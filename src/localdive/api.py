import atexit
from collections.abc import Callable, Iterator
from contextlib import AbstractContextManager, contextmanager, nullcontext
from contextvars import ContextVar
from dataclasses import asdict
from pathlib import Path
from typing import TYPE_CHECKING, Any
from urllib.parse import urlsplit

import numpy as np
from platformdirs import user_data_dir

from localdive import __version__
from localdive.a11y.types import ElementSource
from localdive.agent import route as router
from localdive.agent.commands import Command, parse
from localdive.agent.decision import DecisionLoop
from localdive.agent.executor import Executor, StepResult
from localdive.agent.instant import carry_out
from localdive.agent.loop import AgentLoop
from localdive.agent.result import AgentResult, ConfirmationUnavailable, failure
from localdive.config import load_config, resolve_model
from localdive.decide.types import Decider
from localdive.events import EventBus
from localdive.grounding.ensemble import DEFAULT_AGREE_PX, EnsembleGrounder
from localdive.grounding.grounder import VLMLocator, adapter_for
from localdive.interfaces import STT, TTS, Actuator, Brain, Grounder, Overlay, Point, Screen, Shot
from localdive.linux_session import use_portal
from localdive.perception.screen import MSSScreen, downscale, png_base64
from localdive.perception.windows import NoWindows, Window, WindowSource, make_windows
from localdive.providers import make_brain
from localdive.report import logged_run
from localdive.safety.killswitch import KillSwitch
from localdive.safety.policy import SafetyPolicy
from localdive.safety.takeover import TakeoverWatcher

if TYPE_CHECKING:
    from localdive.voice.setup import VoiceSetup
    from localdive.wayland import PortalDesktop


class _UnavailableGrounder:
    def locate(self, shot: Shot, target: str, window: Window | None = None) -> Point:
        return Point(0, 0, found=False, note="No vision model is configured")


class Runtime:
    portal: "PortalDesktop | None"

    def __init__(
        self,
        config: dict[str, Any],
        *,
        screen: Screen | None = None,
        actuator: Actuator | None = None,
        brain: Brain | None = None,
        grounder: Grounder | None = None,
        overlay: Overlay | None = None,
        tts: TTS | None = None,
        stt: STT | None = None,
        listener: Callable[[float], tuple[np.ndarray, int]] | None = None,
        bus: EventBus | None = None,
        stop: KillSwitch | None = None,
        decider: Decider | None = None,
        elements: ElementSource | None = None,
        windows: WindowSource | None = None,
    ) -> None:
        self.config = config
        self.bus = bus or EventBus()
        self.stop = stop or KillSwitch()
        pinned = int(config.get("monitor") or 0) or None
        self.portal = None
        if screen is None and use_portal(config.get("wayland_portal") is True):
            from localdive.a11y.base import NullSource
            from localdive.wayland import PortalDesktop

            self.portal = PortalDesktop(pinned)
            atexit.register(self.close)
            note = "The Wayland portal provides screen pixels and input, with no window list"
            screen = self.portal
            windows = windows or NoWindows(note)
            elements = elements or NullSource(note)
        self.windows = windows or make_windows()
        self.screen = screen or MSSScreen(monitor=pinned)
        self.overlay = overlay
        self.tts = tts
        self.stt = stt
        self.listener = listener
        self._actuator = actuator
        self._brain = brain
        self._grounder = grounder
        self._decider = decider
        self._elements = elements
        self._voice: VoiceSetup | None = None

    def get_actuator(self) -> Actuator:
        if self._actuator is None:
            from localdive.actions.input import PynputActuator

            speed = float(self.config.get("cursor_speed", 0.2))
            if self.portal is not None:
                from localdive.actions.wayland import WaylandInput

                self._actuator = PynputActuator(WaylandInput(self.portal), stop=self.stop)
            else:
                self._actuator = PynputActuator(stop=self.stop, cursor_speed=speed)
        return self._actuator

    def close(self) -> None:
        if self.portal is not None:
            self.portal.close()
            atexit.unregister(self.close)

    def get_brain(self) -> Brain:
        if self._brain is None:
            settings = resolve_model(self.config, "brain")
            self._brain = make_brain(settings, role="brain", on_event=self._model_event)
        return self._brain

    def get_optional_brain(self) -> Brain | None:
        if self._brain is None and not self.config.get("brain", {}).get("model"):
            return None
        return self.get_brain()

    def get_grounder(self) -> Grounder:
        if self._grounder is None:
            if self.config.get("eyes") or self.config.get("brain"):
                eyes = resolve_model(self.config, "eyes")
                brain = make_brain(eyes, role="eyes", on_event=self._model_event)
                adapter = adapter_for(
                    str(eyes.get("adapter", "generic-json")), str(eyes.get("model", ""))
                )
            else:
                optional_brain = self.get_optional_brain()
                if optional_brain is None:
                    self._grounder = _UnavailableGrounder()
                    return self._grounder
                brain = optional_brain
                adapter = adapter_for("generic-json")
            primary = VLMLocator(brain, adapter)
            advisor_cfg = self.config.get("eyes", {}).get("advisor")
            if isinstance(advisor_cfg, dict) and advisor_cfg.get("enabled", True):
                advisor_settings = self._advisor_settings(advisor_cfg)
                if advisor_settings is not None:
                    advisor_brain = make_brain(
                        advisor_settings, role="eyes", on_event=self._model_event
                    )
                    advisor_adapter = adapter_for(
                        str(advisor_settings.get("adapter", "generic-json")),
                        str(advisor_settings.get("model", "")),
                    )
                    advisor_locator = VLMLocator(advisor_brain, advisor_adapter)
                    referee = self.get_optional_brain()
                    if referee is None or not getattr(referee, "vision", False):
                        referee = (
                            advisor_brain if getattr(advisor_brain, "vision", False) else None
                        )
                    mode = str(advisor_cfg.get("mode", "fallback")).lower()
                    agree_px = float(advisor_cfg.get("agree_px", DEFAULT_AGREE_PX))
                    self._grounder = EnsembleGrounder(
                        primary,
                        advisor_locator,
                        mode=mode,  # type: ignore[arg-type]
                        agree_px=agree_px,
                        referee=referee,
                    )
                    return self._grounder
            self._grounder = primary
        return self._grounder

    def _advisor_settings(self, advisor_cfg: dict[str, Any]) -> dict[str, Any] | None:
        if advisor_cfg.get("model"):
            return dict(advisor_cfg)
        if not self.config.get("brain", {}).get("model"):
            return None
        base = resolve_model(self.config, "brain")
        overrides = {
            k: v for k, v in advisor_cfg.items() if k not in {"enabled", "mode", "agree_px"}
        }
        return {**base, **overrides}

    def get_decider(self) -> Decider:
        if self._decider is None:
            from localdive.decide import make_decider

            settings = resolve_model(self.config, "decider")
            self._decider = make_decider(settings, on_event=self._model_event)
        return self._decider

    def get_elements(self) -> ElementSource:
        if self._elements is None:
            from localdive.a11y import make_source

            self._elements = make_source()
        return self._elements

    def get_voice(self) -> "VoiceSetup":
        """The microphone and the voice. Each part loads when it is used for the first time."""
        if self._voice is None:
            from localdive.voice.setup import VoiceSetup

            self._voice = VoiceSetup(self.config)
        return self._voice

    def has_voice(self) -> bool:
        from localdive.voice.setup import VoiceUnavailable

        try:
            return self.tts is not None or not self.get_voice().missing()
        except VoiceUnavailable:
            return False

    def _model_event(self, event: dict[str, Any]) -> None:
        self.bus.emit("model", **event)


_runtime: Runtime | None = None
_config: dict[str, Any] | None = None
_risk_allowed: ContextVar[bool] = ContextVar("risk_allowed", default=False)
_task_confirmer: ContextVar[Callable[[str], bool] | None] = ContextVar(
    "task_confirmer",
    default=None,
)


def configure(config: dict[str, Any]) -> None:
    global _config, _runtime
    if _runtime is not None:
        _runtime.close()
    _config = config
    _runtime = None


def use_runtime(runtime: Runtime) -> None:
    global _runtime
    _runtime = runtime


def attach_overlay(overlay: Overlay) -> None:
    _get_runtime().overlay = overlay


def attach_voice(
    *,
    tts: TTS | None = None,
    stt: STT | None = None,
    listener: Callable[[float], tuple[np.ndarray, int]] | None = None,
) -> None:
    runtime = _get_runtime()
    runtime.tts = tts
    runtime.stt = stt
    runtime.listener = listener


def _get_runtime() -> Runtime:
    global _runtime
    if _runtime is None:
        _runtime = Runtime(_config if _config is not None else load_config())
    return _runtime


def _policy(runtime: Runtime) -> SafetyPolicy:
    return SafetyPolicy(
        yolo=bool(
            runtime.config.get("allow_risky") or runtime.config.get("yolo") or _risk_allowed.get()
        ),
        dry_run=bool(runtime.config.get("dry_run")),
    )


def _ask(prompt: str) -> bool:
    """Ask the user in the way the caller chose, or in the overlay."""
    runtime = _get_runtime()
    confirmer = _task_confirmer.get()
    if confirmer is not None:
        return confirmer(prompt)
    if runtime.overlay is not None:
        return runtime.overlay.ask_confirm(prompt)
    raise ConfirmationUnavailable(
        prompt,
        "Run it while 'localdive up' is open, or set allow_risky = true in the configuration to "
        "allow risky actions without a question.",
    )


def _log_path(runtime: Runtime) -> Path:
    default = Path(user_data_dir("localdive")) / "actions.jsonl"
    return Path(str(runtime.config.get("action_log") or default))


def _executor() -> Executor:
    runtime = _get_runtime()
    return Executor(
        runtime.screen,
        runtime.get_elements(),
        runtime.windows,
        runtime.get_grounder(),
        runtime.get_actuator,
        ask=_ask,
        stop=runtime.stop,
        policy=_policy(runtime),
        bus=runtime.bus,
        overlay=runtime.overlay,
        brain=runtime.get_optional_brain(),
        log_path=_log_path(runtime),
    )


@contextmanager
def _approved_risk() -> Iterator[None]:
    token = _risk_allowed.set(True)
    try:
        yield
    finally:
        _risk_allowed.reset(token)


@contextmanager
def _with_task_confirmer(confirmer: Callable[[str], bool]) -> Iterator[None]:
    token = _task_confirmer.set(confirmer)
    try:
        yield
    finally:
        _task_confirmer.reset(token)


def _failed(error: Exception, **details: Any) -> dict[str, Any]:
    ended = failure(error)
    return {
        "ok": False,
        "error": ended.summary,
        "reason": ended.reason,
        "code": ended.code,
        "fix": ended.fix,
        **details,
    }


def _act(work: Callable[[Executor], StepResult], **details: Any) -> dict[str, Any]:
    """Let the executor do one thing and tell the caller what came of it."""
    try:
        result = work(_executor())
    except Exception as exc:
        return _failed(exc, **details)
    if result.point is not None and "x" in details:
        details.update(x=result.point.x, y=result.point.y)
    answer = {
        "ok": result.ok,
        "summary": result.summary,
        "code": result.code,
        "how": result.how,
        "changed": result.changed,
        **details,
    }
    if not result.ok:
        answer.update(error=result.error, reason=result.reason, fix=result.fix)
    return answer


def screenshot(monitor: int | None = None, max_side: int = 1280) -> dict[str, Any]:
    try:
        shot = _get_runtime().screen.capture(monitor)
        image, _ = downscale(shot.image, max_side)
        return {
            "ok": True,
            "png_base64": png_base64(image),
            "width": image.width,
            "height": image.height,
            "monitor": shot.monitor,
        }
    except Exception as exc:
        return _failed(exc)


def locate(target: str) -> dict[str, Any]:
    """Find a control without touching it."""
    try:
        spot = _executor().find(target)
    except Exception as exc:
        return _failed(exc, found=False)
    x, y = spot.place
    _get_runtime().bus.emit("point", point=Point(x, y, box=spot.box), target=spot.name, note="")
    return {
        "ok": True,
        "x": x,
        "y": y,
        "found": True,
        "box": spot.box,
        "note": spot.name,
        "how": spot.how,
    }


def click(
    target: str | None = None,
    x: int | None = None,
    y: int | None = None,
    button: str = "left",
    double: bool = False,
) -> dict[str, Any]:
    if not target and (x is None or y is None):
        return _failed(ValueError("Provide a target or both x and y coordinates"))

    def work(executor: Executor) -> StepResult:
        if target or x is None or y is None:
            return executor.click_on(target or "", button, double)
        return executor.click_at(x, y, button, double)

    return _act(work, x=x, y=y, button=button, double=double)


def type_text(text: str, target: str | None = None, enter: bool = False) -> dict[str, Any]:
    def work(executor: Executor) -> StepResult:
        typed = executor.run(Command("type", target or "", text=text))
        if typed.ok and enter:
            sent = executor.run(Command("press", keys=("enter",)))
            return sent if not sent.ok else typed
        return typed

    return _act(work, characters=len(text), enter=enter)


def press_keys(keys: list[str]) -> dict[str, Any]:
    return _act(lambda executor: executor.run(Command("press", keys=tuple(keys))), keys=keys)


def scroll(direction: str, amount: int = 5, target: str | None = None) -> dict[str, Any]:
    command = Command("scroll", target or "", direction=direction, amount=amount)
    return _act(lambda executor: executor.run(command), direction=direction, amount=amount)


def open(what: str) -> dict[str, Any]:
    command = Command("goto" if urlsplit(what).scheme in {"http", "https"} else "open", what)
    return _act(lambda executor: executor.run(command), what=what)


def point(target: str, note: str = "") -> dict[str, Any]:
    if _get_runtime().overlay is None:
        return _failed(RuntimeError("The overlay is not running"))
    command = Command("point", target, text=note)
    return _act(lambda executor: executor.run(command), x=0, y=0, note=note)


def say(text: str) -> dict[str, Any]:
    try:
        runtime = _get_runtime()
        # The overlay shows the text, also where nothing can speak it.
        silent = runtime.overlay is not None and not runtime.has_voice()
        speaker = None if silent else runtime.tts or runtime.get_voice().speaker()
        runtime.bus.emit("say", text=text)
        if speaker is not None:
            speaker.speak(text)
        return {"ok": True, "text": text, "spoken": speaker is not None}
    except Exception as exc:
        return _failed(exc)


def listen(seconds: float = 8.0) -> dict[str, Any]:
    """Return what the user says, as soon as the sentence is over. Waits seconds for the start."""
    try:
        runtime = _get_runtime()
        if runtime.stt is None or runtime.listener is None:
            transcript = runtime.get_voice().hear(seconds)
        else:
            audio, sample_rate = runtime.listener(seconds)
            transcript = runtime.stt.transcribe(audio, sample_rate)
        runtime.bus.emit("transcript", text=transcript)
        return {"ok": True, "text": transcript, "seconds": seconds}
    except Exception as exc:
        return _failed(exc)


def route(request: str, context: str = "") -> str:
    """Tell what a request wants: act, show, answer or ask. context is the conversation so far.

    It needs no look at the screen, and no model when the request is a plain command. Raises when
    the decision model cannot answer.
    """
    runtime = _get_runtime()
    can_answer = runtime.get_optional_brain() is not None
    return runtime.stop.during(
        lambda: router.route(
            request,
            context,
            runtime.get_decider(),
            runtime.bus,
            can_answer=can_answer,
        )
    )


def _watch_takeover(runtime: Runtime, mode: str) -> AbstractContextManager[Any]:
    """Pause the kill switch when the user moves the mouse during an active task."""
    if mode == "show" or runtime.config.get("dry_run") or not runtime.config.get("takeover", True):
        return nullcontext()
    if runtime.portal is not None:
        return nullcontext()
    if runtime._actuator is not None and not hasattr(runtime._actuator, "backend"):
        return nullcontext()
    try:
        actuator = runtime.get_actuator()
        backend = getattr(actuator, "backend", None)
        position = getattr(backend, "position", None)
        if not callable(position):
            return nullcontext()
        position()
    except Exception:
        return nullcontext()
    return TakeoverWatcher(runtime.stop, position, actuator=actuator, bus=runtime.bus)


def run_task(goal: str, mode: str = "do", max_steps: int = 25, context: str = "") -> dict[str, Any]:
    """Finish a whole request. context is the conversation so far, kept apart from the request."""
    try:
        runtime = _get_runtime()
    except Exception as exc:
        return _failed(exc)
    with logged_run(runtime.bus, goal, runtime.config), _watch_takeover(runtime, mode):
        try:
            commands = parse(goal)
            result = (
                carry_out(commands, _executor(), show=mode == "show")
                if commands
                else _loop(runtime, mode).run(goal, mode, max_steps, context)
            )
        except Exception as exc:
            # The loops report how they end. This one could not start.
            result = failure(exc)
            runtime.bus.emit("done", **asdict(result))
    return _answer(result)


def _answer(result: AgentResult) -> dict[str, Any]:
    response: dict[str, Any] = {
        "ok": result.ok,
        "summary": result.summary,
        "steps": result.steps,
        "reason": result.reason,
        "code": result.code,
    }
    if not result.ok:
        response.update(error=result.summary, fix=result.fix)
    return response


def _loop(runtime: Runtime, mode: str) -> AgentLoop | DecisionLoop:
    planner = str(runtime.config.get("planner", "decision"))
    if planner not in {"decision", "llm"}:
        raise ValueError("planner must be 'decision' or 'llm'")
    common: dict[str, Any] = {
        "overlay": runtime.overlay,
        "confirm": _task_confirmer.get(),
        "tts": runtime.tts,
        "bus": runtime.bus,
        "policy": _policy(runtime),
        "stop": runtime.stop,
        "max_side": int(runtime.config.get("max_side", 1280)),
        "log_path": _log_path(runtime),
        "instructions": str(runtime.config.get("instructions", "")),
        "windows": runtime.windows,
    }
    executor = _executor()
    hands = (runtime.screen, runtime.get_grounder(), runtime.get_actuator())
    if planner == "llm" and mode != "auto":
        vision = runtime.config.get("planner_vision")
        return AgentLoop(
            runtime.get_brain(), *hands, executor=executor,
            vision=vision if isinstance(vision, bool) else None, **common,
        )
    return DecisionLoop(
        runtime.get_decider(),
        runtime.get_elements(),
        *hands,
        brain=runtime.get_optional_brain(),
        act_min_confidence=float(runtime.config.get("act_min_confidence", 0.6)),
        executor=executor,
        **common,
    )


def status() -> dict[str, Any]:
    try:
        runtime = _get_runtime()
        return {
            "ok": True,
            "version": __version__,
            "profile": runtime.config.get("profile"),
            "stopped": runtime.stop.stopped,
            "overlay": runtime.overlay is not None,
            "voice": runtime.has_voice(),
        }
    except Exception as exc:
        return _failed(exc)

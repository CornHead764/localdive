"""Turn what a run emits on the event bus into plain lines for the terminal and the run log."""

import platform
import re
import sys
import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from platformdirs import user_data_dir

from localdive import __version__
from localdive.config import configured_secrets, redact_text
from localdive.events import EventBus
from localdive.linux_session import NO_DESKTOP, use_portal

_KINDS = (
    "step",
    "plan",
    "model",
    "decision",
    "point",
    "action",
    "say",
    "confirm_request",
    "confirm_reply",
    "error",
    "done",
)
_HOW = {
    "accessibility": "found by name",
    "eyes": "found by the vision model",
    "keyboard": "by keyboard",
    "system": "by the system",
}
_FIXES = {
    "not_found": (
        "Bring the window with the target to the front, and use the name that is on the screen."
    ),
    "unverified": "Look at the screen to see what happened before you run the command again.",
    "needs_user": (
        "Run the command in a terminal to answer. --yolo allows risky actions without a question."
    ),
    "model_error": "Run 'localdive doctor' to check the model server and the models.",
    "limit": "Split the task into smaller commands, or raise max_steps in the configuration.",
}
_QUOTED = re.compile(r"(?<!\w)[\"'“‘«](.+?)[\"'”’»](?!\w)")
INSTALL = "https://github.com/EschatiaLabs/localdive#install"
NO_REASON = "localdive gave no reason. Run 'localdive logs' to see the last run."


def describe_error(error: BaseException) -> str:
    """The text of an error, or its type when it has none."""
    return " ".join(str(error).split()) or type(error).__name__


_NO_DISPLAY = re.compile(r"cannot connect to display|bad display name|display is unset", re.I)


def fix_for(result: dict[str, Any]) -> str:
    fix = str(result.get("fix") or _FIXES.get(str(result.get("code")), "")).strip()
    if not fix and _NO_DISPLAY.search(str(result.get("error") or "")):
        return NO_DESKTOP
    return fix


def failure(result: dict[str, Any]) -> list[str]:
    """What went wrong, why, and what to do, one line each and without repeating a line."""
    message = str(result.get("error") or result.get("summary") or "").strip() or NO_REASON
    lines = [f"Failed: {message}"]
    reason = str(result.get("reason") or "").strip()
    if reason and reason.casefold() not in message.casefold():
        lines.append(f"Reason: {reason}")
    fix = fix_for(result)
    if fix and fix not in message:
        lines.append(f"Fix: {fix}")
    return lines


def _seconds(data: dict[str, Any]) -> str:
    seconds = data.get("seconds")
    return f"{float(seconds):.1f} s" if seconds is not None else ""


def _action_target(arguments: dict[str, Any]) -> str:
    for key in ("target", "what", "direction", "seconds"):
        if arguments.get(key):
            return str(arguments[key])
    if arguments.get("keys"):
        return "+".join(str(key) for key in arguments["keys"])
    if arguments.get("from_target"):
        return f"{arguments['from_target']} to {arguments.get('to_target', '')}"
    if arguments.get("x") is not None:
        return f"{arguments['x']},{arguments.get('y')}"
    return ""


class RunReport:
    """Describe events as (line, detail) pairs. Detail lines are for verbose output and the log."""

    def __init__(self) -> None:
        self._last_error = ""

    def lines(self, kind: str, data: dict[str, Any]) -> list[tuple[str, bool]]:
        describe: Callable[[dict[str, Any]], list[tuple[str, bool]]] = getattr(self, f"_{kind}")
        return describe(data)

    def _step(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        return [(f"Step {data['step']}/{data['max_steps']}", False)]

    def _plan(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        commands = [str(command) for command in data.get("commands", [])]
        return [(f"Plan {index}: {text}", True) for index, text in enumerate(commands, 1)]

    def _model(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        name, role, phase = data.get("model", ""), data.get("role", "model"), data.get("phase")
        if phase == "loading":
            return [(f"Loading {name}. The first answer can take a minute.", False)]
        if phase == "ready":
            return [(f"{name} is ready after {_seconds(data) or 'loading'}", False)]
        return [(f"  {role} {name} answered in {_seconds(data)}", True)]

    def _decision(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        options = sorted(
            data.get("options", []), key=lambda item: item.get("probability", 0), reverse=True
        )
        texts = {option.get("value"): option.get("text") for option in options}
        chosen = data.get("chosen")
        lines = [
            (
                f"  Decision {data.get('question', '')}: {texts.get(chosen) or chosen} "
                f"({float(data.get('confidence', 0)):.0%})",
                True,
            )
        ]
        others = [option for option in options if option.get("value") != chosen][:4]
        if others:
            choices = "; ".join(
                f"{option['text']} ({option.get('probability', 0):.0%})" for option in others
            )
            lines.append((f"  Other choices: {choices}", True))
        return lines

    def _point(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        point = data["point"]
        target = data.get("target", "")
        if not point.found:
            note = f": {point.note}" if point.note else ""
            return [(f"  Not found: {target}{note}", True)]
        lines = [(f"Grounded {target} at {point.x},{point.y}", False)]
        if point.box is not None:
            lines.append((f"Target box: {tuple(point.box)}", False))
        return lines

    def _action(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        status = data.get("status")
        if status not in {"planned", "done", "denied", "error", "failed"}:
            return []
        target = _action_target(data.get("arguments") or {})
        line = f"{data.get('action')}: {status}" + (f" ({target})" if target else "")
        lines = [(line, False)]
        details = [_HOW.get(data.get("how") or "", data.get("how") or ""), _seconds(data)]
        if any(details):
            lines.append((f"  {', '.join(detail for detail in details if detail)}", True))
        if status in {"error", "failed"}:
            reason = str(data.get("error") or (data.get("arguments") or {}).get("reason") or "")
            self._last_error = reason.strip()
            lines.append((f"  Reason: {self._last_error or NO_REASON}", False))
        return lines

    def _say(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        return [(f"  Says: {data.get('text', '')}", False)]

    def _confirm_request(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        return [(f"  Question: {data.get('prompt', '')}", True)]

    def _confirm_reply(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        return [(f"  Answer: {'yes' if data.get('approved') else 'no'}", True)]

    def _error(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        message = str(data.get("error") or "").strip() or NO_REASON
        # An action that failed has already printed the same reason.
        if self._last_error and message.endswith(self._last_error):
            return []
        return [(f"  Problem: {message}", False)]

    def _done(self, data: dict[str, Any]) -> list[tuple[str, bool]]:
        code = data.get("code") or ("done" if data.get("ok") else "failed")
        texts = [str(data[key]) for key in ("summary", "reason") if data.get(key)]
        detail = "; ".join(dict.fromkeys(texts))
        return [(f"  Result after {data.get('steps', 0)} steps: {code}. {detail}".rstrip(), True)]


def print_events(
    bus: EventBus, write: Callable[[str], None], *, verbose: bool = False
) -> Callable[[], None]:
    """Write every event of the bus as plain lines while it happens. Returns how to end that."""
    report = RunReport()

    def listen(kind: str) -> Callable[[], None]:
        def handler(**data: Any) -> None:
            for line, detail in report.lines(kind, data):
                if verbose or not detail:
                    write(line)

        return bus.on(kind, handler)

    endings = [listen(kind) for kind in _KINDS]

    def end() -> None:
        for unsubscribe in endings:
            unsubscribe()

    return end


def log_path() -> Path:
    return Path(user_data_dir("localdive")) / "last-run.log"


class RunLog:
    """Keep the last run in a file for bug reports. Text that was typed is left out."""

    def __init__(self, path: Path, goal: str, config: dict[str, Any]) -> None:
        self.path = path
        self._started = time.monotonic()
        self._secrets: list[str] = configured_secrets(config)
        self._typed: list[str] = []
        self._hide(*(match.group(1) for match in _QUOTED.finditer(goal)))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")
        python = platform.python_version()
        self.write(f"localdive {__version__}, {platform.platform()}, Python {python}")
        for role in ("brain", "eyes", "decider"):
            settings = config.get(role)
            if isinstance(settings, dict):
                self.write(f"{role}: {settings.get('model')} on {settings.get('runtime')}")
            elif settings:
                self.write(f"{role}: {settings}")
        self.write(f"planner: {config.get('planner')}, profile: {config.get('profile')}")
        if use_portal(config.get("wayland_portal") is True):
            self.write("Capture backend: PipeWire")
            self.write("Input backend: XDG RemoteDesktop portal")
        self.write(f"Request: {goal}")

    def _hide(self, *texts: str) -> None:
        self._typed.extend(text for text in texts if text.strip())
        self._typed.sort(key=len, reverse=True)

    def write(self, line: str) -> None:
        if self._secrets:
            line = redact_text(line, self._secrets)
        for text in self._typed:
            line = re.sub(rf"(?<!\w){re.escape(text)}(?!\w)", "[text omitted]", line)
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(f"{time.monotonic() - self._started:7.1f}  {line}\n")

    def attach(self, bus: EventBus) -> Callable[[], None]:
        def typed(**data: Any) -> None:
            text = (data.get("arguments") or {}).get("text")
            if text and data.get("action") != "say":
                self._hide(str(text))

        endings = [bus.on("action", typed), print_events(bus, self.write, verbose=True)]

        def end() -> None:
            for unsubscribe in endings:
                unsubscribe()

        return end


@contextmanager
def logged_run(bus: EventBus, request: str, config: dict[str, Any]) -> Iterator[None]:
    """Log everything the bus reports inside the block as the last run."""
    try:
        end = RunLog(log_path(), request, config).attach(bus)
    except OSError:
        # A read-only home must not stop the task.
        yield
        return
    try:
        yield
    finally:
        end()


def use_safe_output() -> None:
    """Print a replacement for characters that the console cannot show, instead of failing."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(errors="replace")

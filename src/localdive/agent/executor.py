"""Do one command on the real screen and prove what it did.

After every action the window is compared with how it was before. A result is only ok when a state,
a text or the picture shows it, or when nothing had to be done.
"""

import json
import re
import time
from collections.abc import Callable
from contextlib import suppress
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from functools import partial
from pathlib import Path
from typing import Any
from urllib.parse import quote_plus, urlsplit

from PIL import Image

from localdive.a11y.types import ElementSource
from localdive.actions.apps import open_target
from localdive.agent.commands import Command
from localdive.agent.finder import (
    Finder,
    How,
    Spot,
    same_app,
    short,
    spot_of,
    title,
    usable,
)
from localdive.agent.phrases import SITES, WEB_SEARCH
from localdive.agent.result import CommandFailed, failure
from localdive.agent.scene import (
    ENTRIES,
    Place,
    Scene,
    center,
    changed,
    control_at,
    desktop_box,
    dirty_box,
    distance,
    holds,
)
from localdive.agent.targets import (
    BACK,
    CONTROLS,
    FORWARD,
    SAME,
    SEARCH,
    STATES,
    Reading,
    clean,
    exact,
    nearest_names,
    normal,
    same_name,
    split_kind,
    window_named,
)
from localdive.events import EventBus
from localdive.interfaces import Actuator, Brain, Grounder, Overlay, Point, Screen, Shot
from localdive.perception.change import difference, wait_until_still
from localdive.perception.screen import downscale
from localdive.perception.windows import Window, WindowSource
from localdive.providers.openai_compat import vision_message
from localdive.safety.killswitch import KillSwitch, PausedError, StoppedError
from localdive.safety.policy import Deed, SafetyPolicy

_EFFECT_S = 1.5  # how long an action may take to show something
_OPEN_S = 15.0
_SCROLLS = 12
#: A second click on one of these does the same as the first one.
_REPEATABLE = {"tab", "link", "listitem", "treeitem", "radio", "textbox"}
_FIELDS = {"textbox", "combobox"}
_FILE = re.compile(r"\.[a-z]\w{1,4}$", re.IGNORECASE)
_BROWSER = re.compile(
    r"firefox|chrom|\bedge\b|safari|brave|opera|vivaldi|epiphany|konqueror|librewolf", re.I
)
#: How the eyes are asked for a control that holds a state, a value or a text. Measured on settings
#: pages of three systems: with the bare name Deixis finds 14 of 28 such controls, with these 27.
_SWITCH = "the checkbox or switch for {}"
_VALUE = "the value box for {}"
_FIELD = "the text field for {}"
#: Shortcuts that work without a window.
_GLOBAL_KEYS = {"win", "cmd", "alt", "mod", "print_screen"}
_YES_NO = {
    "type": "object",
    "properties": {"answer": {"type": "string", "enum": ["yes", "no", "unclear"]}},
    "required": ["answer"],
}


@dataclass(frozen=True)
class StepResult:
    """What became of one command.

    error says what went wrong, reason why and fix what the user can do. how tells what found the
    control or did the work. changed means that something on the screen is different now.
    """

    ok: bool
    summary: str
    error: str = ""
    changed: bool = False
    how: How = ""
    code: str = "done"
    reason: str = ""
    fix: str = ""
    point: Point | None = None


class _LookAgain(Exception):
    """The user has answered a question, and the screen may be a different one now."""


class Executor:
    def __init__(
        self,
        screen: Screen,
        elements: ElementSource,
        windows: WindowSource,
        eyes: Grounder,
        hands: Callable[[], Actuator],
        *,
        ask: Callable[[str], bool],
        stop: KillSwitch | None = None,
        policy: SafetyPolicy | None = None,
        bus: EventBus | None = None,
        overlay: Overlay | None = None,
        brain: Brain | None = None,
        launch: Callable[[str], None] = open_target,
        log_path: Path | None = None,
    ) -> None:
        self.stop = stop or KillSwitch()
        self.bus = bus or EventBus()
        self.windows = windows
        self.policy = policy or SafetyPolicy()
        self.ask = ask
        self.overlay = overlay
        self.finder = Finder(
            screen,
            elements,
            windows,
            eyes,
            stop=self.stop,
            bus=self.bus,
            clear_ring=self.clear_ring,
        )
        self.brain = brain
        self.launch = launch
        self.log_path = log_path
        self.step = 0
        self._hands = hands
        self._doing: tuple[str, dict[str, Any]] = ("", {})
        self._approved = ""
        self._pressed = 0
        self._opening: tuple[Scene, Scene, Callable[[], None], Place] | None = None

    @property
    def hands(self) -> Actuator:
        return self._hands()

    # One command

    def run(self, command: Command) -> StepResult:
        """Do a command once. It starts again with a new look when the user took over meanwhile."""
        work = partial(getattr(self, f"_do_{command.action}"), command)
        return self._reported(*_event(command), work)

    def click_on(self, target: str, button: str = "left", double: bool = False) -> StepResult:
        """Click a control that the caller names, with any mouse button."""
        arguments = {"target": target, "button": button, "double": double}

        def click() -> StepResult:
            return self._press(*self.finder.find(target, self._look()), button, double)

        return self._reported("click", arguments, click)

    def click_at(self, x: int, y: int, button: str = "left", double: bool = False) -> StepResult:
        """Click a place that the caller chose, in whatever window is there."""

        def click() -> StepResult:
            scene = self.finder.look_at((x, y))
            element = control_at((x, y), scene.elements)
            name = element.name if element and element.name else f"{x},{y}"
            return self._press(scene, Spot((x, y), name, "system", element), button, double)

        arguments = {"target": None, "x": x, "y": y, "button": button, "double": double}
        return self._reported("click", arguments, click)

    def find(self, target: str) -> Spot:
        """Find a control without touching it."""
        return self._uninterrupted(lambda: self.finder.find(target, self._look(False))[1])

    def _uninterrupted(self, work: Callable[[], Any]) -> Any:
        while True:
            self.stop.wait()
            try:
                return work()
            except (PausedError, _LookAgain):
                continue

    def _reported(
        self, action: str, arguments: dict[str, Any], work: Callable[[], StepResult]
    ) -> StepResult:
        begun = time.monotonic()
        self._doing, self._approved, self._pressed = (action, arguments), "", 0
        self.report("planned")
        try:
            result = self._uninterrupted(work)
        except StoppedError:
            self.report("failed", error="Task stopped")
            raise
        except Exception as exc:
            ended = failure(exc)
            error = ended.summary
            result = StepResult(
                False, error, error, code=ended.code, reason=ended.reason, fix=ended.fix
            )
        status = "done" if result.ok else "denied" if result.code == "declined" else "failed"
        seconds = round(time.monotonic() - begun, 2)
        self.report(status, error=result.error, how=result.how, seconds=seconds)
        return result

    def report(self, status: str, *, error: str = "", **details: Any) -> None:
        """Tell everybody who listens what happens, and keep it in the action log."""
        action, arguments = self._doing
        record = {
            "status": status, "action": action, "arguments": arguments, "step": self.step,
            "error": error, **{key: value for key, value in details.items() if value},
        }  # fmt: skip
        self.bus.emit("action", **record)
        if self.log_path is None:
            return
        if "text" in arguments:
            record["arguments"] = {**arguments, "text": "[text omitted]"}
        record = {"time": datetime.now(timezone.utc).isoformat(), **record}
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        with self.log_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")

    # Showing and asking

    def clear_ring(self) -> None:
        if self.overlay is not None:
            self.overlay.clear()

    def _show(self, spot: Spot, label: str) -> Point:
        point = Point(*spot.place, box=spot.element.box if spot.element else None, note=label)
        self.bus.emit("point", point=point, target=spot.name, note=label)
        if self.overlay is not None:
            self.overlay.show_point(point, label)
            # The action at the point starts once the ghost cursor arrives there.
            self.overlay.glide_to(point)
        return point

    def _permit(
        self,
        deed: Deed,
        scene: Scene,
        what: str,
        spot: Spot | None = None,
        *,
        name: str = "",
        text: str = "",
        keys: tuple[str, ...] = (),
    ) -> None:
        """Ask before something risky. After a yes the command starts again with a new look."""
        name, role = (spot.name, spot.role) if spot else (name, "")
        closes_window = bool(spot and spot.element and spot.element.closes_window)
        judged = self.policy.judge(
            deed,
            name=name,
            role=role,
            text=text,
            keys=keys,
            window=scene.window,
            closes_window=closes_window,
        )
        if judged.forbidden:
            raise _for_the_user(scene.window, judged.reason)
        question = f"{what}? {judged.reason}"
        if not judged.confirmation_required or self.policy.dry_run or question == self._approved:
            return
        action, arguments = self._doing
        self.bus.emit("confirm_request", prompt=question, action=action, arguments=arguments)
        approved = self.ask(question)
        self.bus.emit("confirm_reply", approved=approved, action=action)
        if not approved:
            raise CommandFailed("You said no, so nothing was done.", "declined", judged.reason)
        self._approved = question
        if spot is not None:
            self._open_again(spot.place)
        raise _LookAgain

    def _open_again(self, place: Place) -> None:
        """A question takes the focus, and that closes a menu. Open it the same way once more.

        The place came up with the last click, and the window looks as it did before that click.
        """
        if self._opening is None:
            return
        before, after, click, there = self._opening
        if difference(before.shot, after.shot, (place[0] - 8, place[1] - 8, 16, 16)):
            self.hands.move(*there)
            now = self.finder.settle(self._look())
            if not changed(before, now, there):
                self._effect(now, click, there)

    def _look(self, to_act: bool = True) -> Scene:
        scene = self.finder.look(to_act=to_act)
        if to_act:
            judged = self.policy.judge("press", window=scene.window)
            if judged.forbidden:
                raise _for_the_user(scene.window, judged.reason)
        return scene

    def _sees(self, picture: Image.Image, question: str) -> bool | None:
        """Ask the language model something about a picture that has the answer yes or no."""
        brain = self.brain
        if brain is None or not getattr(brain, "vision", False):
            return None
        text = f'{question} Reply with JSON: {{"answer": "yes"}}, "no" or "unclear".'
        message = vision_message(text, picture, image_first=True)
        reply = self.stop.during(lambda: brain.step([message], [], schema=_YES_NO, max_tokens=24))
        with suppress(ValueError, AttributeError):
            return {"yes": True, "no": False}.get(json.loads(reply.content or "{}").get("answer"))
        return None

    # Acting and proving

    def _effect(
        self,
        scene: Scene,
        act: Callable[[], None],
        place: Place | None = None,
        seconds: float = _EFFECT_S,
    ) -> Scene | None:
        """Do something and return the desktop afterwards, or None when nothing changed."""
        self._opening = None
        if place is not None:
            self.hands.move(*place)
        self.clear_ring()
        before = self.finder.settle(scene)
        act()
        end = time.monotonic() + seconds
        while True:
            shot = wait_until_still(self.finder.capture, check=self._unless_stopped, box=before.box)
            after = self.finder.read(self.windows.target(), shot)
            if changed(before, after, place):
                self.finder.record_change(before, after)
                if place is not None and not self._approved:
                    self._opening = before, after, act, place
                return after
            if time.monotonic() >= end:
                return None

    def _unless_stopped(self) -> None:
        """A pause has to wait now. Starting again would do the same thing a second time."""
        if self.stop.stopped:
            raise StoppedError("Task stopped")

    def _hit(
        self, scene: Scene, spot: Spot, button: str = "left", double: bool = False
    ) -> Scene | None:
        """Click a control, after making sure that the click lands in its window."""
        front = self.windows.target()
        if (
            scene.window is not None
            and (
                (
                    button == "left"
                    and spot.how == "eyes"
                    and spot.element is None
                    and self._opening is None
                    and not self._approved
                )
                or front is None
                or front.id != scene.window.id
                or not front.focused
            )
            and not self.windows.activate(scene.window)
        ):
            raise _unproven(f"I could not bring {title(scene.window)} to the front to click it.")
        top = self.finder.window_at(spot.place)
        if top is not None and scene.window is not None and not same_app(top, scene.window):
            self.windows.activate(scene.window)
            top = self.finder.window_at(spot.place)
            if top is not None and not same_app(top, scene.window):
                raise CommandFailed(
                    f"{title(top)} covers {spot.name}, so I did not click.",
                    "needs_user",
                    "The click would go into the wrong window.",
                    f"Move or close {title(top)}, then try again.",
                )
        return self._effect(
            scene, lambda: self.hands.click(*spot.place, button, double), spot.place
        )

    def _press(
        self, scene: Scene, spot: Spot, button: str = "left", double: bool = False
    ) -> StepResult:
        """Click a control once and say what came of it."""
        verb = "Double-click" if double else "Right-click" if button == "right" else "Click"
        if button == "left":
            self._permit("press", scene, f'{verb} "{spot.name}" in {title(scene.window)}', spot)
        point = self._show(spot, verb)
        if self.policy.dry_run:
            return StepResult(True, f"Would {verb.lower()} {spot.name}.", how=spot.how, point=point)
        after = self._hit(scene, spot, button, double)
        if after is None and verb == "Click" and spot.role in _REPEATABLE:
            scene = self._look()
            spot = self._again(spot, scene) or spot
            if spot.element and (
                spot.element.selected
                or (spot.role in {"textbox", *ENTRIES} and spot.element.focused)
            ):
                return StepResult(True, f"{spot.name} is selected.", how=spot.how, point=point)
            after = self._hit(scene, spot)
        if after is None:
            raise _no_effect(verb, spot, scene)
        return StepResult(True, f"{verb}ed {spot.name}.", changed=True, how=spot.how, point=point)

    def _again(self, spot: Spot, scene: Scene) -> Spot | None:
        """The same control in a newer look at the window."""
        element = spot.element
        same = [
            e for e in scene.elements
            if element is not None and (e.role, e.name) == (element.role, element.name)
        ]  # fmt: skip
        if not same and element is not None:
            same = [
                e for e in scene.elements
                if e.role == element.role and distance(e.box, spot.place) == 0
            ]  # fmt: skip
        if not same:
            return None
        nearest = min(same, key=lambda e: distance(e.box, spot.place))
        return replace(spot_of(nearest), how=spot.how)

    def _value(self, spot: Spot, scene: Scene) -> str | None:
        now = self._again(spot, scene)
        if now is None or now.element is None:
            return None
        if (
            now.element.value is None
            and spot.role == "combobox"
            and spot.element is not None
            and not same_name(now.element.name, spot.element.name)
        ):
            return now.element.name
        return now.element.value

    # The commands

    def _do_click(self, command: Command) -> StepResult:
        scene, spot = self.finder.find(command.target, self._look())
        if command.on and self._state(spot, scene):
            return StepResult(True, f"{spot.name} was already selected.", how=spot.how)
        return self._press(scene, spot)

    def _do_double_click(self, command: Command) -> StepResult:
        return self._press(*self.finder.find(command.target, self._look()), double=True)

    def _do_right_click(self, command: Command) -> StepResult:
        return self._press(*self.finder.find(command.target, self._look()), button="right")

    def _do_toggle(self, command: Command) -> StepResult:
        scene, spot = self.finder.find(command.target, self._look(), _SWITCH)
        state = self._state(spot, scene)
        if command.on is not None and state is command.on:
            return StepResult(True, f"{spot.name} was already {_on(state)}.", how=spot.how)
        if state is None and spot.role not in CONTROLS - STATES:
            raise _unproven(
                f"I cannot tell whether {spot.name} is on or off, so I did not touch it.",
                "The app does not say it, and the picture does not show it clearly.",
                f'Say "click {spot.name}" to press it anyway.',
            )
        done = self._press(scene, spot)
        if state is None or self.policy.dry_run:
            return done
        after = self.finder.now()
        shown = self._state(self._again(spot, after) or spot, after)
        if shown is not (not state):
            raise _unproven(
                f"I clicked {spot.name}, but I cannot see that it is {_on(not state)} now.",
                "Something changed on the screen, but the state of the control did not follow.",
            )
        return replace(done, summary=f"{spot.name} is {_on(not state)} now.")

    def _state(self, spot: Spot, scene: Scene) -> bool | None:
        """Whether a checkbox, a switch or an option is on."""
        element = spot.element
        if element is not None and element.checked is not None:
            return element.checked
        if spot.role in {"listitem", "tab"}:
            return element.selected if element else None
        if spot.role not in {"", *STATES}:
            return None
        question = (
            f'The picture shows a control named "{spot.name}". '
            "Is it switched on, checked or selected?"
        )
        return self._sees(_row(scene, spot), question)

    def _do_set(self, command: Command) -> StepResult:
        scene, spot = self.finder.find(command.target, self._look(), _VALUE)
        wanted, value = command.text, spot.element.value if spot.element else None
        if value is not None and _shows(value, wanted):
            return StepResult(True, f"{spot.name} was already {wanted or 'empty'}.", how=spot.how)
        if spot.role in {"tab", "listitem", *STATES}:
            return self._press(scene, spot)
        self._permit("type", scene, f"Change {spot.name}", spot, text=wanted)
        point = self._show(spot, "Set")
        if self.policy.dry_run:
            return StepResult(True, f"Would set {spot.name} to {wanted}.", how=spot.how)
        if spot.role == "slider":
            done = self._slide(scene, spot, wanted)
        elif spot.role == "textbox" or not wanted:
            self._hit(scene, spot)
            done = self._fill(spot, wanted)
        else:
            done = self._choose(scene, spot, wanted)
        return replace(done, how=spot.how, point=point)

    def _choose(self, scene: Scene, spot: Spot, option: str) -> StepResult:
        """Open a list and choose one entry."""
        after = self._hit(scene, spot)
        opened = after or self.finder.now()
        known = {(e.role, e.name) for e in scene.elements}
        entries = [e for e in opened.elements if (e.role, e.name) not in known]
        named = exact(Reading(option), entries)
        entry = spot_of(named[0]) if named else None
        if entry is None and (after or spot.element):
            entry = self.finder.seen(f"{option} in the list", opened)[0]
        if entry is None and spot.element is None:
            question = f'Is the control named "{spot.name}" a text field that one can write into?'
            field = self._sees(_row(scene, spot), question)
            if field or (field is None and after):
                return self._fill(spot, option)
            if after is None:
                raise _no_effect("Click", spot, scene)
        if entry is None:
            self.hands.press_keys(["esc"])
            shown = ", ".join(nearest_names(option, entries))
            raise CommandFailed(
                f"{spot.name} has no entry named {option}.",
                "not_found",
                f"The list shows {shown}." if shown else "I do not see it in the open list.",
                "Use one of the names in the list.",
            )
        self._hit(opened, entry)
        return self._proven(spot, self.finder.now(), option, before=scene)

    def _fill(self, spot: Spot, text: str) -> StepResult:
        """Replace what is in the field with the caret."""

        def write() -> None:
            self.hands.press_keys(["mod", "a"])
            if text:
                self.hands.type_text(text)
            else:
                self.hands.press_keys(["backspace"])

        self._effect(_in_front(self.finder.now()), write)
        return self._proven(spot, self.finder.now(), text)

    def _proven(
        self, spot: Spot, scene: Scene, text: str, *, before: Scene | None = None
    ) -> StepResult:
        """Check that a field or a list shows what it was set to."""
        value, wanted = self._value(spot, scene), text or "empty"
        question = (
            f'Does the control named "{spot.name}" show the text "{text}"?'
            if text
            else f'Is the field named "{spot.name}" empty?'
        )
        picture = _row(scene, spot)
        right = self._sees(picture, question) if value is None else _shows(value, text)
        if value is not None and right is False and self._sees(picture, question) is True:
            right = True
        if (
            right is not True
            and before is not None
            and spot.box is not None
            and difference(before.shot, scene.shot, spot.box) > 0
        ):
            right = True
        if right is None:
            raise _unproven(
                f"I set {spot.name} to {wanted}, but I cannot read whether it worked.",
                "The app does not say what the control contains.",
            )
        if not right:
            raise _unproven(
                f"I could not set {spot.name} to {wanted}.", f"It shows {value}." if value else ""
            )
        return StepResult(True, f"{spot.name} is {wanted} now.", changed=True)

    def _slide(self, scene: Scene, spot: Spot, wanted: str) -> StepResult:
        """Move a slider with the arrow keys and read what each one does."""
        goal, value = _number(wanted), _number(spot.element.value) if spot.element else None
        if goal is None or value is None:
            raise _unproven(
                f"I cannot read the value of {spot.name}, so I did not touch it.",
                "The app does not say where the slider is.",
                'Move it yourself, or say for example "press right 5 times".',
            )
        self._hit(scene, spot)
        value = _number(self._value(spot, self.finder.now())) or value
        size = 0.0
        for _ in range(8):
            if value == goal or abs(goal - value) < size / 2:
                return StepResult(True, f"{spot.name} is {value:g} now.", changed=True)
            count = min(200, max(1, round(abs(goal - value) / size))) if size else 1
            for _ in range(count):
                self.hands.press_keys(["right" if goal > value else "left"])
            self.finder.rest(0.15)
            moved = _number(self._value(spot, self.finder.now()))
            if moved is None or moved == value:
                break
            size, value = abs(moved - value) / count, moved
        raise _unproven(f"{spot.name} is at {value:g}, and I could not bring it to {goal:g}.")

    def _do_type(self, command: Command) -> StepResult:
        scene, spot = self._look(), None
        window = window_named(command.target, scene.windows) if command.target else None
        if window is not None and not window.launcher:
            self.windows.activate(window)
            scene = self._look()
        elif command.target:
            scene, spot = self.finder.find(command.target, scene, _FIELD)
        spot = spot or _field(scene)
        if scene.window is None and spot is None:
            raise _no_window("type anything", "The text")
        where = spot.name if spot else title(scene.window)
        text = command.text
        self._permit("type", scene, f"Type {_quoted(text)} into {where}", spot, text=text)
        point = self._show(spot, "Type here") if spot else None
        how = spot.how if spot else "keyboard"
        if self.policy.dry_run:
            return StepResult(True, f"Would type into {where}.", how=how, point=point)
        if spot is not None and not (spot.element and spot.element.focused):
            self._hit(scene, spot)
        ready = _in_front(self.finder.now())
        after = self._write(ready, text)
        if after is None or (spot is not None and not self._arrived(ready, after, spot, text)):
            raise _unproven(
                f"I typed into {where}, but the text did not arrive there.",
                "The field may not take text right now, or it changes what is typed.",
            )
        return StepResult(
            True, f"Typed {_quoted(text)} into {where}.", changed=True, how=how, point=point
        )

    def _arrived(self, before: Scene, after: Scene, spot: Spot, text: str) -> bool:
        """Whether a text is in its field now. It can also land in the field that had the caret."""
        value = self._value(spot, after)
        if value is not None:
            return _contains(value, text)
        left, _, width, _ = after.box or desktop_box(after.shot)
        line = spot.box or (left, spot.place[1] - 14, width, 28)
        if difference(before.shot, after.shot, line):
            return True
        # An empty document takes a text at its top, wherever the click was.
        # Send only the changed dirty-rect crop when compact (~5x fewer vision tokens).
        question = f"Does the picture show the text {_quoted(text)} in a field or a document?"
        return bool(self._sees(_changed_view(before, after), question))

    def _write(self, scene: Scene, text: str) -> Scene | None:
        """Type a text once. It does not start again when the user takes over in the middle."""
        begun = False

        def write() -> None:
            nonlocal begun
            begun = True
            self.hands.type_text(text)

        try:
            return self._effect(scene, write)
        except PausedError:
            if not begun:
                raise
            raise CommandFailed(
                "You took over while I was typing, so a part of the text may be missing.",
                "needs_user",
                "I do not type the same text twice.",
                "Look at the field, then tell me what to do.",
            ) from None

    def _do_press(self, command: Command) -> StepResult:
        scene, shown = self._look(), _keys(command.keys)
        if command.target and command.target != "+".join(command.keys):
            named = [e for e in exact(Reading(command.target), scene.elements) if e.enabled]
            if len(named) == 1 and named[0].role in CONTROLS:
                return self._press(scene, spot_of(named[0]))
        if scene.window is None and not set(command.keys) & _GLOBAL_KEYS:
            raise _no_window(f"press {shown}", "The key")
        focus = next((spot_of(e) for e in scene.elements if e.focused), None)
        question = f"Press {shown} in {title(scene.window)}"
        self._permit("keys", scene, question, focus, keys=command.keys)
        if self.policy.dry_run:
            return StepResult(True, f"Would press {shown}.", how="keyboard")

        def press() -> None:
            # What was pressed before a pause is not pressed again after it.
            while self._pressed < max(1, command.amount):
                self.hands.press_keys(list(command.keys))
                self._pressed += 1

        after = self._effect(scene, press, seconds=0.5)
        times = f" {command.amount} times" if command.amount > 1 else ""
        if after is None:
            raise _unproven(
                f"I pressed {shown}{times} in {title(scene.window)}, but nothing changed.",
                "The app did not show any result of the key action.",
                "Check that the right window is active, then try again.",
            )
        return StepResult(True, f"Pressed {shown}{times}.", changed=True, how="keyboard")

    def _do_scroll(self, command: Command) -> StepResult:
        scene = self._look()
        place = center(scene.box) if scene.box else None
        if command.target and split_kind(clean(command.target))[1] not in {"page", "window", "app"}:
            scene, spot = self.finder.find(command.target, scene)
            place = spot.place
        if command.to and command.to not in {"top", "bottom"}:
            return self._scroll_to(command.to, scene, place)
        direction = command.direction or ("up" if command.to == "top" else "down")
        if self.policy.dry_run:
            return StepResult(True, f"Would scroll {direction}.", how="system")
        amount = 30 if command.to else command.amount or 5
        moved = self._wheel(scene, direction, amount, place)
        where = f" in {short(command.target)}" if command.target else ""
        if moved is None:
            raise _unproven(
                f"I scrolled {direction}{where}, but nothing moved.",
                "It may be at the end already, or another part of the window has to be scrolled.",
                "Name the list or the part of the window to scroll.",
            )
        for _ in range(_SCROLLS if command.to else 0):
            moved = self._wheel(moved, direction, amount, place)
            if moved is None:
                break
        end = f"to the {command.to}" if command.to else direction
        return StepResult(True, f"Scrolled {end}{where}.", changed=True, how="system")

    def _wheel(
        self, scene: Scene, direction: str, amount: int, place: Place | None
    ) -> Scene | None:
        x, y = place or (None, None)
        turn = partial(self.hands.scroll, direction, amount, x, y)
        return self._effect(scene, turn, place, seconds=0.4)

    def _scroll_to(self, name: str, scene: Scene, place: Place | None) -> StepResult:
        target, steps = clean(name), 0
        for direction in ("down", "up"):
            for _ in range(_SCROLLS):
                spot = self.finder.named(target, scene) or self.finder.seen(target, scene)[0]
                if spot is not None:
                    point = self._show(spot, "Here")
                    found = f"{spot.name} is in view."
                    return StepResult(True, found, changed=steps > 0, how=spot.how, point=point)
                moved = self._wheel(scene, direction, 5, place)
                if moved is None:
                    break
                scene, steps = moved, steps + 1
            # The way back starts where the first look was.
            scene = self._wheel(scene, "up", 5 * steps, place) or scene
        raise self.finder.missing(target, scene)

    def _do_drag(self, command: Command) -> StepResult:
        scene, start = self.finder.find(command.target, self._look())
        scene, end = self.finder.find(command.to, scene)
        self._permit("press", scene, f"Drag {start.name} to {end.name}", end)
        point = self._show(end, "Drag here")
        if self.policy.dry_run:
            return StepResult(True, f"Would drag {start.name} to {end.name}.", how=start.how)
        after = self._effect(scene, lambda: self.hands.drag(start.place, end.place), start.place)
        if after is None:
            raise _unproven(f"I dragged {start.name} to {end.name}, but nothing moved.")
        done = f"Dragged {start.name} to {end.name}."
        return StepResult(True, done, changed=True, how=start.how, point=point)

    def _do_move_window(self, command: Command) -> StepResult:
        scene = self._look(to_act=not self.policy.dry_run)
        window = window_named(command.target, scene.windows) if command.target else scene.window
        if window is not None and not holds(desktop_box(scene.shot), center(window.box)):
            scene = self.finder.look_at(center(window.box))
        name = (window.title or window.app) if window is not None else command.target
        subject = f'the window titled "{name}"' if name else "the active foreground window"
        query = (
            f"the draggable title bar of {subject}, in the middle of its title, away from buttons "
            "and tabs. If that window has no visible draggable title bar, report not found"
        )
        eyes = self.finder.eyes
        anchor = self.stop.during(lambda: eyes.locate(scene.shot, query, window))
        start = (anchor.x, anchor.y)
        screen = desktop_box(scene.shot)
        topmost = self.finder.window_at(start)
        if (
            not anchor.found
            or not holds(screen, start)
            or (
                window is not None
                and (
                    not holds(window.box, start)
                    or (topmost is not None and topmost.id != window.id)
                )
            )
        ):
            raise CommandFailed(
                f"I could not find a draggable title bar for {subject}.",
                "not_found",
                "The requested window needs a visible title bar on the shared screen.",
                "Bring it to the front and restore it from maximized or fullscreen if needed.",
            )
        direction = command.direction
        axis = 0 if direction in {"left", "right"} else 1
        sign = -1 if direction in {"left", "up"} else 1
        span = screen[axis + 2]
        wanted = command.amount or max(1, span // 5)
        margin = min(24, span // 4)
        edge = screen[axis] + (margin if sign < 0 else span - margin - 1)
        shift = sign * max(0, min(wanted, sign * (edge - start[axis])))
        if not shift:
            return StepResult(True, "The title bar is already at that edge.", how="eyes")
        destination = (start[0] + shift, start[1]) if axis == 0 else (start[0], start[1] + shift)
        description = f"{subject} {direction} by {abs(shift)} pixels"
        self._permit("press", scene, f"Move {description}", Spot(start, subject, "eyes"))
        if self.policy.dry_run:
            return StepResult(True, f"Would move {description}.", how="eyes")
        after = self._effect(scene, lambda: self.hands.drag(start, destination), start)
        verified = False
        if after is not None:
            if window is not None:
                moved = next((item for item in after.windows if item.id == window.id), None)
                verified = moved is not None and sign * (moved.box[axis] - window.box[axis]) > 0
            else:
                # The portal has no window list. Look for the same title bar in a fresh frame.
                located = eyes.locate(after.shot, query)
                tolerance = max(12, min(72, abs(shift) // 3))
                verified = (
                    located.found
                    and max(abs(located.x - destination[0]), abs(located.y - destination[1]))
                    <= tolerance
                )
        if not verified:
            raise _unproven(f"I could not confirm that {subject} moved {direction}.")
        return StepResult(True, f"Moved {subject} {direction}.", changed=True, how="eyes")

    def _do_open(self, command: Command) -> StepResult:
        """Use a control in the window, then a window that is open, then start the app."""
        target = clean(command.target)
        name, kind = split_kind(target)
        app = kind in {"app", "window"}
        name = name if app and name else target
        scene, spot, elsewhere = self._look(), None, ""
        if not app:
            spot = self.finder.named(target, scene)
        window = window_named(name, scene.windows)
        if spot is None and window is not None:
            return self._bring(window)
        if not app and spot is None and scene.window and not scene.elements:
            # The names in this window are unknown, so a control can be missed.
            spot, elsewhere = self.finder.seen(target, scene)
        if spot is not None:
            double = spot.role in ENTRIES or bool(_FILE.search(spot.name))
            return self._press(scene, usable(spot), double=double)
        self._permit("open", scene, f"Open {name}", name=name)
        if self.policy.dry_run:
            return StepResult(True, f"Would open {name}.", how="system")
        try:
            return self._start(scene, name, lambda window: window_named(name, [window]) is not None)
        except FileNotFoundError:
            if site := SITES.get(normal(name)):
                return self._go(scene, f"https://{urlsplit(site).netloc}")
        if not app and scene.elements:
            spot, elsewhere = self.finder.seen(target, scene)
            if spot is not None:
                return self._press(scene, spot)
        if not app:
            raise self.finder.missing(target, scene, elsewhere)
        raise CommandFailed(
            f"There is no app named {name} on this computer.",
            "not_found",
            "It is not among the open windows and not among the installed apps.",
            "Check the name, or install the app first.",
        )

    def _start(self, scene: Scene, what: str, arrived: Callable[[Window], bool]) -> StepResult:
        """Open an app or an address and wait for its window."""
        known = {window.id for window in scene.windows}
        before = self.finder.capture()
        self.launch(what)
        end = time.monotonic() + _OPEN_S
        while time.monotonic() < end:
            self.finder.rest(0.2)
            front = self.windows.target()
            if front is not None and (front.id not in known or arrived(front)):
                wait_until_still(
                    self.finder.capture, timeout_s=3, check=self.stop.check, box=front.box
                )
                front = self.windows.target() or front
                return StepResult(True, f"{title(front)} is open.", changed=True, how="system")
            if front is None and difference(before, self.finder.capture()):
                return StepResult(True, f"Opened {what}.", changed=True, how="system")
        raise _unproven(
            f"I opened {what}, but no window of it came up within {_OPEN_S:g} seconds.",
            "It may still be loading, or it runs in the background.",
            "Wait a moment and look for its window.",
        )

    def _bring(self, window: Window) -> StepResult:
        front = self.windows.target()
        if front is not None and front.id == window.id and front.focused:
            return StepResult(True, f"{title(window)} is already in front.", how="system")
        if self.policy.dry_run:
            return StepResult(True, f"Would switch to {title(window)}.", how="system")
        if not self.windows.activate(window):
            raise _unproven(
                f"I could not bring {title(window)} to the front.",
                "The system did not let localdive change the window.",
                "Click the window yourself, then go on.",
            )
        return StepResult(True, f"{title(window)} is in front.", changed=True, how="system")

    def _do_goto(self, command: Command) -> StepResult:
        scene, where = self._look(), command.target
        if where not in {"back", "forward"}:
            self._permit("open", scene, f"Open {where}", name=where)
            if self.policy.dry_run:
                return StepResult(True, f"Would open {where}.", how="system")
            return self._go(scene, where)
        if scene.window is None or not _is_browser(scene.window):
            name = BACK if where == "back" else FORWARD
            buttons = [e for e in scene.elements if SAME.get(normal(e.name)) == name]
            if buttons:
                return self._press(scene, usable(spot_of(buttons[0])))
            if spot := self.finder.seen(f"{where.capitalize()} button", scene)[0]:
                return self._press(scene, spot)
        mac = getattr(self.hands, "platform", "") == "darwin"
        arrow, bracket = ("left", "[") if where == "back" else ("right", "]")
        keys = ["cmd", bracket] if mac else ["alt", arrow]
        if self.policy.dry_run:
            return StepResult(True, f"Would go {where}.", how="keyboard")
        if self._effect(scene, lambda: self.hands.press_keys(keys)) is None:
            raise _unproven(
                f"I could not go {where} in {title(scene.window)}.",
                f"I see no {where} button, and {_keys(keys)} changed nothing.",
                "Name the button or the page to go to.",
            )
        return StepResult(True, f"Went {where}.", changed=True, how="keyboard")

    def _go(self, scene: Scene, address: str) -> StepResult:
        before = scene.window
        done = self._start(
            scene,
            address,
            lambda window: before is None or (window.id, window.title) != (before.id, before.title),
        )
        site = re.sub(r"^https?://(?:www\.)?|/$", "", address)
        return replace(done, summary=f"Opened {site}.")

    def _do_search(self, command: Command) -> StepResult:
        """Use the search field of the window. Without one, search the web."""
        scene, text = self._look(), command.text
        fields = [
            e for e in scene.elements
            if e.role in _FIELDS and any(SAME.get(w) == SEARCH for w in normal(e.name).split())
        ]  # fmt: skip
        browser = scene.window is not None and _is_browser(scene.window)
        spot = spot_of(fields[0]) if fields else None
        if spot is None and scene.window is not None and (command.target or not browser):
            spot = self.finder.seen("search field", scene)[0]
        if spot is None and command.target:
            raise self.finder.missing("search field", scene)
        if self.policy.dry_run:
            return StepResult(True, f"Would search for {_quoted(text)}.")
        if spot is None:
            return self._go(scene, WEB_SEARCH.format(quote_plus(text)))
        point = self._show(spot, "Search here")
        self._hit(scene, spot)
        self._fill(spot, text)
        if self._effect(self.finder.now(), lambda: self.hands.press_keys(["enter"])) is None:
            raise _unproven(f"I searched for {_quoted(text)}, but nothing came up.")
        done = f"Searched for {_quoted(text)}."
        return StepResult(True, done, changed=True, how=spot.how, point=point)

    def _do_switch(self, command: Command) -> StepResult:
        windows = self.windows.windows()
        window = window_named(command.target, windows)
        if window is not None:
            return self._bring(window)
        scene = self._look()
        name = split_kind(clean(command.target))[0] or command.target
        tabs = [e for e in exact(Reading(name), scene.elements) if e.role == "tab"]
        if tabs:
            return self._press(scene, spot_of(tabs[0]))
        raise CommandFailed(
            f"{name} is not open.", "not_found", _open_windows(windows),
            f'Say "open {name}" to start it.',
        )  # fmt: skip

    def _do_close(self, command: Command) -> StepResult:
        return self._put_away(command, "close", self.windows.close)

    def _do_minimize(self, command: Command) -> StepResult:
        return self._put_away(command, "minimize", self.windows.minimize)

    def _put_away(
        self, command: Command, action: str, put_away: Callable[[Window], bool]
    ) -> StepResult:
        """Close or minimize a window and wait until it is gone from the screen."""
        scene = self._look()
        window = scene.window
        if command.target:
            window = window_named(command.target, scene.windows)
            if window is None and (spot := self.finder.named(command.target, scene)) is not None:
                return self._press(scene, spot)
        if window is None:
            raise CommandFailed(
                f"I could not find a window to {action}.", "not_found",
                _open_windows(scene.windows), "Name the window or bring it to the front.",
            )  # fmt: skip
        question = f"{action.capitalize()} {title(window)}"
        self._permit("close", replace(scene, window=window), question)
        if self.policy.dry_run:
            return StepResult(True, f"Would {action} {title(window)}.", how="system")
        if put_away(window):
            done = f"{action.capitalize().rstrip('e')}ed {title(window)}."
            return StepResult(True, done, changed=True, how="system")
        front = self.windows.target()
        if front is not None and front.id != window.id and front.pid == window.pid:
            raise CommandFailed(
                f"{title(window)} asks something before it closes.",
                "needs_user",
                f"The question is in the window {title(front)}.",
                "Answer it yourself, then tell me to go on.",
            )
        raise _unproven(f"I tried to {action} {title(window)}, but it is still there.")

    def _do_wait(self, command: Command) -> StepResult:
        if command.seconds:
            self.finder.rest(command.seconds)
            return StepResult(True, f"Waited {command.seconds:g} seconds.", how="system")
        wait_until_still(self.finder.capture, timeout_s=10, still_s=1, check=self.stop.check)
        return StepResult(True, "Waited until the screen was still.", how="system")

    def _do_point(self, command: Command) -> StepResult:
        _, spot = self.finder.find(command.target, self._look(False))
        point = self._show(spot, command.text or spot.name)
        return StepResult(True, f"{spot.name} is here.", how=spot.how, point=point)


def _event(command: Command) -> tuple[str, dict[str, Any]]:
    """The name and the arguments under which a command is reported."""
    target = command.target
    match command.action:
        case "double_click":
            return "click", {"target": target, "double": True}
        case "right_click":
            return "click", {"target": target, "button": "right"}
        case "toggle":
            return "toggle", {"target": target, "on": command.on}
        case "type":
            return "type_text", {"text": command.text, "target": target}
        case "set" | "search":
            return command.action, {"target": target, "text": command.text}
        case "press":
            return "press_keys", {"keys": list(command.keys), "amount": max(1, command.amount)}
        case "scroll":
            return "scroll", {
                "target": target, "direction": command.direction or "down",
                "amount": command.amount or 5, "to": command.to,
            }  # fmt: skip
        case "drag":
            return "drag", {"from_target": target, "to_target": command.to}
        case "move_window":
            return command.action, {
                "target": target,
                "direction": command.direction,
                "pixels": command.amount,
            }
        case "open" | "goto":
            return "open", {"what": target}
        case "wait":
            return "wait", {"seconds": command.seconds}
    return command.action, {"target": target}


def _unproven(error: str, reason: str = "", fix: str = "") -> CommandFailed:
    return CommandFailed(
        error,
        "unverified",
        reason or "The app did not react the way it should.",
        fix or "Look at the window before you try again.",
    )


def _no_effect(verb: str, spot: Spot, scene: Scene) -> CommandFailed:
    by_eye = spot.how == "eyes"
    where = f" at {spot.place[0]},{spot.place[1]}" if by_eye else ""
    return _unproven(
        f"I {verb.lower()}ed {spot.name}{where} in {title(scene.window)}, "
        "but nothing changed on the screen.",
        "I know the place only from the picture, so it can be the wrong one."
        if by_eye
        else "The control may do nothing right now, or it works without showing it.",
        f'Say "show me {spot.name}" to see where I clicked.' if by_eye else "",
    )


def _in_front(scene: Scene) -> Scene:
    """Text goes to the window with the focus, so that has to be the right one."""
    if scene.window is not None and not scene.window.focused:
        raise CommandFailed(
            f"I did not type anything, because {title(scene.window)} is not in front.",
            "needs_user",
            "The text would go into another window.",
            "Click the window yourself, then try again.",
        )
    return scene


def _no_window(action: str, what: str) -> CommandFailed:
    return CommandFailed(
        f"I did not {action}, because no window is open that could take it.",
        "not_found",
        f"{what} would go into the terminal or get lost.",
        "Open the app first, or name the field.",
    )


def _for_the_user(window: Window | None, reason: str) -> CommandFailed:
    return CommandFailed(
        f"{title(window)} is waiting for you, so I did not touch it.",
        "needs_user",
        reason,
        "Answer it yourself, then tell me to go on.",
    )


def _field(scene: Scene) -> Spot | None:
    """The field that gets a text: the one with the caret, or the only one there is."""
    fields = [e for e in scene.elements if e.role in _FIELDS and e.enabled]
    chosen = [e for e in fields if e.focused] or [e for e in fields if e.role == "textbox"]
    return spot_of(chosen[0]) if len(chosen) == 1 else None


def _row(scene: Scene, spot: Spot) -> Image.Image:
    """The picture of a control with what is left and right of it, twice as large."""
    x, y = spot.place
    left, _, width, _ = scene.box or desktop_box(scene.shot)
    half = max(22, spot.element.box[3] // 2 + 6 if spot.element else 0)
    picture = _cut(scene.shot, (max(left, x - 320), y - half, min(left + width, x + 320), y + half))
    return picture.resize((picture.width * 2, picture.height * 2), Image.Resampling.LANCZOS)


def _whole(scene: Scene) -> Image.Image:
    """The picture of the window."""
    x, y, width, height = scene.box or desktop_box(scene.shot)
    return downscale(_cut(scene.shot, (x, y, x + width, y + height)), 1280)[0]


def _changed_view(before: Scene, after: Scene) -> Image.Image:
    """Compact dirty-rect crop of what changed in the window, falling back to the whole window."""
    area = after.box or desktop_box(after.shot)
    dirty = dirty_box(before, after, area, padding=32)
    if dirty is not None:
        x, y, width, height = dirty
        area_px = max(1, area[2] * area[3])
        if width >= 32 and height >= 32 and width * height < 0.5 * area_px:
            return downscale(_cut(after.shot, (x, y, x + width, y + height)), 1280)[0]
    return _whole(after)


def _cut(shot: Shot, area: tuple[int, int, int, int]) -> Image.Image:
    """The part of a picture between two corners of the desktop."""
    left, top, right, bottom = (
        round(side * shot.scale) - shot.origin[index % 2] for index, side in enumerate(area)
    )
    return shot.image.crop((left, top, right, bottom))


def _open_windows(windows: list[Window] | tuple[Window, ...]) -> str:
    names = [title(window) for window in windows if not window.own and not window.launcher]
    return f"Open windows: {', '.join(names)}." if names else "I see no open window."


def _is_browser(window: Window) -> bool:
    return bool(_BROWSER.search(f"{window.app} {window.title}"))


def _keys(keys: list[str] | tuple[str, ...]) -> str:
    return "+".join(key.capitalize() if len(key) > 1 else key.upper() for key in keys)


def _quoted(text: str) -> str:
    return f'"{text}"' if len(text) <= 60 else f'"{text[:57]}..."'


def _on(state: bool) -> str:
    return "on" if state else "off"


def _number(text: str | None) -> float | None:
    found = re.search(r"-?\d+(?:[.,]\d+)?", text or "")
    return float(found[0].replace(",", ".")) if found else None


def _shows(value: str, wanted: str) -> bool:
    if value.strip() == wanted.strip() or (wanted and same_name(value, wanted)):
        return True
    # A slider says "80 %" or "80.0" for 80.
    number = _number(wanted)
    return re.fullmatch(r"[\d.,]+ ?%?", wanted.strip()) is not None and (
        _number(value) == number and len(re.findall(r"\d+(?:[.,]\d+)?", value)) == 1
    )


def _contains(value: str, text: str) -> bool:
    """Whether the text arrived. Apps turn quotes around and add capital letters on their own."""
    return re.sub(r"\W", "", text).casefold() in re.sub(r"\W", "", value).casefold()

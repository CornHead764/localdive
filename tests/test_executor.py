"""One command in, one proven result out, on a desktop in memory."""

import json
import threading
import time
from collections.abc import Callable
from dataclasses import replace
from pathlib import Path
from typing import Any

import pytest

from fake_desktop import Clock, Control, Desktop, Pane
from localdive.a11y.types import Element, Snapshot
from localdive.agent.commands import Command, parse
from localdive.agent.executor import _FIELD, _SWITCH, _VALUE, Executor, StepResult
from localdive.agent.instant import carry_out
from localdive.agent.result import AgentResult, ConfirmationUnavailable
from localdive.interfaces import BrainReply, ModelError, Point
from localdive.safety.killswitch import KillSwitch, StoppedError
from localdive.safety.policy import SafetyPolicy


class Seer:
    """A language model with eyes. It answers questions about a picture from a list."""

    vision = True

    def __init__(self, *answers: str) -> None:
        self.answers = list(answers)
        self.questions: list[str] = []

    def step(self, messages: list[dict], tools: list[dict], **_: Any) -> BrainReply:
        self.questions.append(messages[-1]["content"][1]["text"])
        return BrainReply(json.dumps({"answer": self.answers.pop(0)}))


class Bench:
    """An executor on a fake desktop, and everything it said and asked."""

    def __init__(self, desktop: Desktop, clock: Clock, tmp_path: Path) -> None:
        self.desktop = desktop
        self.clock = clock
        self.log = tmp_path / "actions.jsonl"
        self.questions: list[str] = []
        self.yes = True
        self.while_asking: Callable[[], None] = lambda: None
        self.opened: list[str] = []
        self.launches: dict[str, Callable[[], None]] = {}
        self.brain: Any = None
        self.policy = SafetyPolicy()
        self.stop = KillSwitch()
        self.events: list[tuple[str, dict[str, Any]]] = []

    def ask(self, question: str) -> bool:
        self.questions.append(question)
        self.desktop.menu = None  # the question takes the focus
        self.while_asking()
        return self.yes

    def launch(self, what: str) -> None:
        if what not in self.launches:
            raise FileNotFoundError(what)
        self.opened.append(what)
        self.launches[what]()

    def executor(self, overlay: Any = ...) -> Executor:
        desktop = self.desktop
        executor = Executor(
            desktop,
            desktop,
            desktop,
            desktop,
            lambda: desktop,
            ask=self.ask,
            stop=self.stop,
            policy=self.policy,
            overlay=desktop if overlay is ... else overlay,
            brain=self.brain,
            launch=self.launch,
            log_path=self.log,
        )
        for kind in ("plan", "step", "point", "action", "confirm_request", "done"):
            executor.bus.on(kind, lambda kind=kind, **data: self.events.append((kind, data)))
        return executor

    def say(self, request: str, *, show: bool = False) -> AgentResult:
        """What 'localdive do' does with a request that the parser understands."""
        commands = parse(request)
        assert commands, request
        return carry_out(commands, self.executor(), show=show)

    def one(self, request: str) -> StepResult:
        commands = parse(request)
        assert commands is not None and len(commands) == 1, request
        return self.executor().run(commands[0])


@pytest.fixture
def clock(monkeypatch: pytest.MonkeyPatch) -> Clock:
    return Clock(monkeypatch)


@pytest.fixture
def bench(clock: Clock, tmp_path: Path) -> Callable[..., Bench]:
    def make(*panes: Pane, tree: bool = True) -> Bench:
        return Bench(Desktop(*panes, tree=tree), clock, tmp_path)

    return make


def practice(page: str = "home") -> Pane:
    """The pages of the practice app that the bug reports are about."""
    pane = Pane(1, "Practice App", app="Practice")
    done: list[str] = []

    def line(text: str) -> None:
        done.append(text)
        pane.typed = text

    def show(name: str) -> None:
        pane.controls = list(pages[name])
        line(f"page {name}")

    def build(*make: Callable[[], object]) -> list[Control]:
        pane.controls = []
        for one in make:
            one()
        return pane.controls

    def launch() -> None:
        line("launched")
        launched.name = "Launched"

    def flip(control: Control) -> Callable[[], None]:
        def act() -> None:
            control.checked = not control.checked

        return act

    dark = Control("checkbox", "Dark mode", (20, 100, 160, 30), checked=False)
    dark.act = flip(dark)
    launched = Control("button", "Launch", (20, 160, 120, 40), launch)
    pages = {
        "home": build(
            lambda: pane.button("Settings", lambda: show("settings")),
            lambda: pane.button("Files"),
            lambda: pane.button("Send message", lambda: line("sent")),
            lambda: pane.button("Delete everything", lambda: line("deleted")),
            lambda: pane.controls.append(launched),
        ),
        "settings": build(
            lambda: pane.button("Back", lambda: show("home")),
            lambda: pane.button("Appearance", lambda: show("appearance")),
            lambda: pane.button("Refresh"),
            lambda: setattr(pane.button("Sync now"), "enabled", False),
        ),
        "appearance": build(
            lambda: pane.button("Back", lambda: show("settings")),
            lambda: pane.controls.append(dark),
        ),
    }
    show(page)
    done.clear()
    pane.done = done  # type: ignore[attr-defined]
    return pane


# What the bug reports showed


@pytest.mark.parametrize("tree", [True, False])
def test_a_button_is_pressed_exactly_once(bench: Any, tree: bool) -> None:
    pane = practice()
    desk = bench(pane, tree=tree)

    result = desk.say("Click the Launch button")

    assert (result.ok, result.code, result.summary) == (True, "done", "Clicked Launch.")
    assert pane.done == ["launched"]
    assert desk.desktop.input() == [("left", "Launch")]
    assert desk.questions == []


@pytest.mark.parametrize("tree", [True, False])
def test_back_goes_back_once(bench: Any, tree: bool) -> None:
    pane = practice("appearance")
    desk = bench(pane, tree=tree)

    assert desk.say("Click the Back button").ok
    assert pane.done == ["page settings"]


@pytest.mark.parametrize("tree", [True, False])
def test_a_missing_button_is_an_error_and_nothing_else_is_pressed(bench: Any, tree: bool) -> None:
    desk = bench(practice("settings"), tree=tree)

    result = desk.say("Click the Export button")

    assert (result.ok, result.code) == (False, "not_found")
    assert result.summary == "I could not find Export in Practice App."
    assert desk.desktop.input() == []
    if tree:
        assert "Refresh" in result.reason and "Appearance" in result.reason


def test_an_approved_risk_is_asked_once_and_done_once(bench: Any) -> None:
    pane = practice()
    desk = bench(pane)

    assert desk.say("Click Delete everything").ok

    assert pane.done == ["deleted"]
    assert desk.questions == [
        'Click "Delete everything" in Practice App? This can delete something for good.'
    ]


def test_the_eyes_look_once_when_nothing_changed_during_the_question(bench: Any) -> None:
    pane = practice()
    desk = bench(pane, tree=False)

    assert desk.say("Click Delete everything").ok
    assert desk.desktop.looks == ["Delete everything"]
    assert pane.done == ["deleted"]


def test_the_eyes_look_again_when_the_window_changed_during_the_question(bench: Any) -> None:
    pane = practice()
    desk = bench(pane, tree=False)
    button = pane.controls[3]

    def move() -> None:
        button.box = (200, 250, 140, 36)

    desk.while_asking = move
    assert desk.say("Click Delete everything").ok
    assert desk.desktop.looks == ["Delete everything"] * 2
    assert pane.done == ["deleted"]


def menu_of(desk: Bench, pane: Pane, *entries: str) -> Callable[[], None]:
    """Open a menu that also covers a part of the desktop beside the window."""

    def choose(name: str) -> Callable[[], None]:
        return lambda: pane.done.append(name)  # type: ignore[attr-defined]

    def open_it() -> None:
        controls = [
            Control("menuitem", name, (10, 10 + 40 * number, 160, 30), choose(name))
            for number, name in enumerate(entries)
        ]
        desk.desktop.menu = Pane(90, "", (420, 300, 190, 40 * len(entries) + 20), controls=controls)

    return open_it


@pytest.mark.parametrize("tree", [True, False])
def test_a_menu_stays_open_for_the_next_step(bench: Any, tree: bool) -> None:
    pane = practice()
    desk = bench(pane, tree=tree)
    pane.controls[1].alternate = menu_of(desk, pane, "Open", "Copy")

    assert desk.say("Right-click Files, then click Copy").ok

    assert pane.done == ["Copy"]
    assert desk.desktop.events == [("right", "Files"), ("left", "Copy")]


@pytest.mark.parametrize("tree", [True, False])
def test_a_menu_that_the_question_closed_is_opened_again(bench: Any, tree: bool) -> None:
    pane = practice()
    desk = bench(pane, tree=tree)
    pane.controls[1].alternate = menu_of(desk, pane, "Open", "Delete")

    assert desk.say("Right-click Files, then click Delete").ok

    assert len(desk.questions) == 1
    assert pane.done == ["Delete"]
    assert desk.desktop.input() == [("right", "Files"), ("right", "Files"), ("left", "Delete")]


def test_a_note_that_goes_away_during_the_question_repeats_nothing(bench: Any) -> None:
    pane = practice()
    desk = bench(pane)
    files = pane.controls[1]
    files.act = lambda: setattr(pane, "typed", "sorted")
    desk.while_asking = lambda: setattr(pane, "typed", "")

    assert desk.say("Click Files, then click Delete everything").ok
    assert desk.desktop.presses("Files") == 1
    assert desk.desktop.presses("Delete everything") == 1


def test_a_refused_risk_does_nothing(bench: Any) -> None:
    pane = practice()
    desk = bench(pane)
    desk.yes = False

    result = desk.say("Click Send message")

    assert (result.ok, result.code) == (False, "declined")
    assert pane.done == [] and desk.desktop.input() == []
    assert desk.events[-2][1]["status"] == "denied"


def test_nobody_to_ask_means_no_risk(bench: Any) -> None:
    desk = bench(practice())

    def nobody(question: str) -> bool:
        raise ConfirmationUnavailable(question)

    desk.ask = nobody
    result = desk.say("Click Delete everything")

    assert (result.code, desk.desktop.input()) == ("needs_user", [])


def test_show_mode_shows_once_and_ends(bench: Any) -> None:
    desk = bench(practice(), tree=False)

    result = desk.say("Click Files", show=True)

    assert (result.ok, result.steps, result.summary) == (True, 1, "Files is here.")
    assert [kind for kind, _ in desk.events].count("point") == 1
    assert desk.desktop.input() == []
    assert desk.desktop.ring is not None


class ArrivalGuard:
    """The desktop overlay that fails when an input lands before the ghost cursor arrives."""

    def __init__(self, desktop: Desktop) -> None:
        self.desktop = desktop
        self.arrivals: list[tuple[int, int]] = []

    def show_point(self, point: Point, label: str = "") -> None:
        self.desktop.show_point(point, label)

    def glide_to(self, point: Point) -> None:
        assert not self.desktop.input(), f"input before the ghost arrived: {self.desktop.input()}"
        self.arrivals.append((point.x, point.y))

    def clear(self) -> None:
        self.desktop.clear()


def test_the_ghost_glides_to_the_target_before_the_click(bench: Any) -> None:
    pane = practice()
    desk = bench(pane)
    guard = ArrivalGuard(desk.desktop)

    result = desk.executor(overlay=guard).click_on("Launch")

    assert (result.ok, result.summary) == (True, "Clicked Launch.")
    assert guard.arrivals == [(130, 220)]
    assert desk.desktop.input() == [("left", "Launch")]


def test_typing_starts_once_the_ghost_arrives(bench: Any) -> None:
    pane = form()
    desk = bench(pane)
    guard = ArrivalGuard(desk.desktop)

    result = desk.executor(overlay=guard).run(Command("type", "City", text="Ada"))

    assert (result.ok, result.summary) == (True, 'Typed "Ada" into City.')
    assert guard.arrivals == [(170, 145)]
    assert pane.controls[1].value == "Ada"


def test_the_command_path_glides_to_every_pointed_target(bench: Any) -> None:
    desk = bench(practice())

    assert desk.say("Click the Launch button").ok

    assert desk.desktop.glides == [(130, 220)]


def test_without_an_overlay_nothing_glides_and_the_click_lands_at_once(bench: Any) -> None:
    pane = practice()
    desk = bench(pane)

    result = desk.executor(overlay=None).click_on("Launch")

    assert result.ok
    assert desk.desktop.glides == []
    assert desk.desktop.input() == [("left", "Launch")]


def test_a_checkbox_is_switched_once_without_a_question(bench: Any) -> None:
    pane = practice("appearance")
    desk = bench(pane)

    result = desk.say("Turn on dark mode")

    assert (result.ok, result.summary) == (True, "Dark mode is on now.")
    assert pane.controls[1].checked is True
    assert desk.desktop.presses("Dark mode") == 1
    assert desk.questions == []


def test_a_checkbox_that_is_right_already_is_not_touched(bench: Any) -> None:
    pane = practice("appearance")
    pane.controls[1].checked = True
    desk = bench(pane)

    result = desk.say("Turn on dark mode")

    assert (result.ok, result.summary) == (True, "Dark mode was already on.")
    assert desk.desktop.input() == []


def test_an_entry_that_shows_its_selection_with_a_thin_line(bench: Any) -> None:
    """Windows draws a line of 2 x 18 pixels, as small as a caret. The focus tells it as well."""
    pane = Pane(1, "Practice App")
    chosen = pane.button("Budget.xlsx", lambda: setattr(pane, "focused", chosen), "listitem")
    pane.button("Report.txt", role="listitem")
    desk = bench(pane)

    assert desk.one("Select Budget.xlsx").summary == "Clicked Budget.xlsx."
    assert desk.desktop.presses("Budget.xlsx") == 1

    assert desk.one("Select Budget.xlsx").summary == "Budget.xlsx is selected."
    assert desk.one("Select Report.txt").code == "unverified"


def test_no_effect_is_no_success(bench: Any) -> None:
    desk = bench(practice("settings"))

    result = desk.say("Click Refresh")

    assert (result.ok, result.code) == (False, "unverified")
    assert result.summary == (
        "I clicked Refresh in Practice App, but nothing changed on the screen."
    )
    assert desk.desktop.presses("Refresh") == 1


def test_no_effect_by_eye_tells_the_place(bench: Any) -> None:
    desk = bench(practice("settings"), tree=False)

    result = desk.say("Click Refresh")

    assert (result.ok, result.code) == (False, "unverified")
    assert "I clicked Refresh at 460,88 in Practice App" in result.summary
    assert "show me Refresh" in result.fix
    assert desk.desktop.presses("Refresh") == 1


def test_a_greyed_out_button_is_not_pressed(bench: Any) -> None:
    desk = bench(practice("settings"))

    result = desk.say("Click Sync now")

    assert not result.ok and "greyed out" in result.summary
    assert desk.desktop.input() == []


def test_several_steps_and_the_plan(bench: Any) -> None:
    pane = practice()
    desk = bench(pane)

    result = desk.say("Click Settings, then click Appearance, then turn on dark mode")

    assert result.ok and result.steps == 3
    assert pane.done == ["page settings", "page appearance"]
    assert pane.controls[1].checked is True
    plan = next(data for kind, data in desk.events if kind == "plan")
    assert plan["commands"] == ["click Settings", "click Appearance", "turn on dark mode"]


def test_a_chain_ends_at_the_first_failure(bench: Any) -> None:
    desk = bench(practice())

    result = desk.say("Click Settings, then click Export, then click Back")

    assert (result.ok, result.code, result.steps) == (False, "not_found", 2)
    assert "Done before that: Clicked Settings." in result.reason
    assert desk.desktop.presses("Back") == 0


# Finding


def test_the_eyes_get_a_clean_description(bench: Any) -> None:
    desk = bench(practice("settings"), tree=False)

    assert desk.one("Click the Back button at (75, 137)").ok
    assert desk.desktop.looks == ["Back button"]


def test_the_name_in_another_language(bench: Any) -> None:
    pane = practice("appearance")
    desk = bench(pane)

    assert desk.say("Karanlık modu aç").ok
    assert pane.controls[1].checked is True


def test_a_control_in_another_window_is_not_pressed(bench: Any) -> None:
    other = Pane(2, "Files", (560, 40, 200, 300))
    other.button("Back")
    desk = bench(practice(), other, tree=False)

    result = desk.say("Click the Back button")

    assert (result.ok, result.code) == (False, "not_found")
    assert "Files" in result.reason and "Back in Files" in result.fix
    assert desk.desktop.input() == []


def test_a_window_that_is_named_comes_to_the_front(bench: Any) -> None:
    calculator = Pane(2, "Calculator", (560, 40, 200, 300))
    seven = calculator.button("7", lambda: setattr(calculator, "typed", "7"))
    desk = bench(practice(), calculator)

    assert desk.say("Click 7 on the calculator").ok
    assert calculator.typed == "7" and seven
    assert desk.desktop.panes[0] is calculator


def test_a_page_that_is_still_loading(bench: Any) -> None:
    pane = Pane(1, "Shop")
    desk = bench(pane)

    def load() -> None:
        pane.button("Cart", lambda: setattr(pane, "typed", "cart"))

    desk.clock.after(0.5, load)
    assert desk.say("Click Cart").ok
    assert desk.desktop.presses("Cart") == 1


def test_a_typing_error_finds_the_close_name(bench: Any) -> None:
    pane = practice("settings")
    desk = bench(pane)

    assert desk.say("Click Apearance").ok
    assert pane.done == ["page appearance"]


def test_broken_eyes_are_a_model_error_with_a_fix(bench: Any) -> None:
    desk = bench(practice(), tree=False)
    broken = ModelError("Ollama does not answer.", "unreachable", "Start it.")
    desk.desktop.sees["Settings"] = broken

    result = desk.say("Click Settings")

    assert (result.code, result.summary, result.fix) == (
        "model_error",
        "Ollama does not answer.",
        "Start it.",
    )


def rows() -> Pane:
    pane = Pane(1, "Downloads")
    for number, name in enumerate(("Report.txt", "Photo.png", "Notes.md")):
        top = 40 + 60 * number
        pane.controls.append(Control("listitem", name, (20, top, 200, 40)))
        act = lambda name=name: setattr(pane, "typed", f"opened {name}")  # noqa: E731
        pane.controls.append(Control("button", "Open", (300, top, 100, 40), act))
    return pane


def test_several_controls_with_one_name_are_a_question(bench: Any) -> None:
    desk = bench(rows())

    result = desk.say("Click the Open button")

    assert (result.ok, result.code) == (False, "needs_user")
    assert result.summary == "There are 3 controls named Open, so I did not choose one."
    assert "the second Open" in result.fix
    assert desk.desktop.input() == []


@pytest.mark.parametrize(
    ("request_", "opened"),
    [
        ("Click the second Open button", "Photo.png"),
        ("Click the last Open button", "Notes.md"),
        ("Click the Open button next to Photo.png", "Photo.png"),
        ("Click the Open button at the bottom", "Notes.md"),
    ],
)
def test_words_that_tell_them_apart(bench: Any, request_: str, opened: str) -> None:
    pane = rows()
    desk = bench(pane)

    assert desk.say(request_).ok
    assert pane.typed == f"opened {opened}"


# The right window


def test_a_window_on_top_does_not_get_the_click(bench: Any) -> None:
    pane = practice("settings")
    desk = bench(pane)
    executor = desk.executor()
    scene = executor.finder.look()
    notice = Pane(9, "Crash report", (40, 40, 400, 200))
    notice.button("Close")
    desk.desktop.panes.insert(0, notice)
    spot = executor.finder.named("Back", scene)

    executor._hit(scene, spot)

    assert pane.done == ["page home"]
    assert ("left", "Close") not in desk.desktop.events


def test_a_window_that_stays_on_top_is_named(bench: Any) -> None:
    pane = practice("settings")
    notice = Pane(9, "Crash report", (40, 40, 400, 200))
    desk = bench(pane)
    desk.desktop.panes.insert(0, notice)
    desk.desktop.raise_ = lambda pane: None

    result = desk.say("Click the Back button")

    assert (result.ok, result.code) == (False, "needs_user")
    assert result.summary == "Crash report covers Back, so I did not click."
    assert desk.desktop.input() == []


def test_the_terminal_that_started_localdive_gets_no_text(bench: Any) -> None:
    terminal = Pane(5, "bash", launcher=True)
    desk = bench(terminal)

    result = desk.say('Type "rm notes"')

    assert (result.ok, result.code) == (False, "not_found")
    assert terminal.typed == "" and desk.desktop.input() == []


def test_the_app_behind_the_terminal_gets_the_text(bench: Any) -> None:
    terminal = Pane(5, "bash", (0, 0, 700, 500), launcher=True)
    editor = Pane(2, "Notes")
    desk = bench(terminal, editor)
    desk.desktop.active = terminal

    assert desk.say('Type "hello world"').ok
    assert (editor.typed, terminal.typed) == ("hello world", "")


def test_no_text_when_the_window_does_not_come_to_the_front(bench: Any) -> None:
    terminal = Pane(5, "bash", launcher=True)
    editor = Pane(2, "Notes")
    desk = bench(terminal, editor)
    desk.desktop.active = terminal
    desk.desktop.stubborn.add(2)

    result = desk.say('Type "hello world"')

    assert (result.ok, result.code) == (False, "needs_user")
    assert terminal.typed == "" and editor.typed == ""


def test_a_system_dialog_is_left_to_the_user(bench: Any) -> None:
    dialog = Pane(7, "", app="UserNotificationCenter")
    dialog.button("Allow")
    desk = bench(dialog, practice())
    desk.policy = SafetyPolicy(yolo=True)

    result = desk.say("Click Allow")

    assert (result.ok, result.code) == (False, "needs_user")
    assert desk.desktop.input() == [] and desk.questions == []


# States, fields, lists and sliders


def test_without_names_the_picture_shows_the_state(bench: Any) -> None:
    pane = practice("appearance")
    desk = bench(pane, tree=False)
    desk.brain = Seer("no", "yes")

    result = desk.say("Turn on dark mode")

    assert (result.ok, result.summary) == (True, "dark mode is on now.")
    assert pane.controls[1].checked is True
    assert len(desk.brain.questions) == 2 and "dark mode" in desk.brain.questions[0]


def test_a_state_in_the_picture_that_is_right_already(bench: Any) -> None:
    desk = bench(practice("appearance"), tree=False)
    desk.brain = Seer("yes")

    assert desk.say("Turn on dark mode").ok
    assert desk.desktop.input() == []


def test_an_unknown_state_is_left_alone(bench: Any) -> None:
    desk = bench(practice("appearance"), tree=False)

    result = desk.say("Turn off dark mode")

    assert (result.ok, result.code) == (False, "unverified")
    assert "cannot tell" in result.summary and "click dark mode" in result.fix
    assert desk.desktop.input() == []


def form() -> Pane:
    pane = Pane(1, "Profile")
    pane.controls.append(Control("textbox", "Name", (20, 40, 200, 30), value="old"))
    pane.controls.append(Control("textbox", "City", (20, 90, 200, 30), value=""))
    size = Control("combobox", "Text size", (20, 140, 200, 30), value="Small")
    pane.controls.append(size)

    def choose(name: str) -> Callable[[], None]:
        def act() -> None:
            size.value = name
            pane.controls = pane.controls[:4]

        return act

    def unfold() -> None:
        for number, name in enumerate(("Small", "Medium", "Large")):
            box = (20, 175 + 30 * number, 200, 28)
            pane.controls.append(Control("listitem", name, box, choose(name)))

    size.act = unfold
    volume = Control("slider", "Volume", (20, 290, 200, 30), value="50 %")
    pane.controls.append(volume)

    def key(keys: tuple[str, ...]) -> None:
        if pane.focused is volume and keys[0] in {"left", "right"}:
            change = 5 if keys[0] == "right" else -5
            volume.value = f"{int(volume.value.split()[0]) + change} %"

    pane.on_key = key
    return pane


def test_text_goes_into_the_field(bench: Any) -> None:
    pane = form()
    desk = bench(pane)

    result = desk.say("Type Ada Lovelace into the City field")

    assert (result.ok, result.summary) == (True, 'Typed "Ada Lovelace" into City.')
    assert pane.controls[1].value == "Ada Lovelace"


def labelled(desk: Bench, pane: Pane, label: str, control: Control) -> None:
    """Without a control tree: the bare name is the text beside the control, as on most pages."""
    x, y, width, height = control.box
    pane.controls.append(Control("text", label, (x - 110, y, 100, height)))
    pane.controls.append(control)
    left, top = pane.box[:2]
    desk.desktop.sees[label.casefold()] = (left + x - 60, top + y + 15)
    middle = (left + x + width // 2, top + y + 15)
    for wording in (_SWITCH, _VALUE, _FIELD):
        desk.desktop.sees[wording.format(label.casefold())] = middle


def test_the_eyes_are_asked_for_the_control_beside_the_label(bench: Any) -> None:
    pane = Pane(1, "Settings")
    desk = bench(pane, tree=False)
    size = Control("combobox", "", (140, 40, 120, 30), value="Small")
    labelled(desk, pane, "Text size", size)
    other = len(pane.controls)

    def choose() -> None:
        size.value = "Large"
        del pane.controls[other:]

    entry = Control("listitem", "Large", (140, 72, 120, 28), choose)
    size.act = lambda: pane.controls.append(entry)
    desk.brain = Seer("yes")

    result = desk.say("Set the text size to Large")

    assert (result.ok, result.summary) == (True, "text size is Large now.")
    assert size.value == "Large"
    assert not any(event[0] in {"type", "keys"} for event in desk.desktop.events)


def test_a_list_final_value_is_proof_when_the_click_change_was_missed(
    bench: Any, monkeypatch: pytest.MonkeyPatch
) -> None:
    pane = Pane(1, "Settings")
    pane.controls.append(Control("text", "Text size", (20, 40, 100, 30)))
    size = Control("combobox", "Small", (140, 40, 120, 30))
    pane.controls.append(size)

    def choose() -> None:
        size.name = "Large"
        pane.controls.remove(entry)

    entry = Control("listitem", "Large", (140, 72, 120, 28), choose)
    size.act = lambda: pane.controls.append(entry)
    desk = bench(pane)
    desk.desktop.sees[_VALUE.format("text size")] = (250, 95)
    desk.desktop.snapshot = lambda *args, **kwargs: Snapshot(
        "Practice",
        "Settings",
        (
            Element(1, "text", "Text size", None, (70, 80, 100, 30)),
            Element(2, "combobox", "Small", "Small", (190, 80, 120, 30)),
        ),
        "fake",
    )
    desk.brain = Seer("no")
    executor = desk.executor()
    hit = executor._hit

    def miss_change(*args: Any, **kwargs: Any) -> None:
        hit(*args, **kwargs)

    monkeypatch.setattr(executor, "_hit", miss_change)
    command = parse("Set the text size to Large")
    assert command is not None

    result = executor.run(command[0])

    assert (result.ok, result.summary) == (True, "Small is Large now.")
    assert size.name == "Large"


def test_nothing_is_typed_after_a_click_that_did_nothing(bench: Any) -> None:
    pane = Pane(1, "Settings")
    pane.controls.append(Control("text", "Text size", (20, 40, 100, 30)))
    desk = bench(pane, tree=False)
    desk.brain = Seer("no")

    result = desk.say("Set the text size to Large")

    assert (result.ok, result.code) == (False, "unverified")
    assert "nothing changed" in result.summary
    assert desk.desktop.input() == [("left", "Text size")]


def test_a_field_without_a_control_tree_is_replaced(bench: Any) -> None:
    pane = Pane(1, "Profile")
    desk = bench(pane, tree=False)
    name = Control("textbox", "", (140, 40, 120, 30), value="old")
    labelled(desk, pane, "Name", name)
    desk.brain = Seer("yes", "yes")  # it is a text field, and it shows the new text

    assert desk.say("Set the name to Grace").ok
    assert name.value == "Grace"


def test_eyes_ignore_a_disabled_container_over_a_drawn_button(bench: Any) -> None:
    pane = Pane(1, "Practice App")
    launched: list[bool] = []

    def launch() -> None:
        launched.append(True)
        pane.typed = "launched"

    pane.button("Launch", launch)
    desk = bench(pane)
    desk.desktop.snapshot = lambda *args, **kwargs: Snapshot(
        "Practice",
        "Practice App",
        (Element(1, "other", "Practice App", None, pane.box, enabled=False),),
        "fake",
    )

    result = desk.say("Click the Launch button")

    assert result.ok and launched == [True]
    assert desk.desktop.looks == ["Launch button"]


def test_a_plain_text_match_falls_back_to_eyes_for_a_web_button(bench: Any) -> None:
    pane = Pane(1, "Web page", app="Chrome")
    localdive = Pane(2, "localdive", (700, 500, 60, 40), own=True)
    subscribed: list[bool] = []

    def subscribe() -> None:
        subscribed.append(True)
        pane.typed = "subscribed"

    pane.button("Subscribe", subscribe)
    desk = bench(pane, localdive)
    desk.desktop.snapshot = lambda *args, **kwargs: Snapshot(
        "Chrome",
        "Web page",
        (Element(1, "text", "Subscribe", None, (350, 300, 100, 30)),),
        "fake",
    )
    locate = desk.desktop.locate
    click = desk.desktop.click

    def lose_focus(*args: Any, **kwargs: Any) -> Any:
        point = locate(*args, **kwargs)
        desk.desktop.raise_(localdive)
        return point

    def click_after_focus(x: int, y: int, button: str = "left", double: bool = False) -> None:
        if desk.desktop.active is localdive:
            desk.desktop.raise_(pane)
            return
        click(x, y, button, double)

    desk.desktop.locate = lose_focus
    desk.desktop.click = click_after_focus
    target = desk.desktop.target

    def stale_target() -> Any:
        window = target()
        return replace(window, focused=True) if window is not None else None

    desk.desktop.target = stale_target

    result = desk.say("Click the Subscribe button")

    assert result.ok and subscribed == [True]
    assert desk.desktop.looks == ["Subscribe button"]


def test_text_that_lands_in_another_field_is_no_success(bench: Any) -> None:
    pane = Pane(1, "Form")
    desk = bench(pane, tree=False)
    pane.controls.append(Control("text", "Subject", (20, 40, 100, 30)))
    other = Control("textbox", "", (20, 200, 200, 30), value="")
    pane.controls.append(other)
    pane.focused = other
    desk.brain = Seer("no")

    result = desk.say("Type Hello into the Subject field")

    assert (result.ok, result.code) == (False, "unverified")
    assert "did not arrive" in result.summary


def test_text_that_does_not_arrive_is_no_success(bench: Any) -> None:
    pane = form()
    desk = bench(pane)
    desk.desktop.type_text = lambda text: None

    result = desk.say("Type Ada into the City field")

    assert (result.ok, result.code) == (False, "unverified")


def test_a_field_is_replaced_and_emptied(bench: Any) -> None:
    pane = form()
    desk = bench(pane)

    assert desk.say("Replace the text in the Name field with Grace").ok
    assert pane.controls[0].value == "Grace"
    assert desk.say("Clear the Name field").ok
    assert pane.controls[0].value == ""


def test_an_entry_of_a_list_is_chosen(bench: Any) -> None:
    pane = form()
    desk = bench(pane)

    result = desk.say("Set the text size to Large")

    assert (result.ok, result.summary) == (True, "Text size is Large now.")
    assert pane.controls[2].value == "Large"
    assert desk.say("Set the text size to Large").summary == "Text size was already Large."


def test_an_entry_that_is_not_in_the_list(bench: Any) -> None:
    pane = form()
    desk = bench(pane)

    result = desk.say("Set the text size to Huge")

    assert (result.ok, result.code) == (False, "not_found")
    assert "Medium" in result.reason
    assert pane.controls[2].value == "Small"


def test_a_slider_is_moved_with_the_keys(bench: Any) -> None:
    pane = form()
    desk = bench(pane)

    result = desk.say("Set the volume to 80")

    assert (result.ok, result.summary) == (True, "Volume is 80 now.")
    assert pane.controls[3].value == "80 %"


# Apps and windows


def test_an_app_is_started_and_its_window_is_waited_for(bench: Any) -> None:
    desk = bench(practice())
    new = Pane(3, "Calculator")
    desk.launches["calculator"] = lambda: desk.clock.after(2.0, lambda: desk.desktop.add(new))

    result = desk.say("Open the app calculator")

    assert (result.ok, result.summary) == (True, "Calculator is open.")
    assert desk.opened == ["calculator"]


def test_an_open_app_comes_to_the_front(bench: Any) -> None:
    desk = bench(practice(), Pane(3, "Calculator", (300, 200, 200, 200)))

    assert desk.say("Open the app calculator").ok
    assert desk.opened == [] and desk.desktop.panes[0].title == "Calculator"


def test_an_app_that_does_not_exist(bench: Any) -> None:
    desk = bench(practice())

    result = desk.say("Open the app Zorblax Studio")

    assert (result.ok, result.code) == (False, "not_found")
    assert result.summary == "There is no app named Zorblax Studio on this computer."


def test_an_app_without_a_window_is_not_proven(bench: Any) -> None:
    desk = bench(practice())
    desk.launches["daemon"] = lambda: None

    result = desk.say("Open the app daemon")

    assert (result.ok, result.code) == (False, "unverified")


@pytest.mark.parametrize("tree", [True, False])
def test_open_uses_the_control_in_the_window_first(bench: Any, tree: bool) -> None:
    pane = practice()
    desk = bench(pane, tree=tree)
    desk.launches["Settings"] = lambda: None

    assert desk.say("Open Settings").ok
    assert pane.done == ["page settings"] and desk.opened == []


@pytest.mark.parametrize(
    ("words", "action", "summary"),
    [
        ("Close the window", "close", "Closed Practice App."),
        ("Minimize the window", "minimize", "Minimized Practice App."),
    ],
)
def test_close_and_minimize_use_the_window_source(
    bench: Any, words: str, action: str, summary: str
) -> None:
    desk = bench(practice())

    result = desk.one(words)

    assert (result.ok, result.summary, result.how) == (True, summary, "system")
    assert desk.desktop.events == [(action, "Practice App")]


def test_clicking_a_windows_close_button_asks_for_confirmation(bench: Any) -> None:
    pane = Pane(1, "Probe Notes")
    closed: list[bool] = []
    pane.button("close button", lambda: closed.append(True))
    desk = bench(pane)
    desk.yes = False

    result = desk.one("Click close button")

    assert (result.ok, result.code) == (False, "declined")
    assert closed == []
    assert desk.questions == [
        'Click "close button" in Probe Notes? This can close work that is not saved.'
    ]


def test_clicking_title_bar_close_asks_while_dialog_close_does_not(bench: Any) -> None:
    notepad = Pane(1, "Untitled - Notepad")
    closed: list[bool] = []
    notepad.button("Close", lambda: closed.append(True), closes_window=True)
    desk = bench(notepad)
    desk.yes = False

    result = desk.one("Click Close")

    assert (result.ok, result.code) == (False, "declined")
    assert closed == []
    assert desk.questions == [
        'Click "Close" in Untitled - Notepad? This can close work that is not saved.'
    ]

    dialog = Pane(2, "Settings")
    dismissed: list[bool] = []
    dialog.button("Close", lambda: (dismissed.append(True), setattr(dialog, "typed", "closed")))
    dialog_desk = bench(dialog)
    dialog_desk.yes = False

    dialog_result = dialog_desk.one("Click Close")

    assert dialog_result.ok
    assert dismissed == [True]
    assert dialog_desk.questions == []


# What moves on its own, the ring, pauses and stops


def test_a_video_is_no_proof(bench: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    pane = Pane(1, "Player")
    pane.button("Refresh")
    desk = bench(pane)
    capture = desk.desktop.capture

    def playing(monitor: int | None = None) -> Any:
        shot = capture(monitor)
        shade = int(time.monotonic() * 1000) % 200
        shot.image.paste((shade, shade, shade), (300, 250, 500, 400))
        return shot

    monkeypatch.setattr(desk.desktop, "capture", playing)
    result = desk.say("Click Refresh")

    assert (result.ok, result.code) == (False, "unverified")


def test_the_ring_is_never_in_the_picture(bench: Any) -> None:
    desk = bench(practice("settings"))
    capture = desk.desktop.capture
    seen: list[bool] = []

    def spying(monitor: int | None = None) -> Any:
        seen.append(desk.desktop.ring is not None)
        return capture(monitor)

    desk.desktop.capture = spying
    result = desk.say("Click Refresh")

    assert result.code == "unverified" and not any(seen)


def test_a_pause_while_looking_starts_the_command_again(bench: Any) -> None:
    pane = practice("settings")
    desk = bench(pane, tree=False)
    locate = desk.desktop.locate

    def interrupted(*args: Any) -> Any:
        desk.desktop.locate = locate
        desk.stop.pause()
        threading.Timer(0.05, desk.stop.resume).start()
        return locate(*args)

    desk.desktop.locate = interrupted
    assert desk.say("Click Back").ok
    assert pane.done == ["page home"]


def test_a_text_is_not_typed_twice_after_a_pause(bench: Any) -> None:
    pane = form()
    desk = bench(pane)

    def type_text(text: str) -> None:
        pane.controls[1].value = "Ad"
        desk.stop.pause()
        desk.stop.check()

    desk.desktop.type_text = type_text
    threading.Timer(0.2, desk.stop.resume).start()
    result = desk.say("Type Ada into the City field")

    assert (result.ok, result.code) == (False, "needs_user")
    assert pane.controls[1].value == "Ad"


def test_keys_without_an_observed_effect_are_not_done(bench: Any) -> None:
    desk = bench(practice())

    result = desk.one("Press Cmd+N")

    assert (result.ok, result.code, result.changed) == (False, "unverified", False)
    assert result.summary == "I pressed Cmd+N in Practice App, but nothing changed."
    assert desk.desktop.input() == [("keys", "cmd", "n")]


def test_keys_are_not_pressed_again_after_a_pause(bench: Any) -> None:
    pane = form()
    desk = bench(pane)
    press = desk.desktop.press_keys
    left = [2]
    pane.on_key = lambda keys: setattr(pane, "typed", pane.typed + keys[0])

    def press_keys(keys: list[str]) -> None:
        if left[0] == 0:
            left[0] -= 1
            desk.stop.pause()
            threading.Timer(0.05, desk.stop.resume).start()
        desk.stop.check()
        left[0] -= 1
        press(keys)

    desk.desktop.press_keys = press_keys
    assert desk.say("Press down 5 times").ok
    assert pane.keys == [("down",)] * 5


def test_a_stop_ends_a_model_call_at_once_and_its_answer_is_dropped(bench: Any) -> None:
    desk = bench(practice("settings"), tree=False)
    answered = threading.Event()
    locate = desk.desktop.locate

    def slow(*args: Any) -> Any:
        desk.stop.stop()
        answered.wait(5)
        return locate(*args)

    desk.desktop.locate = slow
    started = time.perf_counter()
    result = desk.say("Click Back")
    answered.set()

    assert (result.ok, result.code) == (False, "stopped")
    assert time.perf_counter() - started < 2
    assert desk.desktop.input() == []


def test_during_returns_and_raises_what_the_call_does() -> None:
    stop = KillSwitch()
    assert stop.during(lambda: 7) == 7
    with pytest.raises(ValueError, match="bad"):
        stop.during(lambda: (_ for _ in ()).throw(ValueError("bad")))
    stop.stop()
    with pytest.raises(StoppedError):
        stop.during(lambda: 7)


# What is reported


def test_a_dry_run_only_shows(bench: Any) -> None:
    desk = bench(form())
    desk.policy = SafetyPolicy(dry_run=True)

    for request in ("Click Name", "Type Ada into the City field", "Set the volume to 80"):
        assert desk.say(request).summary.startswith("Would ")
    assert desk.desktop.input() == []


def test_missing_permission_is_for_the_user(bench: Any) -> None:
    desk = bench(practice())

    def refuse(*_: Any) -> None:
        raise PermissionError("macOS does not let localdive use the mouse. Allow it in Settings.")

    desk.desktop.move = refuse
    result = desk.say("Click Settings")

    assert (result.ok, result.code) == (False, "needs_user")
    assert result.summary == "macOS does not let localdive use the mouse. Allow it in Settings."


def test_events_and_the_log_without_the_text(bench: Any) -> None:
    desk = bench(form())

    assert desk.say("Type Rue de Rivoli into the City field").ok

    actions = [data for kind, data in desk.events if kind == "action"]
    assert [data["status"] for data in actions] == ["planned", "done"]
    assert actions[1]["action"] == "type_text"
    assert actions[1]["how"] == "accessibility" and actions[1]["seconds"] > 0
    done = desk.events[-1][1]
    assert (done["ok"], done["code"]) == (True, "done")
    written = desk.log.read_text()
    assert "Rivoli" not in written
    assert json.loads(written.splitlines()[-1])["arguments"]["target"] == "City field"


def test_changed_view_crops_to_compact_dirty_region_and_falls_back_on_large_changes() -> None:
    from PIL import Image, ImageDraw

    from localdive.a11y.types import Snapshot
    from localdive.agent.executor import _changed_view
    from localdive.agent.scene import Scene
    from localdive.interfaces import Shot
    from localdive.perception.windows import Window

    win = Window(1, title="Editor", app="editor", box=(0, 0, 1200, 800), focused=True)
    snap = Snapshot(source="test", app="editor", window="Editor", elements=())
    base = Image.new("RGB", (1200, 800), "white")
    small = base.copy()
    ImageDraw.Draw(small).rectangle((100, 100, 220, 160), fill="black")
    big = base.copy()
    ImageDraw.Draw(big).rectangle((0, 0, 1199, 799), fill="navy")

    before = Scene(win, (win,), snap, Shot(base, 1, (0, 0), 1.0))
    after_small = Scene(win, (win,), snap, Shot(small, 1, (0, 0), 1.0))
    after_big = Scene(win, (win,), snap, Shot(big, 1, (0, 0), 1.0))

    crop = _changed_view(before, after_small)
    assert crop.size == (185, 125)  # 121x61 dirty rect + 32 px padding on each side

    whole = _changed_view(before, after_big)
    assert whole.size == (1200, 800)


def test_finder_records_compact_dirty_change_and_drops_stale_context(bench: Any) -> None:
    from PIL import Image, ImageDraw

    from localdive.a11y.types import Snapshot
    from localdive.agent.scene import Scene
    from localdive.interfaces import Shot
    from localdive.perception.windows import Window

    desk = bench(practice())
    finder = desk.executor().finder
    win1 = Window(1, title="App", app="app", box=(0, 0, 1200, 800), focused=True)
    win2 = Window(2, title="Other", app="other", box=(0, 0, 1200, 800), focused=True)
    snap = Snapshot(source="test", app="app", window="App", elements=())
    base = Image.new("RGB", (1200, 800), "white")
    popup = base.copy()
    ImageDraw.Draw(popup).rectangle((200, 200, 350, 320), fill="black")

    s_before = Scene(win1, (win1,), snap, Shot(base, 1, (0, 0), 1.0))
    s_after = Scene(win1, (win1,), snap, Shot(popup, 1, (0, 0), 1.0))
    s_other = Scene(win2, (win2,), snap, Shot(popup, 1, (0, 0), 1.0))

    recorded = finder.record_change(s_before, s_after)
    assert recorded is not None
    assert finder.recent_change == recorded
    # Switching windows invalidates the recorded focus instead of reusing a stale region.
    assert finder._focus_for(s_other) is None
    assert finder.recent_change is None

    # Matching window consumes the focus once and clears it.
    recorded = finder.record_change(s_before, s_after)
    assert finder._focus_for(s_after) == recorded
    assert finder.recent_change is None


def test_finder_rejects_empty_target_without_calling_vision_model(bench: Any) -> None:
    desk = bench(practice())
    result = desk.executor().click_on("   ")

    assert (result.ok, result.code) == (False, "not_found")
    assert desk.desktop.looks == []
    assert desk.desktop.input() == []


@pytest.mark.parametrize("portal", [False, True])
def test_moves_a_window_by_its_title_bar(bench: Any, monkeypatch: pytest.MonkeyPatch, portal: bool):
    pane = Pane(1, "Practice App", box=(250, 120, 300, 200))
    used = bench(pane, tree=not portal)
    desktop = used.desktop
    if portal:
        monkeypatch.setattr(desktop, "windows", lambda: [])
        monkeypatch.setattr(desktop, "target", lambda: None)
    moves = []

    def locate(_shot, query, _window=None):
        assert "draggable title bar" in query and "Practice App" in query
        return Point(pane.box[0] + 100, pane.box[1] + 10)

    def drag(start, end):
        moves.append((start, end))
        x, y, w, h = pane.box
        pane.box = (x + end[0] - start[0], y + end[1] - start[1], w, h)

    monkeypatch.setattr(desktop, "locate", locate)
    monkeypatch.setattr(desktop, "drag", drag)
    used.policy = SafetyPolicy(dry_run=True)
    preview = used.one("Move the Practice App window left by 110 pixels")
    assert preview.ok and "Would move" in preview.summary
    assert not moves
    used.policy = SafetyPolicy()
    moved = used.one("Move the Practice App window left by 110 pixels")
    assert moved.ok and moved.changed
    assert pane.box == (140, 120, 300, 200)
    assert moves == [((350, 130), (240, 130))]

import base64
import json
import threading
from io import BytesIO
from pathlib import Path
from typing import Any

import pytest
from PIL import Image

from localdive.agent.executor import StepResult
from localdive.agent.loop import AgentLoop, parse_json_calls
from localdive.agent.tools import tool_names, tool_schemas
from localdive.events import EventBus
from localdive.interfaces import BrainReply, Point, Shot
from localdive.perception.windows import Window
from localdive.safety.killswitch import KillSwitch
from localdive.safety.policy import SafetyPolicy


def native(name: str, arguments: dict[str, Any]) -> BrainReply:
    return BrainReply(
        tool_calls=[
            {
                "id": "call-1",
                "type": "function",
                "function": {"name": name, "arguments": json.dumps(arguments)},
            }
        ]
    )


class FakeBrain:
    def __init__(self, replies: list[BrainReply]) -> None:
        self.replies = iter(replies)
        self.calls: list[tuple[list[dict], list[dict]]] = []
        self.vision = True

    def step(self, messages: list[dict], tools: list[dict], **_: Any) -> BrainReply:
        self.calls.append((messages, tools))
        return next(self.replies)


class FakeScreen:
    def __init__(self) -> None:
        self.captures = 0

    def capture(self, monitor: int | None = None) -> Shot:
        self.captures += 1
        return Shot(Image.new("RGB", (100, 100), "white"), 1, (0, 0), 1.0)


class FakeGrounder:
    def __init__(self, points: list[Point] | None = None) -> None:
        self.points = points
        self.targets: list[str] = []
        self.windows: list[Window | None] = []

    def locate(self, shot: Shot, target: str, window: Window | None = None) -> Point:
        self.targets.append(target)
        self.windows.append(window)
        if self.points is not None:
            return self.points.pop(0)
        return Point(10, 20, note=target)


class FakeWindows:
    def target(self) -> Window | None:
        return Window(7, title="Editor", app="TestApp", box=(0, 0, 400, 300))


class RecordingActuator:
    def __init__(self) -> None:
        self.events: list[tuple[Any, ...]] = []

    def move(self, x: int, y: int, glide: float = 0.0) -> None:
        self.events.append(("move", x, y))

    def click(self, x: int, y: int, button: str = "left", double: bool = False) -> None:
        self.events.append(("click", x, y, button, double))

    def double_click(self, x: int, y: int, button: str = "left") -> None:
        self.click(x, y, button, True)

    def right_click(self, x: int, y: int) -> None:
        self.click(x, y, "right")

    def drag(self, start: tuple[int, int], end: tuple[int, int]) -> None:
        self.events.append(("drag", start, end))

    def type_text(self, text: str) -> None:
        self.events.append(("type", text))

    def press_keys(self, keys: list[str]) -> None:
        self.events.append(("keys", keys))

    def scroll(
        self,
        direction: str,
        amount: int = 5,
        x: int | None = None,
        y: int | None = None,
    ) -> None:
        self.events.append(("scroll", direction, amount, x, y))


class FakeOverlay:
    def __init__(self, answers: list[bool] | None = None) -> None:
        self.answers = answers or []
        self.points: list[tuple[Point, str]] = []
        self.prompts: list[str] = []
        self.clears = 0

    def clear(self) -> None:
        self.clears += 1

    def show_point(self, point: Point, label: str = "") -> None:
        self.points.append((point, label))

    def ask_confirm(self, prompt: str) -> bool:
        self.prompts.append(prompt)
        return self.answers.pop(0) if self.answers else False


def make_loop(
    brain: FakeBrain,
    *,
    grounder: FakeGrounder | None = None,
    overlay: FakeOverlay | None = None,
    policy: SafetyPolicy | None = None,
    bus: EventBus | None = None,
    stop: KillSwitch | None = None,
    log_path: Path | None = None,
    max_side: int = 1280,
) -> tuple[AgentLoop, RecordingActuator, FakeScreen]:
    actuator = RecordingActuator()
    screen = FakeScreen()
    loop = AgentLoop(
        brain,
        screen,
        grounder or FakeGrounder(),
        actuator,
        overlay=overlay,
        policy=policy,
        bus=bus,
        stop=stop,
        sleep=lambda seconds: None,
        windows=FakeWindows(),
        log_path=log_path,
        max_side=max_side,
    )
    return loop, actuator, screen


def test_three_step_task_uses_one_capture_per_step(tmp_path: Path) -> None:
    brain = FakeBrain(
        [
            native("click", {"target": "OK"}),
            BrainReply(content='{"action":"type_text","arguments":{"text":"hello"}}'),
            native("done", {"summary": "Finished"}),
        ]
    )
    log_path = tmp_path / "actions.jsonl"
    loop, actuator, screen = make_loop(brain, log_path=log_path)

    result = loop.run("Test the app")

    assert result.ok
    assert result.steps == 3
    assert actuator.events == [("click", 10, 20, "left", False), ("type", "hello")]
    assert screen.captures == 3
    assert brain.calls[0][1] == tool_schemas("do")
    logged = log_path.read_text()
    assert "hello" not in logged
    assert "[text omitted]" in logged


def test_vision_brain_receives_downscaled_screenshot_on_every_step() -> None:
    brain = FakeBrain(
        [native("click", {"target": "OK"}), native("done", {"summary": "Finished"})]
    )
    loop, _, _ = make_loop(brain, max_side=40)

    result = loop.run("Test the app")

    assert result.ok
    assert len(brain.calls) == 2
    for messages, _ in brain.calls:
        content = messages[-1]["content"]
        assert isinstance(content, list)
        assert content[0]["type"] == "text"
        assert content[1]["type"] == "image_url"
        encoded = content[1]["image_url"]["url"].split(",", 1)[1]
        with Image.open(BytesIO(base64.b64decode(encoded))) as image:
            assert image.size == (40, 40)


def test_text_brain_receives_action_results_and_grounder_notes() -> None:
    brain = FakeBrain(
        [native("click", {"target": "OK"}), native("done", {"summary": "Finished"})]
    )
    brain.vision = False
    loop, _, _ = make_loop(brain)

    result = loop.run("Test the app")

    assert result.ok
    first = brain.calls[0][0][-1]["content"]
    second = brain.calls[1][0][-1]["content"]
    assert isinstance(first, str)
    assert isinstance(second, str)
    assert "Active window: TestApp Editor" in first
    assert "Recent actions:\nNo actions yet." in first
    assert "Recent actions:\nclick OK: done" in second
    assert "Grounder notes:\nOK: OK at (10, 20)" in second


def test_executor_receives_tolerant_arguments_and_its_result_reaches_history() -> None:
    class RecordingExecutor:
        step = 0

        def __init__(self) -> None:
            self.clicks: list[tuple[str, str, bool]] = []

        def click_on(
            self, target: str, button: str = "left", double: bool = False
        ) -> StepResult:
            self.clicks.append((target, button, double))
            return StepResult(True, "Clicked the verified Save control.", changed=True)

    brain = FakeBrain(
        [
            native(
                "click",
                {"target": "Save", "button": None, "double": "false", "extra": "ignored"},
            ),
            native("done", {"summary": "Saved"}),
        ]
    )
    brain.vision = False
    executor = RecordingExecutor()
    loop, _, _ = make_loop(brain)
    loop.executor = executor  # type: ignore[assignment]

    result = loop.run("Save the document")

    assert result.ok
    assert executor.clicks == [("Save", "left", False)]
    assert "Clicked the verified Save control." in brain.calls[1][0][-1]["content"]


def test_a_no_ends_the_task_without_clicking() -> None:
    brain = FakeBrain(
        [
            native("click", {"target": "Send"}),
            native("done", {"summary": "Cancelled"}),
        ]
    )
    overlay = FakeOverlay([False])
    bus = EventBus()
    replies: list[bool] = []
    bus.on("confirm_reply", lambda **data: replies.append(data["approved"]))
    loop, actuator, _ = make_loop(brain, overlay=overlay, bus=bus)

    result = loop.run("Reply to the message")

    assert (result.ok, result.code) == (False, "declined")
    assert len(brain.calls) == 1
    assert actuator.events == []
    assert replies == [False]
    assert "Allow click?" in overlay.prompts[0]


def test_stop_event_mid_task() -> None:
    brain = FakeBrain(
        [native("click", {"target": "OK"}), native("done", {"summary": "Late"})]
    )
    bus = EventBus()
    stop = KillSwitch()
    loop, actuator, _ = make_loop(brain, bus=bus, stop=stop)
    bus.on(
        "action",
        lambda **data: bus.emit("stop", source="test")
        if data["status"] == "planned"
        else None,
    )

    result = loop.run("Stop safely")

    assert not result.ok
    assert result.summary == "Task stopped"
    assert result.steps == 1
    assert len(actuator.events) == 1


def test_stop_discards_a_late_language_model_answer() -> None:
    returned = threading.Event()
    release = threading.Event()

    class BlockingBrain:
        vision = False

        def step(self, messages: list[dict], tools: list[dict]) -> BrainReply:
            release.wait(1)
            returned.set()
            return native("done", {"summary": "Late"})

    switch = KillSwitch()
    loop, actuator, _ = make_loop(BlockingBrain(), stop=switch)
    threading.Timer(0.05, switch.stop).start()

    result = loop.run("Get the document ready")

    assert (result.ok, result.code) == (False, "stopped")
    assert actuator.events == []
    assert not returned.is_set()
    release.set()


@pytest.mark.parametrize("target", ["", "   ", None])
def test_click_requires_a_target_before_grounding(target: str | None) -> None:
    brain = FakeBrain([native("click", {"target": target}), native("done", {"summary": "Stopped"})])
    bus = EventBus()
    errors: list[str] = []
    bus.on("error", lambda **data: errors.append(data["error"]))
    brain.vision = False
    grounder = FakeGrounder()
    loop, actuator, _ = make_loop(brain, grounder=grounder, bus=bus)

    loop.run("Click Send")

    assert len(errors) == 1
    assert "target" in errors[0]
    retry_messages, _ = brain.calls[1]
    assert errors[0] in retry_messages[-1]["content"]
    assert grounder.targets == []
    assert actuator.events == []


def test_confirmed_click_uses_grounded_target() -> None:
    brain = FakeBrain([native("click", {"target": "Send"}), native("done", {"summary": "Sent"})])
    grounder = FakeGrounder([Point(30, 40)])
    loop, actuator, _ = make_loop(brain, grounder=grounder, overlay=FakeOverlay([True]))

    assert loop.run("Click Send").ok
    assert grounder.targets == ["Send"]
    assert [window.id for window in grounder.windows if window] == [7]
    assert actuator.events == [("click", 30, 40, "left", False)]


def test_not_found_recovery() -> None:
    brain = FakeBrain(
        [
            native("click", {"target": "Missing"}),
            native("click", {"target": "OK"}),
            native("done", {"summary": "Recovered"}),
        ]
    )
    grounder = FakeGrounder([Point(0, 0, found=False), Point(30, 40)])
    loop, actuator, _ = make_loop(brain, grounder=grounder)

    result = loop.run("Find the right button")

    assert result.ok
    assert actuator.events == [("click", 30, 40, "left", False)]


def test_malformed_json_recovery() -> None:
    brain = FakeBrain(
        [BrainReply(content="I cannot format this"), native("done", {"summary": "Recovered"})]
    )
    bus = EventBus()
    errors: list[str] = []
    bus.on("error", lambda **data: errors.append(data["error"]))
    loop, _, _ = make_loop(brain, bus=bus)

    result = loop.run("Recover")

    assert result.ok
    assert result.steps == 2
    assert len(errors) == 1
    assert "valid action" in errors[0]


def test_dry_run_draws_without_acting() -> None:
    brain = FakeBrain(
        [native("click", {"target": "OK"}), native("done", {"summary": "Previewed"})]
    )
    overlay = FakeOverlay()
    loop, actuator, _ = make_loop(brain, overlay=overlay, policy=SafetyPolicy(dry_run=True))

    result = loop.run("Preview a click")

    assert result.ok
    assert actuator.events == []
    assert overlay.points[0][1] == "Would click"


def test_show_me_registry_and_json_fallback() -> None:
    schemas = tool_schemas("show")
    names = tool_names("show")

    assert names == {"point", "wait", "say", "ask_user", "done", "fail"}
    assert "click" not in names
    schemas[0]["function"]["name"] = "changed"
    assert tool_schemas("show")[0]["function"]["name"] == "point"

    calls = parse_json_calls(
        '```json\n{"action":"point","target":"Save","note":"Here"}\n```'
    )
    assert calls[0].name == "point"
    assert calls[0].arguments == {"target": "Save", "note": "Here"}


@pytest.mark.parametrize("native_tools", [False, True])
def test_repeated_type_plan_requires_a_fresh_observation(native_tools: bool) -> None:
    actions = [
        ("type_text", {"target": "Add a task", "text": "buy oat milk"}),
        ("type_text", {"target": "Add a task", "text": "buy oat milk"}),
        ("click", {"target": "Add task"}),
        ("done", {"summary": "Added task"}),
    ]
    if native_tools:
        plan = BrainReply(tool_calls=[native(name, args).tool_calls[0] for name, args in actions])
    else:
        plan = BrainReply(
            content=json.dumps(
                {
                    "actions": [{"action": name, "arguments": args} for name, args in actions],
                }
            )
        )
    brain = FakeBrain(
        [
            plan,
            native("click", {"target": "Add task"}),
            native("done", {"summary": "Added task"}),
        ]
    )
    loop, actuator, screen = make_loop(brain, policy=SafetyPolicy(yolo=True))

    result = loop.run("Add 'buy oat milk' to the list")

    typed = "".join(event[1] for event in actuator.events if event[0] == "type")
    assert typed == "buy oat milk"
    assert result.ok
    assert result.steps == 3
    assert screen.captures == 3
    assert actuator.events == [
        ("click", 10, 20, "left", False),
        ("type", "buy oat milk"),
        ("click", 10, 20, "left", False),
    ]


def test_typing_can_repeat_after_a_fresh_observation() -> None:
    brain = FakeBrain(
        [
            native("type_text", {"text": "ha"}),
            native("type_text", {"text": "ha"}),
            native("done", {"summary": "Typed twice"}),
        ]
    )
    loop, actuator, screen = make_loop(brain)

    result = loop.run("Type ha twice")

    assert result.ok
    assert actuator.events == [("type", "ha"), ("type", "ha")]
    assert screen.captures == 3


def test_typing_failure_reobserves_before_another_planned_attempt(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    brain = FakeBrain(
        [
            BrainReply(
                content=json.dumps(
                    {
                        "actions": [
                            {"action": "type_text", "text": "partial"},
                            {"action": "type_text", "text": "partial"},
                        ]
                    }
                )
            ),
            native("done", {"summary": "Checked partial input"}),
        ]
    )
    loop, actuator, screen = make_loop(brain)

    def partial_type(text: str) -> None:
        actuator.events.append(("type", text))
        raise RuntimeError("Input stopped after typing")

    monkeypatch.setattr(actuator, "type_text", partial_type)
    result = loop.run("Handle interrupted typing")

    assert result.ok
    assert actuator.events == [("type", "partial")]
    assert screen.captures == 2


def test_actions_without_typing_still_run_in_one_batch() -> None:
    brain = FakeBrain(
        [
            BrainReply(
                content=json.dumps(
                    {
                        "actions": [
                            {"action": "click", "target": "Editor"},
                            {"action": "press_keys", "keys": ["home"]},
                            {"action": "done", "summary": "Ready"},
                        ]
                    }
                )
            )
        ]
    )
    loop, actuator, screen = make_loop(brain)

    result = loop.run("Focus the editor")

    assert result.ok
    assert actuator.events == [("click", 10, 20, "left", False), ("keys", ["home"])]
    assert screen.captures == 1


def test_agent_loop_forbids_system_dialog_even_when_confirm_approves() -> None:
    class SystemWindows:
        def target(self) -> Window:
            return Window(7, "", app="SecurityAgent")

    asked: list[str] = []
    brain = FakeBrain([native("click", {"target": "Allow"}), native("done", {"summary": "Done"})])
    loop, actuator, _ = make_loop(brain)
    loop.windows = SystemWindows()  # type: ignore[assignment]
    loop.confirm = lambda prompt: asked.append(prompt) or True

    result = loop.run("Approve the prompt")

    assert (result.ok, result.code) == (False, "needs_user")
    assert asked == []
    assert actuator.events == []


def test_agent_loop_confirms_type_text_with_enter_in_messenger() -> None:
    class SlackWindows:
        def target(self) -> Window:
            return Window(7, "General", app="Slack")

    brain = FakeBrain(
        [
            native("type_text", {"text": "Confirmed", "enter": True}),
            native("done", {"summary": "Sent"}),
        ]
    )
    overlay = FakeOverlay([False])
    loop, actuator, _ = make_loop(brain, overlay=overlay)
    loop.windows = SlackWindows()  # type: ignore[assignment]

    result = loop.run("Reply in Slack")

    assert (result.ok, result.code) == (False, "declined")
    assert actuator.events == []
    assert overlay.prompts and "Allow type_text?" in overlay.prompts[0]



def test_the_planner_can_drag_a_visible_handle_by_an_offset() -> None:
    brain = FakeBrain([
        native("drag", {"from_target": "handle", "offset": [40, -10]}),
        native("done", {"summary": "Moved it"}),
    ])
    loop, actuator, _ = make_loop(brain, grounder=FakeGrounder([Point(10, 20)]))

    assert loop.run("Give the left panel a little more room", max_steps=2).ok
    assert actuator.events == [("drag", (10, 20), (50, 10))]


def test_the_planner_reviews_a_relative_drag_before_applying_more_input() -> None:
    calls = []

    class RecordingExecutor:
        step = 0

        def run(self, command):
            calls.append(command)
            return StepResult(True, "Dragged the handle 40 pixels right.", changed=True)

    brain = FakeBrain([
        native("drag", {"from_target": "handle", "offset": [40, 0]}),
        BrainReply('{"status": "done"}'),
    ])
    loop, _, _ = make_loop(brain)
    loop.executor = RecordingExecutor()  # type: ignore[assignment]

    assert loop.run("Give the left panel more room", max_steps=2).ok
    assert [call.offset for call in calls] == [(40, 0)]
    assert not brain.calls[1][1]


@pytest.mark.parametrize("args", [
    {"offset": [4.5, 5]}, {"offset": [100, 0]}, {"offset": [0, 0]},
    {"offset": [1, 0], "to_target": "bottom"}, {},
])
def test_a_bad_drag_destination_does_not_send_input(args: dict[str, Any]) -> None:
    brain = FakeBrain([native("drag", {"from_target": "handle", **args})])
    loop, actuator, _ = make_loop(brain)

    assert not loop.run("Adjust the panel", max_steps=1).ok
    assert actuator.events == []

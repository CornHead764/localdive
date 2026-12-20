import sys
from types import SimpleNamespace
from typing import Any

import httpx
import pytest
from PIL import Image
from typer.testing import CliRunner

from localdive import api, cli, doctor
from localdive.a11y.types import Element, Snapshot
from localdive.config import profile_config
from localdive.decide.types import Decision, FieldResult
from localdive.interfaces import BrainReply, ModelError, Point, Shot
from localdive.perception.windows import NoWindows, Window
from localdive.providers.detect import RuntimeInfo


class Screen:
    def __init__(self, image: Image.Image | None = None) -> None:
        self.image = image or Image.linear_gradient("L").convert("RGB")

    def capture(self, monitor: int | None = None) -> Shot:
        return Shot(self.image, 1, (0, 0), 1.0)


class Mouse:
    """An actuator and its backend in one. A stuck mouse ignores every move."""

    def __init__(self, stuck: bool = False) -> None:
        self.backend = self
        self.place = (0, 40)
        self.places: list[tuple[int, int]] = []
        self.stuck = stuck

    def position(self) -> tuple[int, int]:
        return self.place

    def move(self, x: int, y: int, glide: float | None = None) -> None:
        self.places.append((x, y))
        if not self.stuck:
            self.place = (x, y)


class Brain:
    vision = True

    def __init__(self, reply: BrainReply | Exception) -> None:
        self.reply = reply

    def step(self, messages: list[dict], tools: list[dict], **_: Any) -> BrainReply:
        assert "click" in {tool["function"]["name"] for tool in tools}
        if isinstance(self.reply, Exception):
            raise self.reply
        return self.reply


class Decider:
    def __init__(self, value: str = "export") -> None:
        self.value = value

    def decide(self, state: dict, questions: dict, **_: Any) -> Decision:
        field = FieldResult(self.value, {"export": 0.9, "cancel": 0.1}, 0.9)
        return Decision({"action": field}, "decider", 0.1, True)


class Eyes:
    def __init__(self, point: Point | None = None) -> None:
        self.point = point or Point(590, 642)

    def locate(self, shot: Shot, target: str, window: Window | None = None) -> Point:
        assert shot.image.size == (1280, 800) and target == "Export button"
        return self.point


class Elements:
    def __init__(self, *elements: Element, note: str = "") -> None:
        self.elements, self.note = elements, note

    def snapshot(self, **_: Any) -> Snapshot:
        return Snapshot("editor", "Report", self.elements, "test", self.note)


CLICK = BrainReply(tool_calls=[{"function": {"name": "click", "arguments": {"target": "Export"}}}])
WINDOW = Window(1, "Report", "editor", 5)
BUTTON = Element(1, "button", "Export", None, (1, 1, 5, 5))


Runtime = api.Runtime


def runtime(**parts: Any) -> Runtime:
    working: dict[str, Any] = {
        "screen": Screen(),
        "actuator": Mouse(),
        "brain": Brain(CLICK),
        "decider": Decider(),
        "grounder": Eyes(),
        "elements": Elements(BUTTON),
        "windows": SimpleNamespace(target=lambda: WINDOW),
    }
    return Runtime(profile_config("balanced"), **{**working, **parts})


@pytest.fixture(autouse=True)
def no_other_system(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(doctor, "_permissions", lambda: iter(()))
    monkeypatch.setattr(doctor, "_may_record", lambda: True)
    monkeypatch.setattr(doctor, "_memory", lambda runtime: iter(()))
    monkeypatch.setattr(doctor.time, "sleep", lambda seconds: None)


def results(used: Runtime, **options: Any) -> dict[str, doctor.Check]:
    return {check.name: check for check in doctor.prove(used, **options)}


def test_a_working_system_proves_every_part_and_puts_the_mouse_back() -> None:
    mouse = Mouse()

    found = results(runtime(actuator=mouse))

    assert {check.status for check in found.values()} == {"ok"}
    assert mouse.places == [(1, 40), (0, 40)]
    assert "already loaded, answered in" in found["Language model"].detail


@pytest.mark.parametrize(
    ("part", "name", "detail", "fix"),
    [
        (
            {"screen": Screen(Image.new("RGB", (640, 480), "black"))},
            "Screenshot",
            "only one color",
            "unlock",
        ),
        ({"actuator": Mouse(stuck=True)}, "Mouse", "does not move", ""),
        (
            {"brain": Brain(BrainReply(content="I would click it."))},
            "Language model",
            'answered "I would click it."',
            "supports tools",
        ),
        (
            {"brain": Brain(ModelError("No server at port 11434", "unreachable", "Start Ollama."))},
            "Language model",
            "No server at port 11434",
            "Start Ollama.",
        ),
        ({"decider": Decider("cancel")}, "Decision model", "chose Cancel", "decision model"),
        ({"grounder": Eyes(Point(270, 642))}, "Vision model", "pointed at 270,642", "adapter"),
        ({"grounder": Eyes(Point(0, 0, found=False))}, "Vision model", "did not find", "adapter"),
    ],
)
def test_a_broken_part_is_never_ok(part: dict, name: str, detail: str, fix: str) -> None:
    found = results(runtime(**part))

    assert found[name].status == "fix"
    assert detail in found[name].detail
    assert fix in found[name].fix
    assert [check.name for check in found.values() if check.status == "fix"] == [name]


def test_what_could_not_run_is_not_checked() -> None:
    found = results(runtime(windows=NoWindows("No window list here")), models=False)

    unchecked = {name: check.detail for name, check in found.items() if check.status != "ok"}
    assert {found[name].status for name in unchecked} == {"not checked"}
    assert unchecked["Controls of the front window"] == "No window list here"
    assert {"Language model", "Decision model", "Vision model"} < set(unchecked)


def test_an_empty_desktop_of_one_color_is_not_called_broken() -> None:
    black = Screen(Image.new("RGB", (640, 480), "black"))

    check = results(runtime(screen=black, windows=NoWindows("")))["Screenshot"]

    assert check.status == "not checked"
    assert "Open any app" in check.fix


def test_macos_without_the_permission_is_not_called_ok(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(doctor.sys, "platform", "darwin")
    monkeypatch.setattr(doctor, "_may_record", lambda: False)

    assert results(runtime())["Screenshot"].status == "not checked"


def test_an_app_without_readable_controls_is_a_note_with_the_reason() -> None:
    check = results(runtime(elements=Elements(note="no actionable elements")))[
        "Controls of the front window"
    ]

    assert check.status == "note"
    assert "no actionable elements" in check.detail and "vision model" in check.detail


def test_loading_is_told_apart_from_answering(monkeypatch: pytest.MonkeyPatch) -> None:
    now = [0.0]
    monkeypatch.setattr(doctor.time, "monotonic", lambda: now[0])

    class Slow(Brain):
        waits = [9.0, 1.0]

        def step(self, *args: Any, **options: Any) -> BrainReply:
            now[0] += self.waits.pop(0)
            return super().step(*args, **options)

    silent = results(runtime(brain=Slow(CLICK)))["Language model"]

    assert "loaded in 8.0 s, answered in 1.0 s" in silent.detail


@pytest.mark.parametrize(
    ("loaded", "status", "text"),
    [
        ({"qwen3.5:4b": 1.0, "mertkayacs/deixis-4b:q4_k_m": 1.0}, "ok", "stay loaded together"),
        ({"mertkayacs/deixis-4b:q4_k_m": 1.0}, "note", "did not keep qwen3.5:4b loaded"),
        (
            {"qwen3.5:4b": 0.5, "mertkayacs/deixis-4b:q4_k_m": 0.5},
            "note",
            "50% of the models is outside the graphics memory",
        ),
    ],
)
def test_memory_is_what_the_server_kept(
    monkeypatch: pytest.MonkeyPatch, loaded: dict[str, float], status: str, text: str
) -> None:
    monkeypatch.undo()
    size = 4 * 1024**3
    models = [
        {"name": name, "size": size, "size_vram": int(size * share)}
        for name, share in loaded.items()
    ]
    answer = httpx.Response(200, json={"models": models}, request=httpx.Request("GET", "http://x"))
    monkeypatch.setattr(doctor.httpx, "get", lambda url, timeout: answer)

    checks = list(doctor._memory(runtime()))

    assert [check.status for check in checks] == [status]
    assert text in checks[0].detail


def run_doctor(monkeypatch: pytest.MonkeyPatch, *options: str, **parts: Any) -> Any:
    monkeypatch.setattr(cli, "_system_checks", lambda **_: iter(()))
    monkeypatch.setattr(cli, "_overlay_check", lambda: doctor.Check("Overlay", "ok", "Qt starts"))
    monkeypatch.setattr(cli, "load_config", lambda: profile_config("balanced"))
    models = ["qwen3.5:4b"]
    monkeypatch.setattr(
        cli, "detect_runtimes", lambda: [RuntimeInfo("ollama", "http://127.0.0.1:11434/v1", models)]
    )
    used = runtime(**parts)
    monkeypatch.setattr(api, "Runtime", lambda config: used)
    return CliRunner().invoke(cli.app, ["doctor", *options])


def test_doctor_ends_with_a_verdict(monkeypatch: pytest.MonkeyPatch) -> None:
    good = run_doctor(monkeypatch)
    bad = run_doctor(monkeypatch, actuator=Mouse(stuck=True))

    assert good.exit_code == 0
    assert "OK Mouse" in good.output
    assert "NOT CHECKED Voice" in good.output and "Not checked: Voice" in good.output
    assert "Everything that was checked works." in good.output
    assert bad.exit_code == 1
    assert "FIX Mouse" in bad.output and "To fix: Mouse" in bad.output
    assert "works." not in bad.output


def test_quick_names_missing_models_without_asking_one(monkeypatch: pytest.MonkeyPatch) -> None:
    result = run_doctor(monkeypatch, "--quick", brain=Brain(AssertionError("asked")))

    assert result.exit_code == 1
    assert "FIX Model of the eyes: mertkayacs/deixis-4b:q4_k_m is not installed" in result.output
    assert "localdive models pull balanced" in result.output
    assert "Model of the brain" not in result.output
    assert "NOT CHECKED Language model" in result.output


def test_doctor_names_a_qt_problem(monkeypatch: pytest.MonkeyPatch) -> None:
    def fail() -> None:
        raise ImportError("libEGL.so.1: cannot open shared object file")

    monkeypatch.setattr(cli, "_display_available", lambda: True)
    monkeypatch.setattr(cli, "_qt_application", fail)

    check = cli._overlay_check()

    assert check.status == "fix"
    assert "libEGL.so.1" in check.detail and "apt install libegl1" in check.fix


def test_doctor_names_an_audio_problem(monkeypatch: pytest.MonkeyPatch) -> None:
    audio = pytest.importorskip("localdive.voice.audio")
    from localdive.voice.setup import VoiceSetup

    def fail() -> None:
        raise audio.AudioError("audio is unavailable (PulseAudio_Initialize failed)")

    monkeypatch.setattr(VoiceSetup, "missing", lambda self: [])
    monkeypatch.setattr(audio, "list_devices", fail)

    models, reply_voice, devices = cli._voice_checks({})

    assert models.status == "ok"
    assert reply_voice.name == "Reply voice"
    assert devices.status == "fix"
    assert "PulseAudio_Initialize failed" in devices.detail and "audio service" in devices.fix


@pytest.mark.parametrize(
    ("config", "status", "detail", "fix"),
    [
        ({"language": "zh"}, "note", "zh", "reply.voice = false"),
        ({"language": "de"}, "ok", "tts-supertonic-3", ""),
        ({}, "ok", "tts-kokoro-en", ""),
        ({"language": "zh", "tts": {"engine": "voxcpm"}}, "ok", "VoxCPM", ""),
    ],
)
def test_doctor_names_the_reply_voice(
    config: dict[str, Any], status: str, detail: str, fix: str
) -> None:
    check = cli._reply_voice_check(config)

    assert check.name == "Reply voice"
    assert check.status == status
    assert detail in check.detail
    assert fix in check.fix
    if config.get("language") == "zh" and status == "note":
        assert "tts-kokoro-en" in check.detail


@pytest.mark.skipif(sys.platform != "darwin", reason="needs macOS")
def test_the_app_that_needs_the_permission_has_a_name() -> None:
    assert doctor._responsible_app()

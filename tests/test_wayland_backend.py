from __future__ import annotations

from collections import deque
from contextlib import nullcontext
from pathlib import Path
from queue import Queue
from threading import Condition, Event, Thread
from types import SimpleNamespace
from typing import Any

import pytest
from PIL import Image

from localdive import api, cli, wayland
from localdive.actions.input import PynputActuator
from localdive.actions.wayland import WaylandInput
from localdive.perception import pipewire
from localdive.report import RunLog

STREAM = wayland.Monitor(29, (-900, 50), (1600, 900), "path=29")


def response(devices: int = 3, source: int = 1) -> dict:
    return {
        "streams": (
            "a(ua{sv})",
            [
                (
                    29,
                    {
                        "position": ("(ii)", STREAM.origin),
                        "size": ("(ii)", STREAM.size),
                        "source_type": ("u", source),
                    },
                )
            ],
        ),
        "devices": ("u", devices),
    }


class Desktop:
    def __init__(self) -> None:
        self.events: list[tuple] = []

    def ready(self) -> wayland.Monitor:
        return STREAM

    def notify(self, *event: Any) -> None:
        self.events.append(event)


def test_portal_actuator_uses_stream_coordinates_and_native_input() -> None:
    desktop = Desktop()
    backend = WaylandInput(desktop)
    actuator = PynputActuator(backend=backend, sleep=lambda _: None)
    actuator.click(-860, 150, double=True)
    actuator.drag((-860, 150), (-858, 151))
    actuator.scroll("down", amount=2)
    actuator.scroll("left", amount=1)
    actuator.type_text("é日\n")
    actuator.press_keys(["ctrl+a"])
    assert desktop.events[0] == ("PointerMotionAbsolute", "udd", 29, 40.0, 100.0)
    assert [event[-1] for event in desktop.events if event[0] == "PointerButton"] == [
        1,
        0,
        1,
        0,
        1,
        0,
    ]
    assert ("PointerMotionAbsolute", "udd", 29, 42.0, 101.0) in desktop.events
    assert [event[2:] for event in desktop.events if event[0] == "PointerAxisDiscrete"] == [
        (0, 1),
        (0, 1),
        (1, -1),
    ]
    keys = [event[2:] for event in desktop.events if event[0] == "KeyboardKeysym"]
    assert keys == [
        (0xE9, 1),
        (0xE9, 0),
        (0x010065E5, 1),
        (0x010065E5, 0),
        (0xFF0D, 1),
        (0xFF0D, 0),
        (0xFFE3, 1),
        (97, 1),
        (97, 0),
        (0xFFE3, 0),
    ]
    with pytest.raises(ValueError, match="outside"):
        backend.move_to(-901, 150)
    assert backend.position() == (-858, 151)


@pytest.mark.parametrize("devices, source", [(1, 1), (3, 2)])
def test_requires_both_devices_and_a_monitor(devices: int, source: int) -> None:
    assert wayland.Monitor.from_response(response()) == STREAM
    with pytest.raises(RuntimeError):
        wayland.Monitor.from_response(response(devices, source))


def test_plasma_split_and_crop_keep_portal_coordinates(monkeypatch: pytest.MonkeyPatch) -> None:
    outputs = [
        {
            "enabled": True,
            "connected": True,
            "priority": priority,
            "pos": {"x": x, "y": 50},
            "size": {"width": 800, "height": 900},
        }
        for priority, x in [(2, -900), (1, -100)]
    ]
    views = wayland.plasma_views(STREAM, outputs)
    assert views == [(-100, 50, 700, 950), (-900, 50, -100, 950)]
    assert wayland.plasma_views(STREAM, outputs[:1]) == [STREAM.box]
    desktop = wayland.PortalDesktop()
    desktop._views = views
    image = Image.new("RGB", STREAM.size, "red")
    image.paste("blue", (800, 0, 1600, 900))
    desktop._frames = SimpleNamespace(capture=lambda: image)
    monkeypatch.setattr(desktop, "ready", lambda: STREAM)
    monkeypatch.setattr(desktop, "_ensure_open", lambda: None)
    shot = desktop.capture()
    assert shot.image.size == (800, 900)
    assert shot.image.getpixel((20, 20)) == (0, 0, 255)
    assert shot.origin == (-100, 50)
    assert STREAM.local(*shot.origin) == (800.0, 0.0)
    assert desktop.capture(2).image.getpixel((20, 20)) == (255, 0, 0)
    with pytest.raises(ValueError, match="between 1 and 2"):
        desktop.capture(3)


class Connection:
    unique_name = ":1.20"

    def __init__(self, status: int) -> None:
        self.bus_proxy = self
        self.status = status
        self.matched: list[str] = []
        self.requests: list[str] = []
        self.closed = False

    def AddMatch(self, rule: Any, **kw: Any) -> None:
        assert rule.header_fields["sender"] == ":1.25"
        self.matched.append(rule.header_fields["path"])

    def RemoveMatch(self, rule: Any, **kw: Any) -> None:
        self.matched.remove(rule.header_fields["path"])

    def StartServiceByName(self, name: str, **kw: Any) -> tuple[int]:
        return (2,)

    def GetNameOwner(self, name: str, **kw: Any) -> tuple[str]:
        return (":1.25",)

    def filter(self, rule: Any) -> Any:
        return nullcontext(deque())

    def recv_messages(self, **kw: Any) -> None:
        raise TimeoutError

    def recv_until_filtered(self, queue: Any, **kw: Any) -> Any:
        method = self.requests[-1]
        data = {"session_handle": ("o", "/fake/session")} if method == "CreateSession" else {}
        if method == "Start":
            data = response()
        return SimpleNamespace(body=(self.status if method == "Start" else 0, data))

    def call(self, interface: str, method: str, signature: str, *args: Any, **kw: Any) -> tuple:
        self.requests.append(method)
        if method == "Close" or method.startswith("Notify"):
            return ()
        path = f"/org/freedesktop/portal/desktop/request/1_20/{args[-1]['handle_token'][1]}"
        assert path in self.matched
        return (path,)

    def close(self) -> None:
        self.closed = True


@pytest.mark.parametrize("denied", [False, True])
def test_portal_consent_and_cleanup(monkeypatch: pytest.MonkeyPatch, denied: bool) -> None:
    connection = Connection(1 if denied else 0)
    monkeypatch.setattr(wayland, "open_dbus_connection", lambda **_: connection)
    monkeypatch.setattr(wayland.shutil, "which", lambda _: "/bin/gstreamer")
    desktop = wayland.PortalDesktop()
    monkeypatch.setattr(desktop, "_call", connection.call)
    if denied:
        with pytest.raises(RuntimeError, match="denied"):
            desktop.ready()
        with pytest.raises(RuntimeError, match="Restart"):
            desktop.ready()
    else:
        assert desktop.ready() is desktop.ready()
        desktop.notify("PointerButton", "iu", 272, 1)
        desktop._closed_messages.append(object())
        with pytest.raises(RuntimeError, match="sharing stopped"):
            desktop.notify("PointerButton", "iu", 272, 0)
        desktop.close()
    assert connection.requests[:4] == ["CreateSession", "SelectDevices", "SelectSources", "Start"]
    assert connection.requests.count("Start") == 1
    assert connection.requests.count("NotifyPointerButton") == int(not denied)
    assert connection.requests[-1] == "Close"
    assert connection.closed


def test_runtime_and_doctor_route_to_portal_only_when_opted_in(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.setattr(cli.sys, "platform", "linux")
    monkeypatch.setenv("WAYLAND_DISPLAY", "wayland-0")
    monkeypatch.setenv("XDG_CURRENT_DESKTOP", "KDE")
    with_portal = api.Runtime({"wayland_portal": True})
    try:
        assert with_portal.screen is with_portal.portal
        assert isinstance(with_portal.get_actuator().backend, WaylandInput)
        assert api.Runtime({}).portal is None
        report = next(check for check in cli._system_checks(True) if check.name == "Display")
        assert "Wayland (KDE). Capture: PipeWire. Input: RemoteDesktop." in report.detail
        log_path = tmp_path / "run.log"
        RunLog(log_path, "example request", with_portal.config)
        log = log_path.read_text()
        assert "Capture backend: PipeWire" in log
        assert "Input backend: XDG RemoteDesktop portal" in log
    finally:
        with_portal.close()


def test_pipewire_uses_a_new_complete_frame(monkeypatch: pytest.MonkeyPatch) -> None:
    reads: Queue[None] = Queue()
    incoming: Queue[bytes] = Queue()
    pixels: Queue[tuple] = Queue()
    waiting = Event()

    class ObservedCondition(Condition):
        def wait_for(self, predicate: Any, timeout: float | None = None) -> Any:
            waiting.set()
            return super().wait_for(predicate, timeout)

    class Pipe:
        def read(self, length: int) -> bytes:
            assert length == 8
            reads.put(None)
            return incoming.get(timeout=3)

        def close(self) -> None:
            pass

    args: list = []

    def process(command: list[str], **options: Any) -> SimpleNamespace:
        args.extend(command)
        assert options["pass_fds"] == (9,)
        return SimpleNamespace(stdout=Pipe(), poll=lambda: 0)

    monkeypatch.setattr(pipewire.shutil, "which", lambda _: "/bin/gst-launch")
    monkeypatch.setattr(pipewire.subprocess, "Popen", process)
    monkeypatch.setattr(pipewire, "Condition", ObservedCondition)
    frames = pipewire.PipeWireFrames(9, "target-object=24", (2, 1))
    try:
        reads.get(timeout=3)
        incoming.put(bytes((255, 0, 0, 0, 255, 0, 0, 0)))
        reads.get(timeout=3)  # The old red frame is available before capture starts.
        reader = Thread(target=lambda: pixels.put(frames.capture().getpixel((0, 0))))
        reader.start()
        assert waiting.wait(timeout=1)
        incoming.put(bytes((0, 255, 0, 0, 0, 255, 0, 0)))
        assert pixels.get(timeout=3) == (0, 255, 0)
        reader.join(timeout=1)
        assert "target-object=24" in args
    finally:
        incoming.put(b"")
        frames.close()

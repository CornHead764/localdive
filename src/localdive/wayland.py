"""A consent-based Wayland screen and input session using XDG desktop portals."""

from __future__ import annotations

import json
import os
import secrets
import shutil
import subprocess
from contextlib import suppress
from dataclasses import dataclass
from threading import RLock
from typing import Any, cast

from jeepney import DBusAddress, MatchRule, MessageType, new_method_call  # type: ignore[import-untyped]
from jeepney.io.blocking import open_dbus_connection, unwrap_msg  # type: ignore[import-untyped]

from localdive.interfaces import Shot
from localdive.perception.pipewire import PipeWireFrames

_BUS = "org.freedesktop.portal.Desktop"
_PATH = "/org/freedesktop/portal/desktop"
_REMOTE = "org.freedesktop.portal.RemoteDesktop"
_CAST = "org.freedesktop.portal.ScreenCast"
_SESSION = "org.freedesktop.portal.Session"
_REQUEST = "org.freedesktop.portal.Request"
_DEVICES = ("u", 3)  # Keyboard and pointer.
Box = tuple[int, int, int, int]


def _token() -> str:
    return "localdive" + secrets.token_hex(12)


@dataclass(frozen=True)
class Monitor:
    node: int
    origin: tuple[int, int]
    size: tuple[int, int]
    target: str

    @property
    def box(self) -> Box:
        x, y = self.origin
        width, height = self.size
        return x, y, x + width, y + height

    @classmethod
    def from_response(cls, data: dict[str, Any]) -> Monitor:
        streams = data.get("streams", ("a(ua{sv})", []))[1]
        if data.get("devices", ("u", 0))[1] & 3 != 3 or len(streams) != 1:
            raise RuntimeError("Allow keyboard and mouse control and select one monitor")
        node, properties = streams[0]
        if properties.get("source_type", ("u", 1))[1] != 1:
            raise RuntimeError("The portal must share a monitor")
        width, height = properties.get("size", ("(ii)", (0, 0)))[1]
        if width <= 0 or height <= 0:
            raise RuntimeError("The portal did not report a valid logical monitor size")
        x, y = properties.get("position", ("(ii)", (0, 0)))[1]
        serial = properties.get("pipewire-serial")
        target = f"target-object={serial[1]}" if serial else f"path={node}"
        return cls(node, (x, y), (width, height), target)

    def local(self, x: int, y: int) -> tuple[float, float]:
        left, top, right, bottom = self.box
        if not (left <= x < right and top <= y < bottom):
            raise ValueError("Pointer target is outside the monitor shared with LocalDive")
        return float(x - left), float(y - top)


def plasma_views(stream: Monitor, outputs: list[dict[str, Any]]) -> list[Box]:
    """Plasma can share a workspace as a single stream. Split only a matching layout."""
    active = [output for output in outputs if output["enabled"] and output["connected"]]
    views: list[Box] = []
    for output in sorted(active, key=lambda item: item.get("priority") or 999):
        x, y = output["pos"]["x"], output["pos"]["y"]
        width, height = output["size"]["width"], output["size"]["height"]
        if width > 0 and height > 0 and (box := (x, y, x + width, y + height)) not in views:
            views.append(box)
    if len(views) > 1:
        bounds = (
            min(box[0] for box in views),
            min(box[1] for box in views),
            max(box[2] for box in views),
            max(box[3] for box in views),
        )
        if bounds == stream.box:
            return views
    return [stream.box]


def _views(stream: Monitor) -> list[Box]:
    if "kde" in os.environ.get("XDG_CURRENT_DESKTOP", "").casefold().split(":"):
        with suppress(OSError, subprocess.SubprocessError, ValueError, TypeError, KeyError):
            data = subprocess.check_output(["kscreen-doctor", "-j"], timeout=3)
            return plasma_views(stream, json.loads(data)["outputs"])
    return [stream.box]


class PortalDesktop:
    """Share one portal session between capture and input for a LocalDive runtime."""

    def __init__(self, monitor: int | None = None) -> None:
        self._pinned = monitor
        self._views: list[Box] = []
        self._lock = RLock()
        self._connection: Any = None
        self._owner = ""
        self._session = ""
        self._monitor: Monitor | None = None
        self._frames: PipeWireFrames | None = None
        self._closed: Any = None
        self._closed_messages: Any = None
        self._attempted = False

    def _call(
        self, interface: str, method: str, signature: str, *args: Any, path: str = _PATH
    ) -> tuple[Any, ...]:
        address = DBusAddress(path, self._owner, interface)
        message = new_method_call(address, method, signature or None, args)
        return cast(
            tuple[Any, ...], unwrap_msg(self._connection.send_and_get_reply(message, timeout=5))
        )

    def _request(
        self, interface: str, method: str, signature: str, *args: Any, **options: Any
    ) -> dict[str, Any]:
        token = _token()
        sender = self._connection.unique_name[1:].replace(".", "_")
        path = f"{_PATH}/request/{sender}/{token}"
        rule = MatchRule(
            type=MessageType.signal,
            sender=self._owner,
            interface=_REQUEST,
            member="Response",
            path=path,
        )
        self._connection.bus_proxy.AddMatch(rule, _timeout=5)
        try:
            with self._connection.filter(rule) as messages:
                (handle,) = self._call(
                    interface,
                    method,
                    signature + "a{sv}",
                    *args,
                    {**options, "handle_token": ("s", token)},
                )
                if handle != path:
                    with suppress(Exception):
                        self._call(_REQUEST, "Close", "", path=handle)
                    raise RuntimeError("The portal returned an unexpected request handle")
                try:
                    status, result = self._connection.recv_until_filtered(messages, timeout=90).body
                except TimeoutError as exc:
                    with suppress(Exception):
                        self._call(_REQUEST, "Close", "", path=path)
                    raise RuntimeError("The Wayland portal consent request timed out") from exc
                if status:
                    raise RuntimeError(f"The Wayland portal denied or cancelled {method}")
                return cast(dict[str, Any], result)
        finally:
            with suppress(Exception):
                self._connection.bus_proxy.RemoveMatch(rule, _timeout=5)

    def ready(self) -> Monitor:
        with self._lock:
            if self._monitor is not None:
                self._ensure_open()
                return self._monitor
            if self._attempted:
                raise RuntimeError("Restart LocalDive to request a new Wayland desktop session")
            self._attempted = True
            try:
                if not shutil.which("gst-launch-1.0"):
                    raise RuntimeError("Install GStreamer tools and the PipeWire GStreamer plugin")
                self._connection = open_dbus_connection(enable_fds=True)
                bus = self._connection.bus_proxy
                bus.StartServiceByName(_BUS, _timeout=5)
                (self._owner,) = bus.GetNameOwner(_BUS, _timeout=5)
                result = self._request(
                    _REMOTE, "CreateSession", "", session_handle_token=("s", _token())
                )
                self._session = result["session_handle"][1]
                rule = MatchRule(
                    type=MessageType.signal,
                    sender=self._owner,
                    interface=_SESSION,
                    member="Closed",
                    path=self._session,
                )
                bus.AddMatch(rule, _timeout=5)
                self._closed = self._connection.filter(rule)
                self._closed_messages = self._closed.__enter__()
                self._request(_REMOTE, "SelectDevices", "o", self._session, types=_DEVICES)
                self._request(_CAST, "SelectSources", "o", self._session, types=("u", 1))
                result = self._request(_REMOTE, "Start", "os", self._session, "")
                self._monitor = Monitor.from_response(result)
                self._views = _views(self._monitor)
                return self._monitor
            except BaseException:
                self.close()
                raise

    def _ensure_open(self) -> None:
        # Drain pending signals before sending input after the user stops sharing.
        while not self._closed_messages:
            try:
                self._connection.recv_messages(timeout=0)
            except TimeoutError:
                return
        raise RuntimeError("Wayland sharing stopped. Restart LocalDive to request access again")

    def capture(self, monitor: int | None = None) -> Shot:
        with self._lock:
            display = self.ready()
            selected = monitor if monitor is not None else self._pinned or 1
            if not 1 <= selected <= len(self._views):
                raise ValueError(f"Monitor must be between 1 and {len(self._views)}")
            left, top, right, bottom = self._views[selected - 1]
            if self._frames is None:
                (fd,) = self._call(_CAST, "OpenPipeWireRemote", "oa{sv}", self._session, {})
                descriptor = fd.to_raw_fd()
                try:
                    self._frames = PipeWireFrames(descriptor, display.target, display.size)
                finally:
                    os.close(descriptor)
            image = self._frames.capture()
            self._ensure_open()
            if self._views[selected - 1] != display.box:
                x, y = display.origin
                image = image.crop((left - x, top - y, right - x, bottom - y))
            return Shot(image, selected, (left, top), 1.0)

    def notify(self, event: str, signature: str, *args: Any) -> None:
        with self._lock:
            self.ready()
            self._call(_REMOTE, "Notify" + event, "oa{sv}" + signature, self._session, {}, *args)
            if self._closed_messages:
                self._ensure_open()

    def close(self) -> None:
        with self._lock:
            if self._frames is not None:
                self._frames.close()
                self._frames = None
            if self._connection is not None:
                if self._session:
                    with suppress(Exception):
                        self._call(_SESSION, "Close", "", path=self._session)
                if self._closed is not None:
                    self._closed.__exit__(None, None, None)
                self._connection.close()
                self._connection = None
            self._monitor = None
            self._session = ""
            self._closed = self._closed_messages = None

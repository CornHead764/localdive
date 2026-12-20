"""Proves the parts of localdive the way a task uses them, one check at a time."""

from __future__ import annotations

import os
import platform
import sys
import time
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from importlib import resources
from typing import Any, Literal

import httpx
from PIL import Image

from localdive.agent.tools import tool_schemas
from localdive.api import Runtime
from localdive.config import resolve_decider
from localdive.decide.types import Question
from localdive.interfaces import Shot
from localdive.providers import RUNTIME_URLS
from localdive.report import describe_error, fix_for

# doctor.png shows an Export button here: left, top, right, bottom.
_EXPORT = (520, 620, 660, 664)


@dataclass(frozen=True)
class Check:
    """One line of the report. A check that could not run is "not checked", never "ok"."""

    name: str
    status: Literal["ok", "fix", "note", "not checked"]
    detail: str
    fix: str = ""


def prove(runtime: Runtime, models: bool = True) -> Iterator[Check]:
    """Use every part once. models=False leaves the language and vision models alone."""
    yield from _permissions()
    yield _attempt("Screenshot", lambda: _screenshot(runtime))
    yield _attempt("Controls of the front window", lambda: _controls(runtime))
    if runtime.portal is None:
        yield _attempt("Mouse", lambda: _mouse(runtime))
    else:
        yield _attempt("Wayland input", lambda: _portal_input(runtime))
    if models:
        yield from prove_models(runtime)
        return
    for name, _ in _MODELS:
        yield Check(name, "not checked", "Left out with --quick")


def prove_models(runtime: Runtime) -> Iterator[Check]:
    """Ask every model the kind of question that a task asks it."""
    proven = []
    for name, prepare in _MODELS:
        check = _attempt(name, lambda: _model(runtime, name, prepare))  # noqa: B023
        proven.append(check)
        yield check
    if all(check.status == "ok" for check in proven):
        yield from _memory(runtime)


def _attempt(name: str, proof: Callable[[], Check]) -> Check:
    try:
        return proof()
    except Exception as error:
        detail = describe_error(error)
        return Check(name, "fix", detail, getattr(error, "fix", "") or fix_for({"error": detail}))


def _permissions() -> Iterator[Check]:
    if sys.platform != "darwin":
        return
    from ApplicationServices import AXIsProcessTrusted

    app = _responsible_app()
    recording = "Screen & System Audio Recording"
    if int(platform.mac_ver()[0].partition(".")[0]) < 14:
        recording = "Screen Recording"
    for name, granted in (("Accessibility", AXIsProcessTrusted()), (recording, _may_record())):
        if granted:
            yield Check(f"{name} permission", "ok", f"{app} has it")
            continue
        yield Check(
            f"{name} permission",
            "fix",
            f"{app} runs localdive and does not have it",
            f"Open System Settings > Privacy & Security > {name} and switch on {app}. "
            f"Then quit {app} and open it again.",
        )


def _may_record() -> bool:
    import Quartz

    return bool(Quartz.CGPreflightScreenCaptureAccess())


def _responsible_app() -> str:
    """The app that macOS asks for permissions when localdive does something, like Terminal."""
    import ctypes

    from AppKit import NSRunningApplication

    from localdive.perception.macos import MacWindows

    try:
        pid = ctypes.CDLL(None).responsibility_get_pid_responsible_for_pid(os.getpid())
    except AttributeError:  # It is not documented, so it may go away.
        return "The app that started localdive"
    app = NSRunningApplication.runningApplicationWithProcessIdentifier_(pid)
    name = app.localizedName() if app is not None else MacWindows().program(pid)
    return str(name or "The app that started localdive")


def _screenshot(runtime: Runtime) -> Check:
    if sys.platform == "darwin" and not _may_record():
        detail = "Without the permission, macOS gives a picture without the windows"
        return Check("Screenshot", "not checked", detail)
    started = time.monotonic()
    image = runtime.screen.capture().image
    seconds = time.monotonic() - started
    size = f"{image.width} x {image.height}"
    if all(low == high for low, high in image.convert("RGB").getextrema()):
        one_color = f"The picture of the screen ({size}) has only one color"
        if runtime.windows.target() is None:
            return Check(
                "Screenshot",
                "not checked",
                f"{one_color}, and no window is open to compare it with",
                "Open any app and run 'localdive doctor' again.",
            )
        return Check(
            "Screenshot",
            "fix",
            f"{one_color} although a window is open",
            "Wake or unlock the screen. On Wayland, use an X11 session.",
        )
    return Check("Screenshot", "ok", f"{size} in {seconds:.1f} s")


def _controls(runtime: Runtime) -> Check:
    name = "Controls of the front window"
    window = runtime.windows.target()
    if window is None:
        return Check(
            name,
            "not checked",
            getattr(runtime.windows, "note", "") or "No window of another app is open",
            "Open any app and run 'localdive doctor' again.",
        )
    started = time.monotonic()
    snapshot = runtime.get_elements().snapshot()
    seconds = time.monotonic() - started
    title = snapshot.window or window.title or snapshot.app
    if snapshot.elements:
        count = len(snapshot.elements)
        return Check(name, "ok", f'Read {count} controls of "{title}" in {seconds:.1f} s')
    return Check(
        name,
        "note",
        f'"{title}" shows no controls to other programs: {snapshot.note or "no reason given"}. '
        "localdive uses the vision model there.",
    )


def _portal_input(runtime: Runtime) -> Check:
    assert runtime.portal is not None
    runtime.portal.ready()
    return Check(
        "Wayland input", "note", "RemoteDesktop granted pointer and keyboard access",
        "Use the Wayland probe to verify input in a disposable window.",
    )


def _mouse(runtime: Runtime) -> Check:
    actuator: Any = runtime.get_actuator()
    position = actuator.backend.position
    for _ in range(3):  # The user may move the mouse at the same time.
        started = time.monotonic()
        x, y = position()
        near = (x - 1 if x > 0 else x + 1, y)
        actuator.move(*near, glide=0.0)
        moved = _becomes(position, near)
        actuator.move(x, y, glide=0.0)
        if moved and _becomes(position, (x, y)):
            return Check(
                "Mouse", "ok", f"Moved by a pixel and back in {time.monotonic() - started:.1f} s"
            )
    fix = {
        "darwin": "Check the Accessibility permission.",
        "linux": "Use an X11 session. Wayland does not let programs move the mouse.",
    }
    return Check(
        "Mouse",
        "fix",
        "The mouse does not move when localdive moves it",
        fix.get(sys.platform, "Keep the mouse still, unlock the screen and try again."),
    )


def _becomes(position: Callable[[], tuple[int, int]], place: tuple[int, int]) -> bool:
    for _ in range(20):
        if position() == place:
            return True
        time.sleep(0.02)
    return False


def _model(runtime: Runtime, name: str, prepare: Callable[[Runtime], Callable[[], Check]]) -> Check:
    """Ask a model, and tell the time it took to load from the time it took to answer."""
    loads: list[float] = []

    def event(**data: Any) -> None:
        if data.get("phase") == "ready":
            loads.append(float(data.get("seconds") or 0))

    unsubscribe = runtime.bus.on("model", event)
    try:
        ask = prepare(runtime)
        check, first = _timed(ask)
        if check.status != "ok":
            return check
        loading, answering = sum(loads), first - sum(loads)
        if not loads and first > 2:
            # Not every server tells how long it loads. A second answer shows it.
            check, again = _timed(ask)
            if check.status == "ok" and first > 2 * again:
                loading, answering = first - again, again
    finally:
        unsubscribe()
    loaded = f"loaded in {loading:.1f} s" if loading else "already loaded"
    return Check(name, "ok", f"{check.detail}, {loaded}, answered in {answering:.1f} s")


def _timed(ask: Callable[[], Check]) -> tuple[Check, float]:
    started = time.monotonic()
    return ask(), time.monotonic() - started


def _brain(runtime: Runtime) -> Callable[[], Check]:
    model = str(runtime.config.get("brain", {}).get("model"))
    brain = runtime.get_brain()
    messages = [{"role": "user", "content": "Click the Export button. Answer with a tool call."}]

    def ask() -> Check:
        reply = brain.step(messages, tool_schemas("do"))
        called = [str(call.get("function", {}).get("name")) for call in reply.tool_calls]
        if called[:1] == ["click"]:
            return Check("Language model", "ok", f"{model} answered with a tool call")
        answer = f"called {called[0]}" if called else f'answered "{(reply.content or "")[:80]}"'
        return Check(
            "Language model",
            "fix",
            f"{model} was asked to call the click tool and {answer}",
            "Use a model that supports tools. 'localdive setup' recommends one.",
        )

    return ask


def _decider(runtime: Runtime) -> Callable[[], Check]:
    model = str(resolve_decider(runtime.config).get("model"))
    decider = runtime.get_decider()
    options = {"export": "click Export button", "cancel": "click Cancel button"}
    question = Question("choice", options, abstain=False)

    def ask() -> Check:
        decision = decider.decide({"goal": "Export the report"}, {"action": question})
        answer = decision.fields["action"]
        if answer.value == "export":
            share = f"{answer.confidence:.0%}"
            return Check("Decision model", "ok", f"{model} chose the right one of two ({share})")
        return Check(
            "Decision model",
            "fix",
            f"{model} chose Cancel when it was asked to export",
            "Use another decision model. 'localdive setup' recommends one.",
        )

    return ask


def _eyes(runtime: Runtime) -> Callable[[], Check]:
    model = str((runtime.config.get("eyes") or runtime.config.get("brain", {})).get("model"))
    eyes = runtime.get_grounder()
    with resources.files("localdive").joinpath("doctor.png").open("rb") as file:
        image = Image.open(file).convert("RGB")
    left, top, right, bottom = _EXPORT

    def ask() -> Check:
        point = eyes.locate(Shot(image, 1, (0, 0), 1.0), "Export button")
        if point.found and left <= point.x <= right and top <= point.y <= bottom:
            return Check("Vision model", "ok", f"{model} found the button in the test picture")
        seen = f"pointed at {point.x},{point.y}" if point.found else "did not find it"
        return Check(
            "Vision model",
            "fix",
            f"{model} was asked for the button at {(left + right) // 2},{(top + bottom) // 2} "
            f"of the test picture and {seen}",
            "Check that 'adapter' in the config file fits this model, or run 'localdive setup'.",
        )

    return ask


def _memory(runtime: Runtime) -> Iterator[Check]:
    """Look at what Ollama kept loaded after every model was used."""
    roles = [runtime.config.get("brain", {}), runtime.config.get("eyes") or {}]
    roles.append(resolve_decider(runtime.config))
    ours = [role for role in roles if role.get("model") and role.get("runtime") == "ollama"]
    if not ours:
        return
    root = str(ours[0].get("base_url") or RUNTIME_URLS["ollama"]).rstrip("/").removesuffix("/v1")
    try:
        response = httpx.get(f"{root}/api/ps", timeout=5)
        loaded = {_tag(item["name"]): item for item in response.raise_for_status().json()["models"]}
    except (httpx.HTTPError, ValueError, KeyError):
        return
    names = list(dict.fromkeys(_tag(str(role["model"])) for role in ours))
    gone = [name for name in names if name not in loaded]
    used = [loaded[name] for name in names if name in loaded]
    total = sum(item.get("size", 0) for item in used)
    outside = total - sum(item.get("size_vram", 0) for item in used)
    if gone:
        yield Check(
            "Memory",
            "note",
            f"Ollama did not keep {' and '.join(gone)} loaded next to the other models. "
            "It loads again at every change, which makes each step slow.",
            "Close other programs, or choose a smaller profile with 'localdive setup'.",
        )
    elif total and outside > total * 0.02:
        yield Check(
            "Memory",
            "note",
            f"{outside / total:.0%} of the models is outside the graphics memory, "
            "which makes every answer slow.",
            "Close other programs, or choose a smaller profile with 'localdive setup'.",
        )
    elif used:
        size = f"{total / 1024**3:.1f} GB"
        yield Check("Memory", "ok", f"All models stay loaded together ({size})")


def _tag(name: str) -> str:
    return name if ":" in name else f"{name}:latest"


_MODELS: tuple[tuple[str, Callable[[Runtime], Callable[[], Check]]], ...] = (
    ("Language model", _brain),
    ("Decision model", _decider),
    ("Vision model", _eyes),
)

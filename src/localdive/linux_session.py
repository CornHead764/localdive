"""Find the Linux desktop when the program that started localdive did not pass it on.

Many MCP clients start servers with a short list of variables, without DISPLAY among them.
"""

import os
import subprocess
import sys
from pathlib import Path

NAMES = (
    "DISPLAY",
    "WAYLAND_DISPLAY",
    "XAUTHORITY",
    "XDG_SESSION_TYPE",
    "XDG_CURRENT_DESKTOP",
    "DBUS_SESSION_BUS_ADDRESS",
)
NO_DESKTOP = (
    "localdive cannot find your desktop: DISPLAY and WAYLAND_DISPLAY are not set, and your session "
    "does not name one. Add DISPLAY to the env of localdive in the configuration of your MCP "
    "client. 'echo $DISPLAY' in a terminal prints its value."
)


def use_portal(enabled: bool) -> bool:
    return enabled and sys.platform == "linux" and bool(os.environ.get("WAYLAND_DISPLAY"))


def _session_manager() -> dict[str, str]:
    """The variables the desktop gave to systemd for programs like this one."""
    runtime = os.environ.get("XDG_RUNTIME_DIR") or f"/run/user/{os.getuid()}"
    try:
        shown = subprocess.run(
            ["systemctl", "--user", "show-environment"],
            capture_output=True,
            text=True,
            timeout=5,
            env={**os.environ, "XDG_RUNTIME_DIR": runtime},
        )
    except (OSError, subprocess.TimeoutExpired):
        return {}
    pairs = (line.partition("=") for line in shown.stdout.splitlines())
    return {name: value for name, _, value in pairs if name in NAMES and value}


def adopt_desktop(sockets: Path = Path("/tmp/.X11-unix")) -> bool:
    """Set the missing variables of the desktop session. False when there is no desktop to use."""
    if os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"):
        return True
    found = _session_manager()
    if "DISPLAY" not in found and "WAYLAND_DISPLAY" not in found:
        displays = [path.name[1:] for path in sockets.glob("X*") if path.name[1:].isdigit()]
        if len(displays) != 1:  # with several, the right one would be a guess
            return False
        found["DISPLAY"] = f":{displays[0]}"
    for name, value in found.items():
        os.environ.setdefault(name, value)
    return True

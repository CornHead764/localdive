"""Translate LocalDive input into RemoteDesktop portal events."""

from __future__ import annotations

from localdive.wayland import PortalDesktop

_BUTTONS = {"left": 0x110, "right": 0x111, "middle": 0x112}
_KEYSYMS = {
    "backspace": 0xFF08,
    "tab": 0xFF09,
    "enter": 0xFF0D,
    "pause": 0xFF13,
    "scroll_lock": 0xFF14,
    "esc": 0xFF1B,
    "home": 0xFF50,
    "left": 0xFF51,
    "up": 0xFF52,
    "right": 0xFF53,
    "down": 0xFF54,
    "page_up": 0xFF55,
    "page_down": 0xFF56,
    "end": 0xFF57,
    "print_screen": 0xFF61,
    "insert": 0xFF63,
    "menu": 0xFF67,
    "num_lock": 0xFF7F,
    "shift": 0xFFE1,
    "ctrl": 0xFFE3,
    "caps_lock": 0xFFE5,
    "alt": 0xFFE9,
    "win": 0xFFEB,
    "alt_gr": 0xFE03,
    "delete": 0xFFFF,
    "space": 0x20,
    **{f"f{number}": 0xFFBD + number for number in range(1, 21)},
}


def _keysym(key: str) -> int:
    if len(key) == 1:
        code = ord(key)
        return code if code <= 0xFF else code | 0x01000000
    return _KEYSYMS[key]


class WaylandInput:
    keys = frozenset(_KEYSYMS)

    def __init__(self, desktop: PortalDesktop) -> None:
        self._desktop = desktop
        self._position: tuple[int, int] | None = None

    def position(self) -> tuple[int, int]:
        # Portals send input but do not expose the physical cursor position to clients.
        if self._position is None:
            return self._desktop.ready().origin
        return self._position

    def move_to(self, x: int, y: int) -> None:
        monitor = self._desktop.ready()
        self._desktop.notify("PointerMotionAbsolute", "udd", monitor.node, *monitor.local(x, y))
        self._position = (x, y)

    def mouse_down(self, button: str, clicks: int = 1) -> None:
        self._desktop.notify("PointerButton", "iu", _BUTTONS[button], 1)

    def mouse_up(self, button: str, clicks: int = 1) -> None:
        self._desktop.notify("PointerButton", "iu", _BUTTONS[button], 0)

    def scroll_by(self, dx: int, dy: int) -> None:
        if dx:
            self._desktop.notify("PointerAxisDiscrete", "ui", 1, dx)
        if dy:
            self._desktop.notify("PointerAxisDiscrete", "ui", 0, -dy)

    def key_down(self, key: str) -> None:
        self._desktop.notify("KeyboardKeysym", "iu", _keysym(key), 1)

    def key_up(self, key: str) -> None:
        self._desktop.notify("KeyboardKeysym", "iu", _keysym(key), 0)

    def type_character(self, character: str) -> None:
        self.key_down(character)
        self.key_up(character)

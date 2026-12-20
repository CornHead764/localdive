"""The desktop at one moment, and what is different between two moments."""

from dataclasses import dataclass, replace

from PIL import ImageChops

from localdive.a11y.types import Element, Snapshot
from localdive.interfaces import Shot
from localdive.perception.change import changed_box, difference
from localdive.perception.windows import Window

Box = tuple[int, int, int, int]
Place = tuple[int, int]
#: The focus on one of these means that it is the chosen one.
ENTRIES = {"listitem", "treeitem"}


@dataclass(frozen=True)
class Scene:
    """The window in use with its controls, every window front to back, and a picture.

    moving is the area that changes without anybody doing anything, like a video.
    """

    window: Window | None
    windows: tuple[Window, ...]
    tree: Snapshot
    shot: Shot
    moving: Box | None = None

    @property
    def elements(self) -> tuple[Element, ...]:
        return self.tree.elements

    @property
    def box(self) -> Box | None:
        return self.window.box if self.window else None


def holds(box: Box, place: Place) -> bool:
    x, y, width, height = box
    return x <= place[0] < x + width and y <= place[1] < y + height


def center(box: Box) -> Place:
    return box[0] + box[2] // 2, box[1] + box[3] // 2


def distance(box: Box, place: Place) -> int:
    """How far a place is outside of a box, 0 when it is inside."""
    x, y, width, height = box
    return max(x - place[0], 0, place[0] - x - width) + max(y - place[1], 0, place[1] - y - height)


def desktop_box(shot: Shot) -> Box:
    """The part of the desktop that a picture shows, in the units the mouse uses."""
    x, y, width, height = (round(side / shot.scale) for side in (*shot.origin, *shot.image.size))
    return x, y, width, height


def drag_destination(shot: Shot, start: Place, offset: Place) -> Place:
    """Resolve a relative drag inside the screenshot, in the same units as the pointer."""
    end = (start[0] + offset[0], start[1] + offset[1])
    box = desktop_box(shot)
    if not holds(box, start) or not holds(box, end):
        raise ValueError("The drag must begin and end inside the visible display")
    return end


def control_at(place: Place, elements: tuple[Element, ...]) -> Element | None:
    """The innermost control at a place."""
    there = [element for element in elements if holds(element.box, place)]
    return min(there, key=lambda e: (e.box[2] * e.box[3], -e.id), default=None)


def changed(before: Scene, after: Scene, place: Place | None = None) -> bool:
    """Tell whether the window is different now, or whether a window came, went or got a new title.

    An action at a place outside of the window, such as the taskbar, can change the whole screen.
    """
    if _open_windows(before) != _open_windows(after):
        return True
    trees = before.tree, after.tree
    # A tree with a note is not complete, so a control that is missing there says nothing.
    if not any(tree.note for tree in trees):
        first, second = (_states(tree, before.moving) for tree in trees)
        if first != second:
            return True
    if place is not None and _in_use(place, after) and not _in_use(place, before):
        return True
    outside = before.box is not None and place is not None and not holds(before.box, place)
    pictures = (_without(scene.shot, before.moving) for scene in (before, after))
    return difference(*pictures, None if outside else before.box) > 0


def dirty_box(
    before: Scene, after: Scene, box: Box | None = None, *, padding: int = 32
) -> Box | None:
    """The changed region between two scenes in desktop units, ignoring known moving areas."""
    first = _without(before.shot, before.moving)
    second = _without(after.shot, before.moving)
    return changed_box(first, second, box, padding=padding)


def same_view(before: Scene, after: Scene) -> bool:
    """Whether the window is at the same place and shows the same picture."""
    old, new = before.window, after.window
    if (old and (old.id, old.title, old.box)) != (new and (new.id, new.title, new.box)):
        return False
    return difference(before.shot, after.shot, after.box) == 0


def moving_area(first: Shot, second: Shot, known: Box | None = None) -> Box | None:
    """The area around everything that differs between two pictures, joined with the known one."""
    changes = ImageChops.difference(first.image, second.image).point(lambda v: 255 * (v > 12))
    edges = changes.getbbox()
    if edges is None:
        return known
    x, y = second.origin
    left, top, right, bottom = (
        round((edge + (x, y)[index % 2]) / second.scale) for index, edge in enumerate(edges)
    )
    if known is not None:
        left, top = min(left, known[0]), min(top, known[1])
        right, bottom = max(right, known[0] + known[2]), max(bottom, known[1] + known[3])
    return left, top, right - left, bottom - top


def _in_use(place: Place, scene: Scene) -> bool:
    """Whether the entry of a list at a place has the focus. Some lists show that with a line as
    thin as a caret only."""
    entry = control_at(place, scene.elements)
    return entry is not None and entry.role in ENTRIES and entry.focused


def _open_windows(scene: Scene) -> tuple[object, ...]:
    front = (scene.window.id, scene.window.title) if scene.window else None
    return front, {window.id for window in scene.windows if not window.own}


def _states(tree: Snapshot, moving: Box | None) -> list[tuple[object, ...]]:
    """What the controls show. The focus is left out: every click moves it. So is plain text: the
    picture shows it, and some of it changes on its own, like a clock."""
    return [
        (e.role, e.name, e.value, e.box, e.enabled, e.checked, e.selected, e.expanded)
        for e in tree.elements
        if e.role != "text" and not (moving and holds(moving, e.center))
    ]


def _without(shot: Shot, area: Box | None) -> Shot:
    if area is None:
        return shot
    x, y, width, height = (round(side * shot.scale) for side in area)
    left, top = x - shot.origin[0], y - shot.origin[1]
    image = shot.image.copy()
    image.paste("black", (left, top, left + width, top + height))
    return replace(shot, image=image)

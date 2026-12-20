from copy import deepcopy
from typing import Any


def _schema(
    name: str,
    description: str,
    properties: dict[str, Any],
    required: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": properties,
                "required": required or [],
                "additionalProperties": False,
            },
        },
    }


TOOLS = [
    _schema(
        "click",
        "Click a visible interface element.",
        {
            "target": {"type": "string", "description": "Visible element to click."},
            "button": {"type": "string", "enum": ["left", "right", "middle"], "default": "left"},
            "double": {"type": "boolean", "default": False},
        },
        ["target"],
    ),
    _schema(
        "type_text",
        "Type text, optionally after clicking a target field.",
        {
            "text": {"type": "string"},
            "target": {"type": "string", "description": "Optional field to focus first."},
            "enter": {"type": "boolean", "default": False},
        },
        ["text"],
    ),
    _schema(
        "press_keys",
        "Press a keyboard shortcut.",
        {"keys": {"type": "array", "items": {"type": "string"}, "minItems": 1}},
        ["keys"],
    ),
    _schema(
        "scroll",
        "Scroll at the pointer or a visible target.",
        {
            "direction": {"type": "string", "enum": ["up", "down", "left", "right"]},
            "amount": {"type": "integer", "minimum": 1, "default": 5},
            "target": {"type": "string"},
        },
        ["direction"],
    ),
    _schema(
        "drag",
        "Drag a visible item to another element or move it by a pixel offset. Use a visible "
        "drag handle such as a title bar, slider thumb, selection or resize handle when present.",
        {
            "from_target": {
                "type": "string",
                "description": "Describe the visible draggable surface to grab. For a window, "
                "name its title bar and avoid title-bar buttons.",
            },
            "to_target": {"type": "string", "description": "Visible destination, or use offset."},
            "offset": {
                "type": "array",
                "items": {"type": "integer"},
                "minItems": 2,
                "maxItems": 2,
                "description": "[dx, dy] in screen pixels. Positive is right or down. "
                "Provide either offset or to_target. For example, [-200, 0] moves left by 200.",
            },
        },
        ["from_target"],
    ),
    _schema(
        "open",
        "Open an app, URL or local path.",
        {"what": {"type": "string"}},
        ["what"],
    ),
    _schema(
        "point",
        "Draw a pointer at a visible element without clicking.",
        {
            "target": {"type": "string"},
            "note": {"type": "string", "default": ""},
        },
        ["target"],
    ),
    _schema(
        "wait",
        "Wait before taking another screenshot.",
        {"seconds": {"type": "number", "minimum": 0, "exclusiveMaximum": 60}},
        ["seconds"],
    ),
    _schema(
        "say",
        "Say a short message to the user.",
        {"text": {"type": "string"}},
        ["text"],
    ),
    _schema(
        "ask_user",
        "Ask the user a yes or no question.",
        {"question": {"type": "string"}},
        ["question"],
    ),
    _schema(
        "done",
        "Finish a successful task.",
        {"summary": {"type": "string"}},
        ["summary"],
    ),
    _schema(
        "fail",
        "Finish a task that cannot be completed.",
        {"reason": {"type": "string"}},
        ["reason"],
    ),
]

SHOW_TOOLS = {"point", "wait", "say", "ask_user", "done", "fail"}


def normalize_mode(mode: str) -> str:
    normalized = mode.strip().lower().replace("_", " ")
    if normalized in {"show", "show me"}:
        return "show"
    if normalized == "do":
        return "do"
    raise ValueError("Mode must be 'do' or 'show'")


def tool_schemas(mode: str = "do") -> list[dict[str, Any]]:
    normalized = normalize_mode(mode)
    selected = TOOLS if normalized == "do" else [
        tool for tool in TOOLS if tool["function"]["name"] in SHOW_TOOLS
    ]
    return deepcopy(selected)


def tool_names(mode: str = "do") -> set[str]:
    return {tool["function"]["name"] for tool in tool_schemas(mode)}

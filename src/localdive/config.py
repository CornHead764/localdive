import json
import os
import re
import sys
from collections.abc import Iterable
from copy import deepcopy
from functools import lru_cache
from importlib.resources import files
from pathlib import Path
from typing import Any
from urllib.parse import quote

import tomli_w
from platformdirs import user_config_dir

if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomli as tomllib

ROLES = ("brain", "eyes", "decider", "stt", "tts")
# Enough for a screenshot, or for a plan with a long list of controls. Larger sizes cost memory:
# qwen3.5:4b needs 3.7 GB with 8,192 tokens and 5.6 GB with 32,768.
CONTEXTS = {"brain": 8192, "decider": 8192, "eyes": 4096}

_DEFAULTS: dict[str, Any] = {
    "profile": "balanced",
    # 0: follow the monitor under the cursor; 1..N: pin capture and grounding to that monitor.
    "monitor": 0,
    "wayland_portal": False,
    "max_side": 1280,
    "max_steps": 25,
    "planner": "decision",
    "act_min_confidence": 0.6,
    "cursor_speed": 0.2,
    # Pause when the user moves the mouse during a task, then resume once still.
    "takeover": True,
    "dry_run": False,
    "allow_risky": False,
    # Empty: the language of the system.
    "language": "",
    # Free text of the user that every plan and answer follows.
    "instructions": "",
    "listen": {
        "mode": "always",
        "barge_in": "auto",
        "partial_transcripts": True,
        "partial_interval": 0.6,
    },
    "reply": {"voice": True},
    "hotkeys": {
        "push_to_talk": "ctrl+alt+space",
        "text_box": "ctrl+alt+l",
        "stop": "escape escape",
    },
}


def config_path() -> Path:
    return Path(user_config_dir("localdive")) / "config.toml"


@lru_cache(maxsize=1)
def _profile_data() -> dict[str, Any]:
    resource = files("localdive").joinpath("models.toml")
    with resource.open("rb") as handle:
        return tomllib.load(handle)


def available_profiles() -> dict[str, Any]:
    return {
        name: deepcopy(profile)
        for name, profile in _profile_data().items()
        if name not in {"deciders", "voice"}
    }


def available_deciders() -> dict[str, Any]:
    return deepcopy(_profile_data().get("deciders", {}))


def available_voice_presets() -> dict[str, Any]:
    return deepcopy(_profile_data().get("voice", {}))


def normalize_language(language: object) -> str:
    """Normalize a config language tag such as ``de-DE`` or ``tr_TR.UTF-8`` to its base code."""
    raw = str(language or "").strip()
    if not raw:
        return ""
    cleaned = raw.split(".", 1)[0].split("@", 1)[0].replace("_", "-").casefold()
    if cleaned in {"auto", "multi", "multilingual"}:
        return "auto"
    return cleaned.split("-", 1)[0]


def resolve_voice(config: dict[str, Any]) -> dict[str, str]:
    """Select the sherpa-onnx STT and TTS registry keys for ``language`` and explicit overrides.

    Empty or ``en`` keeps the fast English defaults. Any other language (or ``auto``) switches to
    multilingual models — light for the ``tiny`` profile and accurate for larger profiles — unless
    ``listen.model`` or ``reply.model`` overrides a role explicitly.
    """
    from localdive.voice import models as voice_models

    language = normalize_language(config.get("language"))
    listen = config.get("listen") or {}
    reply = config.get("reply") or {}
    presets = available_voice_presets()
    stt_presets = presets.get("stt", {})
    tts_presets = presets.get("tts", {})

    light_stt = str(
        stt_presets.get("light", {}).get("model", voice_models.DEFAULT_STT_MULTILINGUAL_LIGHT)
    )
    accurate_stt = str(
        stt_presets.get("accurate", {}).get("model", voice_models.DEFAULT_STT_MULTILINGUAL_ACCURATE)
    )
    fallback_stt = str(
        stt_presets.get("accurate", {}).get(
            "fallback", voice_models.DEFAULT_STT_MULTILINGUAL_FALLBACK
        )
    )
    multilingual_tts = str(
        tts_presets.get("multilingual", {}).get("model", voice_models.DEFAULT_TTS_MULTILINGUAL)
    )

    def _accurate_stt_for(lang: str) -> str:
        if lang in {"zh", "yue"}:
            return voice_models.DEFAULT_STT_MULTILINGUAL
        accurate_langs = set(voice_models.get(accurate_stt).languages.split())
        if lang in {"", "auto"} or lang in accurate_langs:
            return accurate_stt
        return fallback_stt

    explicit_stt = str(listen.get("model") or "").strip()
    if explicit_stt == "light":
        stt_key = light_stt
    elif explicit_stt == "accurate":
        stt_key = _accurate_stt_for(language)
    elif explicit_stt:
        stt_key = explicit_stt
    elif language in {"", "en"}:
        stt_key = voice_models.DEFAULT_STT
    elif str(config.get("profile") or "") == "tiny":
        stt_key = light_stt
    else:
        stt_key = _accurate_stt_for(language)

    explicit_tts = str(reply.get("model") or "").strip()
    if explicit_tts == "multilingual":
        tts_key = multilingual_tts
    elif explicit_tts == "light":
        tts_key = voice_models.DEFAULT_TTS_LIGHT
    elif explicit_tts:
        tts_key = explicit_tts
    elif language in {"", "en"}:
        tts_key = voice_models.DEFAULT_TTS
    else:
        tts_langs = set(voice_models.get(multilingual_tts).languages.split())
        tts_key = multilingual_tts if language in tts_langs else voice_models.DEFAULT_TTS

    return {"language": language, "stt": stt_key, "tts": tts_key}


def resolve_decider(config: dict[str, Any]) -> dict[str, Any]:
    """The decider's settings. Without its own it is the brain, so no second model is loaded."""
    selected = config.get("decider") or {}
    brain = config.get("brain", {})
    runtime = str(brain.get("runtime", "ollama"))
    if isinstance(selected, str):
        settings = available_deciders().get(selected, {"model": selected})
        if runtime != "ollama" and selected in available_deciders():
            settings["model"] = model_stem(settings["model"])
        settings["runtime"] = runtime
    else:
        catalog = available_deciders()
        model = selected.get("model")
        entry = catalog.get(model) or next(
            (settings for settings in catalog.values() if settings.get("model") == model), {}
        )
        settings = {**deepcopy(entry), **deepcopy(selected)}
        settings.setdefault("runtime", runtime)
    if settings["runtime"] == runtime:
        if not settings.get("model"):
            settings = {**_connection(brain), "vision": brain.get("vision", True), **settings}
            settings["model"] = brain.get("model")
        else:
            settings = {**_connection(brain), **settings}
    return settings


def _connection(settings: dict[str, Any]) -> dict[str, Any]:
    keys = (
        "base_url",
        "api_key",
        "api_key_env",
        "prefer_ipv4",
        "timeout",
        "load_timeout",
        "context",
    )
    return {key: settings[key] for key in keys if key in settings}


def configured_secrets(config: dict[str, Any]) -> list[str]:
    """Collect literal api_key values and resolved api_key_env values from a configuration."""
    found: set[str] = set()

    def walk(node: Any) -> None:
        if not isinstance(node, dict):
            return
        for key, value in node.items():
            if isinstance(value, dict):
                walk(value)
            elif key == "api_key" and isinstance(value, str) and value.strip():
                found.add(value.strip())
            elif key == "api_key_env" and isinstance(value, str) and value.strip():
                env_val = os.environ.get(value.strip(), "").strip()
                if env_val:
                    found.add(env_val)

    walk(config)
    return sorted(found, key=len, reverse=True)


def _percent_char_regex(ch: str) -> str:
    """Match the UTF-8 percent-encoded bytes of a single character case-insensitively."""
    encoded = quote(ch, safe="")
    parts: list[str] = []
    for i in range(0, len(encoded), 3):
        hex_pair = encoded[i + 1 : i + 3]
        pair = "".join(f"[{c.lower()}{c.upper()}]" if c.isalpha() else c for c in hex_pair)
        parts.append(f"%{pair}")
    return "".join(parts)


def _secret_pattern(secret: str) -> re.Pattern[str]:
    """Compile a whole-token pattern matching raw, JSON-escaped and percent-encoded secret forms."""
    pieces: list[str] = []
    for ch in secret:
        alts = [re.escape(ch)]
        if ch == "/":
            alts.append(re.escape(r"\/"))
        json_escaped = json.dumps(ch)[1:-1]
        if json_escaped != ch and re.escape(json_escaped) not in alts:
            alts.append(re.escape(json_escaped))
        if not (ch.isascii() and ch.isalnum()):
            alts.append(_percent_char_regex(ch))
            if ch == " ":
                alts.append(re.escape("+"))
        pieces.append(alts[0] if len(alts) == 1 else f"(?:{'|'.join(alts)})")
    left = r"(?<!\w)" if (secret[0].isalnum() or secret[0] == "_") else ""
    right = r"(?!\w)" if (secret[-1].isalnum() or secret[-1] == "_") else r"(?:(?<=[^\w])|(?!\w))"
    return re.compile(f"{left}{''.join(pieces)}{right}")


def redact_text(text: str, secrets: Iterable[str]) -> str:
    """Replace whole-token raw, JSON-escaped and percent-encoded secret occurrences with '***'."""
    ordered = sorted(
        {secret.strip() for secret in secrets if isinstance(secret, str) and secret.strip()},
        key=len,
        reverse=True,
    )
    for secret in ordered:
        text = _secret_pattern(secret).sub("***", text)
    return text


def redact_secrets(config: dict[str, Any]) -> dict[str, Any]:
    """Return a copy of a configuration with literal API keys masked for display."""
    redacted: dict[str, Any] = {}
    for key, value in config.items():
        if isinstance(value, dict):
            redacted[key] = redact_secrets(value)
        elif key == "api_key" and isinstance(value, str) and value.strip():
            redacted[key] = "***"
        else:
            redacted[key] = deepcopy(value)
    return redacted


def resolve_model(config: dict[str, Any], role: str) -> dict[str, Any]:
    """Everything needed to call the model of a role: brain, eyes or decider.

    Roles that share a model share its context size too, because a server loads a model again
    when the size changes.
    """
    roles = {"brain": config.get("brain", {}), "decider": resolve_decider(config)}
    roles["eyes"] = config.get("eyes") or roles["brain"]
    sizes = {name: int(roles[name].get("context", CONTEXTS[name])) for name in roles}

    def identity(name: str) -> tuple[Any, ...]:
        settings = roles[name]
        runtime = settings.get("runtime", "ollama")
        return (runtime, settings.get("base_url"), settings.get("model"))

    shared = [sizes[name] for name in roles if identity(name) == identity(role)]
    return {**deepcopy(roles[role]), "context": max(shared)}


def model_stem(tag: str) -> str:
    """The name that stays the same on every runtime: mertkayacs/deixis-4b:q4_k_m is deixis-4b."""
    name, _, variant = tag.lower().rpartition("/")[2].partition(":")
    name = name.removesuffix(".gguf").removesuffix("-gguf")
    quantized = re.match(r"(i?q\d|bf16|f16|fp16|latest|$)", variant)
    return name if quantized else f"{name}-{variant}"


def find_model(tag: str, installed: list[str]) -> str | None:
    """The installed model that is the catalog's tag, whatever the runtime calls it."""
    if tag in installed or f"{tag}:latest" in installed:
        return tag
    stem = model_stem(tag)
    matches = [name for name in installed if model_stem(name).startswith(stem)]
    return min(matches, key=len, default=None)


def profile_config(
    name: str, runtime: str = "ollama", models: list[str] | None = None
) -> dict[str, Any]:
    """The settings of a profile. models are the names installed on a runtime other than Ollama."""
    profiles = available_profiles()
    if name not in profiles:
        choices = ", ".join(sorted(profiles))
        raise ValueError(f"Unknown profile {name}. Choose one of: {choices}")
    profile = profiles[name]
    config = deepcopy(_DEFAULTS)
    config["profile"] = name
    for section in ROLES:
        if section in profile:
            config[section] = profile[section]
            config[section].pop("replaces", None)
    if runtime != "ollama":
        for role in ("brain", "eyes"):
            _move(config[role], runtime, models or [])
        if decider := config.get("decider"):
            if models and not find_model(decider["model"], models):
                del config["decider"]
            else:
                _move(decider, runtime, models or [])
    return config


def _move(settings: dict[str, Any], runtime: str, models: list[str]) -> None:
    """Point a role at another runtime. A server with one model serves every role with it."""
    found = find_model(settings["model"], models)
    if found is None and len(models) == 1:
        found = models[0]
        if "adapter" in settings:
            settings["adapter"] = _adapter_of(found)
    settings["runtime"] = runtime
    settings["model"] = found or model_stem(settings["model"])
    settings.pop("verified", None)


def _adapter_of(model: str) -> str:
    stem = model_stem(model)
    families = {
        "deixis": "deixis",
        "holo": "holo",
        "ui-tars": "uitars",
        "qwen2.5-vl": "qwen2.5-vl",
        "os-atlas-base": "os-atlas",
    }
    return next((adapter for key, adapter in families.items() if key in stem), "generic-json")


def _merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _merge(merged[key], value)
        else:
            merged[key] = deepcopy(value)
    return merged


def load_config(path: Path | None = None) -> dict[str, Any]:
    selected = path or config_path()
    stored: dict[str, Any] = {}
    if selected.exists():
        with selected.open("rb") as handle:
            stored = tomllib.load(handle)
    profile = str(stored.get("profile", _DEFAULTS["profile"]))
    defaults = profile_config(profile)
    return _merge(defaults, _drop_old_defaults(stored, profile))


def _drop_old_defaults(stored: dict[str, Any], profile: str) -> dict[str, Any]:
    """Forget values that an earlier version wrote only because they were its defaults.

    localdive 0.1.0 saved every setting, so a better model in the catalog never reached its users.
    """
    kept = deepcopy(stored)
    catalog = available_profiles()[profile]
    for role in ROLES:
        section = kept.get(role)
        if not isinstance(section, dict):
            continue
        source = catalog.get(role, catalog["brain"])
        old = [*source.get("replaces", [])]
        if role == "decider":
            # The decider was saved as a copy of the brain.
            old += [source["model"], catalog["brain"]["model"]]
        runtime = section.get("runtime", "ollama")
        if section.get("model") in old and runtime == source.get("runtime", "ollama"):
            for key in ("runtime", "model", "engine", "adapter", "voice", "vision", "verified"):
                section.pop(key, None)
    return kept


def _changes(config: dict[str, Any], defaults: dict[str, Any]) -> dict[str, Any]:
    changed: dict[str, Any] = {}
    for key, value in config.items():
        default = defaults.get(key)
        if isinstance(value, dict) and isinstance(default, dict):
            if inner := _changes(value, default):
                changed[key] = inner
        elif value != default:
            changed[key] = value
    return changed


def save_config(config: dict[str, Any], path: Path | None = None) -> Path:
    """Save the profile and what differs from it, so new defaults reach the user later."""
    selected = path or config_path()
    profile = str(config.get("profile", _DEFAULTS["profile"]))
    stored = {"profile": profile, **_changes(config, profile_config(profile))}
    selected.parent.mkdir(parents=True, exist_ok=True)
    temporary = selected.with_suffix(".tmp")
    temporary.write_text(tomli_w.dumps(stored), encoding="utf-8")
    temporary.replace(selected)
    return selected

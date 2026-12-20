# Configuration

localdive reads TOML from the platform-specific user config directory. Print the exact path on your system:

```sh
localdive config path
```

Inspect the effective configuration after profile defaults and your overrides are merged:

```sh
localdive config show
```

If the TOML is invalid or the profile is unknown, `localdive config show` prints the file path and the error on stderr and exits with status 1. The same message appears when `up`, `do`, `run`, `point`, `models pull voice` or `benchmark duplex --real` loads the file. Correct the file or run `localdive setup --yes` to write a new one.

Create or edit the file with:

```sh
localdive config edit
```

The edit command uses `EDITOR`, splitting its value into a command and arguments. If unset, it uses `notepad` on Windows and `vi` elsewhere.

## Example

This example selects the balanced profile and shows its shipped model values. You can keep only the keys you want to override. Missing profile sections and values come from `src/localdive/models.toml` and `src/localdive/config.py`.

```toml
profile = "balanced"
planner = "decision"
act_min_confidence = 0.6
max_side = 1280
max_steps = 25
cursor_speed = 0.2
dry_run = false
allow_risky = false

[listen]
mode = "always"
barge_in = "auto"
partial_transcripts = true
partial_interval = 0.6

[reply]
voice = true

[brain]
runtime = "ollama"
model = "qwen3.5:4b"
vision = true

[eyes]
runtime = "ollama"
model = "mertkayacs/deixis-4b:q4_k_m"
adapter = "deixis"
vision = true

[stt]
engine = "sherpa-onnx"
model = "csukuangfj/sherpa-onnx-moonshine-base-en-int8"

[tts]
engine = "sherpa-onnx"
model = "csukuangfj/kokoro-int8-multi-lang-v1_1"
voice = "af_heart"

[hotkeys]
push_to_talk = "ctrl+alt+space"
text_box = "ctrl+alt+l"
stop = "escape escape"
```

## General keys

| Key | Type and default | Meaning |
|---|---|---|
| `profile` | String, `balanced` | Selects `tiny`, `balanced`, `max` or `hermes` |
| `instructions` | String, `""` | Adds your preferences for language, wording and choices to every plan and answer. |
| `language` | String, `""` | Language code (for example `de`, `tr`, `fr`, `es`, `auto`); sets the overlay interface language (bar, tray and RTL layout) and selects matching multilingual STT and TTS models (empty or `en` keeps English voice defaults) |
| `planner` | String, `decision` | Use the decision loop, or `llm` for the older language-model tool-call loop |
| `planner_vision` | Boolean, inherits `brain.vision` | Send screenshots to the `llm` planner independently of whether conversational replies use the screen |
| `act_min_confidence` | Float, `0.6` | Act at or above this decision probability; ask below it |
| `max_side` | Integer, `1280` | Longest screenshot side sent to a model, in pixels |
| `max_steps` | Integer, `25` | Maximum agent steps for `localdive do`, and for MCP `run_task` when the client omits `max_steps` |
| `cursor_speed` | Float, `0.2` | Seconds the mouse pointer takes to its target. `0` moves it at once |
| `monitor` | Integer, `0` | Display used for screenshots and grounding. `0` follows the display under the cursor; `1` to `N` pins that display |
| `wayland_portal` | Boolean, `false` | On Wayland, opt into the desktop portal for PipeWire capture and keyboard and pointer input. `monitor = 0` uses the first shared display view. When Plasma shares the workspace, display views are numbered by Plasma priority. |
| `takeover` | Boolean, `true` | Pause the task automatically when you move the mouse and resume once still |
| `dry_run` | Boolean, `false` | Plan actions without sending mouse or keyboard input |
| `allow_risky` | Boolean, `false` | Allow actions that would otherwise need confirmation |
| `yolo` | Boolean, unset | Additional risk override used by the CLI and policy |
| `action_log` | String, platform data path | Overrides the JSONL action log location |

Use `allow_risky` for a persistent configuration choice. The CLI sets `yolo` for the current invocation when you pass `--yolo`. Both are false by default. See [safety](safety.md) before enabling either one.

The default action log is `actions.jsonl` below the `localdive` directory in the platformdirs user data directory. It stays on your machine.

## Duplex keys

| Key | Type and default | Meaning |
|---|---|---|
| `listen.mode` | String, `always` | `always`, `push_to_talk` or `off` |
| `listen.barge_in` | String, `auto` | `auto`, `always` or `off` interruption behavior during TTS |
| `listen.partial_transcripts` | Boolean, `true` | Run interim STT while speech is active |
| `listen.partial_interval` | Float, `0.6` | Minimum seconds between interim STT passes |
| `listen.model` | String, voice registry default | Optional STT registry key, or `"light"` / `"accurate"` for multilingual presets |
| `listen.input_device` | Integer or string, system default | Optional PortAudio input device index or name |
| `reply.voice` | Boolean, `true` | Speak replies when the voice extra and cached TTS model are available |
| `reply.model` | String, voice registry default | Optional TTS registry key, or `"light"` / `"multilingual"` |
| `reply.voice_name` | String, model default | Optional TTS speaker name |
| `reply.output_device` | Integer, system default | Optional PortAudio output device index |

The CLI flags `localdive up --listen`, `--voice` and `--no-voice` override these values for one process. `--no-voice` disables both speech output and microphone input unless `--listen` is given; text replies remain enabled. See [duplex sessions](duplex.md) for interruption, echo handling and the event contract.

## Decider keys

Each profile can have a `[<profile>.decider]` table. Without an override, the decider uses that profile's brain model, so no extra download is needed. This example selects the trained Deem-4B model and its built-in calibration for the balanced profile:

```toml
[balanced.decider]
runtime = "ollama"
model = "mertkayacs/deem-4b"
calibration = "builtin:deem-4b"
```

| Key | Type and default | Meaning |
|---|---|---|
| `<profile>.decider.runtime` | String, `ollama` in shipped profiles | Decision runtime: `ollama` or `openai` |
| `<profile>.decider.model` | String, profile brain model | Model that scores the labeled action options |
| `<profile>.decider.calibration` | String, unset | Optional calibration JSON path or `builtin:deem-4b` |
| `<profile>.decider.base_url` | String, runtime default | Optional decision endpoint override |
| `<profile>.decider.api_key_env` | String, unset | Environment variable name holding the Bearer token (inherited from `brain` when sharing the runtime; a literal `api_key` takes precedence over `api_key_env`) |
| `<profile>.decider.prefer_ipv4` | Boolean, `false` | Bind outbound HTTP sockets to IPv4 (`0.0.0.0`, inherited from `brain` when sharing the runtime) |

Ollama 0.12.11 or newer is required because the decider reads first-token logprobs. Scores are calibrated only when a fitted temperature is applied. See [models](models.md) for Deem-4B's fitting data and calibration scope.

## Brain keys

The `brain` section configures the language client. With the default decision planner, it writes answers, generated text to type and spoken status lines. With `planner = "llm"`, it also runs the older tool-call loop.

| Key | Type and default | Meaning |
|---|---|---|
| `brain.runtime` | String, `ollama` | Runtime name used to select a loopback endpoint |
| `brain.model` | String, profile value | Model identifier supplied to the server |
| `brain.vision` | Boolean, profile value | Whether screenshot image parts are sent to the language client |
| `brain.base_url` | String, runtime default | OpenAI-compatible `/v1` base URL override |
| `brain.api_key` | String, unset | Optional literal Bearer token (takes precedence over `api_key_env`; masked in `config show`, provider errors and `localdive logs`) |
| `brain.api_key_env` | String, unset | Environment variable name holding the Bearer token (preferred over storing `api_key` in TOML; also masked in provider errors and `localdive logs`) |
| `brain.prefer_ipv4` | Boolean, `false` | Bind outbound HTTP sockets to IPv4 (`0.0.0.0`) to avoid IPv6 connect-timeout stalls on dual-stack hosts with unreachable AAAA records |
| `brain.timeout` | Float, `60.0` | Request timeout in seconds |

Known runtime names are `ollama`, `lmstudio`, `llama.cpp`, `mlx-vlm` and `vllm`. A custom runtime requires `base_url`.

## Eyes keys

| Key | Type and default | Meaning |
|---|---|---|
| `eyes.runtime` | String, `ollama` | Runtime used by the grounding model |
| `eyes.model` | String, profile value | Grounding model identifier |
| `eyes.adapter` | String, `deixis` in shipped profiles | Output parser: `deixis`, `holo`, `uitars`, `qwen2.5-vl`, `os-atlas` (OS-Atlas-Base) or `generic-json` |
| `eyes.vision` | Boolean, `true` in shipped profiles | Enables image input for the eyes |
| `eyes.base_url` | String, runtime default | OpenAI-compatible `/v1` base URL override |
| `eyes.api_key` | String, unset | Optional literal Bearer token (takes precedence over `api_key_env`) |
| `eyes.api_key_env` | String, unset | Environment variable name holding the Bearer token |
| `eyes.prefer_ipv4` | Boolean, `false` | Bind outbound HTTP sockets to IPv4 (`0.0.0.0`) |
| `eyes.timeout` | Float, `60.0` | Request timeout in seconds |
| `eyes.advisor.mode` | String, unset (`fallback` or `parallel`) | Optional second grounding model (`[eyes.advisor]`) that rescues misses (`fallback`) or cross-checks in parallel with visual A/B arbitration (`parallel`); omits `model` to reuse `[brain]` |
| `eyes.advisor.agree_px` | Float, `64.0` | Pixel radius within which primary and advisor clicks count as consensus in `parallel` mode |

See [models](models.md) for a custom server example. The runtime API can also reuse the brain with `generic-json` when it receives an empty eyes mapping directly.

## Profile verification metadata

The `verified` key appears inside `brain`, `eyes`, `stt` and `tts` in shipped profiles. It is a boolean source-verification marker from `models.toml`. Each section also preserves this value in the effective configuration. It does not change runtime behavior.

## Voice keys

| Key | Type and default | Meaning |
|---|---|---|
| `stt.engine` | String, `sherpa-onnx` | Speech recognition engine |
| `stt.model` | String, profile value | STT model tag |
| `tts.engine` | String, `sherpa-onnx` | Speech synthesis engine |
| `tts.model` | String, profile value | TTS model tag |
| `tts.voice` | String, profile value | Speaker or voice name |

See [voice](voice.md) for registry behavior and [models](models.md) for every profile tag.

## Hotkey keys

| Key | Shipped value | Meaning |
|---|---|---|
| `hotkeys.push_to_talk` | `ctrl+alt+space` | Talk key in push-to-talk mode; mute control in always-listening mode |
| `hotkeys.text_box` | `ctrl+alt+l` | Open the overlay text box |
| `hotkeys.stop` | `escape escape` | Stop with a double Escape press |

On macOS, the voice session names the push-to-talk chord `ctrl+option+space`. The listener treats Option as Alt. Stop uses a 600 ms double-tap window.

Hotkey modifiers are `ctrl`, `alt`, `shift` and `cmd`. Common aliases such as `control`, `option`, `command`, `win`, `return` and `escape` are normalized by the listener.

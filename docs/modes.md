# Do and Show me

localdive has two agent modes. Choose Do for automation and Show me for guidance.

## Do mode

Do mode captures the screen and reads the OS accessibility tree. UI Automation supplies elements on Windows, AX on macOS and AT-SPI on Linux. Their names, roles, values and boxes become labeled action options. The decision model scores those options in one forward pass, and localdive reads each option's probability from the first answer token.

At or above `act_min_confidence`, localdive applies the safety policy and performs the chosen action. Below that threshold, it asks you before acting. Accessible element boxes supply target coordinates. Deixis locates a target from the screenshot when the accessibility tree has nothing usable. After an action, localdive checks for a screen change before the next decision.

A language model writes answers, unquoted text to type and spoken status lines. It does not choose actions in the default decision loop. The loop stops on `done`, `fail`, the step limit, a stop event or three consecutive failures.

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

Do mode can choose these actions:

| Tool | Purpose |
|---|---|
| `click` | Left, right or middle click, with an optional double click |
| `type_text` | Type into the focused field or a target, optionally pressing Enter |
| `press_keys` | Press a key combination |
| `scroll` | Scroll up, down, left or right |
| `drag` | Drag one described element to another |
| `open` | Open an app, HTTP(S) URL, mailto URL or local path |
| `point` | Draw a pointer without clicking |
| `wait` | Wait before the next screenshot |
| `say` | Speak a short message |
| `ask_user` | Ask a yes or no question |
| `done` | Finish with a summary |
| `fail` | Stop with a reason |

The default limit is 25 steps. Change `max_steps` in the [configuration](configuration.md).

## Route a request with `run`

`localdive run` makes one decision before starting work. The router chooses `act`, `show`, `answer` or `ask`, then localdive follows that route:

| Route | Result |
|---|---|
| `act` | Carry out the request in Do mode |
| `show` | Point and explain in Show me mode |
| `answer` | Use a language model to write a direct reply |
| `ask` | Ask for the missing information before continuing |

```sh
localdive run "Show me where to change the wallpaper"
localdive run "What can I do from this screen?"
```

## Confidence gate and questions

Every decision includes a probability for the chosen option. The default `act_min_confidence` is `0.6`. At or above that value, localdive continues to the safety policy and acts. Below it, localdive asks a short question, such as `Which Save button should I use?`, and waits for your reply. The proposed action sends no pointer or keyboard input before that reply.

A probability is a calibrated confidence only when the decider applies a fitted temperature. See [models](models.md) for Deem-4B's built-in calibration and its fitting data.

## Show me mode

Show me removes every input action from the decision options. It can point, speak, wait, ask a question, finish or fail. It cannot click, type, scroll, drag or open apps.

```sh
localdive do "Show me where to change the wallpaper" --show
```

The pointer layer draws a ring or highlight box and a short note. Voice output can explain the next step. You stay in control of the mouse and keyboard.

## Point once

Use the direct command when you need one visual pointer. `point` makes one Deixis call and draws the returned target without running the decision loop:

```sh
localdive point "the Save button"
localdive point "the Export menu" --profile balanced
```

The overlay must be running and able to draw on the target monitor.

## Preview and override flags

| Flag | Commands | Effect |
|---|---|---|
| `--show` | `do` | Use Show me mode |
| `--max-steps N` | `do`, `run` | Override `max_steps` for this task only (1 to 200) |
| `--dry-run` | `do`, `point` | Plan and draw actions without sending input |
| `--yolo` | `do`, `point` | Skip risky-action confirmation for this invocation |
| `--profile NAME` | `do`, `point` | Use `tiny`, `balanced`, `max` or `hermes` instead of the saved configuration |
| `--planner decision\|llm` | `do` | Use the decision loop or the older language-model tool-call loop |

The default is `--planner decision`. The older loop remains available for existing setups:

```sh
localdive do "Click the Save button" --planner llm
```

In the LLM planner, each typing attempt ends the current action batch. localdive
captures a fresh screenshot and replans the remaining actions before continuing.
This also applies after a typing error, since some text may already have reached
the field.

To use this planner for desktop tasks from the voice overlay, set `planner = "llm"`
and `planner_vision = true` at the top of your configuration with a vision-capable brain.
The latter sends screenshots during planning. Describe a goal in your own words. The
planner can drag a visible title bar or another handle by a requested offset.

Examples:

```sh
localdive do "Click the Save button" --dry-run
localdive do "Open the report" --profile tiny
localdive do "Submit the form" --yolo
```

`--yolo` removes a safety boundary. Use it only when you accept every action the agent may take. The MCP server has a separate `--allow-risky` flag described in [safety](safety.md).

## Start the desktop interface

```sh
localdive up
```

The desktop interface combines the overlay, voice input and hotkeys. The bar shows status and transcripts, accepts typed tasks, switches modes and provides a Stop button. The pointer layer is hidden from captures where the OS supports exclusion, or hidden for the capture frame on Linux.

## Stop a task

Press Escape twice within 600 ms, use the Stop button, press Ctrl+C or say "stop" during a voice session. The actuator checks the stop flag before every low-level input event.

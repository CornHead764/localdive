# localdive for Hermes Agent

This package gives Hermes Agent the localdive tools: see the screen, find an element, click, type, press keys,
scroll, open apps, point, speak and listen. It starts `localdive mcp` on your machine and contains no code of its
own. The models run where you configured them, by default on the same machine. Windows, macOS and Linux.

- Product: https://localdive.info
- Source: https://github.com/EschatiaLabs/localdive
- License: Apache-2.0

## Requirements

- Hermes Agent 1.0.0 or newer.
- The `localdive` command on the same machine, set up and checked:

  ```sh
  uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
  localdive setup --yes
  localdive doctor
  ```

## Install

From a clone of the localdive repository:

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

An older copy of this plugin registered its own Python tools and needed a `localdive` package from PyPI, which does
not exist. Delete `~/.hermes/plugins/localdive` before you copy the new one.

## Tools

Hermes lists every tool as `mcp__localdive__NAME`:

| Name | What it does |
|---|---|
| `status` | Version, profile, stop, overlay and voice state |
| `screenshot` | Picture of the screen |
| `locate` | Find an element without clicking |
| `click` | Click a described target, or x and y |
| `type_text` | Type text, optionally into a target and with Enter |
| `press_keys` | Press a key or a combination |
| `scroll` | Scroll at the pointer or a target |
| `open` | Open an app, a URL or a file |
| `point` | Draw a ring or box with a note, without clicking |
| `say`, `listen` | Speak, or record and transcribe. They need `localdive models pull voice` |
| `run_task` | Hand over a whole goal |

## Questions before risky actions

Before an action that may send, buy, delete or install something, localdive asks you through Hermes. You answer in
the Hermes window or chat. When nobody can answer, for example in a cron job, the action is not done and the result
says so.

## When something does not work

- No localdive tools in Hermes: run `localdive --version` in the terminal that starts Hermes. If the command is not
  found, run `uv tool update-shell` and open a new terminal.
- Hermes keeps the server in its background gateway. After an update of localdive, run `hermes gateway restart`.
- Linux, "cannot find your desktop": Hermes does not pass `DISPLAY` on. localdive asks your session for it and tells
  you when that fails. Then add `DISPLAY=:0`, with the value that `echo $DISPLAY` prints, to `~/.hermes/.env`, and
  `"env": {"DISPLAY": "${DISPLAY}"}` to the server in `mcp.json`.
- Every other failure carries a reason and a fix in the tool result. `localdive doctor` checks the rest.

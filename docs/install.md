# Install localdive

localdive supports Windows, macOS and Linux. Python 3.11 or newer is required. The default profiles also need [Ollama](https://ollama.com) running on the same machine.

## Install

### Any OS with npm

The easiest start on any OS. It needs Node.js 18 or newer and either uv or pipx on `PATH`.

```sh
npx localdive
npm install -g localdive
```

### macOS and Linux

```sh
brew install eschatialabs/tap/localdive
```

### Windows

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

### Any OS with uv

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

### Any OS with pipx

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

The npm launcher runs the pinned GitHub release wheel with the `all` extra.

The `all` extra includes the PySide6 overlay, sherpa-onnx voice support, sounddevice and the platform frameworks. The base package includes the CLI, MCP server, local runtime clients, screen capture, actions and agent loop.

## Uninstall

If you installed localdive with uv, remove the tool with:

```sh
uv tool uninstall localdive
```

Uninstalling the tool may leave your local files behind. If you want to remove them too, check the user config directory for `config.toml`, the user data directory for `actions.jsonl` (the default action log), and the platformdirs cache under `localdive/models` for downloaded voice models. Run `localdive config path` **before uninstalling** to find the exact config location on your system. See [Local files](architecture.md#local-files) for what each directory contains. Delete only the files you no longer need.

## Set up models

Start Ollama. Then let localdive look at your computer and choose a profile:

```sh
localdive setup
```

This changes nothing. It prints the profile that fits your memory and the models that are missing. The next command downloads them, saves the profile and checks every part of localdive:

```sh
localdive setup --yes
```

An interrupted download goes on where it stopped when you run the command again. Your hotkeys and other settings are kept. The speech models are separate, because you can also type:

```sh
localdive models pull voice
```

You can choose another profile yourself:

```sh
localdive models list
localdive models pull balanced
```

Start localdive once. It stays running in the background and keeps listening. Mute it any time. Enable start at login if you want it ready after a restart:

```sh
localdive up
localdive autostart enable
```

## macOS permissions

macOS gives permissions to the app that starts localdive: Terminal or iTerm when you type the command, your agent or MCP client when it starts the server. `localdive doctor` names that app. Each app needs its own permissions, so a green doctor in Terminal does not cover an MCP client.

1. **System Settings > Privacy & Security > Screen & System Audio Recording** lets localdive see the screen. macOS 13 and older call it **Screen Recording**.
2. **System Settings > Privacy & Security > Accessibility** lets localdive control the pointer, keyboard and global hotkeys.
3. **System Settings > Privacy & Security > Microphone** lets localdive record spoken requests. You can skip this permission for text-only use.

Quit and reopen that app after a change. Then run `localdive doctor`, and `localdive doctor --voice` for the microphone.

## Windows permissions and elevated apps

Use a standard PowerShell window for ordinary work. Windows blocks input to an elevated app from a process with standard permissions. If the target app runs as administrator, start localdive from an elevated PowerShell window too.

`localdive doctor` shows a `Windows input` note when localdive runs with standard permissions. Run it elevated only when the target app needs it.

## Linux display sessions

X11 is fully supported. Make sure `DISPLAY` is set and run localdive inside the graphical session.

On KDE Plasma or GNOME Wayland, install the GStreamer command-line tools, base video plugins and
PipeWire source plugin. Run `localdive config edit` and add `wayland_portal = true` at the top of the
file, before any `[section]`. Start with `localdive doctor --quick`. Your desktop asks you to share
a screen and grant keyboard and pointer access. LocalDive uses that grant until the process ends
or you stop sharing. Then try a task in a disposable window with `localdive do`.

This experimental backend uses visual grounding. LocalDive's window list, pointer takeover and
desktop-wide shortcuts have limited support on Wayland. Stop a task from the overlay or with
Ctrl+C in the terminal where you started it. X11 remains the default. See
[Wayland troubleshooting](troubleshooting.md#check-a-native-wayland-session-from-a-source-checkout)
for the standalone portal check.

On a headless machine, the doctor reports `No display detected`. Install and configure a desktop session before using screen or input tools.

## Next steps

- Try `localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"`.
- Read [models](models.md) to select hardware-appropriate tags.
- Review [safety](safety.md) before allowing autonomous actions.
- Use [troubleshooting](troubleshooting.md) when the doctor reports `FIX`.

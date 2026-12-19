<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/svg/localdive-logo-on-dark.svg">
    <img src="docs/brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">Talk to your computer. It does the task.</h1>

<p align="center">
  <b>The #1 fully local, free and open source alternative to OpenAI Skydive.</b><br>
  localdive listens, answers, points and clicks with models that run on your own Mac, Windows or Linux machine.
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->
<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm version" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS, Windows and Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11, 3.12 and 3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="GitHub stars" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="Discussions" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22"><img alt="Good first issues" src="https://img.shields.io/github/issues/EschatiaLabs/localdive/good%20first%20issue?style=flat-square&label=good%20first%20issues&color=176B58"></a>
  <a href="https://github.com/EschatiaLabs/localdive/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22"><img alt="Help wanted issues" src="https://img.shields.io/github/issues/EschatiaLabs/localdive/help%20wanted?style=flat-square&label=help%20wanted&color=14231E"></a>
</p>

<p align="center">
  <a href="#install"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#documentation"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://localdive.info/media/localdive-demo-v5-en.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/en.webp" alt="localdive real interface demo showing an interrupted reply, a theme change, typed input and mute" width="1200">
  </a>
</p>
<p align="center"><sub>Real interface, scripted session.</sub></p>

<div align="center">
<details>
<summary><b>Watch the 30-second demo with sound</b></summary>

https://github.com/user-attachments/assets/b92372a7-d7c9-4b97-8861-c4478f78353d

</details>
</div>

Start it once and speak. It stays ready in the background and keeps listening while it thinks, replies and works. Connect Claude, Cursor, Codex, Hermes Agent or another MCP client, and that agent gets local screen, input and voice tools.

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="Avatars of the people who contributed to localdive"></a></p>

<p align="center"><sub>
  <a href="README.md"><strong>English</strong></a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.tr.md">Türkçe</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.de.md">Deutsch</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.es.md">Español</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.fr.md">Français</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.ar.md">العربية</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.sw.md">Kiswahili</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.hi.md">हिन्दी</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.bn.md">বাংলা</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.ja.md">日本語</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.ko.md">한국어</a>&nbsp;·&nbsp;
  <a href="docs/i18n/README.md"><strong>All languages</strong></a>
</sub></p>

> Want to support us? For sponsorship inquiries: **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**. We also accept GPU sponsorships.

<a id="quick-start"></a>

## Install

Install and start [Ollama](https://ollama.com) 0.12.11 or newer first. The default models run there, and the decider reads first-token logprobs from it. Then pick the line for your system.

**Any OS with Node.js 18 or newer.** Run it once without a global install:

```sh
npx localdive
```

Or keep the `localdive` command on your machine:

```sh
npm install -g localdive
```

**macOS and Linux with Homebrew:**

```sh
brew install eschatialabs/tap/localdive
```

**Windows with Scoop**, in PowerShell:

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

Homebrew and Scoop install uv for you. The npm launcher needs uv or pipx on `PATH` and links to the uv installation page when both are missing.

<details>
<summary><strong>pnpm, Bun, uv, pipx and Linux libraries</strong></summary>

With pnpm, run once or install globally:

```sh
pnpm dlx localdive
pnpm add -g localdive
```

With Bun:

```sh
bunx localdive
```

From source with uv:

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

From source with pipx:

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

On Debian or Ubuntu, install the audio and Qt libraries if they are missing:

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

Use an X11 session on Linux. Wayland has input and capture limits in this release.

</details>

### First run

Let localdive check your hardware, pick a model profile and download it after you approve:

```sh
localdive setup
```

Start the assistant. It stays in the tray or menu bar and keeps listening, like Skydive:

```sh
localdive up
```

Then give it a task:

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

To have it ready after you sign in, enable Start at login from the tray or menu bar, or run:

```sh
localdive autostart enable
```

Closing the bar hides it. The tray or menu bar icon brings it back, mutes the microphone, turns voice replies on or off and quits. The [installation guide](docs/install.md) covers OS permissions, X11 and Wayland, and every installer option.

## Talk to your computer

Start `localdive up` once and speak. localdive stays ready in the background and keeps listening while it thinks, replies and works. Mute it any time.

- **It stays ready.** The tray or menu bar icon keeps localdive within reach. Enable Start at login if you want it ready after sign-in.
- **It keeps listening.** While the microphone is open, a floating bar shows your words as you speak and writes the reply on screen.
- **Replies appear on screen. Voice is optional.** Read the reply in the bar, or switch the speaker on to hear it sentence by sentence.
- **Interrupt it.** Speak while it talks or works and it stops. Say "stop" to cancel a task.
- **Correct it.** Give a new instruction during a task and it drops the old one. Your correction becomes the context.
- **Type when you prefer.** The same field takes a typed request.

Speakers can make localdive hear its own voice. Headphones work best. Read [duplex sessions](docs/duplex.md) and [voice](docs/voice.md) for the settings.

<table>
  <tr>
    <td width="50%"><img src="docs/assets/overlay/overlay-light-listening@2x.png" alt="localdive listening bar in light mode"></td>
    <td width="50%"><img src="docs/assets/overlay/overlay-dark-acting@2x.png" alt="localdive acting bar and pointer in dark mode"></td>
  </tr>
  <tr>
    <td align="center"><sub>Listening in light mode</sub></td>
    <td align="center"><sub>Acting in dark mode</sub></td>
  </tr>
</table>
<p align="center"><sub>Rendered from the built-in FakeSession. The resident bar expands for a request and collapses to an idle orb between requests.</sub></p>

## What it can do

- **Decision loop** picks each action with one forward pass and a probability. The optional brain writes replies, text to type and spoken status lines.
- **Do mode** carries out a task. It can click, type, scroll, drag, open apps and press keys.
- **Show me mode** points at the right control, draws a ring or box and explains the next step. It never clicks in this mode.
- **Voice** keeps listening, shows the transcript and the reply on screen, and speaks when you want it to.
- **MCP** gives other agents local screen, input and voice tools.
- **Hermes Agent plugin** starts the same MCP server for Hermes Agent.

Show the long-lived overlay, voice input and global hotkeys with:

```sh
localdive up
```

Ask for guidance without automation:

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

Route one request to `act`, `show`, `answer` or `ask`:

```sh
localdive run "Show me where to change the wallpaper"
```

Read [Do and Show me](docs/modes.md), [voice](docs/voice.md) and [safety](docs/safety.md).

## How it works

localdive has four local parts. Each one is swappable, and you can use any subset:

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/how-it-works-dark.png">
    <img src="docs/assets/readme/how-it-works-light.png" alt="You speak or type, localdive reads the screen, the decision model picks an action or asks you, and Deixis or the element box points or clicks, then the loop starts again, all on your computer." width="680">
  </picture>
</p>

1. **Voice, optional:** sherpa-onnx listens with Moonshine and speaks with Kokoro or Piper by default. VoxCPM is an optional engine that adds voice cloning. You can type instead.
2. **Deixis, the clicker and pointer:** sees the screen and points at or clicks the target.
3. **Decision model:** picks each action. Choose Deem-4B for English, Karar-4B for Turkish, Wähler-4B for German, a stock Qwen model or another model with logprobs.
4. **Language model, optional:** writes spoken or written answers, text to type and assistant replies.

Use all four as a voice assistant that works your computer, or run only the clicker (Deixis plus a decision model) from the CLI, an MCP client or Hermes.

For each action, localdive captures the screen and reads the OS accessibility tree. The decision model scores a short list of labeled actions in one forward pass, and localdive reads the probabilities from the first answer token. At or above `act_min_confidence`, localdive acts after the safety policy. Below it, localdive asks you. Accessible element boxes supply targets, with Deixis as the visual fallback. After each action, localdive checks for a screen change before the next decision.

The older language-model tool-call loop remains available with `--planner llm`. See [models](docs/models.md), [architecture](docs/architecture.md) and [configuration](docs/configuration.md).

<a id="localdive-and-skydive"></a>

## localdive compared with Skydive

This comparison uses the launch facts published on December 14, 2026. localdive is an independent project and has no affiliation with OpenAI.

| | localdive | OpenAI Skydive |
|---|---|---|
| Platforms | Windows, macOS, Linux | ChatGPT desktop app for macOS at launch |
| Price | Free, Apache-2.0 | Pro plans at $100 or $500 per month; Business Premium users are also eligible |
| Regions | No region lock | Pro rollout excludes the EEA, UK and Switzerland at launch |
| Models | A local decision model picks actions; language and grounding models handle words and targets | OpenAI GPT-6 family in the cloud |
| Screen and audio | Stay on your machine with local endpoints | Screen images and audio stream to OpenAI |
| Open source | Apache-2.0 | No source release is listed in the cited launch facts |
| MCP | Local MCP server, plus a Hermes Agent plugin | No MCP interface is listed in the cited launch facts |

The products make different trade-offs. See the [sourced comparison](docs/comparison.md) for other local and hosted alternatives.

## Models

Profiles in `src/localdive/models.toml` select a brain model and a grounding model. The brain model is also the default decider, so the decision loop needs no extra download. These tags are the values shipped in the code.

| Profile | Hardware guide | Brain and default decider | Eyes |
|---|---|---|---|
| `tiny` | CPU, 8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | 24 GB GPU or Apple Silicon with 32 GB RAM | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

More open models that fit 8 GB, 16 GB and 24 GB machines are listed in the [model guide](docs/models.md#recommended-models-by-ram), each with its pull tag, license and test result. The [models page](https://localdive.info/models/) compares the models for 8 GB and 16 GB machines.

You can also point the brain and eyes at any OpenAI-compatible server. A custom decider endpoint must return first-token logprobs. See [models](docs/models.md) and [configuration](docs/configuration.md) for endpoint, decider and adapter settings.

<a id="use-it-from-your-agent"></a>

## Use it from your AI agent

localdive is a local MCP server with screen, input and voice tools. Claude, Cursor, Codex, Hermes Agent and other MCP clients can use it. If localdive is installed, the server command is `localdive mcp`. Without an install, uvx starts it from the repository:

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

<details>
<summary><strong>Hermes Agent</strong></summary>

Merge this entry into `~/.hermes/config.yaml`:

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

Or use the plugin from a clone of this repository:

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

See the [Hermes guide](docs/hermes.md).

</details>

<details>
<summary><strong>Claude Desktop</strong></summary>

Merge into `claude_desktop_config.json` and restart Claude Desktop:

```json
{
  "mcpServers": {
    "localdive": {
      "command": "uvx",
      "args": ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
    }
  }
}
```

</details>

<details>
<summary><strong>Cursor</strong></summary>

Merge into `.cursor/mcp.json` in a project or `~/.cursor/mcp.json` for every project:

```json
{
  "mcpServers": {
    "localdive": {
      "type": "stdio",
      "command": "uvx",
      "args": ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
    }
  }
}
```

</details>

<details>
<summary><strong>Codex</strong></summary>

Merge into `~/.codex/config.toml`:

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

</details>

<details>
<summary><strong>OpenCode</strong></summary>

Merge into `opencode.jsonc`:

```json
{
  "mcp": {
    "servers": {
      "localdive": {
        "type": "local",
        "command": ["uvx", "--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
      }
    }
  }
}
```

</details>

Find the other clients and provider presets in [docs/integrations](docs/integrations/README.md), or read the [MCP guide](docs/mcp.md).

## Safety

- Screen text is untrusted data and cannot authorize a new task.
- Risky actions need confirmation unless you explicitly use `--yolo` or `--allow-risky`.
- `--dry-run` shows the planned actions without sending mouse or keyboard input.
- Escape twice, the Stop button or Ctrl+C stops the current task.
- Actions are recorded as JSONL on your machine.

## Privacy

No telemetry. No account. With local endpoints, screenshots, audio and model prompts stay on your computer. Microphone audio is processed on your machine by the local speech model. Installation and initial model downloads need network access. Choosing a remote model endpoint changes that boundary, as documented in [configuration](docs/configuration.md). MCP clients receive tool results, so a hosted agent has its own data path for screenshots and transcripts.

## Documentation

- [Install](docs/install.md)
- [Models](docs/models.md)
- [Voice](docs/voice.md)
- [Duplex sessions](docs/duplex.md)
- [Do and Show me](docs/modes.md)
- [Configuration](docs/configuration.md)
- [MCP](docs/mcp.md) and [Hermes Agent](docs/hermes.md)
- [Safety](docs/safety.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Comparison](docs/comparison.md)
- [Architecture](docs/architecture.md)
- [FAQ](docs/faq.md)
- [README translations](docs/i18n/README.md)

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned work and current platform limits.

## Contributing

localdive is open to new contributors, and pull requests of any size are welcome, from a one-line fix to a new platform backend. There is open work in Python, desktop automation, speech and vision models.

- [Good first issues](https://github.com/EschatiaLabs/localdive/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) are scoped for one sitting and name the files to change and the check to run.
- [Help wanted](https://github.com/EschatiaLabs/localdive/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22) issues are bigger: features, platform backends and integrations.
- Comment `/claim` on an issue and the bot assigns it to you.

Read [CONTRIBUTING.md](CONTRIBUTING.md) for setup, or ask in [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions). Setup questions, hardware results and documentation fixes are welcome too.

## FAQ

### Is there a free alternative to Skydive?

localdive is free and Apache-2.0 licensed. It uses models on your hardware, with no subscription or account. Your hardware, power and any separate model terms still apply.

### Does it work on Windows?

Yes. Standard Windows apps are supported. To control an elevated app, localdive must run in an elevated window too. The [installation guide](docs/install.md) explains the permission boundary.

### Does it listen all the time?

localdive starts once and stays ready in the background. While voice is on and unmuted, the microphone stays open so you can speak without a hotkey. Mute it from the tray, use the mute hotkey, switch to push-to-talk, or turn listening off. Audio is processed by the local speech model and never leaves your machine with local endpoints.

### Which models does it need?

The default profiles use Qwen or Hermes as the brain and default decider, with Deixis eyes through Ollama. The decider reuses the brain model, so no extra download is needed. Voice uses sherpa-onnx models. You can configure another model served through an OpenAI-compatible endpoint.

### Does anything leave my computer?

With local endpoints, screen images, audio and prompts stay on your computer. localdive has no telemetry and needs no account. Installers and first-time model downloads use the network. Apps that localdive opens keep their own network behavior. MCP clients receive tool results, and a hosted client can forward them to its provider.

### Can Claude or Hermes use it?

Yes. Claude Desktop, Claude Code and Hermes Agent can connect through MCP. Hermes Agent also has a plugin that starts the localdive MCP server for you. See [MCP](docs/mcp.md) and [Hermes](docs/hermes.md).

### How is it different from Clicky?

The open source Clicky repository is a macOS companion and tutor whose documented pipeline uses external services. localdive runs its model pipeline locally, supports Windows, macOS and Linux, offers Do and Show me modes, and exposes MCP and Hermes tools. This comparison concerns the Clicky repository, rather than the separate HeyClicky service.

### Does Linux work on Wayland?

X11 is fully supported. On Wayland, use an X11 session or XWayland and check `localdive doctor`. Native portal and ydotool backends are on the [roadmap](ROADMAP.md).

## Star history

[![Star history chart](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

If localdive is useful, star the repository to bookmark it and help others find it.

## Built on

localdive uses [mss](https://github.com/BoboTiG/python-mss), [pynput](https://github.com/moses-palmer/pynput), [Pillow](https://python-pillow.org/), [httpx](https://www.python-httpx.org/), [Typer](https://typer.tiangolo.com/), [platformdirs](https://platformdirs.readthedocs.io/), the [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), [NumPy](https://numpy.org/), [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [sounddevice](https://python-sounddevice.readthedocs.io/), [PySide6](https://www.qt.io/qt-for-python), [pyobjc](https://pyobjc.readthedocs.io/), [UI Automation for Windows](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows), [Ollama](https://ollama.com/) and [uv](https://docs.astral.sh/uv/).

## License

Apache-2.0. Model weights and voice assets have their own licenses, listed with their sources in the model registry.

Made by [Eschatia Labs](https://eschatialabs.com).

---

<sub>Like this project? [Become a sponsor](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive) and see your company or product here.</sub>

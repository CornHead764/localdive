<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">和电脑说话。它会完成任务。</h1>

<p align="center">
  <b>排名第一的完全本地、免费开源 OpenAI Skydive 替代方案。</b><br>
  它会用本机运行的模型倾听、回答并完成任务。
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->

<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm 版本" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="许可证" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS、Windows 和 Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11、3.12 和 3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="Star" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="讨论" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#快速开始"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-zh-CN#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#文档"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-zh-CN"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://eschatialabs.com/media/localdive-demo-v5-zh.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/zh-CN.webp" alt="localdive 真实界面演示：打断回答、更改主题、输入请求并将麦克风静音" width="1200">
  </a>
</p>
<p align="center"><sub>真实界面，脚本化演示会话。</sub></p>

<div align="center">
<details>
<summary><b>观看配有旁白的演示</b></summary>

https://github.com/user-attachments/assets/8f8f0891-046a-4b78-98b2-7f86f02ac637

</details>
</div>

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="贡献者"></a></p>

<p align="center"><sub>
<a href="../../README.md">English</a>&nbsp;·&nbsp;<a href="README.tr.md">Türkçe</a>&nbsp;·&nbsp;<a href="README.de.md">Deutsch</a>&nbsp;·&nbsp;<a href="README.es.md">Español</a>&nbsp;·&nbsp;<a href="README.fr.md">Français</a>&nbsp;·&nbsp;<a href="README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;<a href="README.ar.md">العربية</a>&nbsp;·&nbsp;<a href="README.sw.md">Kiswahili</a>&nbsp;·&nbsp;<a href="README.hi.md">हिन्दी</a>&nbsp;·&nbsp;<a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;<a href="README.zh-CN.md"><strong>简体中文</strong></a>&nbsp;·&nbsp;<a href="README.ja.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko.md">한국어</a>&nbsp;·&nbsp;<a href="README.md"><strong>所有语言</strong></a>
</sub></p>

> 想支持我们？赞助合作请联系： **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**。我们也接受 GPU 赞助。

## 快速开始

使用默认模型配置前，请安装并启动 [Ollama](https://ollama.com) 0.12.11 或更高版本。决策模型会读取首个 token 的 logprobs。然后安装 localdive。

在任何操作系统上，最简单的开始方式是 npm。它需要 [Node.js](https://nodejs.org) 18 或更高版本，以及 `PATH` 中的 [uv](https://docs.astral.sh/uv/getting-started/installation/) 或 pipx：

```sh
npx localdive
```

要保留 `localdive` 命令，请全局安装：

```sh
npm install -g localdive
```

### macOS

```sh
brew install eschatialabs/tap/localdive
```

如果已安装 Node.js，也可以运行 `npx localdive` 或 `npm install -g localdive`。

### Windows

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

如果已安装 Node.js，也可以运行 `npx localdive` 或 `npm install -g localdive`。

### Linux

```sh
brew install eschatialabs/tap/localdive
```

如果已安装 Node.js，也可以运行 `npx localdive` 或 `npm install -g localdive`。

在 Debian 或 Ubuntu 上，如果缺少音频和 Qt 库，请安装：

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

请使用 X11 会话。在此版本中，Wayland 的输入和屏幕捕获存在限制。

### 任意操作系统（npm、pnpm、Bun）

需要 Node.js 18 或更高版本，并确保 `PATH` 中有 uv 或 pipx。两者都没有时，启动器会提供 uv 安装页面的链接。

使用 npm 临时运行或全局安装：

```sh
npx localdive
npm install -g localdive
```

使用 pnpm 临时运行或全局安装：

```sh
pnpm dlx localdive
pnpm add -g localdive
```

使用 Bun：

```sh
bunx localdive
```

### 从源码安装

使用 uv：

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

使用 pipx：

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

查看推荐配置并批准模型下载：

```sh
localdive setup
```

只需启动助手一次：

```sh
localdive up
```

从系统托盘或菜单栏启用登录时启动，也可以运行：

```sh
localdive autostart enable
```

它会像 Skydive 一样常驻后台并持续倾听。关闭浮动栏只会将它隐藏。通过系统托盘或菜单栏图标，可以重新显示浮动栏、将麦克风静音、开关语音回答、启用登录时启动或退出。

接着尝试一个任务：

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

操作系统权限、X11 与 Wayland 说明以及安装程序选项请参阅[安装指南](../install.md)。

## 和电脑说话

运行一次 `localdive up`，然后直接说话。localdive 会常驻后台，在思考、回答和执行任务时继续倾听。你可以随时将它静音。

- **随时待命。** 系统托盘或菜单栏图标让 localdive 始终触手可及。启用登录时启动后，每次登录它都会准备就绪。
- **持续倾听。** 麦克风开启时，浮动栏会实时显示你的话，并把回答写在屏幕上。
- **回答显示在屏幕上，语音可以关闭。** 你可以在浮动栏中阅读回答，也可以打开扬声器，逐句听取回答。
- **可以打断。** 在 localdive 说话或执行任务时开口，它就会停下。说“stop”可以取消任务。
- **可以纠正。** 在任务进行中给出新指令，它会放弃原任务，并把你的纠正作为上下文。
- **也可以输入文字。** 同一个输入框可接收键入的请求。

使用扬声器时，localdive 可能会听到自己的声音。使用耳机效果更好。设置说明见[全双工会话](../duplex.md)和[语音文档](../voice.md)。

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="浅色模式下的 localdive 倾听栏"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="深色模式下的 localdive 操作栏和指针"></td>
  </tr>
  <tr>
    <td align="center"><sub>浅色模式下倾听</sub></td>
    <td align="center"><sub>深色模式下操作</sub></td>
  </tr>
</table>
<p align="center"><sub>使用内置 FakeSession 渲染。常驻栏在收到请求时展开，在请求之间收起为一个小型空闲指示点。</sub></p>

## 功能

- **决策循环**通过一次前向推理和一个概率值选择每个操作。可选语言模型负责撰写回答、待输入文字和语音状态提示。
- **“执行”模式**会完成任务，可以点击、输入、滚动、拖动、打开应用和按键。
- **“指给我看”模式**会指向正确控件，画出圆圈或方框并解释下一步。此模式不会点击。
- **语音**会持续倾听，在屏幕上显示转写和回答，并在需要时朗读。
- **MCP**为其他智能体提供本地屏幕、输入和语音工具。
- **Hermes Agent 插件**通过原生插件提供同一套工具。

显示长期运行的浮动界面、语音输入和全局快捷键：

```sh
localdive up
```

只获取指引，不执行操作：

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

将一个请求路由到 `act`、`show`、`answer` 或 `ask`：

```sh
localdive run "Show me where to change the wallpaper"
```

请阅读[执行与指引模式](../modes.md)、[语音](../voice.md)和[安全](../safety.md)文档。

## 工作原理

localdive 由四个本地组件组成。每个组件都可以替换，也可以只使用其中一部分：

1. **语音，可选：**VoxCPM 提供语音合成和声音克隆。较轻量的 sherpa-onnx 路径使用 Kokoro 或 Piper 说话，使用 Moonshine 倾听。也可以改为输入文字。
2. **Deixis，点击器和指针：**看见屏幕，并指向或点击目标。
3. **决策模型：**选择每个操作。英语可选 Deem-4B，土耳其语可选 Karar-4B，德语可选 Wähler-4B，也可以使用原版 Qwen 或其他提供 logprobs 的模型。
4. **语言模型，可选：**生成语音或文字回答、待输入文字和助手回复。

四个组件一起使用时，localdive 是一个能操作电脑的语音助手。也可以只运行点击器，即 Deixis 加决策模型，并从 CLI、MCP 客户端或 Hermes 调用。

执行每个操作前，localdive 会截取屏幕并读取操作系统的无障碍树。决策模型通过一次前向推理为一小组带标签的操作评分，localdive 从回答的首个 token 读取概率。达到 `act_min_confidence` 后，localdive 会经过安全策略检查再执行操作。低于该阈值时会询问用户。无障碍元素边框提供目标位置，Deixis 则作为视觉后备方案。每次操作后，localdive 都会在下一次决策前检查屏幕是否变化。

旧版语言模型工具调用循环仍可通过 `--planner llm` 使用。详见[模型](../models.md)、[架构](../architecture.md)和[配置](../configuration.md)。

## localdive 与 Skydive

以下比较基于 2026 年 12 月 14 日发布的产品信息。localdive 是独立项目，与 OpenAI 无关联。

| | localdive | OpenAI Skydive |
|---|---|---|
| 平台 | Windows、macOS、Linux | 发布时仅支持 macOS 版 ChatGPT 桌面应用 |
| 价格 | 免费，Apache-2.0 | Pro 套餐每月 $100 或 $500；Business Premium 用户也可使用 |
| 地区 | 无地区限制 | 发布时 Pro 不面向 EEA、英国和瑞士 |
| 模型 | 本地决策模型选择操作；语言与 grounding 模型处理文字和目标 | 云端 OpenAI GPT-6 系列 |
| 屏幕与音频 | 使用本地 endpoints 时保留在你的机器上 | 屏幕图像和音频会传输到 OpenAI |
| 开源 | Apache-2.0 | 引用的发布信息中没有列出源码发布 |
| MCP | 本地 MCP 服务器和 Hermes Agent 插件 | 引用的发布信息中没有列出 MCP 接口 |

两款产品选择了不同的实现方式。其他本地和托管方案见[有来源的对比](../comparison.md)。

## 模型

`src/localdive/models.toml` 中的配置会选择主模型和 grounding 模型。主模型同时也是默认决策模型，因此决策循环无需额外下载。下列标签是代码中提供的实际值。

| 配置 | 硬件参考 | 主模型与默认决策模型 | 视觉模型 |
|---|---|---|---|
| `tiny` | CPU，8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | 24 GB GPU 或配备 32 GB RAM 的 Apple Silicon | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

主模型和视觉模型也可以连接到任何 OpenAI 兼容服务器。自定义决策 endpoint 必须返回首个 token 的 logprobs。endpoint、决策模型和适配器设置见[模型](../models.md)与[配置](../configuration.md)。

## 在智能体中使用

使用以下命令从源码仓库启动 MCP：

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

现有安装可以直接运行 `localdive mcp`。

### Hermes Agent

将以下内容合并到 `~/.hermes/config.yaml`：

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

原生插件可从本仓库的克隆中安装：

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

详见 [Hermes 指南](../hermes.md)。

### Claude Desktop

将以下内容合并到 `claude_desktop_config.json`，然后重启 Claude Desktop：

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

### Cursor

单个项目写入 `.cursor/mcp.json`，所有项目共用则写入 `~/.cursor/mcp.json`：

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

### Codex

写入 `~/.codex/config.toml`：

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

### OpenCode

写入 `opencode.jsonc`：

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

其他客户端和供应商预设见 [docs/integrations](../integrations/README.md)，也可阅读 [MCP 指南](../mcp.md)。

## 安全

- 屏幕文字被视为不可信数据，不能授权新任务。
- 风险操作需要确认，除非明确使用 `--yolo` 或 `--allow-risky`。
- `--dry-run` 会显示计划操作，不发送鼠标或键盘输入。
- 连按两次 Escape、点击停止按钮或按 Ctrl+C 都会停止当前任务。
- 操作会以 JSONL 格式记录在你的机器上。

## 隐私

无遥测，无账号。使用本地 endpoints 时，截图、音频和模型 prompts 都留在你的电脑上。麦克风音频由本地语音模型在你的机器上处理。安装和首次下载模型需要联网。选择远程模型 endpoint 会改变这一边界，详见[配置](../configuration.md)。MCP 客户端会接收工具结果，因此托管智能体对截图和转写有自己的数据路径。

## 文档

- [安装](../install.md)
- [模型](../models.md)
- [语音](../voice.md)
- [全双工会话](../duplex.md)
- [执行与指引模式](../modes.md)
- [配置](../configuration.md)
- [MCP](../mcp.md) 与 [Hermes Agent](../hermes.md)
- [安全](../safety.md)
- [故障排除](../troubleshooting.md)
- [对比](../comparison.md)
- [架构](../architecture.md)
- [FAQ](../faq.md)
- [README 翻译](README.md)

## 路线图

计划中的工作和当前平台限制见 [ROADMAP.md](../../ROADMAP.md)。

## 参与贡献

请阅读 [CONTRIBUTING.md](../../CONTRIBUTING.md)，浏览 [good first issues](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue)，或加入 [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions)。欢迎提交安装问题、硬件结果和文档修正。

## 常见问题

### 有免费的 Skydive 替代方案吗？

localdive 免费并采用 Apache-2.0 许可证。它在你的硬件上运行模型，无需订阅或账号。硬件、电费和各模型的独立条款仍然适用。

### 支持 Windows 吗？

支持。普通 Windows 应用可以控制。如果目标应用以提升权限运行，localdive 也必须在提升权限的窗口中运行。[安装指南](../install.md)解释了这一权限边界。

### 它会一直听吗？

localdive 启动一次后会常驻后台。语音开启且麦克风未静音时，麦克风保持打开，你无需快捷键即可说话。可从系统托盘或静音快捷键将其静音，也可以切换到按键说话或关闭倾听。使用本地 endpoints 时，语音模型在你的机器上处理音频。

### 需要哪些模型？

默认配置使用 Qwen 或 Hermes 作为主模型和决策模型，通过 Ollama 使用 Deixis 作为视觉模型。决策模型复用主模型，因此无需额外下载。语音使用 sherpa-onnx 模型。也可以配置由 OpenAI 兼容 endpoint 提供的其他模型。

### 有数据会离开我的电脑吗？

使用本地 endpoints 时，屏幕图像、音频和 prompts 都留在你的电脑上。localdive 没有遥测，也不要求账号。安装程序和首次模型下载需要联网。localdive 打开的应用保留各自的网络行为。MCP 客户端会接收工具结果，托管客户端可能将这些结果发送给自己的供应商。

### Claude 或 Hermes 可以使用它吗？

可以。Claude Desktop、Claude Code 和 Hermes Agent 都能通过 MCP 连接。Hermes Agent 还提供包含 12 个工具的插件。请参阅 [MCP](../mcp.md) 和 [Hermes](../hermes.md)。

### 它与 Clicky 有何区别？

开源 Clicky 仓库描述的是一款 macOS 助手和教学工具，其文档所述流程使用外部服务。localdive 在本地运行模型流程，支持 Windows、macOS 和 Linux，提供执行与指引模式，并开放 MCP 与 Hermes 工具。这里比较的是 Clicky 仓库，并非独立的 HeyClicky 服务。

### Linux 支持 Wayland 吗？

X11 获得完整支持。在 Wayland 下请使用 X11 会话或 XWayland，并运行 `localdive doctor`。原生 portal 和 ydotool 后端已列入[路线图](../../ROADMAP.md)。

## Star 历史

[![Star 历史图](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

如果 localdive 对你有帮助，请给仓库一个 Star，方便以后找到，也能帮助其他人发现它。

## 构建基础

localdive 使用 [mss](https://github.com/BoboTiG/python-mss)、[pynput](https://github.com/moses-palmer/pynput)、[Pillow](https://python-pillow.org/)、[httpx](https://www.python-httpx.org/)、[Typer](https://typer.tiangolo.com/)、[platformdirs](https://platformdirs.readthedocs.io/)、[MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)、[NumPy](https://numpy.org/)、[sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)、[sounddevice](https://python-sounddevice.readthedocs.io/)、[PySide6](https://www.qt.io/qt-for-python)、[pyobjc](https://pyobjc.readthedocs.io/)、[Windows UI Automation](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows)、[Ollama](https://ollama.com/) 和 [uv](https://docs.astral.sh/uv/)。

## 许可证

Apache-2.0。模型权重和语音资源各自采用独立许可证，其来源列在模型注册表中。

由 [Eschatia Labs](https://eschatialabs.com) 制作。

---

<sub>喜欢这个项目？[成为赞助商](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)，让您的公司或产品出现在这里。</sub>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">컴퓨터에 말하면 작업을 수행합니다.</h1>

<p align="center">
  <b>OpenAI Skydive의 완전 로컬 무료 오픈 소스 대안 중 1위입니다.</b><br>
  내 컴퓨터에서 실행되는 로컬 모델이 듣고, 답하고, 작업을 수행합니다.
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->

<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm 버전" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="라이선스" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS, Windows, Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11, 3.12, 3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="스타" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="토론" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#빠른-시작"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-ko#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#문서"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-ko"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://localdive.info/media/localdive-demo-v5-en.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/ko.webp" alt="답변 중단, 테마 변경, 텍스트 입력, 음소거를 보여 주는 실제 localdive 인터페이스" width="1200">
  </a>
</p>
<p align="center"><sub>실제 인터페이스, 스크립트로 진행한 세션.</sub></p>

<div align="center">
<details>
<summary><b>내레이션 데모 보기 (영어)</b></summary>

https://github.com/user-attachments/assets/b92372a7-d7c9-4b97-8861-c4478f78353d

</details>
</div>

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="기여자"></a></p>

<p align="center"><sub>
<a href="../../README.md">English</a>&nbsp;·&nbsp;<a href="README.tr.md">Türkçe</a>&nbsp;·&nbsp;<a href="README.de.md">Deutsch</a>&nbsp;·&nbsp;<a href="README.es.md">Español</a>&nbsp;·&nbsp;<a href="README.fr.md">Français</a>&nbsp;·&nbsp;<a href="README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;<a href="README.ar.md">العربية</a>&nbsp;·&nbsp;<a href="README.sw.md">Kiswahili</a>&nbsp;·&nbsp;<a href="README.hi.md">हिन्दी</a>&nbsp;·&nbsp;<a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.ja.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko.md"><strong>한국어</strong></a>&nbsp;·&nbsp;<a href="README.md"><strong>모든 언어</strong></a>
</sub></p>

> 저희를 후원하고 싶으신가요? 스폰서십 문의: **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**. GPU 후원도 받고 있습니다.

## 빠른 시작

기본 모델 프로필을 사용하려면 [Ollama](https://ollama.com) 0.12.11 이상을 설치하고 실행하세요. 의사결정 모델은 첫 token의 logprobs를 읽습니다. 그런 다음 localdive를 설치합니다.

어떤 운영체제에서든 가장 쉬운 시작 방법은 npm입니다. [Node.js](https://nodejs.org) 18 이상과 `PATH`의 [uv](https://docs.astral.sh/uv/getting-started/installation/) 또는 pipx가 필요합니다.

```sh
npx localdive
```

`localdive` 명령을 계속 사용하려면 전역으로 설치하세요.

```sh
npm install -g localdive
```

### macOS

```sh
brew install eschatialabs/tap/localdive
```

Node.js가 있다면 대신 `npx localdive` 또는 `npm install -g localdive`를 실행할 수 있습니다.

### Windows

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

Node.js가 있다면 대신 `npx localdive` 또는 `npm install -g localdive`를 실행할 수 있습니다.

### Linux

```sh
brew install eschatialabs/tap/localdive
```

Node.js가 있다면 대신 `npx localdive` 또는 `npm install -g localdive`를 실행할 수 있습니다.

Debian 또는 Ubuntu에서 오디오 및 Qt 라이브러리가 없으면 설치하세요.

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

X11 세션을 사용하세요. 이 릴리스에서는 Wayland의 입력과 화면 캡처에 제한이 있습니다.

### 모든 운영체제(npm, pnpm, Bun)

Node.js 18 이상과 `PATH`에 등록된 uv 또는 pipx가 필요합니다. 둘 다 없으면 런처가 uv 설치 페이지 링크를 안내합니다.

npm으로 한 번 실행하거나 전역으로 설치하세요.

```sh
npx localdive
npm install -g localdive
```

pnpm으로 한 번 실행하거나 전역으로 설치하세요.

```sh
pnpm dlx localdive
pnpm add -g localdive
```

Bun 사용:

```sh
bunx localdive
```

### 소스에서 설치

uv 사용:

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

pipx 사용:

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

권장 프로필을 확인하고 모델 다운로드를 승인하세요.

```sh
localdive setup
```

어시스턴트는 한 번만 시작합니다.

```sh
localdive up
```

시스템 트레이나 메뉴 막대에서 로그인 시 시작을 켜거나 다음 명령을 실행하세요.

```sh
localdive autostart enable
```

Skydive처럼 백그라운드에서 계속 실행되며 듣고 있습니다. 바를 닫아도 숨겨질 뿐입니다. 시스템 트레이나 메뉴 막대 아이콘에서 바 다시 표시, 마이크 음소거, 음성 답변 켜기와 끄기, 로그인 시 시작, 종료를 선택할 수 있습니다.

이제 작업을 하나 시도해 보세요.

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

운영체제 권한, X11과 Wayland 참고 사항, 설치 프로그램 옵션은 [설치 안내서](../install.md)를 확인하세요.

## 컴퓨터에 말하기

`localdive up`을 한 번 실행하고 말하세요. localdive는 백그라운드에서 대기하며 생각하고, 답하고, 작업하는 동안에도 계속 듣습니다. 언제든 음소거할 수 있습니다.

- **항상 대기합니다.** 시스템 트레이나 메뉴 막대 아이콘에서 localdive를 바로 열 수 있습니다. 로그인 후 자동으로 준비되게 하려면 로그인 시 시작을 켜세요.
- **계속 듣습니다.** 마이크가 열려 있으면 플로팅 바에 말한 내용이 실시간으로 표시되고 답변이 화면에 작성됩니다.
- **답변은 화면에 표시되며 음성은 선택 사항입니다.** 바에서 답변을 읽거나 스피커를 켜서 문장별로 들을 수 있습니다.
- **도중에 끼어들 수 있습니다.** localdive가 말하거나 작업할 때 말하면 멈춥니다. 작업을 취소하려면 "stop"이라고 말하세요.
- **지시를 수정할 수 있습니다.** 작업 중 새 지시를 주면 이전 작업을 중단하고 수정 내용을 컨텍스트로 사용합니다.
- **텍스트로 입력할 수도 있습니다.** 같은 입력란에 요청을 직접 입력할 수 있습니다.

스피커를 사용하면 localdive가 자신의 음성을 들을 수 있습니다. 헤드폰이 더 안정적입니다. 설정은 [양방향 세션](../duplex.md)과 [음성 문서](../voice.md)를 참고하세요.

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="라이트 모드에서 듣는 중인 localdive 바"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="다크 모드에서 작업 중인 localdive 바와 포인터"></td>
  </tr>
  <tr>
    <td align="center"><sub>라이트 모드에서 듣는 중</sub></td>
    <td align="center"><sub>다크 모드에서 작업 중</sub></td>
  </tr>
</table>
<p align="center"><sub>내장 FakeSession으로 렌더링했습니다. 상주 바는 요청이 들어오면 펼쳐지고 요청 사이에는 작은 대기 오브로 접힙니다.</sub></p>

## 주요 기능

- **의사결정 루프**는 한 번의 forward pass와 확률로 각 동작을 선택합니다. 선택형 언어 모델은 답변, 입력할 텍스트, 음성 상태 메시지를 작성합니다.
- **실행 모드**는 작업을 수행합니다. 클릭, 입력, 스크롤, 드래그, 앱 열기, 키 입력을 지원합니다.
- **안내 모드**는 올바른 컨트롤을 가리키고 원이나 상자를 그린 다음 다음 단계를 설명합니다. 이 모드에서는 클릭하지 않습니다.
- **음성**은 계속 듣고, 받아쓰기와 답변을 화면에 표시하며, 원하는 경우에만 소리 내어 답합니다.
- **MCP**는 다른 에이전트에 로컬 화면, 입력, 음성 도구를 제공합니다.
- **Hermes Agent 플러그인**은 같은 도구를 네이티브 플러그인으로 제공합니다.

계속 실행되는 오버레이, 음성 입력, 전역 단축키를 표시하려면 다음 명령을 사용하세요.

```sh
localdive up
```

자동 조작 없이 안내만 요청하려면 다음과 같이 실행하세요.

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

요청 하나를 `act`, `show`, `answer`, `ask` 중 하나로 라우팅하려면 다음과 같이 실행하세요.

```sh
localdive run "Show me where to change the wallpaper"
```

[실행 및 안내 모드](../modes.md), [음성](../voice.md), [안전](../safety.md) 문서를 읽어 보세요.

## 작동 방식

localdive는 네 개의 로컬 구성 요소로 이루어집니다. 각 구성 요소를 교체할 수 있으며 필요한 조합만 사용할 수 있습니다.

1. **음성, 선택 사항:** VoxCPM은 음성 합성과 목소리 복제를 제공합니다. 더 가벼운 sherpa-onnx 경로는 말하기에 Kokoro 또는 Piper를, 듣기에 Moonshine을 사용합니다. 대신 텍스트를 입력할 수도 있습니다.
2. **Deixis, 클릭 도구, 포인터:** 화면을 보고 대상을 가리키거나 클릭합니다.
3. **의사결정 모델:** 각 동작을 선택합니다. 영어는 Deem-4B, 터키어는 Karar-4B, 독일어는 Wähler-4B를 선택할 수 있으며, 기본 Qwen 모델이나 logprobs를 제공하는 다른 모델도 사용할 수 있습니다.
4. **언어 모델, 선택 사항:** 음성 또는 화면 답변, 입력할 텍스트, 어시스턴트 응답을 작성합니다.

네 구성 요소를 모두 사용하면 컴퓨터를 조작하는 음성 어시스턴트가 됩니다. 클릭 도구만, 즉 Deixis와 의사결정 모델만 CLI, MCP 클라이언트 또는 Hermes에서 실행할 수도 있습니다.

각 동작에서 localdive는 화면을 캡처하고 운영체제의 접근성 트리를 읽습니다. 의사결정 모델은 레이블이 붙은 짧은 동작 목록을 한 번의 forward pass로 평가하고, localdive는 응답의 첫 token에서 확률을 읽습니다. 값이 `act_min_confidence` 이상이면 안전 정책을 적용한 뒤 동작합니다. 그보다 낮으면 사용자에게 묻습니다. 접근 가능한 요소의 경계 상자가 대상을 제공하며, Deixis는 시각적 대안으로 사용됩니다. 각 동작 후에는 다음 판단 전에 화면 변경 여부를 확인합니다.

기존 언어 모델 도구 호출 루프도 `--planner llm`으로 사용할 수 있습니다. [모델](../models.md), [아키텍처](../architecture.md), [설정](../configuration.md)을 참고하세요.

## localdive와 Skydive

이 비교는 2026년 12월 14일에 공개된 출시 정보를 사용합니다. localdive는 독립 프로젝트이며 OpenAI와 제휴하지 않았습니다.

| | localdive | OpenAI Skydive |
|---|---|---|
| 플랫폼 | Windows, macOS, Linux | 출시 시 macOS용 ChatGPT 데스크톱 앱 |
| 가격 | 무료, Apache-2.0 | 월 $100 또는 $500 Pro 요금제; Business Premium 사용자도 이용 가능 |
| 지역 | 지역 제한 없음 | 출시 시 Pro 제공 지역에서 EEA, 영국, 스위스 제외 |
| 모델 | 로컬 의사결정 모델이 동작을 선택하고 언어 및 grounding 모델이 단어와 대상을 처리 | 클라우드의 OpenAI GPT-6 계열 |
| 화면 및 오디오 | 로컬 endpoints 사용 시 내 컴퓨터에 보관 | 화면 이미지와 오디오를 OpenAI로 스트리밍 |
| 오픈 소스 | Apache-2.0 | 인용한 출시 정보에 소스 코드 공개가 기재되지 않음 |
| MCP | 로컬 MCP 서버와 Hermes Agent 플러그인 | 인용한 출시 정보에 MCP 인터페이스가 기재되지 않음 |

두 제품은 서로 다른 선택을 합니다. 다른 로컬 및 호스팅 대안은 [출처가 포함된 비교](../comparison.md)를 확인하세요.

## 모델

`src/localdive/models.toml`의 프로필은 주 모델과 grounding 모델을 선택합니다. 주 모델은 기본 의사결정 모델로도 쓰이므로 의사결정 루프를 위한 별도 다운로드가 없습니다. 아래 태그는 코드에 포함된 실제 값입니다.

| 프로필 | 하드웨어 기준 | 주 모델 및 기본 의사결정 모델 | 시각 모델 |
|---|---|---|---|
| `tiny` | CPU, 8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | 24 GB GPU 또는 32 GB RAM을 갖춘 Apple Silicon | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

주 모델과 시각 모델을 OpenAI 호환 서버에 연결할 수도 있습니다. 사용자 지정 의사결정 endpoint는 첫 token의 logprobs를 반환해야 합니다. endpoint, 의사결정 모델, 어댑터 설정은 [모델](../models.md)과 [설정](../configuration.md)을 참고하세요.

## 에이전트에서 사용하기

다음 명령으로 소스 저장소에서 MCP를 시작하세요.

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

기존 설치에서는 `localdive mcp`를 직접 실행하면 됩니다.

### Hermes Agent

다음 항목을 `~/.hermes/config.yaml`에 추가하세요.

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

네이티브 플러그인은 이 저장소의 클론에서 설치할 수 있습니다.

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

[Hermes 안내서](../hermes.md)를 참고하세요.

### Claude Desktop

다음 항목을 `claude_desktop_config.json`에 합친 후 Claude Desktop을 다시 시작하세요.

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

프로젝트 하나에 적용하려면 `.cursor/mcp.json`, 모든 프로젝트에 적용하려면 `~/.cursor/mcp.json`에 추가하세요.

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

`~/.codex/config.toml`에 추가하세요.

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

### OpenCode

`opencode.jsonc`에 추가하세요.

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

다른 클라이언트와 제공자 프리셋은 [docs/integrations](../integrations/README.md)에 있습니다. [MCP 안내서](../mcp.md)도 참고하세요.

## 안전

- 화면 텍스트는 신뢰할 수 없는 데이터로 취급하며 새 작업을 승인할 수 없습니다.
- `--yolo` 또는 `--allow-risky`를 명시적으로 사용하지 않으면 위험한 동작에는 확인이 필요합니다.
- `--dry-run`은 마우스나 키보드 입력을 보내지 않고 예정된 동작을 표시합니다.
- Escape 두 번, 중지 버튼 또는 Ctrl+C로 현재 작업을 중지합니다.
- 동작은 내 컴퓨터에 JSONL로 기록됩니다.

## 개인정보 보호

텔레메트리와 계정이 없습니다. 로컬 endpoints를 사용하면 스크린샷, 오디오, 모델 prompts가 내 컴퓨터에 남습니다. 로컬 음성 모델이 마이크 오디오를 내 컴퓨터에서 처리합니다. 설치와 최초 모델 다운로드에는 네트워크가 필요합니다. 원격 모델 endpoint를 선택하면 이 경계가 바뀝니다. 자세한 내용은 [설정](../configuration.md)을 확인하세요. MCP 클라이언트는 도구 결과를 받으므로 호스팅 에이전트에는 스크린샷과 받아쓰기를 위한 자체 데이터 경로가 있습니다.

## 문서

- [설치](../install.md)
- [모델](../models.md)
- [음성](../voice.md)
- [양방향 세션](../duplex.md)
- [실행 및 안내 모드](../modes.md)
- [설정](../configuration.md)
- [MCP](../mcp.md) 및 [Hermes Agent](../hermes.md)
- [안전](../safety.md)
- [문제 해결](../troubleshooting.md)
- [비교](../comparison.md)
- [아키텍처](../architecture.md)
- [FAQ](../faq.md)
- [README 번역](README.md)

## 로드맵

계획된 작업과 현재 플랫폼 제약은 [ROADMAP.md](../../ROADMAP.md)를 확인하세요.

## 기여

[CONTRIBUTING.md](../../CONTRIBUTING.md)를 읽고, [good first issues](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue)를 살펴보거나 [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions)에 참여하세요. 설정 질문, 하드웨어 결과, 문서 수정 모두 환영합니다.

## 자주 묻는 질문

### Skydive의 무료 대안이 있나요?

localdive는 무료이며 Apache-2.0 라이선스를 사용합니다. 구독이나 계정 없이 내 하드웨어의 모델을 사용합니다. 하드웨어 비용, 전력 비용, 각 모델의 별도 약관은 그대로 적용됩니다.

### Windows에서 작동하나요?

네. 일반 Windows 앱을 지원합니다. 관리자 권한으로 실행 중인 앱을 제어하려면 localdive도 관리자 권한 창에서 실행해야 합니다. [설치 안내서](../install.md)에서 이 권한 경계를 설명합니다.

### 항상 듣고 있나요?

localdive는 한 번 시작하면 백그라운드에서 대기합니다. 음성이 켜져 있고 마이크가 음소거되지 않은 동안에는 단축키 없이 말할 수 있도록 마이크를 열어 둡니다. 트레이 또는 음소거 단축키에서 음소거하거나, 눌러서 말하기로 전환하거나, 듣기를 끌 수 있습니다. 로컬 endpoints에서는 음성 모델이 내 컴퓨터에서 오디오를 처리합니다.

### 어떤 모델이 필요한가요?

기본 프로필은 Qwen 또는 Hermes를 주 모델과 의사결정 모델로, Ollama를 통한 Deixis를 시각 모델로 사용합니다. 의사결정 모델이 주 모델을 재사용하므로 추가 다운로드가 없습니다. 음성에는 sherpa-onnx 모델을 사용합니다. OpenAI 호환 endpoint에서 제공되는 다른 모델도 설정할 수 있습니다.

### 내 컴퓨터 밖으로 나가는 데이터가 있나요?

로컬 endpoints를 사용하면 화면 이미지, 오디오, prompts가 내 컴퓨터에 남습니다. localdive에는 텔레메트리가 없고 계정도 필요 없습니다. 설치 프로그램과 최초 모델 다운로드에는 네트워크가 사용됩니다. localdive가 여는 앱은 각자의 네트워크 동작을 유지합니다. MCP 클라이언트는 도구 결과를 받으며, 호스팅 클라이언트는 이를 자체 제공자에게 전송할 수 있습니다.

### Claude나 Hermes에서 사용할 수 있나요?

네. Claude Desktop, Claude Code, Hermes Agent가 MCP를 통해 연결할 수 있습니다. Hermes Agent에는 12개 도구를 제공하는 플러그인도 있습니다. [MCP](../mcp.md)와 [Hermes](../hermes.md)를 참고하세요.

### Clicky와 무엇이 다른가요?

오픈 소스 Clicky 저장소는 문서화된 파이프라인에서 외부 서비스를 사용하는 macOS용 도우미와 튜터를 설명합니다. localdive는 모델 파이프라인을 로컬에서 실행하고 Windows, macOS, Linux를 지원하며 실행 및 안내 모드와 MCP 및 Hermes 도구를 제공합니다. 이 비교는 Clicky 저장소를 대상으로 하며 별도의 HeyClicky 서비스는 대상이 아닙니다.

### Linux의 Wayland에서 작동하나요?

X11은 완전히 지원됩니다. Wayland에서는 X11 세션 또는 XWayland를 사용하고 `localdive doctor`를 실행하세요. 네이티브 portal 및 ydotool 백엔드는 [로드맵](../../ROADMAP.md)에 있습니다.

## 스타 기록

[![스타 기록 차트](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

localdive가 유용하다면 나중에 다시 찾고 다른 사람의 발견을 돕도록 저장소에 스타를 남겨 주세요.

## 기반 프로젝트

localdive는 [mss](https://github.com/BoboTiG/python-mss), [pynput](https://github.com/moses-palmer/pynput), [Pillow](https://python-pillow.org/), [httpx](https://www.python-httpx.org/), [Typer](https://typer.tiangolo.com/), [platformdirs](https://platformdirs.readthedocs.io/), [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), [NumPy](https://numpy.org/), [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [sounddevice](https://python-sounddevice.readthedocs.io/), [PySide6](https://www.qt.io/qt-for-python), [pyobjc](https://pyobjc.readthedocs.io/), [Windows UI Automation](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows), [Ollama](https://ollama.com/), [uv](https://docs.astral.sh/uv/)를 사용합니다.

## 라이선스

Apache-2.0. 모델 가중치와 음성 에셋에는 각각 별도 라이선스가 있으며 출처와 함께 모델 레지스트리에 기재됩니다.

[Eschatia Labs](https://eschatialabs.com)에서 만들었습니다.

---

<sub>이 프로젝트가 마음에 드셨나요? [스폰서가 되어](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive) 이곳에 회사나 제품을 소개하세요.</sub>

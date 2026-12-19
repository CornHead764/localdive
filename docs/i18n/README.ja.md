<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">コンピューターに話しかけると、タスクを実行します。</h1>

<p align="center">
  <b>完全ローカルで無料のオープンソース、OpenAI Skydiveに代わるNo.1の選択肢です。</b><br>
  手元のマシンで動くローカルモデルが聞き取り、応答し、タスクを実行します。
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->

<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="npmバージョン" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="ライセンス" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS、Windows、Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11、3.12、3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="スター" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="ディスカッション" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#クイックスタート"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-ja#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#ドキュメント"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-ja"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://localdive.info/media/localdive-demo-v5-en.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/ja.webp" alt="応答の中断、テーマ変更、文字入力、ミュートを行うlocaldiveの実際のインターフェース" width="1200">
  </a>
</p>
<p align="center"><sub>実際のインターフェース、台本に沿ったセッション。</sub></p>

<div align="center">
<details>
<summary><b>ナレーション付きデモを見る（英語）</b></summary>

https://github.com/user-attachments/assets/b92372a7-d7c9-4b97-8861-c4478f78353d

</details>
</div>

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="コントリビューター"></a></p>

<p align="center"><sub>
<a href="../../README.md">English</a>&nbsp;·&nbsp;<a href="README.tr.md">Türkçe</a>&nbsp;·&nbsp;<a href="README.de.md">Deutsch</a>&nbsp;·&nbsp;<a href="README.es.md">Español</a>&nbsp;·&nbsp;<a href="README.fr.md">Français</a>&nbsp;·&nbsp;<a href="README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;<a href="README.ar.md">العربية</a>&nbsp;·&nbsp;<a href="README.sw.md">Kiswahili</a>&nbsp;·&nbsp;<a href="README.hi.md">हिन्दी</a>&nbsp;·&nbsp;<a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.ja.md"><strong>日本語</strong></a>&nbsp;·&nbsp;<a href="README.ko.md">한국어</a>&nbsp;·&nbsp;<a href="README.md"><strong>すべての言語</strong></a>
</sub></p>

> 私たちを応援しませんか？スポンサーに関するお問い合わせ： **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**。GPU によるご支援も歓迎しています。

## クイックスタート

デフォルトのモデルプロファイルを使うには、[Ollama](https://ollama.com) 0.12.11以降をインストールして起動します。意思決定モデルは最初のtokenのlogprobsを読み取ります。その後、localdiveをインストールします。

どのOSでも、最も簡単な始め方はnpmです。[Node.js](https://nodejs.org) 18以降と、`PATH`上の[uv](https://docs.astral.sh/uv/getting-started/installation/)またはpipxが必要です：

```sh
npx localdive
```

`localdive`コマンドを引き続き使うには、グローバルにインストールします：

```sh
npm install -g localdive
```

### macOS

```sh
brew install eschatialabs/tap/localdive
```

Homebrewがuvも一緒にインストールします。Node.jsがある場合は、代わりに`npx localdive`または`npm install -g localdive`を実行できます。

### Windows

PowerShellで実行します：

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

Scoopがuvも一緒にインストールします。Node.jsがある場合は、代わりに`npx localdive`または`npm install -g localdive`を実行できます。

### Linux

```sh
brew install eschatialabs/tap/localdive
```

Node.jsがある場合は、代わりに`npx localdive`または`npm install -g localdive`を実行できます。

DebianまたはUbuntuで音声とQtのライブラリがない場合は、インストールします：

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

X11セッションを使ってください。このリリースでは、Waylandでの入力と画面キャプチャに制限があります。

### すべてのOS（npm、pnpm、Bun）

Node.jsのランチャーには、Node.js 18以降と、`PATH`上のuvまたはpipxが必要です。どちらもない場合、ランチャーにuvのインストールページへのリンクが表示されます。

npmで一度だけ実行するか、グローバルにインストールします：

```sh
npx localdive
npm install -g localdive
```

pnpmで一度だけ実行するか、グローバルにインストールします：

```sh
pnpm dlx localdive
pnpm add -g localdive
```

Bunを使う場合：

```sh
bunx localdive
```

### ソースから

uvを使う場合：

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

pipxを使う場合：

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

推奨プロファイルを確認し、モデルのダウンロードを承認します：

```sh
localdive setup
```

アシスタントは一度だけ起動します：

```sh
localdive up
```

システムトレイまたはメニューバーからログイン時の起動を有効にするか、次を実行します：

```sh
localdive autostart enable
```

Skydiveと同じようにバックグラウンドで動き続け、音声を聞き取ります。バーを閉じても非表示になるだけです。システムトレイまたはメニューバーのアイコンから、バーの再表示、マイクのミュート、音声応答の切り替え、ログイン時の起動、終了を操作できます。

次にタスクを試します：

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

OSの権限、X11とWaylandに関する注意点、インストーラーのオプションは[インストールガイド](../install.md)を参照してください。

## コンピューターに話しかける

`localdive up`を一度実行して話しかけます。localdiveはバックグラウンドで待機し、考えている間、応答中、操作中も聞き取りを続けます。いつでもミュートできます。

- **常に待機します。** システムトレイまたはメニューバーのアイコンから、すぐlocaldiveを呼び出せます。ログイン後に自動で待機させる場合は、ログイン時に起動を有効にします。
- **聞き取りを続けます。** マイクが開いている間、フローティングバーに発話がリアルタイムで表示され、応答が画面に書き出されます。
- **応答は画面に表示されます。読み上げは任意です。** バーで応答を読むか、読み上げをオンにして文ごとに聞けます。
- **途中で割り込めます。** localdiveが話している間や操作中に話しかけると停止します。タスクを中止するには「stop」と言います。
- **指示を修正できます。** タスクの途中で新しい指示を出すと、前の指示は取り消されます。修正した内容がそのままコンテキストになります。
- **文字でも入力できます。** 同じ入力欄にテキストの依頼を入力できます。

スピーカーを使うと、localdiveが自分の音声を拾うことがあります。ヘッドホンの使用を推奨します。設定は[双方向セッション](../duplex.md)と[音声ドキュメント](../voice.md)を参照してください。

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="ライトモードで聞き取り中のlocaldiveバー"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="ダークモードで操作中のlocaldiveバーとポインター"></td>
  </tr>
  <tr>
    <td align="center"><sub>ライトモードで聞き取り中</sub></td>
    <td align="center"><sub>ダークモードで操作中</sub></td>
  </tr>
</table>
<p align="center"><sub>内蔵のFakeSessionからレンダリングしています。常駐バーはリクエスト時に展開し、リクエストの間は小さな待機中のオーブに戻ります。</sub></p>

## できること

- **意思決定ループ**は、1回のフォワードパスと確率で各操作を選びます。任意の言語モデルが、応答、入力する文章、音声のステータスを作成します。
- **実行モード**はタスクを実行します。クリック、入力、スクロール、ドラッグ、アプリの起動、キー操作に対応します。
- **案内モード**は正しいコントロールを指し、円または枠を描いて次の手順を説明します。このモードではクリックしません。
- **音声**は聞き取りを続け、文字起こしと応答を画面に表示し、必要なときだけ読み上げます。
- **MCP**は他のエージェントにローカルの画面、入力、音声ツールを提供します。
- **Hermes Agentプラグイン**は、Hermes Agent向けに同じMCPサーバーを起動します。

常駐するオーバーレイ、音声入力、グローバルホットキーを表示するには：

```sh
localdive up
```

自動操作せずに案内だけを依頼するには：

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

リクエストを`act`、`show`、`answer`、`ask`のいずれかに振り分けるには：

```sh
localdive run "Show me where to change the wallpaper"
```

[実行モードと案内モード](../modes.md)、[音声](../voice.md)、[安全性](../safety.md)を参照してください。

## 仕組み

localdiveは4つのローカルコンポーネントで構成されます。各コンポーネントは交換でき、必要なものだけを組み合わせられます：

1. **音声、任意：** VoxCPMは音声合成と声のクローンを提供します。軽量なsherpa-onnx構成では、発話にKokoroまたはPiper、聞き取りにMoonshineを使います。代わりに文字入力も使えます。
2. **Deixis、クリッカー、ポインター：** 画面を見て、対象を指すかクリックします。
3. **意思決定モデル：** 各操作を選びます。英語にはDeem-4B、トルコ語にはKarar-4B、ドイツ語にはWähler-4B、または標準のQwenモデルやlogprobsを返す別のモデルを選べます。
4. **言語モデル、任意：** 音声または文字の回答、入力する文章、アシスタントの応答を作成します。

4つすべてを使えば、コンピューターを操作する音声アシスタントになります。クリッカーだけ、つまりDeixisと意思決定モデルだけをCLI、MCPクライアント、Hermesから使うこともできます。

各操作でlocaldiveは画面をキャプチャし、OSのアクセシビリティツリーを読み取ります。意思決定モデルは、ラベル付きの短い操作候補を1回のフォワードパスで採点し、localdiveは応答の最初のtokenから確率を読み取ります。`act_min_confidence`以上なら、安全ポリシーを通した後で操作します。しきい値未満ならユーザーに確認します。アクセシブルな要素の枠をターゲットとして使い、見つからない場合はDeixisが視覚的な代替手段になります。各操作の後、次の判断前に画面の変化を確認します。

従来の言語モデルによるツール呼び出しループも`--planner llm`で利用できます。[モデル](../models.md)、[アーキテクチャ](../architecture.md)、[設定](../configuration.md)を参照してください。

## localdiveとSkydive

この比較は2026年12月14日に公開されたリリース情報に基づきます。localdiveは独立したプロジェクトで、OpenAIとの提携関係はありません。

| | localdive | OpenAI Skydive |
|---|---|---|
| プラットフォーム | Windows、macOS、Linux | リリース時はmacOS版ChatGPTデスクトップアプリ |
| 価格 | 無料、Apache-2.0 | 月額$100または$500のProプラン。Business Premiumユーザーも対象 |
| 地域 | 地域制限なし | リリース時のPro提供地域からEEA、英国、スイスを除外 |
| モデル | ローカルの意思決定モデルが操作を選択し、言語モデルとgroundingモデルが言葉と対象を処理 | クラウド上のOpenAI GPT-6ファミリー |
| 画面と音声 | ローカルのエンドポイント利用時は手元のマシン内に保持 | 画面画像と音声をOpenAIへストリーミング |
| オープンソース | Apache-2.0 | 引用したリリース情報にはソース公開の記載なし |
| MCP | ローカルMCPサーバーとHermes Agentプラグイン | 引用したリリース情報にはMCPインターフェースの記載なし |

両製品は異なる方針を採っています。他のローカルおよびホスト型の選択肢は[出典付きの比較](../comparison.md)を参照してください。

## モデル

`src/localdive/models.toml`のプロファイルで、メインモデルとgroundingモデルを選びます。メインモデルは既定の意思決定モデルも兼ねるため、意思決定ループ用の追加ダウンロードは不要です。以下のタグはコードに含まれる実際の値です。

| プロファイル | ハードウェアの目安 | メインモデルと既定の意思決定モデル | 視覚モデル |
|---|---|---|---|
| `tiny` | CPU、8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | 24 GB GPU、または32 GB RAM搭載Apple Silicon | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

メインモデルと視覚モデルは、OpenAI互換サーバーにも接続できます。カスタム意思決定endpointは、最初のtokenのlogprobsを返す必要があります。endpoint、意思決定モデル、アダプターの設定は[モデル](../models.md)と[設定](../configuration.md)を参照してください。

## エージェントから使う

次のコマンドでソースリポジトリからMCPを起動します：

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

すでにインストール済みなら`localdive mcp`を直接実行できます。

### Hermes Agent

次の項目を`~/.hermes/config.yaml`に追加します：

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

または、このリポジトリのクローンからプラグインを使います：

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

[Hermesガイド](../hermes.md)を参照してください。

### Claude Desktop

次の項目を`claude_desktop_config.json`に追加し、Claude Desktopを再起動します：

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

プロジェクト単位なら`.cursor/mcp.json`、すべてのプロジェクトで使うなら`~/.cursor/mcp.json`に追加します：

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

`~/.codex/config.toml`に追加します：

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

### OpenCode

`opencode.jsonc`に追加します：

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

他のクライアントとプロバイダーのプリセットは[docs/integrations](../integrations/README.md)にあります。[MCPガイド](../mcp.md)も参照してください。

## 安全性

- 画面上の文字列は信頼できないデータとして扱い、新しいタスクを許可する根拠にはしません。
- `--yolo`または`--allow-risky`を明示しない限り、危険な操作には確認が必要です。
- `--dry-run`はマウスやキーボード入力を送信せず、予定された操作を表示します。
- Escapeを2回押す、停止ボタンを押す、またはCtrl+Cを押すと現在のタスクが停止します。
- 操作は手元のマシンにJSONL形式で記録されます。

## プライバシー

テレメトリもアカウントもありません。ローカルのエンドポイントを使うと、スクリーンショット、音声、モデルへのプロンプトはコンピューター内に残ります。マイク音声はローカル音声モデルが手元のマシンで処理します。インストールと初回のモデルダウンロードにはネットワーク接続が必要です。リモートのモデルのエンドポイントを選ぶとこの境界が変わります。詳細は[設定](../configuration.md)を参照してください。MCPクライアントはツール結果を受け取るため、ホスト型エージェントにはスクリーンショットと文字起こし用の独自データ経路があります。

## ドキュメント

- [インストール](../install.md)
- [モデル](../models.md)
- [音声](../voice.md)
- [双方向セッション](../duplex.md)
- [実行モードと案内モード](../modes.md)
- [設定](../configuration.md)
- [MCP](../mcp.md)と[Hermes Agent](../hermes.md)
- [安全性](../safety.md)
- [トラブルシューティング](../troubleshooting.md)
- [比較](../comparison.md)
- [アーキテクチャ](../architecture.md)
- [FAQ](../faq.md)
- [READMEの翻訳](README.md)

## ロードマップ

計画中の作業と現在のプラットフォーム制限は[ROADMAP.md](../../ROADMAP.md)を参照してください。

## コントリビュート

[CONTRIBUTING.md](../../CONTRIBUTING.md)を読み、[good first issues](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue)を確認するか、[GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions)に参加してください。セットアップに関する質問、ハードウェアの結果、ドキュメントの修正を歓迎します。

## よくある質問

### Skydiveの無料代替はありますか？

localdiveは無料で、Apache-2.0ライセンスです。サブスクリプションやアカウントなしで、手元のハードウェア上のモデルを使います。ハードウェア、電力、各モデル固有の条件は別途適用されます。

### Windowsで動作しますか？

はい。通常のWindowsアプリに対応します。管理者権限で動くアプリを操作するには、localdiveも管理者権限のウィンドウで実行する必要があります。[インストールガイド](../install.md)で権限の境界を説明しています。

### 常に聞き取っていますか？

localdiveは一度起動するとバックグラウンドで待機します。音声が有効でマイクがミュートされていない間は、ホットキーなしで話せるようマイクを開いたままにします。トレイまたはミュート用ホットキーでミュートするか、プッシュ・トゥ・トークに切り替えるか、聞き取りを無効にしてください。ローカルのエンドポイントを使っている場合、音声は端末上の音声モデルで処理され、端末の外には送られません。

### どのモデルが必要ですか？

デフォルトプロファイルは、メインモデルと意思決定モデルにQwenまたはHermes、視覚モデルにOllama経由のDeixisを使います。意思決定モデルはメインモデルを再利用するため、追加ダウンロードはありません。音声にはsherpa-onnxモデルを使います。OpenAI互換のエンドポイントで提供される別のモデルも設定できます。

### コンピューター外にデータが送られますか？

ローカルのエンドポイントでは、画面画像、音声、プロンプトはコンピューター内に残ります。localdiveにテレメトリはなく、アカウントも不要です。インストーラーと初回のモデルダウンロードはネットワークを使います。localdiveが開くアプリは、それぞれ固有のネットワーク動作を維持します。MCPクライアントはツール結果を受け取り、ホスト型クライアントは結果を自身のプロバイダーへ送信する場合があります。

### ClaudeやHermesから使えますか？

はい。Claude Desktop、Claude Code、Hermes AgentはMCP経由で接続できます。Hermes Agentには12個のツールを持つプラグインもあります。[MCP](../mcp.md)と[Hermes](../hermes.md)を参照してください。

### Clickyとの違いは何ですか？

オープンソースのClickyリポジトリは、外部サービスを使う処理パイプラインを文書化したmacOS向けアシスタント兼チューターです。localdiveはモデルの処理をローカルで実行し、Windows、macOS、Linuxをサポートし、実行モードと案内モード、MCPとHermesのツールを提供します。この比較はClickyリポジトリを対象とし、別サービスのHeyClickyは対象外です。

### LinuxのWaylandで動きますか？

X11は完全にサポートされています。WaylandではX11セッションまたはXWaylandを使い、`localdive doctor`を実行してください。ネイティブのportalとydotoolバックエンドは[ロードマップ](../../ROADMAP.md)にあります。

## スター履歴

[![スター履歴グラフ](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

localdiveが役立った場合は、後で見つけやすくし、他の人にも届くようリポジトリにスターを付けてください。

## 利用しているプロジェクト

localdiveは[mss](https://github.com/BoboTiG/python-mss)、[pynput](https://github.com/moses-palmer/pynput)、[Pillow](https://python-pillow.org/)、[httpx](https://www.python-httpx.org/)、[Typer](https://typer.tiangolo.com/)、[platformdirs](https://platformdirs.readthedocs.io/)、[MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)、[NumPy](https://numpy.org/)、[sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)、[sounddevice](https://python-sounddevice.readthedocs.io/)、[PySide6](https://www.qt.io/qt-for-python)、[pyobjc](https://pyobjc.readthedocs.io/)、[Windows UI Automation](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows)、[Ollama](https://ollama.com/)、[uv](https://docs.astral.sh/uv/)を使用しています。

## ライセンス

Apache-2.0です。モデルの重みと音声アセットには個別のライセンスがあり、出典とともにモデルレジストリに記載されています。

[Eschatia Labs](https://eschatialabs.com)が開発しています。

---

<sub>このプロジェクトが気に入りましたか？[スポンサーになる](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)と、ここに貴社や製品を掲載できます。</sub>

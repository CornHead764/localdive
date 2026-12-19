<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">Zungumza na kompyuta yako. Inatekeleza kazi.</h1>

<p align="center">
  <b>Mbadala namba 1 wa ndani kabisa, bila malipo na wa chanzo huria wa OpenAI Skydive.</b><br>
  Inasikiliza, inajibu na kutekeleza kazi kwa kutumia modeli za ndani kwenye kifaa chako.
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->

<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="Toleo la npm" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="Leseni" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS, Windows na Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11, 3.12 na 3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="Nyota" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="Majadiliano" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#kuanza-haraka"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-sw#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#nyaraka"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-sw"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://localdive.info/media/localdive-demo-v5-en.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/sw.webp" alt="Kiolesura halisi cha localdive kikionyesha jibu kukatizwa, mandhari kubadilishwa, ombi kuandikwa na maikrofoni kunyamazishwa" width="1200">
  </a>
</p>
<p align="center"><sub>Kiolesura halisi, kipindi chenye hatua zilizopangwa.</sub></p>

<div align="center">
<details>
<summary><b>Tazama onyesho lenye simulizi (kwa Kiingereza)</b></summary>

https://github.com/user-attachments/assets/b92372a7-d7c9-4b97-8861-c4478f78353d

</details>
</div>

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="Wachangiaji"></a></p>

<p align="center"><sub>
<a href="../../README.md">English</a>&nbsp;·&nbsp;<a href="README.tr.md">Türkçe</a>&nbsp;·&nbsp;<a href="README.de.md">Deutsch</a>&nbsp;·&nbsp;<a href="README.es.md">Español</a>&nbsp;·&nbsp;<a href="README.fr.md">Français</a>&nbsp;·&nbsp;<a href="README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;<a href="README.ar.md">العربية</a>&nbsp;·&nbsp;<a href="README.sw.md"><strong>Kiswahili</strong></a>&nbsp;·&nbsp;<a href="README.hi.md">हिन्दी</a>&nbsp;·&nbsp;<a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.ja.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko.md">한국어</a>&nbsp;·&nbsp;<a href="README.md"><strong>Lugha zote</strong></a>
</sub></p>

> Ungependa kutuunga mkono? Kwa maswali kuhusu udhamini: **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**. Pia tunapokea udhamini wa GPU.

## Kuanza haraka

Sakinisha na uanzishe [Ollama](https://ollama.com) 0.12.11 au toleo jipya zaidi ili kutumia wasifu chaguo-msingi. Modeli ya uamuzi husoma logprobs za token ya kwanza. Kisha sakinisha localdive.

Njia rahisi zaidi ya kuanza kwenye mfumo wowote ni npm. Inahitaji [Node.js](https://nodejs.org) 18 au mpya zaidi, na [uv](https://docs.astral.sh/uv/getting-started/installation/) au pipx kwenye `PATH`:

```sh
npx localdive
```

Ili kuendelea kutumia amri ya `localdive`, isakinishe kwa mfumo mzima:

```sh
npm install -g localdive
```

### macOS

```sh
brew install eschatialabs/tap/localdive
```

Ukiwa na Node.js, unaweza badala yake kuendesha `npx localdive` au `npm install -g localdive`.

### Windows

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

Ukiwa na Node.js, unaweza badala yake kuendesha `npx localdive` au `npm install -g localdive`.

### Linux

```sh
brew install eschatialabs/tap/localdive
```

Ukiwa na Node.js, unaweza badala yake kuendesha `npx localdive` au `npm install -g localdive`.

Kwenye Debian au Ubuntu, sakinisha maktaba za sauti na Qt ikiwa hazipo:

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

Tumia kipindi cha X11. Kwenye Wayland, ingizo na unasa wa skrini vina vikwazo katika toleo hili.

### Mfumo wowote (npm, pnpm, Bun)

Unahitaji Node.js 18 au mpya zaidi pamoja na uv au pipx kwenye `PATH`. Zote mbili zikikosekana, kizinduzi huonyesha kiungo cha ukurasa wa kusakinisha uv.

Kwa npm, iendeshe mara moja au uisakinishe kwa mfumo mzima:

```sh
npx localdive
npm install -g localdive
```

Kwa pnpm, iendeshe mara moja au uisakinishe kwa mfumo mzima:

```sh
pnpm dlx localdive
pnpm add -g localdive
```

Kwa Bun:

```sh
bunx localdive
```

### Kutoka kwenye msimbo chanzo

Kwa uv:

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Kwa pipx:

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Kagua wasifu uliopendekezwa na uruhusu upakuaji wa modeli:

```sh
localdive setup
```

Anzisha msaidizi mara moja:

```sh
localdive up
```

Washa kuanza wakati wa kuingia kupitia trei au upau wa menyu, au endesha:

```sh
localdive autostart enable
```

Inaendelea kufanya kazi chinichini na kusikiliza, kama Skydive. Kufunga upau kunauficha tu. Tumia ikoni ya trei au upau wa menyu kuonyesha upau tena, kunyamazisha maikrofoni, kuwasha au kuzima majibu ya sauti, kuwezesha kuanza wakati wa kuingia, au kuondoka.

Kisha jaribu kazi:

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

Soma [mwongozo wa usakinishaji](../install.md) kuhusu ruhusa za mfumo, maelezo ya X11 na Wayland, na chaguo za visakinishi.

## Zungumza na kompyuta yako

Endesha `localdive up` mara moja na uzungumze. localdive hubaki tayari chinichini na huendelea kusikiliza inapofikiri, kujibu na kufanya kazi. Unaweza kuinyamazisha wakati wowote.

- **Hubaki tayari.** Ikoni ya trei au upau wa menyu huweka localdive karibu. Washa Anza wakati wa kuingia ikiwa unataka iwe tayari baada ya kila kuingia.
- **Huendelea kusikiliza.** Maikrofoni ikiwa wazi, upau unaoelea huonyesha maneno yako unapozungumza na huandika jibu kwenye skrini.
- **Majibu huonekana kwenye skrini na sauti ni hiari.** Soma jibu kwenye upau au washa spika ili ulisikie sentensi kwa sentensi.
- **Unaweza kuikatiza.** Zungumza localdive inapozungumza au kufanya kazi, nayo itasimama. Sema "stop" kughairi kazi.
- **Unaweza kuirekebisha.** Toa agizo jipya wakati wa kazi. Itaacha la awali na kutumia marekebisho yako kama muktadha.
- **Unaweza pia kuandika.** Sehemu hiyo hiyo hupokea ombi lililoandikwa.

Spika zinaweza kufanya localdive isikie sauti yake. Vipokea sauti hufanya kazi vizuri zaidi. Soma mipangilio ya [vipindi vya pande mbili](../duplex.md) na [sauti](../voice.md).

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="Upau wa kusikiliza wa localdive katika hali angavu"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="Upau wa kutenda na kielekezi cha localdive katika hali nyeusi"></td>
  </tr>
  <tr>
    <td align="center"><sub>Kusikiliza katika hali angavu</sub></td>
    <td align="center"><sub>Kutenda katika hali nyeusi</sub></td>
  </tr>
</table>
<p align="center"><sub>Imechorwa kwa FakeSession iliyojengewa ndani. Upau wa kudumu hupanuka kwa ombi na kujikunja kuwa kiashiria kidogo cha kusubiri kati ya maombi.</sub></p>

## Inachofanya

- **Mzunguko wa uamuzi** huchagua kila kitendo kwa pitio moja la mbele na uwezekano. Modeli ya lugha ya hiari huandika majibu, maandishi ya kuingiza na ujumbe wa hali unaotamkwa.
- **Hali ya Fanya** hutekeleza kazi. Inaweza kubofya, kuandika, kusogeza, kuburuta, kufungua programu na kubonyeza vitufe.
- **Hali ya Nionyeshe** huonyesha kidhibiti sahihi, huchora duara au kisanduku na kueleza hatua inayofuata. Haibofyi katika hali hii.
- **Sauti** huendelea kusikiliza, huonyesha nakala na jibu kwenye skrini, na huzungumza unapotaka.
- **MCP** huwapa mawakala wengine zana za ndani za skrini, ingizo na sauti.
- **Plugin ya Hermes Agent** hutoa zana hizo kupitia plugin asili.

Onyesha kiolesura kinachoendelea kufanya kazi, ingizo la sauti na mikato ya jumla kwa:

```sh
localdive up
```

Omba maelekezo bila uendeshaji wa kiotomatiki:

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

Elekeza ombi kwa `act`, `show`, `answer` au `ask`:

```sh
localdive run "Show me where to change the wallpaper"
```

Soma [Fanya na Nionyeshe](../modes.md), [sauti](../voice.md) na [usalama](../safety.md).

## Jinsi inavyofanya kazi

localdive ina sehemu nne za ndani. Kila moja inaweza kubadilishwa, na unaweza kutumia mchanganyiko wowote:

1. **Sauti, hiari:** VoxCPM hutoa usemi na uigaji wa sauti. Njia nyepesi ya sherpa-onnx hutumia Kokoro au Piper kuzungumza na Moonshine kusikiliza. Unaweza kuandika badala yake.
2. **Deixis, kibofya na kielekezi:** huona skrini na kuelekeza au kubofya lengo.
3. **Modeli ya uamuzi:** huchagua kila kitendo. Chagua Deem-4B kwa Kiingereza, Karar-4B kwa Kituruki, Wähler-4B kwa Kijerumani, modeli ya kawaida ya Qwen au modeli nyingine yenye logprobs.
4. **Modeli ya lugha, hiari:** huandika majibu ya sauti au maandishi, maandishi ya kuingiza na majibu ya msaidizi.

Tumia sehemu zote nne kupata msaidizi wa sauti anayesimamia kompyuta yako, au endesha kibofya pekee, yaani Deixis pamoja na modeli ya uamuzi, kupitia CLI, mteja wa MCP au Hermes.

Kwa kila kitendo, localdive hunasa skrini na kusoma mti wa ufikivu wa mfumo. Modeli ya uamuzi hupanga orodha fupi ya vitendo vilivyo na lebo katika pitio moja, na localdive husoma uwezekano kutoka token ya kwanza ya jibu. Ikiwa thamani ni `act_min_confidence` au zaidi, localdive hutenda baada ya sera ya usalama. Chini ya hapo huuliza. Visanduku vya vipengele vinavyofikika hutoa malengo, huku Deixis ikiwa njia mbadala ya kuona. Baada ya kila kitendo, localdive hukagua mabadiliko ya skrini kabla ya uamuzi unaofuata.

Mzunguko wa zamani wa modeli ya lugha wa kuita zana bado unapatikana kwa `--planner llm`. Angalia [modeli](../models.md), [usanifu](../architecture.md) na [usanidi](../configuration.md).

## localdive na Skydive

Ulinganisho huu unatumia taarifa za uzinduzi zilizochapishwa tarehe 14 Desemba 2026. localdive ni mradi huru usiohusishwa na OpenAI.

| | localdive | OpenAI Skydive |
|---|---|---|
| Mifumo | Windows, macOS, Linux | Programu ya mezani ya ChatGPT kwa macOS wakati wa uzinduzi |
| Bei | Bure, Apache-2.0 | Mipango ya Pro ya $100 au $500 kwa mwezi; watumiaji wa Business Premium pia wanastahiki |
| Maeneo | Hakuna kizuizi cha eneo | Uzinduzi wa Pro haujumuishi EEA, Uingereza na Uswisi |
| Modeli | Modeli ya uamuzi ya ndani huchagua vitendo; modeli za lugha na grounding hushughulikia maneno na malengo | Familia ya OpenAI GPT-6 kwenye wingu |
| Skrini na sauti | Hubaki kwenye kifaa chako ukitumia endpoints za ndani | Picha za skrini na sauti hutumwa kwa OpenAI |
| Chanzo huria | Apache-2.0 | Taarifa za uzinduzi zilizotajwa haziorodheshi toleo la msimbo wa chanzo |
| MCP | Seva ya MCP ya ndani na plugin ya Hermes Agent | Taarifa za uzinduzi zilizotajwa haziorodheshi kiolesura cha MCP |

Bidhaa hizi hufanya maamuzi tofauti. Soma [ulinganisho wenye vyanzo](../comparison.md) kuhusu mibadala mingine ya ndani na inayohifadhiwa.

## Modeli

Wasifu katika `src/localdive/models.toml` huchagua modeli kuu na modeli ya grounding. Modeli kuu pia ndiyo modeli ya uamuzi chaguo-msingi, kwa hiyo mzunguko wa uamuzi hauhitaji upakuaji mwingine. Lebo hizi ndizo thamani zilizowekwa kwenye msimbo.

| Wasifu | Mwongozo wa maunzi | Modeli kuu na modeli ya uamuzi chaguo-msingi | Macho |
|---|---|---|---|
| `tiny` | CPU, 8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | GPU ya 24 GB au Apple Silicon yenye 32 GB RAM | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

Unaweza pia kuunganisha modeli kuu na ya kuona kwenye seva yoyote inayolingana na OpenAI. Endpoint maalum ya uamuzi lazima irudishe logprobs za token ya kwanza. Soma [modeli](../models.md) na [usanidi](../configuration.md) kuhusu endpoints, modeli za uamuzi na adapta.

## Itumie kutoka kwa wakala wako

Anzisha MCP kutoka kwenye hazina ya msimbo chanzo kwa amri hii:

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

Usakinishaji uliopo unaweza kuendesha `localdive mcp` moja kwa moja.

### Hermes Agent

Ongeza ingizo hili kwenye `~/.hermes/config.yaml`:

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

Plugin asili inapatikana kutoka nakala ya hifadhi hii:

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

Soma [mwongozo wa Hermes](../hermes.md).

### Claude Desktop

Unganisha ingizo hili na `claude_desktop_config.json`, kisha uanzishe upya Claude Desktop:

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

Ongeza kwenye `.cursor/mcp.json` kwa mradi mmoja au `~/.cursor/mcp.json` kwa miradi yote:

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

Ongeza kwenye `~/.codex/config.toml`:

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

### OpenCode

Ongeza kwenye `opencode.jsonc`:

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

Pata wateja wengine na mipangilio ya watoa huduma katika [docs/integrations](../integrations/README.md), au soma [mwongozo wa MCP](../mcp.md).

## Usalama

- Maandishi kwenye skrini huchukuliwa kuwa data isiyoaminika na hayawezi kuidhinisha kazi mpya.
- Vitendo hatarishi vinahitaji uthibitisho isipokuwa utumie `--yolo` au `--allow-risky` kwa uwazi.
- `--dry-run` huonyesha vitendo vilivyopangwa bila kutuma ingizo la kipanya au kibodi.
- Kubonyeza Escape mara mbili, kitufe cha Simamisha au Ctrl+C husimamisha kazi ya sasa.
- Vitendo huhifadhiwa kama JSONL kwenye kifaa chako.

## Faragha

Hakuna telemetria wala akaunti. Ukitumia endpoints za ndani, picha za skrini, sauti na prompts za modeli hubaki kwenye kompyuta yako. Modeli ya sauti ya ndani huchakata sauti ya maikrofoni kwenye kifaa chako. Usakinishaji na upakuaji wa kwanza wa modeli huhitaji mtandao. Kuchagua endpoint ya mbali hubadilisha mpaka huu, kama ilivyoelezwa katika [usanidi](../configuration.md). Wateja wa MCP hupokea matokeo ya zana, hivyo wakala anayehifadhiwa ana njia yake ya data kwa picha za skrini na nakala za mazungumzo.

## Nyaraka

- [Usakinishaji](../install.md)
- [Modeli](../models.md)
- [Sauti](../voice.md)
- [Vipindi vya pande mbili](../duplex.md)
- [Fanya na Nionyeshe](../modes.md)
- [Usanidi](../configuration.md)
- [MCP](../mcp.md) na [Hermes Agent](../hermes.md)
- [Usalama](../safety.md)
- [Utatuzi wa matatizo](../troubleshooting.md)
- [Ulinganisho](../comparison.md)
- [Usanifu](../architecture.md)
- [FAQ](../faq.md)
- [Tafsiri za README](README.md)

## Ramani ya maendeleo

Soma [ROADMAP.md](../../ROADMAP.md) kuhusu kazi zilizopangwa na mipaka ya sasa ya mifumo.

## Kuchangia

Soma [CONTRIBUTING.md](../../CONTRIBUTING.md), angalia [masuala mazuri ya kuanzia](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue), au jiunge na [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions). Maswali ya usakinishaji, matokeo ya maunzi na marekebisho ya nyaraka yanakaribishwa.

## Maswali yanayoulizwa mara kwa mara

### Je, kuna mbadala wa bure wa Skydive?

localdive ni bure na ina leseni ya Apache-2.0. Inatumia modeli kwenye maunzi yako bila usajili wala akaunti. Gharama za maunzi na umeme, pamoja na masharti tofauti ya modeli, bado zinatumika.

### Je, inafanya kazi kwenye Windows?

Ndiyo. Programu za kawaida za Windows zinatumika. Ili kudhibiti programu yenye ruhusa za juu, localdive lazima pia iendeshwe kwenye dirisha lenye ruhusa hizo. [Mwongozo wa usakinishaji](../install.md) unaeleza mpaka huu wa ruhusa.

### Je, inasikiliza wakati wote?

localdive huanzishwa mara moja na hubaki tayari chinichini. Sauti ikiwa imewashwa na maikrofoni haijanyamazishwa, hubaki wazi ili uzungumze bila mkato. Inyamazishe kutoka trei au kwa mkato, badili hadi bonyeza-kuongea, au zima usikilizaji. Ukitumia endpoints za ndani, modeli ya sauti huchakata sauti kwenye kifaa chako.

### Inahitaji modeli zipi?

Wasifu chaguo-msingi hutumia Qwen au Hermes kama modeli kuu na ya uamuzi, na Deixis kupitia Ollama kwa kuona. Modeli ya uamuzi hutumia tena modeli kuu, hivyo hakuna upakuaji wa ziada. Sauti hutumia modeli za sherpa-onnx. Unaweza kusanidi modeli nyingine inayotolewa kupitia endpoint inayolingana na OpenAI.

### Je, data yoyote huondoka kwenye kompyuta yangu?

Ukitumia endpoints za ndani, picha za skrini, sauti na prompts hubaki kwenye kompyuta yako. localdive haina telemetria na haihitaji akaunti. Visakinishi na upakuaji wa kwanza wa modeli hutumia mtandao. Programu zinazofunguliwa na localdive huhifadhi tabia zao za mtandao. Wateja wa MCP hupokea matokeo ya zana, na mteja anayehifadhiwa anaweza kuyapeleka kwa mtoa huduma wake.

### Claude au Hermes wanaweza kuitumia?

Ndiyo. Claude Desktop, Claude Code na Hermes Agent wanaweza kuunganisha kupitia MCP. Hermes Agent pia ina plugin yenye zana 12. Soma [MCP](../mcp.md) na [Hermes](../hermes.md).

### Inatofautianaje na Clicky?

Hifadhi ya chanzo huria ya Clicky inaeleza msaidizi na mwalimu wa macOS ambaye mchakato wake uliorekodiwa hutumia huduma za nje. localdive huendesha mchakato wake wa modeli ndani ya kifaa, inatumia Windows, macOS na Linux, inatoa hali za Fanya na Nionyeshe na zana za MCP na Hermes. Ulinganisho huu unahusu hifadhi ya Clicky, si huduma tofauti ya HeyClicky.

### Je, Linux inafanya kazi na Wayland?

X11 inatumika kikamilifu. Kwenye Wayland, tumia kipindi cha X11 au XWayland na uendeshe `localdive doctor`. Backends asili za portal na ydotool ziko kwenye [ramani ya maendeleo](../../ROADMAP.md).

## Historia ya nyota

[![Chati ya historia ya nyota](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

Ikiwa localdive inakufaa, weka nyota kwenye hifadhi ili uipate baadaye na kuwasaidia wengine kuigundua.

## Imejengwa juu ya

localdive hutumia [mss](https://github.com/BoboTiG/python-mss), [pynput](https://github.com/moses-palmer/pynput), [Pillow](https://python-pillow.org/), [httpx](https://www.python-httpx.org/), [Typer](https://typer.tiangolo.com/), [platformdirs](https://platformdirs.readthedocs.io/), [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), [NumPy](https://numpy.org/), [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [sounddevice](https://python-sounddevice.readthedocs.io/), [PySide6](https://www.qt.io/qt-for-python), [pyobjc](https://pyobjc.readthedocs.io/), [UI Automation for Windows](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows), [Ollama](https://ollama.com/) na [uv](https://docs.astral.sh/uv/).

## Leseni

Apache-2.0. Uzito wa modeli na mali za sauti zina leseni zake, zilizoorodheshwa pamoja na vyanzo vyake kwenye sajili ya modeli.

Imeundwa na [Eschatia Labs](https://eschatialabs.com).

---

<sub>Umeupenda mradi huu? [Kuwa mfadhili](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive) na uone kampuni au bidhaa yako hapa.</sub>

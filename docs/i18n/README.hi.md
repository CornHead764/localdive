<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">अपने कंप्यूटर से बात करें। काम वह कर देगा।</h1>

<p align="center">
  <b>OpenAI Skydive का नंबर 1 पूरी तरह लोकल, मुफ़्त और ओपन सोर्स विकल्प।</b><br>
  localdive आपके अपने Mac, Windows या Linux कंप्यूटर पर चलने वाले मॉडलों से सुनता है, जवाब देता है, सही जगह पर इशारा करता है और क्लिक करता है।
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->

<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm वर्ज़न" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="लाइसेंस: Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS, Windows और Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11, 3.12 और 3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="GitHub स्टार" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="डिस्कशन" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#install"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-hi#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#documentation"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-hi"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://localdive.info/media/localdive-demo-v5-en.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/hi.webp" alt="localdive का असली इंटरफ़ेस: जवाब को बीच में रोकना, थीम बदलना, टाइप करके काम देना और म्यूट करना" width="1200">
  </a>
</p>
<p align="center"><sub>असली इंटरफ़ेस, पहले से लिखी स्क्रिप्ट वाला सेशन।</sub></p>

<div align="center">
<details>
<summary><b>आवाज़ के साथ 30 सेकंड का डेमो देखें (अंग्रेज़ी में)</b></summary>

https://github.com/user-attachments/assets/b92372a7-d7c9-4b97-8861-c4478f78353d

</details>
</div>

इसे एक बार चालू करें और बोलें। यह बैकग्राउंड में तैयार रहता है, और सोचते, जवाब देते या काम करते हुए भी आपकी बात सुनता रहता है। Claude, Cursor, Codex, Hermes Agent या कोई दूसरा MCP क्लाइंट जोड़ें, तो उस एजेंट को आपके कंप्यूटर पर स्क्रीन, इनपुट और वॉइस के टूल मिल जाते हैं।

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="localdive में योगदान देने वालों की तस्वीरें"></a></p>

<p align="center"><sub>
<a href="../../README.md">English</a>&nbsp;·&nbsp;<a href="README.tr.md">Türkçe</a>&nbsp;·&nbsp;<a href="README.de.md">Deutsch</a>&nbsp;·&nbsp;<a href="README.es.md">Español</a>&nbsp;·&nbsp;<a href="README.fr.md">Français</a>&nbsp;·&nbsp;<a href="README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;<a href="README.ar.md">العربية</a>&nbsp;·&nbsp;<a href="README.sw.md">Kiswahili</a>&nbsp;·&nbsp;<a href="README.hi.md"><strong>हिन्दी</strong></a>&nbsp;·&nbsp;<a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.ja.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko.md">한국어</a>&nbsp;·&nbsp;<a href="README.md"><strong>सभी भाषाएँ</strong></a>
</sub></p>

<p align="center"><sub>अंग्रेज़ी से अनुवादित। सुधार के सुझावों का स्वागत है।</sub></p>

> हमें सपोर्ट करना चाहते हैं? स्पॉन्सरशिप के लिए यहाँ लिखें: **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**। GPU स्पॉन्सरशिप का भी स्वागत है।

<a id="quick-start"></a><a id="install"></a><a id="तुरंत-शुरू-करें"></a>

## इंस्टॉल करें

पहले [Ollama](https://ollama.com) 0.12.11 या उससे नया वर्ज़न इंस्टॉल करके चालू करें। डिफ़ॉल्ट मॉडल इसी पर चलते हैं, और डिसीज़न मॉडल (decider) इसी से पहले token के logprobs पढ़ता है। फिर अपने सिस्टम वाली कमांड चुनें।

**Node.js 18 या उससे नए वर्ज़न वाला कोई भी OS।** ग्लोबल इंस्टॉल किए बिना एक बार चलाकर देखें:

```sh
npx localdive
```

या `localdive` कमांड को अपनी मशीन पर हमेशा के लिए रख लें:

```sh
npm install -g localdive
```

**macOS और Linux, Homebrew से:**

```sh
brew install eschatialabs/tap/localdive
```

**Windows, Scoop से** (PowerShell में):

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

Homebrew और Scoop आपके लिए uv भी इंस्टॉल कर देते हैं। npm लॉन्चर को `PATH` में uv या pipx चाहिए। दोनों न मिलें, तो वह uv के इंस्टॉलेशन पेज का लिंक दिखाता है।

<details>
<summary><strong>pnpm, Bun, uv, pipx और Linux लाइब्रेरी</strong></summary>

pnpm से, एक बार चलाएँ या ग्लोबल इंस्टॉल करें:

```sh
pnpm dlx localdive
pnpm add -g localdive
```

Bun से:

```sh
bunx localdive
```

uv से, सीधे सोर्स कोड से:

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

pipx से, सीधे सोर्स कोड से:

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Debian या Ubuntu पर ऑडियो और Qt लाइब्रेरी न हों, तो इंस्टॉल करें:

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

Linux पर X11 सेशन इस्तेमाल करें। इस रिलीज़ में Wayland पर इनपुट और स्क्रीन कैप्चर की कुछ सीमाएँ हैं।

</details>

### पहली बार चलाना

localdive को आपका हार्डवेयर जाँचने दें। वह एक मॉडल प्रोफ़ाइल चुनेगा और आपकी मंज़ूरी के बाद उसे डाउनलोड करेगा:

```sh
localdive setup
```

असिस्टेंट चालू करें। यह ट्रे या मेन्यू बार में रहता है और Skydive की तरह सुनता रहता है:

```sh
localdive up
```

अब उसे कोई काम दें:

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

साइन इन करते ही यह तैयार मिले, इसके लिए ट्रे या मेन्यू बार से "लॉगिन पर शुरू करें" चालू करें, या यह कमांड चलाएँ:

```sh
localdive autostart enable
```

बार बंद करने पर वह सिर्फ़ छिप जाता है। ट्रे या मेन्यू बार के आइकन से आप उसे वापस ला सकते हैं, माइक म्यूट कर सकते हैं, आवाज़ में जवाब चालू या बंद कर सकते हैं और ऐप से बाहर निकल सकते हैं। OS की परमिशन, X11 और Wayland, और इंस्टॉलर के सभी विकल्पों के बारे में [इंस्टॉलेशन गाइड](../install.md) में पढ़ें।

## अपने कंप्यूटर से बात करें

`localdive up` एक बार चलाएँ और बोलें। localdive बैकग्राउंड में तैयार रहता है, और सोचते, जवाब देते या काम करते हुए भी सुनता रहता है। जब चाहें, इसे म्यूट कर दें।

- **हमेशा तैयार।** ट्रे या मेन्यू बार के आइकन से localdive हमेशा आपकी पहुँच में रहता है। साइन इन के बाद अपने-आप तैयार चाहिए, तो "लॉगिन पर शुरू करें" चालू कर दें।
- **सुनता रहता है।** माइक चालू होने पर एक फ़्लोटिंग बार आपके बोलते-बोलते आपके शब्द दिखाता है और जवाब स्क्रीन पर लिखता है।
- **जवाब स्क्रीन पर दिखते हैं, आवाज़ आपकी मर्ज़ी।** जवाब बार में पढ़ें, या स्पीकर चालू करके उसे एक-एक वाक्य करके सुनें।
- **बीच में टोक सकते हैं।** वह बोल रहा हो या काम कर रहा हो, आप बोलिए और वह रुक जाएगा। काम रद्द करना हो, तो "stop" कहें।
- **उसे सुधार सकते हैं।** काम के बीच में नया निर्देश दें। वह पुराना निर्देश छोड़ देगा और आपके सुधार को ही आगे का संदर्भ मानेगा।
- **चाहें तो टाइप करें।** उसी बॉक्स में अपनी रिक्वेस्ट लिख भी सकते हैं।

स्पीकर पर localdive अपनी ही आवाज़ सुन सकता है, इसलिए हेडफ़ोन सबसे अच्छे रहते हैं। सेटिंग के लिए [डुप्लेक्स सेशन](../duplex.md) और [वॉइस](../voice.md) पढ़ें।

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="लाइट मोड में आपकी बात सुनता हुआ localdive बार"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="डार्क मोड में काम करता हुआ localdive बार और पॉइंटर"></td>
  </tr>
  <tr>
    <td align="center"><sub>लाइट मोड में सुनते समय</sub></td>
    <td align="center"><sub>डार्क मोड में काम करते समय</sub></td>
  </tr>
</table>
<p align="center"><sub>ये तस्वीरें ऐप में पहले से मौजूद FakeSession से बनाई गई हैं। बार हमेशा स्क्रीन पर रहता है: रिक्वेस्ट आने पर फैल जाता है और बाकी समय एक छोटे गोले (orb) में सिमट जाता है।</sub></p>

## यह क्या-क्या कर सकता है

- **डिसीज़न लूप** हर ऐक्शन एक ही फ़ॉरवर्ड पास में और एक प्रॉबेबिलिटी के साथ चुनता है। ब्रेन मॉडल, जो ऑप्शनल है, जवाब, टाइप करने वाला टेक्स्ट और बोलकर बताए जाने वाले स्टेटस लिखता है।
- **Do मोड** काम पूरा करके देता है। यह क्लिक, टाइप, स्क्रॉल और ड्रैग कर सकता है, ऐप खोल सकता है और कीबोर्ड की कीज़ दबा सकता है।
- **Show me मोड** सही कंट्रोल की तरफ़ इशारा करता है, उस पर घेरा या बॉक्स बनाता है और अगला कदम समझाता है। इस मोड में यह कभी क्लिक नहीं करता।
- **वॉइस** सुनती रहती है, ट्रांसक्रिप्ट और जवाब स्क्रीन पर दिखाती है, और आप चाहें तो जवाब बोलकर भी सुनाती है।
- **MCP** से दूसरे एजेंट को आपके कंप्यूटर के स्क्रीन, इनपुट और वॉइस टूल मिलते हैं।
- **Hermes Agent प्लगइन** Hermes Agent के लिए वही MCP सर्वर चालू करता है।

हमेशा चलने वाला ओवरले, वॉइस इनपुट और ग्लोबल हॉटकी आज़माने के लिए:

```sh
localdive up
```

कुछ अपने-आप कराए बिना सिर्फ़ रास्ता पूछना हो, तो:

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

किसी एक रिक्वेस्ट को `act`, `show`, `answer` या `ask` पर रूट करें:

```sh
localdive run "Show me where to change the wallpaper"
```

[Do और Show me](../modes.md), [वॉइस](../voice.md) और [सुरक्षा](../safety.md) के बारे में पढ़ें।

## यह कैसे काम करता है

localdive के चार हिस्से हैं और चारों आपके कंप्यूटर पर चलते हैं। हर हिस्सा बदला जा सकता है, और आप चाहें तो इनमें से कुछ ही इस्तेमाल करें:

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/readme/how-it-works-dark.png">
    <img src="../assets/readme/how-it-works-light.png" alt="आप बोलते या टाइप करते हैं, localdive स्क्रीन पढ़ता है, डिसीज़न मॉडल कोई ऐक्शन चुनता है या आपसे पूछता है, और Deixis या एलिमेंट बॉक्स की मदद से इशारा या क्लिक होता है। फिर लूप दोबारा शुरू होता है, और यह सब आपके कंप्यूटर पर ही होता है।" width="680">
  </picture>
</p>

1. **वॉइस (ऑप्शनल):** बोलने और आवाज़ क्लोन करने का काम VoxCPM करता है। हल्का विकल्प sherpa-onnx वाला है, जो बोलने के लिए Kokoro या Piper और सुनने के लिए Moonshine इस्तेमाल करता है। बोलने की जगह आप टाइप भी कर सकते हैं।
2. **Deixis, क्लिकर और पॉइंटर:** स्क्रीन देखता है और सही जगह पर इशारा या क्लिक करता है।
3. **डिसीज़न मॉडल:** हर ऐक्शन चुनता है। अंग्रेज़ी के लिए Deem-4B, तुर्की के लिए Karar-4B, जर्मन के लिए Wähler-4B, कोई सामान्य Qwen मॉडल, या logprobs देने वाला कोई और मॉडल लें।
4. **लैंग्वेज मॉडल (ऑप्शनल):** बोले या लिखे जाने वाले जवाब, टाइप करने वाला टेक्स्ट और असिस्टेंट के रिप्लाई तैयार करता है।

चारों को साथ चलाएँ, तो आपको ऐसा वॉइस असिस्टेंट मिलता है जो आपका कंप्यूटर चलाता है। या फिर CLI, MCP क्लाइंट या Hermes से सिर्फ़ क्लिकर (Deixis और डिसीज़न मॉडल) इस्तेमाल करें।

हर ऐक्शन के लिए localdive स्क्रीन कैप्चर करता है और OS का एक्सेसिबिलिटी ट्री पढ़ता है। डिसीज़न मॉडल लेबल वाले ऐक्शन की एक छोटी सूची को एक ही फ़ॉरवर्ड पास में स्कोर करता है, और localdive जवाब के पहले token से प्रॉबेबिलिटी पढ़ता है। प्रॉबेबिलिटी `act_min_confidence` के बराबर या उससे ज़्यादा हो, तो localdive सेफ़्टी पॉलिसी लागू करने के बाद ऐक्शन कर देता है। कम हो, तो आपसे पूछता है। कहाँ क्लिक करना है, यह एक्सेसिबल एलिमेंट के बॉक्स से पता चलता है, और जहाँ इनसे काम न चले वहाँ Deixis स्क्रीन देखकर जगह ढूँढता है। हर ऐक्शन के बाद, अगला फ़ैसला लेने से पहले, localdive देखता है कि स्क्रीन बदली या नहीं।

पुराना तरीका, जिसमें लैंग्वेज मॉडल टूल-कॉल लूप चलाता है, `--planner llm` के साथ अब भी मौजूद है। [मॉडल](../models.md), [आर्किटेक्चर](../architecture.md) और [कॉन्फ़िगरेशन](../configuration.md) देखें।

<a id="localdive-and-skydive"></a>

## Skydive से localdive की तुलना

यह तुलना 14 दिसंबर 2026 को प्रकाशित लॉन्च की जानकारी पर आधारित है। localdive एक स्वतंत्र प्रोजेक्ट है और OpenAI से इसका कोई संबंध नहीं है।

| | localdive | OpenAI Skydive |
|---|---|---|
| प्लेटफ़ॉर्म | Windows, macOS, Linux | लॉन्च के समय macOS के लिए ChatGPT डेस्कटॉप ऐप |
| कीमत | मुफ़्त, Apache-2.0 | $100 या $500 महीने वाले Pro प्लान; Business Premium वाले भी इस्तेमाल कर सकते हैं |
| इलाके | कहीं कोई रोक नहीं | लॉन्च के समय Pro रोलआउट में EEA, UK और Switzerland शामिल नहीं |
| मॉडल | आपके कंप्यूटर पर चलने वाला डिसीज़न मॉडल ऐक्शन चुनता है; लैंग्वेज और grounding मॉडल शब्द और टारगेट संभालते हैं | क्लाउड पर OpenAI GPT-6 परिवार |
| स्क्रीन और ऑडियो | लोकल endpoints के साथ आपकी मशीन पर ही रहते हैं | स्क्रीन की तस्वीरें और ऑडियो OpenAI को स्ट्रीम होते हैं |
| ओपन सोर्स | Apache-2.0 | जिस लॉन्च जानकारी का हवाला है, उसमें सोर्स कोड जारी करने का ज़िक्र नहीं है |
| MCP | लोकल MCP सर्वर और Hermes Agent प्लगइन | जिस लॉन्च जानकारी का हवाला है, उसमें MCP इंटरफ़ेस का ज़िक्र नहीं है |

दोनों प्रोडक्ट ने अलग-अलग चीज़ों को तरजीह दी है। दूसरे लोकल और होस्टेड विकल्पों के लिए [स्रोतों वाली तुलना](../comparison.md) देखें।

## मॉडल

`src/localdive/models.toml` की हर प्रोफ़ाइल एक ब्रेन मॉडल और एक grounding मॉडल चुनती है। ब्रेन मॉडल ही डिफ़ॉल्ट डिसीज़न मॉडल भी होता है, इसलिए डिसीज़न लूप के लिए अलग से कुछ डाउनलोड नहीं करना पड़ता। नीचे वही टैग हैं जो कोड में दिए गए हैं।

| प्रोफ़ाइल | हार्डवेयर | ब्रेन और डिफ़ॉल्ट डिसीज़न मॉडल | विज़न मॉडल |
|---|---|---|---|
| `tiny` | CPU, 8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | 24 GB GPU या 32 GB RAM वाला Apple Silicon | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

8 GB, 16 GB और 24 GB वाली मशीनों पर चलने वाले और भी ओपन मॉडल [मॉडल गाइड](../models.md#recommended-models-by-ram) में दिए गए हैं, हर एक के pull tag, लाइसेंस और टेस्ट के नतीजे के साथ। 8 GB और 16 GB मशीनों के लिए मॉडलों की तुलना [मॉडल पेज](https://localdive.info/models/) पर है।

चाहें तो ब्रेन और विज़न मॉडल के लिए कोई भी OpenAI-compatible सर्वर लगा सकते हैं। अपना अलग डिसीज़न endpoint इस्तेमाल करें, तो उसे पहले token के logprobs लौटाने होंगे। endpoint, डिसीज़न मॉडल और एडेप्टर की सेटिंग के लिए [मॉडल](../models.md) और [कॉन्फ़िगरेशन](../configuration.md) देखें।

<a id="use-it-from-your-agent"></a>

## अपने AI एजेंट से इस्तेमाल करें

localdive एक लोकल MCP सर्वर है, जिसमें स्क्रीन, इनपुट और वॉइस के टूल हैं। Claude, Cursor, Codex, Hermes Agent और दूसरे MCP क्लाइंट इसे इस्तेमाल कर सकते हैं। अगर localdive इंस्टॉल है, तो सर्वर की कमांड `localdive mcp` है। इंस्टॉल न हो, तो uvx इसे सीधे रिपॉज़िटरी से चला देता है:

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

<details>
<summary><strong>Hermes Agent</strong></summary>

यह एंट्री `~/.hermes/config.yaml` में जोड़ें:

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

या इस रिपॉज़िटरी के क्लोन से प्लगइन इस्तेमाल करें:

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

[Hermes गाइड](../hermes.md) देखें।

</details>

<details>
<summary><strong>Claude Desktop</strong></summary>

इसे `claude_desktop_config.json` में जोड़ें और Claude Desktop दोबारा शुरू करें:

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

किसी एक प्रोजेक्ट के लिए `.cursor/mcp.json` में, या सभी प्रोजेक्ट के लिए `~/.cursor/mcp.json` में जोड़ें:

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

इसे `~/.codex/config.toml` में जोड़ें:

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

</details>

<details>
<summary><strong>OpenCode</strong></summary>

इसे `opencode.jsonc` में जोड़ें:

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

बाकी क्लाइंट और प्रोवाइडर प्रीसेट [docs/integrations](../integrations/README.md) में मिलेंगे, या [MCP गाइड](../mcp.md) पढ़ें।

## सुरक्षा

- स्क्रीन पर लिखे टेक्स्ट को भरोसेमंद नहीं माना जाता, इसलिए वह किसी नए काम की इजाज़त नहीं दे सकता।
- जोखिम वाले ऐक्शन से पहले आपसे पुष्टि ली जाती है, जब तक आप खुद `--yolo` या `--allow-risky` न लगाएँ।
- `--dry-run` माउस या कीबोर्ड को कोई इनपुट भेजे बिना सिर्फ़ यह दिखाता है कि क्या-क्या किया जाएगा।
- दो बार Escape, Stop बटन या Ctrl+C से चल रहा काम रुक जाता है।
- सभी ऐक्शन आपकी मशीन पर JSONL के रूप में दर्ज होते हैं।

## प्राइवेसी

कोई टेलीमेट्री नहीं। कोई अकाउंट नहीं। लोकल endpoints के साथ स्क्रीनशॉट, ऑडियो और मॉडल prompts आपके कंप्यूटर पर ही रहते हैं। माइक की आवाज़ आपकी मशीन पर ही लोकल स्पीच मॉडल से प्रोसेस होती है। इंस्टॉल करने और पहली बार मॉडल डाउनलोड करने के लिए इंटरनेट चाहिए। रिमोट मॉडल endpoint चुनने पर यह बात बदल जाती है, जैसा [कॉन्फ़िगरेशन](../configuration.md) में बताया गया है। MCP क्लाइंट को टूल के नतीजे मिलते हैं, इसलिए होस्टेड एजेंट के पास स्क्रीनशॉट और ट्रांसक्रिप्ट के लिए अपना अलग डेटा रास्ता होता है।

<a id="documentation"></a><a id="दस्तावेज़"></a>

## डॉक्यूमेंटेशन

- [इंस्टॉलेशन](../install.md)
- [मॉडल](../models.md)
- [वॉइस](../voice.md)
- [डुप्लेक्स सेशन](../duplex.md)
- [Do और Show me](../modes.md)
- [कॉन्फ़िगरेशन](../configuration.md)
- [MCP](../mcp.md) और [Hermes Agent](../hermes.md)
- [सुरक्षा](../safety.md)
- [आम दिक्कतें और उनके हल](../troubleshooting.md)
- [तुलना](../comparison.md)
- [आर्किटेक्चर](../architecture.md)
- [FAQ](../faq.md)
- [README के अनुवाद](README.md)

## रोडमैप

आगे क्या आने वाला है और अभी किस प्लेटफ़ॉर्म पर क्या सीमाएँ हैं, यह [ROADMAP.md](../../ROADMAP.md) में देखें।

## योगदान दें

[CONTRIBUTING.md](../../CONTRIBUTING.md) पढ़ें, [good first issues](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue) पर नज़र डालें, या [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions) में शामिल हों। सेटअप से जुड़े सवाल, हार्डवेयर पर आपके नतीजे और डॉक्स के सुधार, सबका स्वागत है।

## अक्सर पूछे जाने वाले सवाल

### क्या Skydive का कोई मुफ़्त विकल्प है?

localdive मुफ़्त है और Apache-2.0 लाइसेंस के साथ आता है। यह आपके अपने हार्डवेयर पर मॉडल चलाता है, बिना किसी सब्सक्रिप्शन या अकाउंट के। हार्डवेयर और बिजली का खर्च आपका है, और किसी मॉडल की अलग शर्तें हों तो वे भी लागू होती हैं।

### क्या यह Windows पर चलता है?

हाँ। आम Windows ऐप के साथ यह काम करता है। अगर कोई ऐप एडमिनिस्ट्रेटर के तौर पर (elevated) चल रहा है, तो उसे कंट्रोल करने के लिए localdive को भी एडमिनिस्ट्रेटर विंडो में चलाना होगा। परमिशन की यह सीमा [इंस्टॉलेशन गाइड](../install.md) में समझाई गई है।

### क्या यह हर समय सुनता रहता है?

localdive एक बार चालू होकर बैकग्राउंड में तैयार रहता है। जब तक वॉइस चालू है और माइक म्यूट नहीं है, माइक खुला रहता है, ताकि आप बिना हॉटकी दबाए बोल सकें। ट्रे से या म्यूट हॉटकी से म्यूट करें, push-to-talk पर स्विच करें, या सुनना पूरी तरह बंद कर दें। ऑडियो लोकल स्पीच मॉडल प्रोसेस करता है, और लोकल endpoints के साथ वह आपकी मशीन से कभी बाहर नहीं जाता।

### इसे कौन-से मॉडल चाहिए?

डिफ़ॉल्ट प्रोफ़ाइलें ब्रेन और डिसीज़न मॉडल के लिए Qwen या Hermes, और विज़न के लिए Ollama के ज़रिए Deixis इस्तेमाल करती हैं। डिसीज़न का काम भी ब्रेन मॉडल ही करता है, इसलिए अलग से कुछ डाउनलोड नहीं करना पड़ता। वॉइस के लिए sherpa-onnx मॉडल हैं। चाहें तो OpenAI-compatible endpoint से चलने वाला कोई और मॉडल भी सेट कर सकते हैं।

### क्या मेरा कोई डेटा कंप्यूटर से बाहर जाता है?

लोकल endpoints के साथ स्क्रीन की तस्वीरें, ऑडियो और prompts आपके कंप्यूटर पर ही रहते हैं। localdive में न टेलीमेट्री है, न अकाउंट की ज़रूरत। इंस्टॉलर और पहली बार का मॉडल डाउनलोड इंटरनेट इस्तेमाल करते हैं। localdive जो ऐप खोलता है, वे अपने हिसाब से इंटरनेट इस्तेमाल करते रहते हैं। MCP क्लाइंट को टूल के नतीजे मिलते हैं, और होस्टेड क्लाइंट उन्हें अपने प्रोवाइडर को भेज सकता है।

### क्या Claude या Hermes इसे इस्तेमाल कर सकते हैं?

हाँ। Claude Desktop, Claude Code और Hermes Agent MCP के ज़रिए जुड़ सकते हैं। Hermes Agent के लिए 12 टूल वाला एक नेटिव प्लगइन भी है। [MCP](../mcp.md) और [Hermes](../hermes.md) देखें।

### यह Clicky से कैसे अलग है?

ओपन सोर्स Clicky रिपॉज़िटरी में macOS के लिए एक साथी और ट्यूटर ऐप है, जिसकी डॉक्यूमेंटेड पाइपलाइन बाहरी सेवाओं पर चलती है। localdive अपनी मॉडल पाइपलाइन आपके कंप्यूटर पर ही चलाता है, Windows, macOS और Linux पर काम करता है, Do और Show me मोड देता है, और MCP व Hermes के टूल भी। ध्यान रहे, यह तुलना Clicky रिपॉज़िटरी से है, अलग HeyClicky सर्विस से नहीं।

### क्या Linux पर यह Wayland में चलता है?

X11 पर पूरा सपोर्ट है। Wayland पर हों, तो X11 सेशन या XWayland इस्तेमाल करें और `localdive doctor` चलाकर जाँच लें। नेटिव portal और ydotool backends [रोडमैप](../../ROADMAP.md) में हैं।

## स्टार हिस्ट्री

[![स्टार हिस्ट्री चार्ट](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

अगर localdive आपके काम आए, तो रिपॉज़िटरी को स्टार दें। इससे आप इसे बाद में आसानी से ढूँढ पाएँगे और दूसरों को भी इसका पता चलेगा।

## किन टूल्स पर बना है

localdive [mss](https://github.com/BoboTiG/python-mss), [pynput](https://github.com/moses-palmer/pynput), [Pillow](https://python-pillow.org/), [httpx](https://www.python-httpx.org/), [Typer](https://typer.tiangolo.com/), [platformdirs](https://platformdirs.readthedocs.io/), [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), [NumPy](https://numpy.org/), [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [sounddevice](https://python-sounddevice.readthedocs.io/), [PySide6](https://www.qt.io/qt-for-python), [pyobjc](https://pyobjc.readthedocs.io/), [UI Automation for Windows](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows), [Ollama](https://ollama.com/) और [uv](https://docs.astral.sh/uv/) का इस्तेमाल करता है।

## लाइसेंस

Apache-2.0. मॉडल वेट्स और वॉइस एसेट्स के अपने अलग लाइसेंस हैं, जो उनके स्रोतों के साथ मॉडल रजिस्ट्री में दिए गए हैं।

इसे [Eschatia Labs](https://eschatialabs.com) ने बनाया है।

---

<sub>प्रोजेक्ट अच्छा लगा? [स्पॉन्सर बनें](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive) और अपनी कंपनी या प्रोडक्ट को यहाँ दिखाएँ।</sub>

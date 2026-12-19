<div dir="rtl">

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">تحدّث إلى حاسوبك. ينفّذ المهمة.</h1>

<p align="center">
  <b>البديل رقم 1 المحلي بالكامل والمجاني ومفتوح المصدر لـ OpenAI Skydive.</b><br>
  يستمع ويجيب وينفّذ المهمة باستخدام نماذج محلية على جهازك.
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->

<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="إصدار npm" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="الرخصة" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS وWindows وLinux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11 و3.12 و3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="النجوم" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="النقاشات" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#البدء-السريع"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-ar#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#التوثيق"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-ar"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://localdive.info/media/localdive-demo-v5-en.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/ar.webp" alt="عرض لواجهة localdive الحقيقية يتضمن مقاطعة الرد وتغيير السمة وكتابة طلب وكتم الميكروفون" width="1200">
  </a>
</p>
<p align="center"><sub>واجهة حقيقية، جلسة مكتوبة مسبقًا.</sub></p>

<div align="center">
<details>
<summary><b>شاهد العرض التوضيحي المصحوب بالسرد (بالإنجليزية)</b></summary>

https://github.com/user-attachments/assets/b92372a7-d7c9-4b97-8861-c4478f78353d

</details>
</div>

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="المساهمون"></a></p>

<p align="center"><sub>
<a href="../../README.md">English</a>&nbsp;·&nbsp;<a href="README.tr.md">Türkçe</a>&nbsp;·&nbsp;<a href="README.de.md">Deutsch</a>&nbsp;·&nbsp;<a href="README.es.md">Español</a>&nbsp;·&nbsp;<a href="README.fr.md">Français</a>&nbsp;·&nbsp;<a href="README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;<a href="README.ar.md"><strong>العربية</strong></a>&nbsp;·&nbsp;<a href="README.sw.md">Kiswahili</a>&nbsp;·&nbsp;<a href="README.hi.md">हिन्दी</a>&nbsp;·&nbsp;<a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.ja.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko.md">한국어</a>&nbsp;·&nbsp;<a href="README.md"><strong>كل اللغات</strong></a>
</sub></p>

> هل تريد دعمنا؟ لاستفسارات الرعاية: **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**. نقبل أيضًا الرعاية بوحدات معالجة الرسومات (GPU).

</div>

## البدء السريع

ثبّت [Ollama](https://ollama.com) 0.12.11 أو إصداراً أحدث وشغّله لاستخدام ملفات تعريف النماذج الافتراضية. يقرأ نموذج القرار قيم logprobs لأول token. بعد ذلك ثبّت localdive.

أسهل طريقة للبدء على أي نظام تشغيل هي npm. يتطلب ذلك [Node.js](https://nodejs.org) 18 أو أحدث، و[uv](https://docs.astral.sh/uv/getting-started/installation/) أو pipx في `PATH`:

```sh
npx localdive
```

للاحتفاظ بالأمر `localdive`، ثبّته على مستوى النظام:

```sh
npm install -g localdive
```

### macOS

```sh
brew install eschatialabs/tap/localdive
```

إذا كان Node.js مثبتًا، يمكنك بدلًا من ذلك تشغيل `npx localdive` أو `npm install -g localdive`.

### Windows

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

إذا كان Node.js مثبتًا، يمكنك بدلًا من ذلك تشغيل `npx localdive` أو `npm install -g localdive`.

### Linux

```sh
brew install eschatialabs/tap/localdive
```

إذا كان Node.js مثبتًا، يمكنك بدلًا من ذلك تشغيل `npx localdive` أو `npm install -g localdive`.

على Debian أو Ubuntu، ثبّت مكتبات الصوت وQt إذا كانت غير موجودة:

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

استخدم جلسة X11. في Wayland توجد قيود على الإدخال والتقاط الشاشة في هذا الإصدار.

### أي نظام تشغيل (npm وpnpm وBun)

يتطلب هذا الخيار Node.js 18 أو إصداراً أحدث، مع وجود uv أو pipx ضمن `PATH`. إذا كان كلاهما غير موجود، يعرض المشغّل رابط صفحة تثبيت uv.

باستخدام npm، شغّله مرة واحدة أو ثبّته على مستوى النظام:

```sh
npx localdive
npm install -g localdive
```

باستخدام pnpm، شغّله مرة واحدة أو ثبّته على مستوى النظام:

```sh
pnpm dlx localdive
pnpm add -g localdive
```

باستخدام Bun:

```sh
bunx localdive
```

### من المصدر

باستخدام uv:

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

باستخدام pipx:

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

راجع ملف التعريف المقترح ووافق على تنزيل النماذج:

```sh
localdive setup
```

شغّل المساعد مرة واحدة:

```sh
localdive up
```

فعّل التشغيل عند تسجيل الدخول من صينية النظام أو شريط القوائم، أو شغّل:

```sh
localdive autostart enable
```

يبقى قيد التشغيل في الخلفية ويواصل الاستماع مثل Skydive. إغلاق الشريط يخفيه فقط. من أيقونة صينية النظام أو شريط القوائم يمكنك إظهاره مجدداً، وكتم الميكروفون، وتشغيل الردود الصوتية أو إيقافها، وتفعيل التشغيل عند تسجيل الدخول، أو إنهاء البرنامج.

جرّب بعدها مهمة:

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

راجع [دليل التثبيت](../install.md) لمعرفة أذونات نظام التشغيل، وملاحظات X11 وWayland، وخيارات برامج التثبيت.

## تحدّث إلى حاسوبك

شغّل `localdive up` مرة واحدة وابدأ الكلام. يبقى localdive جاهزاً في الخلفية ويواصل الاستماع أثناء التفكير والرد والعمل. يمكنك كتمه في أي وقت.

- **يبقى جاهزاً.** تضعه أيقونة صينية النظام أو شريط القوائم في متناولك. فعّل التشغيل عند تسجيل الدخول ليكون جاهزاً بعد كل دخول.
- **يواصل الاستماع.** ما دام الميكروفون مفتوحاً، يعرض شريط عائم كلامك أثناء نطقه ويكتب الرد على الشاشة.
- **تظهر الردود على الشاشة والصوت اختياري.** اقرأ الرد في الشريط أو شغّل مكبر الصوت لسماعه جملة بعد جملة.
- **يمكنك مقاطعته.** تكلّم أثناء حديث localdive أو عمله وسيتوقف. قل "stop" لإلغاء المهمة.
- **يمكنك تصحيحه.** أعطه تعليمة جديدة أثناء المهمة فيترك السابقة ويستخدم تصحيحك كسياق.
- **يمكنك الكتابة أيضاً.** يقبل الحقل نفسه طلباً مكتوباً.

قد تجعل مكبرات الصوت localdive يسمع صوته. تعمل سماعات الرأس بصورة أفضل. اقرأ إعدادات [الجلسات مزدوجة الاتجاه](../duplex.md) و[الصوت](../voice.md).

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="شريط استماع localdive في الوضع الفاتح"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="شريط تنفيذ localdive ومؤشره في الوضع الداكن"></td>
  </tr>
  <tr>
    <td align="center"><sub>الاستماع في الوضع الفاتح</sub></td>
    <td align="center"><sub>التنفيذ في الوضع الداكن</sub></td>
  </tr>
</table>
<p align="center"><sub>عُرضت باستخدام FakeSession المضمّنة. يتسع الشريط المقيم عند ورود طلب وينكمش إلى مؤشر خمول صغير بين الطلبات.</sub></p>

## ما الذي يفعله؟

- **حلقة القرار** تختار كل إجراء بتمرير أمامي واحد واحتمال. يكتب نموذج اللغة الاختياري الردود والنص المطلوب إدخاله ورسائل الحالة المنطوقة.
- **وضع التنفيذ** ينفّذ المهمة. يمكنه النقر والكتابة والتمرير والسحب وفتح التطبيقات والضغط على المفاتيح.
- **وضع أرني** يشير إلى عنصر التحكم الصحيح، ويرسم حلقة أو إطاراً، ويشرح الخطوة التالية. لا ينقر في هذا الوضع.
- **الصوت** يواصل الاستماع ويعرض النص المنطوق والرد على الشاشة ويتحدث عندما تريد.
- **MCP** يمنح الوكلاء الآخرين أدوات محلية للشاشة والإدخال والصوت.
- **إضافة Hermes Agent** تعرض الأدوات نفسها عبر إضافة أصلية.

أظهر الواجهة التي تعمل باستمرار والإدخال الصوتي والاختصارات العامة باستخدام:

```sh
localdive up
```

اطلب إرشاداً من دون تنفيذ آلي:

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

وجّه طلباً إلى `act` أو `show` أو `answer` أو `ask`:

```sh
localdive run "Show me where to change the wallpaper"
```

اقرأ [نفّذ وأرني](../modes.md) و[الصوت](../voice.md) و[الأمان](../safety.md).

## كيف يعمل

يتكوّن localdive من أربعة مكونات محلية. يمكن تبديل كل مكوّن واستخدام أي مجموعة فرعية منها:

1. **الصوت، اختياري:** يوفر VoxCPM النطق واستنساخ الصوت. يستخدم المسار الأخف عبر sherpa-onnx كلاً من Kokoro أو Piper للنطق وMoonshine للاستماع. ويمكنك الكتابة بدلاً من ذلك.
2. **Deixis، أداة النقر والمؤشر:** يرى الشاشة ويشير إلى الهدف أو ينقر عليه.
3. **نموذج القرار:** يختار كل إجراء. اختر Deem-4B للإنجليزية، أو Karar-4B للتركية، أو Wähler-4B للألمانية، أو نموذج Qwen قياسياً، أو نموذجاً آخر يوفر logprobs.
4. **نموذج اللغة، اختياري:** يكتب الردود المنطوقة أو المعروضة، والنص المطلوب إدخاله، وردود المساعد.

استخدم المكونات الأربعة للحصول على مساعد صوتي يدير حاسوبك، أو شغّل أداة النقر وحدها، أي Deixis مع نموذج قرار، من سطر الأوامر أو عميل MCP أو Hermes.

يلتقط localdive الشاشة لكل إجراء ويقرأ شجرة إمكانية الوصول في نظام التشغيل. يقيّم نموذج القرار قائمة قصيرة من الإجراءات المسماة في تمرير واحد، ويقرأ localdive الاحتمالات من أول token في الرد. عند `act_min_confidence` أو أعلى ينفّذ localdive الإجراء بعد تطبيق سياسة الأمان. تحت هذا الحد يسألك. توفر إطارات عناصر إمكانية الوصول الأهداف، ويعمل Deixis كخيار بصري احتياطي. بعد كل إجراء يتحقق localdive من تغيّر الشاشة قبل القرار التالي.

تبقى حلقة استدعاء أدوات نموذج اللغة الأقدم متاحة عبر `--planner llm`. راجع [النماذج](../models.md) و[البنية](../architecture.md) و[الإعداد](../configuration.md).

## localdive وSkydive

تستخدم هذه المقارنة معلومات الإطلاق المنشورة في 14 ديسمبر 2026. localdive مشروع مستقل وغير تابع لـ OpenAI.

| | localdive | OpenAI Skydive |
|---|---|---|
| المنصات | Windows وmacOS وLinux | تطبيق ChatGPT المكتبي على macOS عند الإطلاق |
| السعر | مجاني، Apache-2.0 | خطط Pro بسعر $100 أو $500 شهرياً؛ مستخدمو Business Premium مؤهلون أيضاً |
| المناطق | بلا حظر إقليمي | يستثني إطلاق Pro المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا |
| النماذج | يختار نموذج قرار محلي الإجراءات؛ تعالج نماذج اللغة وgrounding الكلمات والأهداف | عائلة OpenAI GPT-6 في السحابة |
| الشاشة والصوت | يبقيان على جهازك عند استخدام endpoints محلية | تُبث صور الشاشة والصوت إلى OpenAI |
| مفتوح المصدر | Apache-2.0 | لا تذكر معلومات الإطلاق المشار إليها إصداراً للشيفرة المصدرية |
| MCP | خادم MCP محلي وإضافة Hermes Agent | لا تذكر معلومات الإطلاق المشار إليها واجهة MCP |

يتخذ المنتجان خيارات مختلفة. راجع [المقارنة الموثقة بالمصادر](../comparison.md) لمعرفة بدائل محلية ومستضافة أخرى.

## النماذج

تختار ملفات التعريف في `src/localdive/models.toml` نموذجاً رئيسياً ونموذج grounding. النموذج الرئيسي هو أيضاً نموذج القرار الافتراضي، لذلك لا تحتاج حلقة القرار إلى تنزيل إضافي. هذه الوسوم هي القيم المضمّنة في الشيفرة.

| ملف التعريف | إرشاد العتاد | النموذج الرئيسي ونموذج القرار الافتراضي | الرؤية |
|---|---|---|---|
| `tiny` | CPU، ‏8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | ‏16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | ‏GPU بسعة 24 GB أو Apple Silicon مع 32 GB RAM | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | ‏16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

يمكنك أيضاً توصيل النموذج الرئيسي ونموذج الرؤية بأي خادم متوافق مع OpenAI. يجب أن يعيد endpoint القرار المخصص logprobs لأول token. راجع [النماذج](../models.md) و[الإعداد](../configuration.md) لإعداد endpoints ونماذج القرار والمحوّلات.

## استخدمه من وكيلك

شغّل MCP من مستودع المصدر بهذا الأمر:

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

يمكن للتثبيت الموجود تشغيل `localdive mcp` مباشرة.

### Hermes Agent

أضف هذا الإدخال إلى `~/.hermes/config.yaml`:

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

تتوفر الإضافة الأصلية من نسخة مستنسخة من هذا المستودع:

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

راجع [دليل Hermes](../hermes.md).

### Claude Desktop

ادمج هذا الإدخال في `claude_desktop_config.json` ثم أعد تشغيل Claude Desktop:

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

أضفه إلى `.cursor/mcp.json` لمشروع واحد أو `~/.cursor/mcp.json` لكل المشاريع:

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

أضفه إلى `~/.codex/config.toml`:

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

### OpenCode

أضفه إلى `opencode.jsonc`:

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

اعثر على العملاء الآخرين وإعدادات المزوّدين في [docs/integrations](../integrations/README.md)، أو اقرأ [دليل MCP](../mcp.md).

## الأمان

- يُعامل نص الشاشة كبيانات غير موثوقة ولا يمكنه تفويض مهمة جديدة.
- تتطلب الإجراءات الخطرة تأكيداً إلا إذا استخدمت `--yolo` أو `--allow-risky` صراحة.
- يعرض `--dry-run` الإجراءات المخطط لها من دون إرسال إدخال للفأرة أو لوحة المفاتيح.
- يؤدي الضغط مرتين على Escape أو زر الإيقاف أو Ctrl+C إلى إيقاف المهمة الحالية.
- تُسجّل الإجراءات بصيغة JSONL على جهازك.

## الخصوصية

لا توجد قياسات عن بُعد ولا حساب. عند استخدام endpoints محلية تبقى لقطات الشاشة والصوت وprompts النماذج على حاسوبك. يعالج نموذج الكلام المحلي صوت الميكروفون على جهازك. يحتاج التثبيت وتنزيل النماذج أول مرة إلى اتصال بالشبكة. يغيّر اختيار endpoint بعيد هذا الحد، كما توضّح صفحة [الإعداد](../configuration.md). يتلقى عملاء MCP نتائج الأدوات، لذلك يملك الوكيل المستضاف مسار بيانات خاصاً به للقطات الشاشة والنصوص المنطوقة.

## التوثيق

- [التثبيت](../install.md)
- [النماذج](../models.md)
- [الصوت](../voice.md)
- [الجلسات مزدوجة الاتجاه](../duplex.md)
- [نفّذ وأرني](../modes.md)
- [الإعداد](../configuration.md)
- [MCP](../mcp.md) و[Hermes Agent](../hermes.md)
- [الأمان](../safety.md)
- [استكشاف الأخطاء](../troubleshooting.md)
- [المقارنة](../comparison.md)
- [البنية](../architecture.md)
- [الأسئلة الشائعة](../faq.md)
- [ترجمات README](README.md)

## خريطة الطريق

راجع [ROADMAP.md](../../ROADMAP.md) للأعمال المخطط لها والقيود الحالية للمنصات.

## المساهمة

اقرأ [CONTRIBUTING.md](../../CONTRIBUTING.md)، وتصفّح [المشكلات المناسبة للمساهمة الأولى](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue)، أو انضم إلى [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions). نرحب بأسئلة الإعداد ونتائج العتاد وتصحيحات التوثيق.

## الأسئلة الشائعة

### هل يوجد بديل مجاني لـ Skydive؟

localdive مجاني ومرخّص وفق Apache-2.0. يستخدم نماذج على عتادك من دون اشتراك أو حساب. تبقى تكاليف العتاد والطاقة وشروط النماذج المنفصلة سارية.

### هل يعمل على Windows؟

نعم. تطبيقات Windows العادية مدعومة. للتحكم في تطبيق يعمل بصلاحيات مرتفعة، يجب تشغيل localdive في نافذة مرتفعة الصلاحيات أيضاً. يشرح [دليل التثبيت](../install.md) حدود الأذونات.

### هل يستمع طوال الوقت؟

يبدأ localdive مرة واحدة ويبقى جاهزاً في الخلفية. عندما يكون الصوت مفعّلاً والميكروفون غير مكتوم، يبقى مفتوحاً لتتحدث من دون اختصار. اكتمه من صينية النظام أو باختصار الكتم، أو انتقل إلى وضع اضغط للتحدث، أو أوقف الاستماع. عند استخدام endpoints محلية يعالج نموذج الكلام الصوت على جهازك.

### ما النماذج التي يحتاج إليها؟

تستخدم ملفات التعريف الافتراضية Qwen أو Hermes كنموذج رئيسي ونموذج قرار افتراضي، وDeixis عبر Ollama للرؤية. يعيد نموذج القرار استخدام النموذج الرئيسي، لذلك لا يلزم تنزيل إضافي. يستخدم الصوت نماذج sherpa-onnx. ويمكنك إعداد نموذج آخر يُقدّم عبر endpoint متوافق مع OpenAI.

### هل تغادر أي بيانات حاسوبي؟

عند استخدام endpoints محلية تبقى صور الشاشة والصوت وprompts على حاسوبك. لا يتضمن localdive قياسات عن بُعد ولا يحتاج إلى حساب. تستخدم برامج التثبيت وتنزيلات النماذج الأولى الشبكة. تحتفظ التطبيقات التي يفتحها localdive بسلوكها الشبكي الخاص. يتلقى عملاء MCP نتائج الأدوات وقد يرسلها العميل المستضاف إلى مزوّده.

### هل يستطيع Claude أو Hermes استخدامه؟

نعم. يمكن لـ Claude Desktop وClaude Code وHermes Agent الاتصال عبر MCP. لدى Hermes Agent أيضاً إضافة تضم 12 أداة. راجع [MCP](../mcp.md) و[Hermes](../hermes.md).

### كيف يختلف عن Clicky؟

يصف مستودع Clicky مفتوح المصدر مساعداً ومدرّباً لنظام macOS تستخدم سلسلة المعالجة الموثقة فيه خدمات خارجية. يشغّل localdive سلسلة نماذجه محلياً، ويدعم Windows وmacOS وLinux، ويقدم وضعي التنفيذ وأرني، ويعرض أدوات MCP وHermes. تتعلق هذه المقارنة بمستودع Clicky لا بخدمة HeyClicky المنفصلة.

### هل يعمل Linux مع Wayland؟

يحظى X11 بدعم كامل. على Wayland استخدم جلسة X11 أو XWayland وشغّل `localdive doctor`. توجد backends أصلية للبوابة وydotool ضمن [خريطة الطريق](../../ROADMAP.md).

## سجل النجوم

[![مخطط سجل النجوم](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

إذا كان localdive مفيداً لك فأضف نجمة إلى المستودع لتجده لاحقاً وتساعد الآخرين على اكتشافه.

## مبني على

يستخدم localdive كلاً من [mss](https://github.com/BoboTiG/python-mss)، و[pynput](https://github.com/moses-palmer/pynput)، و[Pillow](https://python-pillow.org/)، و[httpx](https://www.python-httpx.org/)، و[Typer](https://typer.tiangolo.com/)، و[platformdirs](https://platformdirs.readthedocs.io/)، و[MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)، و[NumPy](https://numpy.org/)، و[sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)، و[sounddevice](https://python-sounddevice.readthedocs.io/)، و[PySide6](https://www.qt.io/qt-for-python)، و[pyobjc](https://pyobjc.readthedocs.io/)، و[UI Automation for Windows](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows)، و[Ollama](https://ollama.com/)، و[uv](https://docs.astral.sh/uv/).

## الرخصة

Apache-2.0. لأوزان النماذج وموارد الصوت رخصها الخاصة، وهي مدرجة مع مصادرها في سجل النماذج.

صنعته [Eschatia Labs](https://eschatialabs.com).

</div>

---

<sub>هل أعجبك هذا المشروع؟ [كن راعيًا](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive) واعرض شركتك أو منتجك هنا.</sub>

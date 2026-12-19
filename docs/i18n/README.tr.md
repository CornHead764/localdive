<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">Bilgisayarınızla konuşun. İstediğiniz işi yapar.</h1>

<p align="center">
  <b>OpenAI Skydive'ın tamamen yerel olarak çalışan, ücretsiz ve açık kaynaklı 1 numaralı alternatifi.</b><br>
  localdive, bilgisayarınızda çalışan yerel modellerle sizi dinler, size yanıt verir ve istediğiniz işi yapar.
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->

<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm sürümü" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="Lisans" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS, Windows ve Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11, 3.12 ve 3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="Yıldızlar" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="Tartışmalar" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#hızlı-başlangıç"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/tr/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-tr#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#belgeler"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/tr/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-tr"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://localdive.info/media/localdive-demo-v5-tr.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/tr.webp" alt="Yanıtı kesme, temayı değiştirme, istek yazma ve sessize alma adımlarını gösteren gerçek localdive arayüzü" width="1200">
  </a>
</p>
<p align="center"><sub>Gerçek arayüz, senaryolu oturum.</sub></p>

<div align="center">
<details>
<summary><b>Anlatımlı demoyu izleyin</b></summary>

https://github.com/user-attachments/assets/da34d2e6-b15f-401c-9997-2b272642d655

</details>
</div>

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="Katkıda bulunanlar"></a></p>

<p align="center"><sub>
<a href="../../README.md">English</a>&nbsp;·&nbsp;<a href="README.tr.md"><strong>Türkçe</strong></a>&nbsp;·&nbsp;<a href="README.de.md">Deutsch</a>&nbsp;·&nbsp;<a href="README.es.md">Español</a>&nbsp;·&nbsp;<a href="README.fr.md">Français</a>&nbsp;·&nbsp;<a href="README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;<a href="README.ar.md">العربية</a>&nbsp;·&nbsp;<a href="README.sw.md">Kiswahili</a>&nbsp;·&nbsp;<a href="README.hi.md">हिन्दी</a>&nbsp;·&nbsp;<a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.ja.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko.md">한국어</a>&nbsp;·&nbsp;<a href="README.md"><strong>Tüm diller</strong></a>
</sub></p>

> Bize destek olmak ister misiniz? Sponsorluk için: **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**. GPU sponsorluklarını da kabul ediyoruz.

## Hızlı başlangıç

Varsayılan model profillerini kullanmak için [Ollama](https://ollama.com)'nın 0.12.11 sürümünü veya daha yeni bir sürümünü kurup başlatın. Karar modeli ilk token için hesaplanan logaritmik olasılıkları (logprobs) okur. Ardından localdive'ı kurun.

Tüm işletim sistemlerinde başlamanın en kolay yolu npm kullanmaktır. [Node.js](https://nodejs.org) 18 veya daha yeni bir sürüm kurulu olmalı ve `PATH` üzerinden [uv](https://docs.astral.sh/uv/getting-started/installation/) ya da pipx'e erişilebilmelidir:

```sh
npx localdive
```

`localdive` komutunu kalıcı olarak kullanmak için sistem genelinde kurun:

```sh
npm install -g localdive
```

### macOS

```sh
brew install eschatialabs/tap/localdive
```

Homebrew, uv'yi de kurar. Node.js kullanıyorsanız bunun yerine `npx localdive` ya da `npm install -g localdive` komutlarından birini çalıştırın.

### Windows

PowerShell'de şu komutları çalıştırın:

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

Scoop, uv'yi de kurar. Node.js kullanıyorsanız bunun yerine `npx localdive` ya da `npm install -g localdive` komutlarından birini çalıştırın.

### Linux

```sh
brew install eschatialabs/tap/localdive
```

Node.js kullanıyorsanız bunun yerine `npx localdive` ya da `npm install -g localdive` komutlarından birini çalıştırın.

Debian veya Ubuntu'da ses ve Qt kitaplıkları eksikse kurun:

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

X11 oturumu kullanın. Bu sürümde Wayland oturumlarında giriş ve ekran yakalama desteği sınırlıdır.

### Her işletim sistemi (npm, pnpm, Bun)

Node.js tabanlı başlatıcılar için Node.js 18 veya daha yeni bir sürüm gerekir. Ayrıca `PATH` üzerinden uv ya da pipx'e erişilebilmelidir. Başlatıcı bu iki araçtan hiçbirini bulamazsa uv kurulum sayfasına bağlantı verir.

npm ile bir kez çalıştırın ya da sistem genelinde kurun:

```sh
npx localdive
npm install -g localdive
```

pnpm ile bir kez çalıştırın ya da sistem genelinde kurun:

```sh
pnpm dlx localdive
pnpm add -g localdive
```

Bun ile:

```sh
bunx localdive
```

### Kaynaktan

uv ile:

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

pipx ile:

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Önerilen profili inceleyin ve modellerin indirilmesini onaylayın:

```sh
localdive setup
```

Asistanı bir kez başlatın:

```sh
localdive up
```

Sistem tepsisinden veya menü çubuğundan "Oturum açılışında başlat" seçeneğini etkinleştirebilir ya da şu komutu çalıştırabilirsiniz:

```sh
localdive autostart enable
```

Çubuğu kapattığınızda yalnızca çubuk gizlenir. localdive arka planda çalışmaya devam eder. Mikrofon açıkken tıpkı Skydive gibi sizi dinlemeyi sürdürür.

Sistem tepsisindeki veya menü çubuğundaki localdive simgesini kullanarak çubuğu yeniden gösterebilir ya da mikrofonu istediğiniz an sessize alabilirsiniz. Aynı menüden sesli yanıtları açıp kapatabilir, "Oturum açılışında başlat" seçeneğini etkinleştirebilir ya da uygulamadan çıkabilirsiniz.

Ardından bir görev deneyin:

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

İşletim sistemi izinleri, X11 ve Wayland ile ilgili notlar ve kurulum seçenekleri için [kurulum kılavuzunu](../install.md) okuyun.

## Bilgisayarınızla konuşun

`localdive up` komutunu bir kez çalıştırıp konuşmaya başlayın. localdive arka planda hazır bekler. Düşünürken, yanıt verirken ve bir görevi yerine getirirken de sizi dinler. Mikrofonu istediğiniz an sessize alabilirsiniz.

- **Hazır bekler.** Sistem tepsisindeki veya menü çubuğundaki simgeden localdive'a erişebilirsiniz. Oturum açar açmaz kullanabilmek için "Oturum açılışında başlat" seçeneğini etkinleştirin.
- **Dinlemeyi sürdürür.** Mikrofon açıkken yüzen çubuk, siz konuştukça söylediklerinizi yazıya döker ve yanıtı gösterir.
- **Sesli yanıtlar isteğe bağlıdır.** Yanıtı ekrandaki çubuktan okuyabilir veya hoparlörü açıp cümle cümle dinleyebilirsiniz.
- **Sözünü kesebilirsiniz.** Siz konuşmaya başladığınızda localdive sesli yanıtını ya da o sırada yaptığı işi durdurur. Görevi iptal etmek için "dur" deyin.
- **Talimatınızı düzeltebilirsiniz.** Görev sürerken yeni bir talimat verirseniz localdive önceki görevi bırakır ve düzeltmenizi esas alır.
- **İsterseniz yazın.** Konuşmak yerine isteğinizi aynı alana yazabilirsiniz.

Hoparlör kullanıldığında localdive kendi sesini duyabilir. Kulaklık en iyi sonucu verir. Ayarlar için [çift yönlü oturumlar](../duplex.md) ve [ses](../voice.md) belgelerini okuyun.

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="Açık modda localdive dinleme çubuğu"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="Koyu modda localdive eylem çubuğu ve işaretçisi"></td>
  </tr>
  <tr>
    <td align="center"><sub>Açık modda dinleme</sub></td>
    <td align="center"><sub>Koyu modda eylem</sub></td>
  </tr>
</table>
<p align="center"><sub>Yerleşik FakeSession ile oluşturuldu. Kalıcı çubuk bir istek geldiğinde genişler, yeni bir istek beklerken küçük, yuvarlak bir simgeye dönüşür.</sub></p>

## Neler yapar?

- **Karar döngüsü** her eylemi tek bir ileri geçiş ve olasılık değeriyle seçer. İsteğe bağlı beyin modeli yanıtları, yazılacak metni ve sesli durum cümlelerini hazırlar.
- **Yap modu** görevi yerine getirir. Tıklayabilir, yazabilir, kaydırabilir, sürükleyebilir, uygulama açabilir ve tuşlara basabilir.
- **Bana göster modu** doğru denetimi işaretler, çevresine halka veya kutu çizer ve sonraki adımı açıklar. Bu modda tıklamaz.
- **Ses özelliği** sizi dinlemeyi sürdürür, konuşma dökümünü ve yanıtı ekranda gösterir, istediğinizde yanıtı seslendirir.
- **MCP** diğer ajanlara yerel ekran, giriş ve ses araçları verir.
- **Hermes Agent eklentisi** aynı MCP sunucusunu Hermes Agent için başlatır.

Kalıcı çubuğu, ses girişini ve genel klavye kısayollarını kullanmak için şu komutu çalıştırın:

```sh
localdive up
```

Otomasyon olmadan yardım isteyin:

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

Bir isteği `act`, `show`, `answer` veya `ask` rotasına yönlendirin:

```sh
localdive run "Show me where to change the wallpaper"
```

[Yap ve Bana göster](../modes.md), [ses](../voice.md) ve [güvenlik](../safety.md) belgelerini okuyun.

## Nasıl çalışır?

localdive yerel olarak çalışan dört bileşenden oluşur. Her birini değiştirebilir, yalnızca ihtiyacınız olanları kullanabilirsiniz:

1. **Ses, isteğe bağlı:** VoxCPM konuşma sentezi ve ses klonlama özellikleri sunar. Daha hafif bir seçenek olan sherpa-onnx ile konuşma sentezi için Kokoro veya Piper, konuşma tanıma için Moonshine kullanılır. İsterseniz konuşmak yerine yazabilirsiniz.
2. **Deixis, tıklayıcı ve işaretçi:** ekranı görür, hedefi işaretler veya tıklar.
3. **Karar modeli:** her eylemi seçer. İngilizce için Deem-4B, Türkçe için Karar-4B, Almanca için Wähler-4B, standart bir Qwen modeli veya logprob sağlayan başka bir model kullanabilirsiniz.
4. **Dil modeli, isteğe bağlı:** sesli ya da yazılı yanıtları, yazılacak metni ve asistan yanıtlarını hazırlar.

Dört bileşeni birlikte kullanarak bilgisayarınızı yöneten sesli bir asistan elde edebilir veya yalnızca tıklayıcıyı (Deixis ve karar modeli) CLI, MCP istemcisi ya da Hermes üzerinden çalıştırabilirsiniz.

localdive her eylem için ekran görüntüsü alır ve işletim sisteminin erişilebilirlik ağacını okur. Karar modeli kısa bir listedeki etiketli eylemleri tek bir ileri geçişte puanlar. localdive olasılıkları yanıtın ilk tokenından okur. Seçilen eylemin olasılığı `act_min_confidence` eşiğine eşitse veya eşiği aşıyorsa localdive güvenlik politikasını uyguladıktan sonra eylemi gerçekleştirir. Eşiğin altındaysa size sorar. Hedefleri belirlemek için erişilebilir öğelerin ekrandaki sınırlarını kullanır. Bu bilgiler yetersiz kaldığında hedefi görsel olarak bulmak için Deixis'e başvurur. Her eylemin ardından, bir sonraki kararı vermeden önce ekranda bir değişiklik olup olmadığını kontrol eder.

Eski dil modeli araç çağrısı döngüsü `--planner llm` ile kullanılabilir. [Modeller](../models.md), [mimari](../architecture.md) ve [yapılandırma](../configuration.md) belgelerine bakın.

## localdive ve Skydive

Bu karşılaştırma 14 Aralık 2026'da yayımlanan lansman bilgilerine dayanır. localdive bağımsız bir projedir ve OpenAI ile bağlantısı yoktur.

| | localdive | OpenAI Skydive |
|---|---|---|
| Platformlar | Windows, macOS, Linux | Lansmanda macOS için ChatGPT masaüstü uygulaması |
| Fiyat | Ücretsiz, Apache-2.0 | Aylık $100 veya $500 Pro planları; Business Premium kullanıcıları da yararlanabilir |
| Bölgeler | Bölge kısıtı yok | Lansmanda Pro dağıtımı AEA, Birleşik Krallık ve İsviçre'yi kapsamıyor |
| Modeller | Yerel bir karar modeli eylemleri seçer; dil ve grounding modelleri sözcükleri ve hedefleri işler | Bulutta OpenAI GPT-6 ailesi |
| Ekran ve ses | Yerel uç noktalarla kendi makinenizde kalır | Ekran görüntüleri ve ses OpenAI'a aktarılır |
| Açık kaynak | Apache-2.0 | Kaynak gösterilen lansman bilgilerinde bir kaynak kod sürümü yer almıyor |
| MCP | Yerel MCP sunucusu ve Hermes Agent eklentisi | Kaynak gösterilen lansman bilgilerinde MCP arayüzü yer almıyor |

İki ürünün avantajları ve sınırlamaları farklıdır. Yerel olarak veya uzak sunucularda çalışan diğer seçenekler için [kaynaklarıyla birlikte sunulan karşılaştırmaya](../comparison.md) bakın.

## Modeller

`src/localdive/models.toml` dosyasındaki profiller hangi beyin ve grounding modellerinin kullanılacağını belirler. Beyin modeli aynı zamanda varsayılan karar modelidir; karar döngüsü için ek bir indirme gerekmez. Aşağıdaki etiketler kodda kullanılan model etiketleriyle aynıdır.

| Profil | Donanım kılavuzu | Beyin ve varsayılan karar modeli | Gözler |
|---|---|---|---|
| `tiny` | CPU, 8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | 24 GB GPU veya 32 GB RAM'li Apple Silicon | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

Hem beyin hem de gözler için OpenAI uyumlu herhangi bir sunucu kullanabilirsiniz. Karar modeli için özel bir uç nokta kullanıyorsanız bu uç nokta ilk token için hesaplanan logaritmik olasılıkları döndürmelidir. Uç nokta, karar modeli ve adaptör ayarları için [modeller](../models.md) ile [yapılandırma](../configuration.md) belgelerine bakın.

## Ajanınızdan kullanın

MCP'yi kaynak deposundan şu komutla başlatın:

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

localdive zaten kuruluysa doğrudan `localdive mcp` komutunu çalıştırabilirsiniz.

### Hermes Agent

Bu girdiyi `~/.hermes/config.yaml` dosyasına ekleyin:

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

Alternatif olarak, bu depoyu klonladıktan sonra kök dizininde şu komutları çalıştırarak eklentiyi etkinleştirebilirsiniz:

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

[Hermes kılavuzuna](../hermes.md) bakın.

### Claude Desktop

Aşağıdaki girdiyi `claude_desktop_config.json` ile birleştirip Claude Desktop'ı yeniden başlatın:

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

Bir proje için `.cursor/mcp.json`, tüm projeler için `~/.cursor/mcp.json` dosyasına ekleyin:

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

`~/.codex/config.toml` dosyasına ekleyin:

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

### OpenCode

`opencode.jsonc` dosyasına ekleyin:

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

Diğer istemcileri ve sağlayıcı ön ayarlarını [docs/integrations](../integrations/README.md) altında bulabilir veya [MCP kılavuzunu](../mcp.md) okuyabilirsiniz.

## Güvenlik

- Ekrandaki metin güvenilmeyen veridir ve yeni bir göreve yetki veremez.
- Riskli eylemler, açıkça `--yolo` veya `--allow-risky` kullanmadığınız sürece onay ister.
- `--dry-run`, fare veya klavye girdisi göndermeden planlanan eylemleri gösterir.
- Geçerli görevi durdurmak için Escape tuşuna iki kez basın, Durdur düğmesine tıklayın ya da Ctrl+C tuşlarına basın.
- Eylemler makinenizde JSONL biçiminde kaydedilir.

## Gizlilik

localdive telemetri verisi toplamaz ve hesap gerektirmez. Yerel uç noktalar kullanıldığında ekran görüntüleri, ses ve model istemleri bilgisayarınızda kalır. Mikrofondan gelen sesi bilgisayarınızdaki yerel konuşma modeli işler. Kurulum ve modellerin ilk kez indirilmesi için ağ erişimi gerekir. Uzak bir model uç noktası seçerseniz hangi verilerin bilgisayarınızda kaldığı değişir. Ayrıntılar için [yapılandırma](../configuration.md) belgesine bakın. MCP istemcileri araç sonuçlarını alır. Uzak bir sunucuda çalışan bir ajan kullanıyorsanız bu sonuçlardaki ekran görüntüleri ve konuşma dökümleri o ajanın altyapısından da geçer.

## Belgeler

- [Kurulum](../install.md)
- [Modeller](../models.md)
- [Ses](../voice.md)
- [Çift yönlü oturumlar](../duplex.md)
- [Yap ve Bana göster](../modes.md)
- [Yapılandırma](../configuration.md)
- [MCP](../mcp.md) ve [Hermes Agent](../hermes.md)
- [Güvenlik](../safety.md)
- [Sorun giderme](../troubleshooting.md)
- [Karşılaştırma](../comparison.md)
- [Mimari](../architecture.md)
- [SSS](../faq.md)
- [README çevirileri](README.md)

## Yol haritası

Planlanan çalışmalar ve güncel platform sınırlamaları için [ROADMAP.md](../../ROADMAP.md) dosyasına bakın.

## Katkıda bulunma

[CONTRIBUTING.md](../../CONTRIBUTING.md) dosyasını okuyun, [good first issues](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue) etiketli konulara göz atın veya [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions) üzerinden katılın. Kurulum soruları, donanım sonuçları ve belge düzeltmeleri değerlidir.

## Sık sorulan sorular

### Skydive'ın ücretsiz bir alternatifi var mı?

localdive ücretsizdir ve Apache-2.0 lisansına sahiptir. Modeller kendi donanımınızda çalışır. Abonelik veya hesap gerekmez. Donanım ve elektrik maliyetlerini yine de hesaba katmalısınız. Varsa modellere özgü kullanım koşulları da geçerlidir.

### Windows'ta çalışır mı?

Evet. Standart Windows uygulamaları desteklenir. Yönetici yetkileriyle çalışan bir uygulamayı denetlemek için localdive'ı da yönetici olarak açtığınız bir terminal penceresinde çalıştırmalısınız. [Kurulum kılavuzu](../install.md) bu yetki gereksinimini açıklar.

### Sürekli dinler mi?

localdive'ı bir kez başlatmanız yeterlidir. Arka planda hazır bekler. Ses özelliği etkinse ve mikrofonu sessize almadıysanız mikrofon açık kalır. Böylece herhangi bir kısayol tuşuna basmadan konuşabilirsiniz. Mikrofonu istediğiniz an sistem tepsisindeki simgeden veya klavye kısayoluyla sessize alabilirsiniz. İsterseniz bas-konuş moduna geçebilir ya da dinlemeyi kapatabilirsiniz. Yerel uç noktalar kullandığınızda sesiniz yerel konuşma modeli tarafından işlenir ve bilgisayarınızdan çıkmaz.

### Hangi modellere ihtiyaç duyar?

Varsayılan profillerde Qwen veya Hermes hem beyin hem de karar modeli olarak kullanılır. Bu nedenle karar modeli için ek bir indirme gerekmez. Görsel hedefleri bulmak için Ollama üzerinden Deixis kullanılır. Ses özelliği sherpa-onnx modellerini kullanır. OpenAI uyumlu bir uç noktadan sunulan başka bir modeli de yapılandırabilirsiniz.

### Bilgisayarımdan herhangi bir veri çıkar mı?

Yerel uç noktalar kullanıldığında ekran görüntüleri, ses ve istemler bilgisayarınızda kalır. localdive telemetri verisi toplamaz ve hesap gerektirmez. Kurulum programları ve ilk model indirmeleri için ağ bağlantısı gerekir. localdive'ın açtığı uygulamalar ağı her zamanki gibi kullanır. MCP istemcileri araç sonuçlarını alır. Uzak bir sunucuda çalışan bir istemci bu sonuçları kendi sağlayıcısına iletebilir.

### Claude veya Hermes kullanabilir mi?

Evet. Claude Desktop, Claude Code ve Hermes Agent MCP üzerinden bağlanabilir. Hermes Agent ayrıca 12 araçlı bir eklentiye sahiptir. [MCP](../mcp.md) ve [Hermes](../hermes.md) belgelerine bakın.

### Clicky'den farkı nedir?

Clicky, belgelerine göre harici hizmetlerden yararlanan açık kaynaklı bir macOS yardımcısı ve eğitmenidir. localdive ise modellerini yerel olarak çalıştırır ve Windows, macOS ve Linux'u destekler. Yap ve Bana göster modlarını sunar, MCP ve Hermes araçlarını kullanıma açar. Bu karşılaştırma ayrı bir hizmet olan HeyClicky'yi değil, Clicky deposunu esas alır.

### Linux'ta Wayland ile çalışır mı?

X11 tam olarak desteklenir. Wayland'de X11 oturumu veya XWayland kullanın ve `localdive doctor` çalıştırın. Yerel portal ve ydotool arka uçları [yol haritasındadır](../../ROADMAP.md).

## Yıldız geçmişi

[![Yıldız geçmişi grafiği](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

localdive işinize yarıyorsa depoyu daha sonra bulmak ve başkalarının keşfetmesine yardımcı olmak için yıldızlayın.

## Kullandığı projeler

localdive; [mss](https://github.com/BoboTiG/python-mss), [pynput](https://github.com/moses-palmer/pynput), [Pillow](https://python-pillow.org/), [httpx](https://www.python-httpx.org/), [Typer](https://typer.tiangolo.com/), [platformdirs](https://platformdirs.readthedocs.io/), [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), [NumPy](https://numpy.org/), [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [sounddevice](https://python-sounddevice.readthedocs.io/), [PySide6](https://www.qt.io/qt-for-python), [pyobjc](https://pyobjc.readthedocs.io/), [Windows UI Automation](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows), [Ollama](https://ollama.com/) ve [uv](https://docs.astral.sh/uv/) projelerini kullanır.

## Lisans

Apache-2.0. Model ağırlıkları ile ses varlıklarının kendi lisansları vardır ve kaynakları model kayıt defterinde listelenir.

[Eschatia Labs](https://eschatialabs.com) tarafından geliştirildi.

---

<sub>Bu projeyi beğendiniz mi? [Sponsor olun](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive), şirketiniz ya da ürününüz burada yer alsın.</sub>

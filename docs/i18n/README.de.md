<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">Sprechen Sie mit Ihrem Computer. Er erledigt die Aufgabe.</h1>

<p align="center">
  <b>Die Nr. 1 unter den vollständig lokalen, kostenlosen Open-Source-Alternativen zu OpenAI Skydive.</b><br>
  localdive hört zu, antwortet, zeigt auf Elemente und klickt mit Modellen, die direkt auf Ihrem Mac-, Windows- oder Linux-Rechner laufen.
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->
<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm-Version" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="Lizenz: Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS, Windows und Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11, 3.12 und 3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="GitHub-Sterne" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="Diskussionen" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#install"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/de/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-de#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#dokumentation"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/de/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-de"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://localdive.info/media/localdive-demo-v5-de.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/de.webp" alt="Echte localdive-Oberfläche: unterbrochene Antwort, Designwechsel, Texteingabe und Stummschaltung" width="1200">
  </a>
</p>
<p align="center"><sub>Echte Oberfläche, geskriptete Sitzung.</sub></p>

<div align="center">
<details>
<summary><b>30-Sekunden-Demo mit Ton ansehen</b></summary>

https://github.com/user-attachments/assets/188d2115-bb55-44c1-8296-32d19592f8a0

</details>
</div>

Einmal starten und einfach sprechen. localdive bleibt im Hintergrund bereit und hört weiter zu, während es nachdenkt, antwortet und arbeitet. Verbinden Sie Claude, Cursor, Codex, Hermes Agent oder einen anderen MCP-Client, erhält dieser Agent lokale Werkzeuge für Bildschirm, Eingabe und Sprache.

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="Avatare aller Mitwirkenden an localdive"></a></p>

<p align="center"><sub>
  <a href="../../README.md">English</a>&nbsp;·&nbsp;
  <a href="README.tr.md">Türkçe</a>&nbsp;·&nbsp;
  <a href="README.de.md"><strong>Deutsch</strong></a>&nbsp;·&nbsp;
  <a href="README.es.md">Español</a>&nbsp;·&nbsp;
  <a href="README.fr.md">Français</a>&nbsp;·&nbsp;
  <a href="README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;
  <a href="README.ar.md">العربية</a>&nbsp;·&nbsp;
  <a href="README.sw.md">Kiswahili</a>&nbsp;·&nbsp;
  <a href="README.hi.md">हिन्दी</a>&nbsp;·&nbsp;
  <a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;
  <a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;
  <a href="README.ja.md">日本語</a>&nbsp;·&nbsp;
  <a href="README.ko.md">한국어</a>&nbsp;·&nbsp;
  <a href="README.md"><strong>Alle Sprachen</strong></a>
</sub></p>

> Sie möchten uns unterstützen? Sponsoring-Anfragen richten Sie gern an **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**. Wir freuen uns auch über GPU-Sponsoring.

<a id="quick-start"></a><a id="install"></a><a id="schnellstart"></a>

## Installation

Installieren und starten Sie zuerst [Ollama](https://ollama.com) 0.12.11 oder neuer. Die Standardmodelle laufen darüber, und das Entscheidungsmodell liest dort die Logprobs des ersten Tokens. Wählen Sie anschließend den Befehl für Ihr System.

**Jedes Betriebssystem mit Node.js 18 oder neuer.** Einmalig ohne globale Installation ausprobieren:

```sh
npx localdive
```

Oder den Befehl `localdive` dauerhaft auf Ihrem Rechner installieren:

```sh
npm install -g localdive
```

**macOS und Linux mit Homebrew:**

```sh
brew install eschatialabs/tap/localdive
```

**Windows mit Scoop** (in PowerShell):

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

Homebrew und Scoop installieren uv automatisch mit. Der npm-Starter benötigt uv oder pipx im `PATH` und verweist auf die Installationsseite von uv, falls beides fehlt.

<details>
<summary><strong>pnpm, Bun, uv, pipx und Linux-Bibliotheken</strong></summary>

Mit pnpm einmal ausführen oder global installieren:

```sh
pnpm dlx localdive
pnpm add -g localdive
```

Mit Bun:

```sh
bunx localdive
```

Aus dem Quellcode mit uv:

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Aus dem Quellcode mit pipx:

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Unter Debian oder Ubuntu installieren Sie fehlende Audio- und Qt-Bibliotheken:

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

Verwenden Sie unter Linux eine X11-Sitzung. Unter Wayland sind Eingabe und Bildschirmaufnahme in diesem Release noch eingeschränkt.

</details>

### Erster Start

Lassen Sie localdive Ihre Hardware prüfen, ein Modellprofil vorschlagen und die Modelle nach Ihrer Bestätigung herunterladen:

```sh
localdive setup
```

Starten Sie den Assistenten. Wie Skydive bleibt er im Infobereich bzw. in der Menüleiste aktiv und hört weiter zu:

```sh
localdive up
```

Geben Sie ihm anschließend eine erste Aufgabe:

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

Wenn localdive nach dem Anmelden automatisch bereit sein soll, aktivieren Sie „Bei Anmeldung starten“ über den Infobereich bzw. die Menüleiste oder führen Sie aus:

```sh
localdive autostart enable
```

Das Schließen der Leiste blendet sie nur aus. Über das Symbol im Infobereich oder in der Menüleiste holen Sie sie zurück, schalten das Mikrofon stumm, aktivieren oder deaktivieren Sprachantworten und beenden localdive. Der [Installationsleitfaden](../install.md) erklärt Betriebssystemberechtigungen, X11 und Wayland sowie sämtliche Installationsoptionen.

## Sprechen Sie mit Ihrem Computer

Starten Sie `localdive up` einmal und sprechen Sie einfach los. localdive bleibt im Hintergrund bereit und hört auch während des Nachdenkens, Antwortens und Arbeitens weiter zu. Sie können es jederzeit stummschalten.

- **Bleibt bereit.** Über das Symbol im Infobereich oder in der Menüleiste bleibt localdive immer in Reichweite. Aktivieren Sie „Bei Anmeldung starten“, wenn es direkt nach dem Login bereitstehen soll.
- **Hört weiter zu.** Solange das Mikrofon aktiv ist, zeigt eine schwebende Leiste Ihre Worte live beim Sprechen und schreibt die Antwort direkt auf den Bildschirm.
- **Antworten erscheinen auf dem Bildschirm. Sprachausgabe ist optional.** Lesen Sie die Antwort in der Leiste mit oder schalten Sie den Lautsprecher ein, um sie Satz für Satz vorgelesen zu bekommen.
- **Jederzeit unterbrechbar.** Sprechen Sie einfach dazwischen, während localdive redet oder arbeitet. Es hält sofort an. Mit „Stopp“ brechen Sie eine laufende Aufgabe ab.
- **Direkt korrigierbar.** Eine neue Anweisung während einer Aufgabe verwirft den alten Schritt und übernimmt Ihre Korrektur direkt als Kontext.
- **Tippen, wann immer Sie möchten.** Dasselbe Eingabefeld nimmt auch getippte Anfragen entgegen.

Über Lautsprecher kann localdive seine eigene Stimme hören. Kopfhörer funktionieren am zuverlässigsten. Alle Einstellungen dazu finden Sie unter [Duplex-Sitzungen](../duplex.md) und [Sprache](../voice.md).

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="Zuhörleiste von localdive im hellen Design"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="Aktionsleiste und Zeiger von localdive im dunklen Design"></td>
  </tr>
  <tr>
    <td align="center"><sub>Zuhören im hellen Design</sub></td>
    <td align="center"><sub>Ausführen im dunklen Design</sub></td>
  </tr>
</table>
<p align="center"><sub>Gerendert mit der integrierten FakeSession. Die dauerhafte Leiste klappt bei einer Anfrage auf und schrumpft dazwischen zu einem kleinen Bereitschaftspunkt.</sub></p>

## Was localdive kann

- **Entscheidungsschleife:** Wählt jede Aktion in einem einzigen Forward-Pass anhand ihrer Wahrscheinlichkeit. Das optionale Sprachmodell formuliert Antworten, einzugebenden Text und gesprochene Statusmeldungen.
- **Ausführen-Modus (Do):** Erledigt Aufgaben direkt auf Ihrem Rechner: Klicken, Tippen, Scrollen, Ziehen, Öffnen von Apps und Tastendrücke.
- **Zeig-es-mir-Modus (Show me):** Zeigt auf das richtige Bedienelement, zeichnet einen Ring oder Rahmen und erklärt den nächsten Schritt. In diesem Modus klickt localdive niemals selbst.
- **Sprache:** Hört fortlaufend zu, zeigt Transkript und Antwort auf dem Bildschirm an und spricht Antworten auf Wunsch vor.
- **MCP:** Stellt anderen KI-Agenten lokale Werkzeuge für Bildschirm, Eingabe und Sprache bereit.
- **Hermes-Agent-Plugin:** Startet denselben MCP-Server direkt für Hermes Agent.

Die dauerhaft laufende Oberfläche, Spracheingabe und globalen Tastenkürzel starten Sie mit:

```sh
localdive up
```

Anleitung ohne Automatisierung anfordern:

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

Eine Anfrage automatisch an `act`, `show`, `answer` oder `ask` weiterleiten:

```sh
localdive run "Show me where to change the wallpaper"
```

Weitere Details finden Sie unter [Ausführen und Zeig es mir](../modes.md), [Sprache](../voice.md) und [Sicherheit](../safety.md).

## So funktioniert es

localdive besteht aus vier lokalen Bausteinen. Jeder davon ist austauschbar, und Sie können auch beliebige Teilmengen verwenden:

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/readme/how-it-works-dark.png">
    <img src="../assets/readme/how-it-works-light.png" alt="Sie sprechen oder tippen, localdive liest den Bildschirm, das Entscheidungsmodell wählt eine Aktion oder fragt nach, und Deixis oder die Elementkoordinaten zeigen auf das Ziel oder klicken darauf. Dann beginnt die Schleife erneut, komplett auf Ihrem Rechner." width="680">
  </picture>
</p>

1. **Sprache (optional):** VoxCPM liefert Sprachsynthese und Stimmklonen. Der leichtgewichtigere sherpa-onnx-Pfad nutzt Kokoro oder Piper zum Sprechen und Moonshine zum Zuhören. Alternativ können Sie jederzeit tippen.
2. **Deixis (Klicker und Zeiger):** Sieht den Bildschirm und zeigt auf das Ziel oder klickt darauf.
3. **Entscheidungsmodell:** Wählt jede einzelne Aktion. Nutzen Sie Deem-4B für Englisch, Karar-4B für Türkisch, Wähler-4B für Deutsch, ein unverändertes Qwen-Modell oder ein anderes Modell mit Logprobs.
4. **Sprachmodell (optional):** Schreibt gesprochene oder angezeigte Antworten, einzugebenden Text und Assistenten-Antworten.

Nutzen Sie alle vier Bausteine zusammen als Sprachassistenten für Ihren Computer, oder starten Sie nur den Klicker (Deixis plus Entscheidungsmodell) über die CLI, einen MCP-Client oder Hermes.

Vor jeder Aktion erfasst localdive den Bildschirm und liest den Accessibility-Tree (Barrierefreiheitsbaum) des Betriebssystems aus. Das Entscheidungsmodell bewertet eine kurze Liste beschrifteter Aktionen in einem einzigen Forward-Pass, und localdive liest die Wahrscheinlichkeiten direkt aus dem ersten Antworttoken ab. Ab `act_min_confidence` führt localdive die Aktion nach Prüfung der Sicherheitsrichtlinie aus; darunter fragt es bei Ihnen nach. Elementkoordinaten aus dem Accessibility-Tree liefern die Klickziele, mit Deixis als visueller Rückfallebene. Nach jeder Aktion prüft localdive auf eine Bildschirmänderung, bevor die nächste Entscheidung fällt.

Die ältere Werkzeugschleife des Sprachmodells bleibt über `--planner llm` weiterhin verfügbar. Siehe [Modelle](../models.md), [Architektur](../architecture.md) und [Konfiguration](../configuration.md).

<a id="localdive-and-skydive"></a>

## localdive im Vergleich zu Skydive

Dieser Vergleich stützt sich auf die am 14. Dezember 2026 veröffentlichten Angaben zum Start. localdive ist ein unabhängiges Projekt und steht in keiner Verbindung zu OpenAI.

| | localdive | OpenAI Skydive |
|---|---|---|
| Plattformen | Windows, macOS, Linux | Zum Start die ChatGPT-Desktop-App für macOS |
| Preis | Kostenlos, Apache-2.0 | Pro-Tarife für $100 oder $500 pro Monat; Business-Premium-Nutzer sind ebenfalls berechtigt |
| Regionen | Keine regionale Sperre | Der Pro-Rollout schließt zum Start den EWR, das Vereinigte Königreich und die Schweiz aus |
| Modelle | Ein lokales Entscheidungsmodell wählt Aktionen; Sprach- und Grounding-Modelle übernehmen Text und Zielerkennung | OpenAI GPT-6-Familie in der Cloud |
| Bildschirm und Audio | Bleiben bei lokalen Endpunkten auf Ihrem Rechner | Bildschirmbilder und Audio werden an OpenAI gestreamt |
| Open Source | Apache-2.0 | In den zitierten Startangaben ist keine Quellcode-Veröffentlichung aufgeführt |
| MCP | Lokaler MCP-Server sowie ein Hermes-Agent-Plugin | In den zitierten Startangaben ist keine MCP-Schnittstelle aufgeführt |

Beide Produkte setzen unterschiedliche Schwerpunkte. Weitere lokale und gehostete Alternativen finden Sie im [belegten Vergleich](../comparison.md).

## Modelle

Profile in `src/localdive/models.toml` wählen ein Sprachmodell (Brain) und ein Grounding-Modell (Eyes). Das Sprachmodell dient zugleich als Standard-Entscheidungsmodell, sodass die Entscheidungsschleife keinen zusätzlichen Download benötigt. Die folgenden Tags entsprechen den im Code hinterlegten Werten.

| Profil | Hardware-Empfehlung | Sprachmodell und Standard-Entscheidungsmodell | Augen |
|---|---|---|---|
| `tiny` | CPU, 8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | 24-GB-GPU oder Apple Silicon mit 32 GB RAM | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

Weitere offene Modelle für Rechner mit 8 GB, 16 GB und 24 GB RAM finden Sie im [Modell-Leitfaden](../models.md#recommended-models-by-ram), jeweils mit Pull-Tag, Lizenz und Testergebnis. Die [Modellseite](https://localdive.info/models/) vergleicht die Modelle für 8-GB- und 16-GB-Rechner.

Sie können Brain und Eyes auch mit jedem OpenAI-kompatiblen Server verbinden. Ein eigener Endpunkt für das Entscheidungsmodell muss Logprobs für das erste Token zurückgeben. [Modelle](../models.md) und [Konfiguration](../configuration.md) dokumentieren Endpunkte, Entscheidungsmodelle und Adapter.

<a id="use-it-from-your-agent"></a>

## Nutzung über Ihren KI-Agenten

localdive ist ein lokaler MCP-Server mit Werkzeugen für Bildschirm, Eingabe und Sprache. Claude, Cursor, Codex, Hermes Agent und weitere MCP-Clients können ihn direkt anbinden. Ist localdive bereits installiert, lautet der Serverbefehl `localdive mcp`. Ohne Installation startet uvx ihn direkt aus dem Repository:

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

<details>
<summary><strong>Hermes Agent</strong></summary>

Fügen Sie diesen Eintrag in `~/.hermes/config.yaml` ein:

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

Oder nutzen Sie das Plugin aus einem Klon dieses Repositorys:

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

Siehe den [Hermes-Leitfaden](../hermes.md).

</details>

<details>
<summary><strong>Claude Desktop</strong></summary>

In `claude_desktop_config.json` einfügen und Claude Desktop neu starten:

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

Für ein Projekt in `.cursor/mcp.json` oder global in `~/.cursor/mcp.json` einfügen:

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

In `~/.codex/config.toml` einfügen:

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

</details>

<details>
<summary><strong>OpenCode</strong></summary>

In `opencode.jsonc` einfügen:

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

Weitere Clients und Anbieter-Presets finden Sie unter [docs/integrations](../integrations/README.md) oder im [MCP-Leitfaden](../mcp.md).

## Sicherheit

- Text auf dem Bildschirm wird als nicht vertrauenswürdige Eingabe behandelt und kann keine neue Aufgabe autorisieren.
- Riskante Aktionen erfordern eine Bestätigung, sofern Sie nicht ausdrücklich `--yolo` oder `--allow-risky` übergeben.
- `--dry-run` zeigt die geplanten Aktionen an, ohne Maus- oder Tastatureingaben auszuführen.
- Zweimal Escape, die Stopptaste oder Ctrl+C bricht die aktuelle Aufgabe ab.
- Aktionen werden lokal auf Ihrem Rechner als JSONL protokolliert.

## Datenschutz

Keine Telemetrie. Kein Konto. Mit lokalen Endpunkten bleiben Bildschirmaufnahmen, Audio und Prompts auf Ihrem Computer. Mikrofonaudio wird lokal vom Sprachmodell auf Ihrem Rechner verarbeitet. Installation und erste Modelldownloads benötigen Netzwerkzugriff. Ein entfernter Modellendpunkt verschiebt diese Grenze, wie in der [Konfiguration](../configuration.md) beschrieben. MCP-Clients empfangen Werkzeugergebnisse, sodass ein gehosteter Agent seinen eigenen Datenpfad für Screenshots und Transkripte hat.

<a id="documentation"></a>

## Dokumentation

- [Installation](../install.md)
- [Modelle](../models.md)
- [Sprache](../voice.md)
- [Duplex-Sitzungen](../duplex.md)
- [Ausführen und Zeig es mir](../modes.md)
- [Konfiguration](../configuration.md)
- [MCP](../mcp.md) und [Hermes Agent](../hermes.md)
- [Sicherheit](../safety.md)
- [Fehlerbehebung](../troubleshooting.md)
- [Vergleich](../comparison.md)
- [Architektur](../architecture.md)
- [FAQ](../faq.md)
- [README-Übersetzungen](README.md)

## Roadmap

Geplante Funktionen und aktuelle Plattformeinschränkungen stehen in [ROADMAP.md](../../ROADMAP.md).

## Mitwirken

Lesen Sie [CONTRIBUTING.md](../../CONTRIBUTING.md), stöbern Sie in den [Good First Issues](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue) oder beteiligen Sie sich an den [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions). Fragen zur Einrichtung, Hardware-Erfahrungen und Dokumentationskorrekturen sind jederzeit willkommen.

## Häufige Fragen

### Gibt es eine kostenlose Alternative zu Skydive?

localdive ist kostenlos und unter Apache-2.0 lizenziert. Es nutzt Modelle auf Ihrer eigenen Hardware, ganz ohne Abo oder Konto. Kosten für Hardware und Strom sowie etwaige separate Modell-Lizenzen bleiben davon unberührt.

### Funktioniert es unter Windows?

Ja. Reguläre Windows-Anwendungen werden unterstützt. Um eine Anwendung mit Administratorrechten zu steuern, muss localdive ebenfalls mit erhöhten Rechten gestartet werden. Der [Installationsleitfaden](../install.md) erklärt diese Berechtigungsgrenze.

### Hört es ständig zu?

localdive startet einmal und bleibt im Hintergrund bereit. Solange Sprache aktiv und das Mikrofon nicht stummgeschaltet ist, bleibt es offen, damit Sie ohne Tastenkürzel sprechen können. Schalten Sie es über den Infobereich oder das Stummschaltkürzel stumm, wechseln Sie zu Push-to-Talk oder deaktivieren Sie das Zuhören ganz. Audiodaten werden vom lokalen Sprachmodell verarbeitet und verlassen Ihren Rechner bei lokalen Endpunkten nicht.

### Welche Modelle werden benötigt?

Die Standardprofile nutzen Qwen oder Hermes als Sprach- und Standard-Entscheidungsmodell sowie Deixis als Augenmodell über Ollama. Das Entscheidungsmodell nutzt dasselbe Modell wie das Sprachmodell, sodass kein zusätzlicher Download anfällt. Für Sprache kommen sherpa-onnx-Modelle zum Einsatz. Sie können auch jedes andere Modell über einen OpenAI-kompatiblen Endpunkt konfigurieren.

### Verlassen Daten meinen Computer?

Bei lokalen Endpunkten bleiben Bildschirmbilder, Audio und Prompts auf Ihrem Rechner. localdive sammelt keine Telemetrie und benötigt kein Konto. Installationsprogramme und erste Modelldownloads nutzen das Netzwerk. Anwendungen, die localdive öffnet, behalten ihr eigenes Netzwerkverhalten. MCP-Clients erhalten Werkzeugergebnisse, und ein gehosteter Client kann diese an seinen Anbieter weiterleiten.

### Können Claude oder Hermes localdive verwenden?

Ja. Claude Desktop, Claude Code und Hermes Agent lassen sich über MCP verbinden. Hermes Agent bringt zusätzlich ein natives Plugin mit 12 Werkzeugen mit. Siehe [MCP](../mcp.md) und [Hermes](../hermes.md).

### Worin unterscheidet es sich von Clicky?

Das Open-Source-Repository Clicky ist ein macOS-Begleiter und Tutor, dessen dokumentierte Pipeline externe Dienste verwendet. localdive führt seine Modell-Pipeline lokal aus, unterstützt Windows, macOS und Linux, bietet die Modi „Ausführen“ und „Zeig es mir“ sowie MCP- und Hermes-Werkzeuge. Dieser Vergleich bezieht sich auf das Clicky-Repository und nicht auf den separaten Dienst HeyClicky.

### Funktioniert Linux unter Wayland?

X11 wird vollständig unterstützt. Nutzen Sie unter Wayland eine X11-Sitzung oder XWayland und prüfen Sie die Umgebung mit `localdive doctor`. Native Portal- und ydotool-Backends stehen auf der [Roadmap](../../ROADMAP.md).

## Star History

[![Star-History-Diagramm](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

Wenn Ihnen localdive weiterhilft, geben Sie dem Repository gern einen Stern. So finden Sie es leicht wieder und helfen anderen, es zu entdecken.

## Verwendete Projekte

localdive basiert auf [mss](https://github.com/BoboTiG/python-mss), [pynput](https://github.com/moses-palmer/pynput), [Pillow](https://python-pillow.org/), [httpx](https://www.python-httpx.org/), [Typer](https://typer.tiangolo.com/), [platformdirs](https://platformdirs.readthedocs.io/), dem [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), [NumPy](https://numpy.org/), [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [sounddevice](https://python-sounddevice.readthedocs.io/), [PySide6](https://www.qt.io/qt-for-python), [pyobjc](https://pyobjc.readthedocs.io/), [UI Automation für Windows](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows), [Ollama](https://ollama.com/) und [uv](https://docs.astral.sh/uv/).

## Lizenz

Apache-2.0. Modellgewichte und Sprachressourcen unterliegen eigenen Lizenzen, die zusammen mit ihren Quellen in der Modell-Registry aufgeführt sind.

Entwickelt von [Eschatia Labs](https://eschatialabs.com).

---

<sub>Gefällt Ihnen dieses Projekt? [Werden Sie Sponsor](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive) und zeigen Sie hier Ihr Unternehmen oder Produkt.</sub>

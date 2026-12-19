<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">Habla con tu ordenador. Realiza la tarea.</h1>

<p align="center">
  <b>La alternativa n.º 1 totalmente local, gratuita y de código abierto a OpenAI Skydive.</b><br>
  Escucha, responde y realiza la tarea con modelos locales en tu propia máquina.
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->

<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="Versión de npm" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="Licencia" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS, Windows y Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11, 3.12 y 3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="Estrellas" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="Debates" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#inicio-rápido"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-es#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#documentación"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-es"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://eschatialabs.com/media/localdive-demo-v5-es.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/es.webp" alt="Interfaz real de localdive con una respuesta interrumpida, cambio de tema, entrada de texto y silencio" width="1200">
  </a>
</p>
<p align="center"><sub>Interfaz real, sesión con guion.</sub></p>

<div align="center">
<details>
<summary><b>Ver la demo narrada</b></summary>

https://github.com/user-attachments/assets/8ba13147-2c19-4eaa-9216-20bf0ef17a7e

</details>
</div>

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="Colaboradores"></a></p>

<p align="center"><sub>
<a href="../../README.md">English</a>&nbsp;·&nbsp;<a href="README.tr.md">Türkçe</a>&nbsp;·&nbsp;<a href="README.de.md">Deutsch</a>&nbsp;·&nbsp;<a href="README.es.md"><strong>Español</strong></a>&nbsp;·&nbsp;<a href="README.fr.md">Français</a>&nbsp;·&nbsp;<a href="README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;<a href="README.ar.md">العربية</a>&nbsp;·&nbsp;<a href="README.sw.md">Kiswahili</a>&nbsp;·&nbsp;<a href="README.hi.md">हिन्दी</a>&nbsp;·&nbsp;<a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.ja.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko.md">한국어</a>&nbsp;·&nbsp;<a href="README.md"><strong>Todos los idiomas</strong></a>
</sub></p>

> ¿Quieres apoyarnos? Para patrocinios: **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**. También aceptamos patrocinios de GPU.

## Inicio rápido

Instala e inicia [Ollama](https://ollama.com) 0.12.11 o una versión posterior para usar los perfiles predeterminados. El modelo de decisión lee los logprobs del primer token. Después, instala localdive.

La forma más fácil de empezar en cualquier sistema es npm. Necesita [Node.js](https://nodejs.org) 18 o posterior y [uv](https://docs.astral.sh/uv/getting-started/installation/) o pipx en el `PATH`:

```sh
npx localdive
```

Para conservar el comando `localdive`, instálelo de forma global:

```sh
npm install -g localdive
```

### macOS

```sh
brew install eschatialabs/tap/localdive
```

Si tiene Node.js, puede ejecutar `npx localdive` o `npm install -g localdive`.

### Windows

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

Si tiene Node.js, puede ejecutar `npx localdive` o `npm install -g localdive`.

### Linux

```sh
brew install eschatialabs/tap/localdive
```

Si tiene Node.js, puede ejecutar `npx localdive` o `npm install -g localdive`.

En Debian o Ubuntu, instale las bibliotecas de audio y Qt si faltan:

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

Use una sesión X11. En Wayland, la entrada y la captura tienen límites en esta versión.

### Cualquier sistema operativo (npm, pnpm, Bun)

Necesitas Node.js 18 o una versión posterior y uv o pipx en `PATH`. Si faltan ambos, el iniciador muestra un enlace a la página de instalación de uv.

Con npm, ejecútalo una vez o instálalo de forma global:

```sh
npx localdive
npm install -g localdive
```

Con pnpm, ejecútalo una vez o instálalo de forma global:

```sh
pnpm dlx localdive
pnpm add -g localdive
```

Con Bun:

```sh
bunx localdive
```

### Desde el código fuente

Con uv:

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Con pipx:

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Revisa el perfil recomendado y aprueba las descargas de modelos:

```sh
localdive setup
```

Inicia el asistente una vez:

```sh
localdive up
```

Activa el inicio de sesión automático desde la bandeja o la barra de menús, o ejecuta:

```sh
localdive autostart enable
```

Permanece en segundo plano y sigue escuchando, como Skydive. Cerrar la barra solo la oculta. Desde el icono de la bandeja o la barra de menús puedes volver a mostrarla, silenciar el micrófono, activar o desactivar las respuestas de voz, habilitar el inicio de sesión automático o salir.

Prueba una tarea:

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

Consulta la [guía de instalación](../install.md) para conocer los permisos del sistema operativo, las notas sobre X11 y Wayland y las opciones de los instaladores.

## Habla con tu ordenador

Ejecuta `localdive up` una vez y habla. localdive permanece listo en segundo plano y sigue escuchando mientras piensa, responde y trabaja. Puedes silenciarlo en cualquier momento.

- **Siempre está listo.** El icono de la bandeja o la barra de menús mantiene localdive al alcance. Activa Iniciar al acceder si quieres que esté disponible después de cada inicio de sesión.
- **Sigue escuchando.** Mientras el micrófono está abierto, una barra flotante muestra tus palabras y escribe la respuesta en la pantalla.
- **Las respuestas aparecen en pantalla y la voz es opcional.** Lee la respuesta en la barra o activa el altavoz para oírla frase a frase.
- **Puedes interrumpirlo.** Habla mientras localdive habla o trabaja y se detendrá. Di «stop» para cancelar una tarea.
- **Puedes corregirlo.** Da una nueva instrucción durante una tarea y abandonará la anterior, usando tu corrección como contexto.
- **También puedes escribir.** El mismo campo acepta solicitudes escritas.

Los altavoces pueden hacer que localdive oiga su propia voz. Los auriculares ofrecen el mejor resultado. Consulta los ajustes en [sesiones dúplex](../duplex.md) y [voz](../voice.md).

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="Barra de escucha de localdive en modo claro"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="Barra de acción y puntero de localdive en modo oscuro"></td>
  </tr>
  <tr>
    <td align="center"><sub>Escucha en modo claro</sub></td>
    <td align="center"><sub>Acción en modo oscuro</sub></td>
  </tr>
</table>
<p align="center"><sub>Renderizado con FakeSession, incluida en el proyecto. La barra residente se expande para una solicitud y se reduce a un pequeño indicador inactivo entre solicitudes.</sub></p>

## Qué hace

- **El bucle de decisión** elige cada acción con una sola pasada hacia delante y una probabilidad. El modelo de lenguaje opcional redacta respuestas, texto que escribir y mensajes de estado hablados.
- **El modo Hacer** realiza la tarea. Puede hacer clic, escribir, desplazarse, arrastrar, abrir aplicaciones y pulsar teclas.
- **El modo Muéstrame** señala el control correcto, dibuja un círculo o un recuadro y explica el siguiente paso. No hace clic en este modo.
- **La voz** sigue escuchando, muestra la transcripción y la respuesta en pantalla y habla cuando lo deseas.
- **MCP** proporciona a otros agentes herramientas locales de pantalla, entrada y voz.
- **El complemento de Hermes Agent** expone las mismas herramientas mediante un complemento nativo.

Muestra la interfaz de larga duración, la entrada de voz y los atajos globales con:

```sh
localdive up
```

Pide indicaciones sin automatizar:

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

Envía una solicitud a `act`, `show`, `answer` o `ask`:

```sh
localdive run "Show me where to change the wallpaper"
```

Lee [Hacer y Muéstrame](../modes.md), [voz](../voice.md) y [seguridad](../safety.md).

## Cómo funciona

localdive tiene cuatro componentes locales. Todos son intercambiables y puedes usar cualquier subconjunto:

1. **Voz, opcional:** VoxCPM ofrece síntesis y clonación de voz. La opción más ligera con sherpa-onnx utiliza Kokoro o Piper para hablar y Moonshine para escuchar. También puedes escribir.
2. **Deixis, el clicador y el puntero:** ve la pantalla y señala o pulsa el objetivo.
3. **Modelo de decisión:** elige cada acción. Puedes usar Deem-4B para inglés, Karar-4B para turco, Wähler-4B para alemán, un modelo Qwen estándar u otro modelo que proporcione logprobs.
4. **Modelo de lenguaje, opcional:** redacta respuestas habladas o escritas, texto que introducir y respuestas del asistente.

Usa los cuatro componentes para obtener un asistente de voz que maneje el ordenador, o ejecuta solo el clicador, Deixis más un modelo de decisión, desde la CLI, un cliente MCP o Hermes.

Para cada acción, localdive captura la pantalla y lee el árbol de accesibilidad del sistema operativo. El modelo de decisión puntúa una lista breve de acciones etiquetadas en una pasada y localdive lee las probabilidades del primer token de respuesta. Con un valor igual o superior a `act_min_confidence`, localdive actúa después de aplicar la política de seguridad. Por debajo de ese umbral, pregunta. Los recuadros de los elementos accesibles proporcionan objetivos y Deixis sirve como alternativa visual. Después de cada acción, localdive comprueba si la pantalla ha cambiado antes de tomar la siguiente decisión.

El bucle anterior de llamadas a herramientas del modelo de lenguaje sigue disponible con `--planner llm`. Consulta [modelos](../models.md), [arquitectura](../architecture.md) y [configuración](../configuration.md).

## localdive y Skydive

Esta comparación utiliza los datos de lanzamiento publicados el 14 de diciembre de 2026. localdive es un proyecto independiente y no está afiliado a OpenAI.

| | localdive | OpenAI Skydive |
|---|---|---|
| Plataformas | Windows, macOS, Linux | Aplicación de escritorio de ChatGPT para macOS en el lanzamiento |
| Precio | Gratis, Apache-2.0 | Planes Pro de $100 o $500 al mes; los usuarios Business Premium también pueden acceder |
| Regiones | Sin bloqueo regional | El lanzamiento Pro excluye el EEE, el Reino Unido y Suiza |
| Modelos | Un modelo de decisión local elige las acciones; los modelos de lenguaje y grounding gestionan palabras y objetivos | Familia OpenAI GPT-6 en la nube |
| Pantalla y audio | Permanecen en tu máquina con endpoints locales | Las imágenes de pantalla y el audio se transmiten a OpenAI |
| Código abierto | Apache-2.0 | Los datos de lanzamiento citados no incluyen una publicación del código fuente |
| MCP | Servidor MCP local y complemento de Hermes Agent | Los datos de lanzamiento citados no incluyen una interfaz MCP |

Los productos toman decisiones distintas. Consulta la [comparación con fuentes](../comparison.md) para conocer otras alternativas locales y alojadas.

## Modelos

Los perfiles de `src/localdive/models.toml` seleccionan un modelo principal y uno de grounding. El modelo principal también es el modelo de decisión predeterminado, por lo que el bucle de decisión no necesita otra descarga. Estas etiquetas son los valores incluidos en el código.

| Perfil | Orientación de hardware | Modelo principal y modelo de decisión predeterminado | Ojos |
|---|---|---|---|
| `tiny` | CPU, 8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | GPU de 24 GB o Apple Silicon con 32 GB RAM | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

También puedes conectar el modelo principal y el visual a cualquier servidor compatible con OpenAI. Un endpoint de decisión personalizado debe devolver los logprobs del primer token. Consulta [modelos](../models.md) y [configuración](../configuration.md) para ajustar endpoints, modelos de decisión y adaptadores.

## Úsalo desde tu agente

Inicia MCP desde el repositorio de código fuente con este comando:

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

Una instalación existente puede ejecutar `localdive mcp` directamente.

### Hermes Agent

Añade esta entrada a `~/.hermes/config.yaml`:

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

El complemento nativo está disponible desde un clon de este repositorio:

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

Consulta la [guía de Hermes](../hermes.md).

### Claude Desktop

Combina esta entrada con `claude_desktop_config.json` y reinicia Claude Desktop:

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

Añádela a `.cursor/mcp.json` para un proyecto o a `~/.cursor/mcp.json` para todos los proyectos:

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

Añádela a `~/.codex/config.toml`:

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

### OpenCode

Añádela a `opencode.jsonc`:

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

Encuentra otros clientes y ajustes predefinidos de proveedores en [docs/integrations](../integrations/README.md), o lee la [guía de MCP](../mcp.md).

## Seguridad

- El texto de la pantalla se trata como datos no fiables y no puede autorizar una tarea nueva.
- Las acciones de riesgo requieren confirmación salvo que uses de forma explícita `--yolo` o `--allow-risky`.
- `--dry-run` muestra las acciones previstas sin enviar entradas de ratón o teclado.
- Pulsar Escape dos veces, el botón Detener o Ctrl+C detiene la tarea actual.
- Las acciones se guardan como JSONL en tu máquina.

## Privacidad

Sin telemetría ni cuenta. Con endpoints locales, las capturas, el audio y los prompts permanecen en tu ordenador. El modelo de voz local procesa el audio del micrófono en tu máquina. La instalación y las primeras descargas de modelos necesitan acceso a la red. Elegir un endpoint remoto cambia este límite, tal como se explica en [configuración](../configuration.md). Los clientes MCP reciben resultados de herramientas, por lo que un agente alojado tiene su propia ruta de datos para capturas y transcripciones.

## Documentación

- [Instalación](../install.md)
- [Modelos](../models.md)
- [Voz](../voice.md)
- [Sesiones dúplex](../duplex.md)
- [Hacer y Muéstrame](../modes.md)
- [Configuración](../configuration.md)
- [MCP](../mcp.md) y [Hermes Agent](../hermes.md)
- [Seguridad](../safety.md)
- [Solución de problemas](../troubleshooting.md)
- [Comparación](../comparison.md)
- [Arquitectura](../architecture.md)
- [FAQ](../faq.md)
- [Traducciones del README](README.md)

## Hoja de ruta

Consulta [ROADMAP.md](../../ROADMAP.md) para ver el trabajo previsto y los límites actuales de cada plataforma.

## Contribuir

Lee [CONTRIBUTING.md](../../CONTRIBUTING.md), revisa las [incidencias aptas para empezar](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue) o participa en [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions). Se agradecen las preguntas de instalación, los resultados de hardware y las correcciones de documentación.

## Preguntas frecuentes

### ¿Existe una alternativa gratuita a Skydive?

localdive es gratuito y tiene licencia Apache-2.0. Usa modelos en tu hardware y no requiere suscripción ni cuenta. El hardware, la electricidad y las condiciones independientes de cada modelo siguen siendo aplicables.

### ¿Funciona en Windows?

Sí. Las aplicaciones estándar de Windows son compatibles. Para controlar una aplicación con privilegios elevados, localdive también debe ejecutarse en una ventana elevada. La [guía de instalación](../install.md) explica este límite de permisos.

### ¿Escucha todo el tiempo?

localdive se inicia una vez y permanece listo en segundo plano. Mientras la voz esté activa y el micrófono no esté silenciado, se mantiene abierto para que puedas hablar sin pulsar un atajo. Siléncialo desde la bandeja o con el atajo, cambia a pulsar para hablar o desactiva la escucha. Con endpoints locales, el modelo de voz procesa el audio en tu máquina.

### ¿Qué modelos necesita?

Los perfiles predeterminados usan Qwen o Hermes como modelo principal y de decisión, y Deixis mediante Ollama como modelo visual. El modelo de decisión reutiliza el principal, por lo que no hace falta otra descarga. La voz usa modelos sherpa-onnx. Puedes configurar otro modelo servido por un endpoint compatible con OpenAI.

### ¿Sale algún dato de mi ordenador?

Con endpoints locales, las imágenes de pantalla, el audio y los prompts permanecen en tu ordenador. localdive no tiene telemetría ni necesita cuenta. Los instaladores y las primeras descargas usan la red. Las aplicaciones que abre localdive conservan su propio comportamiento de red. Los clientes MCP reciben resultados de herramientas y un cliente alojado puede reenviarlos a su proveedor.

### ¿Pueden usarlo Claude o Hermes?

Sí. Claude Desktop, Claude Code y Hermes Agent pueden conectarse mediante MCP. Hermes Agent también dispone de un complemento con 12 herramientas. Consulta [MCP](../mcp.md) y [Hermes](../hermes.md).

### ¿En qué se diferencia de Clicky?

El repositorio de código abierto Clicky describe un asistente y tutor para macOS cuya canalización documentada usa servicios externos. localdive ejecuta su canalización de modelos localmente, admite Windows, macOS y Linux, ofrece los modos Hacer y Muéstrame y expone herramientas de MCP y Hermes. Esta comparación se refiere al repositorio de Clicky y no al servicio independiente HeyClicky.

### ¿Funciona Linux con Wayland?

X11 es totalmente compatible. En Wayland, usa una sesión X11 o XWayland y ejecuta `localdive doctor`. Los backends nativos para portal y ydotool figuran en la [hoja de ruta](../../ROADMAP.md).

## Historial de estrellas

[![Gráfico del historial de estrellas](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

Si localdive te resulta útil, marca el repositorio con una estrella para guardarlo y ayudar a otras personas a encontrarlo.

## Se apoya en

localdive usa [mss](https://github.com/BoboTiG/python-mss), [pynput](https://github.com/moses-palmer/pynput), [Pillow](https://python-pillow.org/), [httpx](https://www.python-httpx.org/), [Typer](https://typer.tiangolo.com/), [platformdirs](https://platformdirs.readthedocs.io/), el [SDK de Python de MCP](https://github.com/modelcontextprotocol/python-sdk), [NumPy](https://numpy.org/), [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [sounddevice](https://python-sounddevice.readthedocs.io/), [PySide6](https://www.qt.io/qt-for-python), [pyobjc](https://pyobjc.readthedocs.io/), [UI Automation para Windows](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows), [Ollama](https://ollama.com/) y [uv](https://docs.astral.sh/uv/).

## Licencia

Apache-2.0. Los pesos de los modelos y los recursos de voz tienen sus propias licencias, indicadas con sus fuentes en el registro de modelos.

Creado por [Eschatia Labs](https://eschatialabs.com).

---

<sub>¿Te gusta este proyecto? [Hazte patrocinador](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive) y muestra aquí tu empresa o producto.</sub>

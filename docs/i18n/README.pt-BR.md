<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">Fale com seu computador. Ele executa a tarefa.</h1>

<p align="center">
  <b>A alternativa nº 1 totalmente local, gratuita e de código aberto ao OpenAI Skydive.</b><br>
  Ele ouve, responde e executa a tarefa com modelos locais na sua própria máquina.
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->

<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="Versão no npm" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="Licença" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS, Windows e Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11, 3.12 e 3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="Estrelas" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="Discussões" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#início-rápido"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-pt-BR#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#documentação"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-pt-BR"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://localdive.info/media/localdive-demo-v5-en.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/pt-BR.webp" alt="Interface real do localdive com resposta interrompida, troca de tema, entrada de texto e microfone silenciado" width="1200">
  </a>
</p>
<p align="center"><sub>Interface real, sessão roteirizada.</sub></p>

<div align="center">
<details>
<summary><b>Assista à demonstração narrada (em inglês)</b></summary>

https://github.com/user-attachments/assets/b92372a7-d7c9-4b97-8861-c4478f78353d

</details>
</div>

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="Colaboradores"></a></p>

<p align="center"><sub>
<a href="../../README.md">English</a>&nbsp;·&nbsp;<a href="README.tr.md">Türkçe</a>&nbsp;·&nbsp;<a href="README.de.md">Deutsch</a>&nbsp;·&nbsp;<a href="README.es.md">Español</a>&nbsp;·&nbsp;<a href="README.fr.md">Français</a>&nbsp;·&nbsp;<a href="README.pt-BR.md"><strong>Português (Brasil)</strong></a>&nbsp;·&nbsp;<a href="README.ar.md">العربية</a>&nbsp;·&nbsp;<a href="README.sw.md">Kiswahili</a>&nbsp;·&nbsp;<a href="README.hi.md">हिन्दी</a>&nbsp;·&nbsp;<a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.ja.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko.md">한국어</a>&nbsp;·&nbsp;<a href="README.md"><strong>Todos os idiomas</strong></a>
</sub></p>

> Quer nos apoiar? Para patrocínios: **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**. Também aceitamos patrocínio em GPUs.

## Início rápido

Instale e inicie o [Ollama](https://ollama.com) 0.12.11 ou mais recente para usar os perfis padrão. O modelo de decisão lê os logprobs do primeiro token. Depois, instale o localdive.

O jeito mais fácil de começar em qualquer sistema é o npm. Ele precisa do [Node.js](https://nodejs.org) 18 ou mais recente e do [uv](https://docs.astral.sh/uv/getting-started/installation/) ou pipx no `PATH`:

```sh
npx localdive
```

Para manter o comando `localdive`, instale globalmente:

```sh
npm install -g localdive
```

### macOS

```sh
brew install eschatialabs/tap/localdive
```

Com o Node.js, você pode usar `npx localdive` ou `npm install -g localdive`.

### Windows

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

Com o Node.js, você pode usar `npx localdive` ou `npm install -g localdive`.

### Linux

```sh
brew install eschatialabs/tap/localdive
```

Com o Node.js, você pode usar `npx localdive` ou `npm install -g localdive`.

No Debian ou Ubuntu, instale as bibliotecas de áudio e Qt se estiverem faltando:

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

Use uma sessão X11. No Wayland, a entrada e a captura têm limites nesta versão.

### Qualquer sistema operacional (npm, pnpm, Bun)

É preciso ter Node.js 18 ou mais recente e uv ou pipx no `PATH`. Se os dois estiverem ausentes, o inicializador mostra um link para a página de instalação do uv.

Com npm, execute uma vez ou instale globalmente:

```sh
npx localdive
npm install -g localdive
```

Com pnpm, execute uma vez ou instale globalmente:

```sh
pnpm dlx localdive
pnpm add -g localdive
```

Com Bun:

```sh
bunx localdive
```

### Pelo código-fonte

Com uv:

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Com pipx:

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Confira o perfil recomendado e aprove os downloads dos modelos:

```sh
localdive setup
```

Inicie o assistente uma vez:

```sh
localdive up
```

Ative a inicialização ao entrar pela bandeja ou pela barra de menus, ou execute:

```sh
localdive autostart enable
```

Ele continua em execução em segundo plano e ouvindo, como o Skydive. Fechar a barra apenas a oculta. Pelo ícone da bandeja ou da barra de menus, você pode exibi-la novamente, silenciar o microfone, ativar ou desativar as respostas por voz, habilitar a inicialização ao entrar ou sair do aplicativo.

Em seguida, experimente uma tarefa:

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

Leia o [guia de instalação](../install.md) para entender as permissões do sistema, as observações sobre X11 e Wayland e as opções dos instaladores.

## Fale com seu computador

Execute `localdive up` uma vez e fale. O localdive fica pronto em segundo plano e continua ouvindo enquanto pensa, responde e trabalha. Você pode silenciá-lo a qualquer momento.

- **Fica sempre pronto.** O ícone da bandeja ou da barra de menus mantém o localdive ao alcance. Ative Iniciar ao entrar se quiser encontrá-lo pronto depois de cada login.
- **Continua ouvindo.** Enquanto o microfone está aberto, uma barra flutuante mostra suas palavras e escreve a resposta na tela.
- **As respostas aparecem na tela e a voz é opcional.** Leia a resposta na barra ou ative o alto-falante para ouvi-la frase por frase.
- **Pode ser interrompido.** Fale enquanto o localdive estiver falando ou trabalhando e ele parará. Diga "stop" para cancelar uma tarefa.
- **Pode ser corrigido.** Dê uma nova instrução durante uma tarefa. Ele abandona a anterior e usa sua correção como contexto.
- **Você também pode digitar.** O mesmo campo recebe uma solicitação escrita.

Ao usar alto-falantes, o localdive pode ouvir a própria voz. Fones de ouvido funcionam melhor. Leia sobre [sessões duplex](../duplex.md) e [voz](../voice.md) para conhecer as configurações.

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="Barra de escuta do localdive no modo claro"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="Barra de ação e ponteiro do localdive no modo escuro"></td>
  </tr>
  <tr>
    <td align="center"><sub>Escuta no modo claro</sub></td>
    <td align="center"><sub>Ação no modo escuro</sub></td>
  </tr>
</table>
<p align="center"><sub>Renderizado com a FakeSession integrada. A barra residente se expande para uma solicitação e se reduz a um pequeno indicador ocioso entre solicitações.</sub></p>

## O que ele faz

- **O ciclo de decisão** escolhe cada ação com uma única passagem e uma probabilidade. O modelo de linguagem opcional escreve respostas, texto a ser digitado e mensagens de status faladas.
- **O modo Fazer** executa a tarefa. Pode clicar, digitar, rolar, arrastar, abrir aplicativos e pressionar teclas.
- **O modo Mostre-me** aponta para o controle correto, desenha um círculo ou uma caixa e explica a próxima etapa. Não clica nesse modo.
- **A voz** continua ouvindo, mostra a transcrição e a resposta na tela e fala quando você quiser.
- **O MCP** oferece a outros agentes ferramentas locais de tela, entrada e voz.
- **O plugin do Hermes Agent** expõe as mesmas ferramentas por meio de um plugin nativo.

Mostre a interface persistente, a entrada de voz e os atalhos globais com:

```sh
localdive up
```

Peça orientação sem automação:

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

Encaminhe uma solicitação para `act`, `show`, `answer` ou `ask`:

```sh
localdive run "Show me where to change the wallpaper"
```

Leia [Fazer e Mostre-me](../modes.md), [voz](../voice.md) e [segurança](../safety.md).

## Como funciona

O localdive tem quatro componentes locais. Cada um pode ser trocado e você pode usar qualquer subconjunto:

1. **Voz, opcional:** o VoxCPM oferece fala e clonagem de voz. O caminho mais leve com sherpa-onnx usa Kokoro ou Piper para falar e Moonshine para ouvir. Você também pode digitar.
2. **Deixis, o clicador e o ponteiro:** vê a tela e aponta ou clica no alvo.
3. **Modelo de decisão:** escolhe cada ação. Use Deem-4B para inglês, Karar-4B para turco, Wähler-4B para alemão, um modelo Qwen padrão ou outro modelo com logprobs.
4. **Modelo de linguagem, opcional:** escreve respostas faladas ou exibidas, o texto a digitar e as respostas do assistente.

Use os quatro componentes para ter um assistente de voz que controla o computador, ou execute apenas o clicador, Deixis com um modelo de decisão, pela CLI, por um cliente MCP ou pelo Hermes.

Em cada ação, o localdive captura a tela e lê a árvore de acessibilidade do sistema operacional. O modelo de decisão pontua uma lista curta de ações rotuladas em uma única passagem, e o localdive lê as probabilidades do primeiro token de resposta. Em `act_min_confidence` ou acima, o localdive age depois de aplicar a política de segurança. Abaixo desse limite, ele pergunta. As caixas dos elementos acessíveis fornecem os alvos, com o Deixis como alternativa visual. Depois de cada ação, o localdive verifica se a tela mudou antes da próxima decisão.

O ciclo anterior de chamadas de ferramentas do modelo de linguagem continua disponível com `--planner llm`. Consulte [modelos](../models.md), [arquitetura](../architecture.md) e [configuração](../configuration.md).

## localdive e Skydive

Esta comparação usa os dados de lançamento publicados em 14 de dezembro de 2026. O localdive é um projeto independente e não tem vínculo com a OpenAI.

| | localdive | OpenAI Skydive |
|---|---|---|
| Plataformas | Windows, macOS, Linux | Aplicativo de desktop do ChatGPT para macOS no lançamento |
| Preço | Gratuito, Apache-2.0 | Planos Pro de $100 ou $500 por mês; usuários do Business Premium também são elegíveis |
| Regiões | Sem bloqueio regional | O lançamento Pro exclui o EEE, o Reino Unido e a Suíça |
| Modelos | Um modelo de decisão local escolhe as ações; modelos de linguagem e grounding tratam palavras e alvos | Família OpenAI GPT-6 na nuvem |
| Tela e áudio | Permanecem na sua máquina com endpoints locais | Imagens da tela e áudio são transmitidos para a OpenAI |
| Código aberto | Apache-2.0 | Os dados de lançamento citados não informam uma versão do código-fonte |
| MCP | Servidor MCP local e plugin do Hermes Agent | Os dados de lançamento citados não informam uma interface MCP |

Os produtos fazem escolhas diferentes. Consulte a [comparação com fontes](../comparison.md) para conhecer outras alternativas locais e hospedadas.

## Modelos

Os perfis em `src/localdive/models.toml` escolhem um modelo principal e um modelo de grounding. O modelo principal também é o modelo de decisão padrão, então o ciclo de decisão não exige outro download. Estas tags são os valores enviados no código.

| Perfil | Orientação de hardware | Modelo principal e modelo de decisão padrão | Olhos |
|---|---|---|---|
| `tiny` | CPU, 8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | GPU de 24 GB ou Apple Silicon com 32 GB RAM | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

Você também pode conectar os modelos principal e visual a qualquer servidor compatível com a OpenAI. Um endpoint de decisão personalizado deve retornar os logprobs do primeiro token. Consulte [modelos](../models.md) e [configuração](../configuration.md) para ajustar endpoints, modelos de decisão e adaptadores.

## Use pelo seu agente

Inicie o MCP pelo repositório de código-fonte com este comando:

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

Uma instalação existente pode executar `localdive mcp` diretamente.

### Hermes Agent

Adicione esta entrada a `~/.hermes/config.yaml`:

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

O plugin nativo está disponível a partir de um clone deste repositório:

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

Consulte o [guia do Hermes](../hermes.md).

### Claude Desktop

Mescle esta entrada em `claude_desktop_config.json` e reinicie o Claude Desktop:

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

Adicione a `.cursor/mcp.json` para um projeto ou a `~/.cursor/mcp.json` para todos os projetos:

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

Adicione a `~/.codex/config.toml`:

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

### OpenCode

Adicione a `opencode.jsonc`:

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

Encontre outros clientes e predefinições de provedores em [docs/integrations](../integrations/README.md), ou leia o [guia do MCP](../mcp.md).

## Segurança

- O texto na tela é tratado como dado não confiável e não pode autorizar uma nova tarefa.
- Ações de risco exigem confirmação, a menos que você use explicitamente `--yolo` ou `--allow-risky`.
- `--dry-run` mostra as ações planejadas sem enviar entradas de mouse ou teclado.
- Pressionar Escape duas vezes, o botão Parar ou Ctrl+C encerra a tarefa atual.
- As ações são registradas como JSONL na sua máquina.

## Privacidade

Sem telemetria e sem conta. Com endpoints locais, capturas de tela, áudio e prompts dos modelos ficam no seu computador. O modelo de fala local processa o áudio do microfone na sua máquina. A instalação e os primeiros downloads de modelos precisam de acesso à rede. Escolher um endpoint remoto muda esse limite, como explica a [configuração](../configuration.md). Clientes MCP recebem resultados de ferramentas, portanto um agente hospedado tem seu próprio caminho de dados para capturas e transcrições.

## Documentação

- [Instalação](../install.md)
- [Modelos](../models.md)
- [Voz](../voice.md)
- [Sessões duplex](../duplex.md)
- [Fazer e Mostre-me](../modes.md)
- [Configuração](../configuration.md)
- [MCP](../mcp.md) e [Hermes Agent](../hermes.md)
- [Segurança](../safety.md)
- [Solução de problemas](../troubleshooting.md)
- [Comparação](../comparison.md)
- [Arquitetura](../architecture.md)
- [FAQ](../faq.md)
- [Traduções do README](README.md)

## Roteiro

Consulte [ROADMAP.md](../../ROADMAP.md) para ver os trabalhos planejados e os limites atuais das plataformas.

## Como contribuir

Leia [CONTRIBUTING.md](../../CONTRIBUTING.md), procure [boas primeiras issues](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue) ou participe das [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions). Perguntas de instalação, resultados de hardware e correções de documentação são bem-vindos.

## Perguntas frequentes

### Existe uma alternativa gratuita ao Skydive?

O localdive é gratuito e licenciado sob Apache-2.0. Ele usa modelos no seu hardware, sem assinatura ou conta. Seu hardware, o consumo de energia e os termos específicos dos modelos continuam valendo.

### Funciona no Windows?

Sim. Aplicativos Windows comuns são compatíveis. Para controlar um aplicativo com privilégios elevados, o localdive também deve ser executado em uma janela elevada. O [guia de instalação](../install.md) explica esse limite de permissões.

### Ele escuta o tempo todo?

O localdive é iniciado uma vez e fica pronto em segundo plano. Enquanto a voz estiver ativa e o microfone não estiver silenciado, ele permanece aberto para você falar sem usar um atalho. Silencie-o pela bandeja ou pelo atalho, mude para pressionar para falar ou desative a escuta. Com endpoints locais, o modelo de fala processa o áudio na sua máquina.

### De quais modelos ele precisa?

Os perfis padrão usam Qwen ou Hermes como modelo principal e modelo de decisão, com Deixis pelo Ollama como modelo visual. O modelo de decisão reutiliza o principal, então não há download adicional. A voz usa modelos sherpa-onnx. Você pode configurar outro modelo fornecido por um endpoint compatível com a OpenAI.

### Algum dado sai do meu computador?

Com endpoints locais, imagens da tela, áudio e prompts ficam no seu computador. O localdive não tem telemetria nem exige conta. Os instaladores e os primeiros downloads usam a rede. Os aplicativos abertos pelo localdive mantêm seu próprio comportamento de rede. Clientes MCP recebem resultados de ferramentas, e um cliente hospedado pode encaminhá-los ao próprio provedor.

### Claude ou Hermes podem usá-lo?

Sim. Claude Desktop, Claude Code e Hermes Agent podem se conectar pelo MCP. O Hermes Agent também tem um plugin com 12 ferramentas. Consulte [MCP](../mcp.md) e [Hermes](../hermes.md).

### Qual é a diferença para o Clicky?

O repositório de código aberto Clicky descreve um assistente e tutor para macOS cujo pipeline documentado usa serviços externos. O localdive executa seu pipeline de modelos localmente, oferece suporte a Windows, macOS e Linux, inclui os modos Fazer e Mostre-me e expõe ferramentas de MCP e Hermes. Esta comparação trata do repositório Clicky, e não do serviço separado HeyClicky.

### O Linux funciona com Wayland?

O X11 tem suporte completo. No Wayland, use uma sessão X11 ou XWayland e execute `localdive doctor`. Backends nativos para portal e ydotool estão no [roteiro](../../ROADMAP.md).

## Histórico de estrelas

[![Gráfico do histórico de estrelas](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

Se o localdive for útil para você, dê uma estrela ao repositório para encontrá-lo depois e ajudar outras pessoas a descobri-lo.

## Projetos utilizados

O localdive usa [mss](https://github.com/BoboTiG/python-mss), [pynput](https://github.com/moses-palmer/pynput), [Pillow](https://python-pillow.org/), [httpx](https://www.python-httpx.org/), [Typer](https://typer.tiangolo.com/), [platformdirs](https://platformdirs.readthedocs.io/), o [SDK Python do MCP](https://github.com/modelcontextprotocol/python-sdk), [NumPy](https://numpy.org/), [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [sounddevice](https://python-sounddevice.readthedocs.io/), [PySide6](https://www.qt.io/qt-for-python), [pyobjc](https://pyobjc.readthedocs.io/), [UI Automation para Windows](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows), [Ollama](https://ollama.com/) e [uv](https://docs.astral.sh/uv/).

## Licença

Apache-2.0. Pesos de modelos e recursos de voz têm licenças próprias, listadas com suas fontes no registro de modelos.

Criado pela [Eschatia Labs](https://eschatialabs.com).

---

<sub>Gostou deste projeto? [Seja um patrocinador](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive) e veja sua empresa ou produto aqui.</sub>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../brand/svg/localdive-logo-on-dark.svg">
    <img src="../brand/svg/localdive-logo-on-light.svg" alt="localdive" width="260">
  </picture>
</p>

<h1 align="center">Parlez à votre ordinateur. Il effectue la tâche.</h1>

<p align="center">
  <b>L'alternative n° 1 entièrement locale, gratuite et open source à OpenAI Skydive.</b><br>
  Il écoute, répond et effectue la tâche avec des modèles locaux sur votre propre machine.
</p>

<!-- mcp-name: io.github.EschatiaLabs/localdive -->

<p align="center">
  <a href="https://www.npmjs.com/package/localdive"><img alt="Version npm" src="https://img.shields.io/npm/v/localdive?style=flat-square&logo=npm&label=npm&color=176B58"></a>
  <a href="../../LICENSE"><img alt="Licence" src="https://img.shields.io/badge/license-Apache--2.0-14231E?style=flat-square"></a>
  <a href="https://github.com/EschatiaLabs/localdive/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/EschatiaLabs/localdive/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <img alt="macOS, Windows et Linux" src="https://img.shields.io/badge/macOS%20%7C%20Windows%20%7C%20Linux-14231E?style=flat-square">
  <img alt="Python 3.11, 3.12 et 3.13" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-14231E?style=flat-square">
  <a href="https://github.com/EschatiaLabs/localdive"><img alt="Étoiles" src="https://img.shields.io/github/stars/EschatiaLabs/localdive?style=flat-square&logo=github&color=8A6D3B"></a>
  <a href="https://github.com/EschatiaLabs/localdive/discussions"><img alt="Discussions" src="https://img.shields.io/badge/Discussions-14231E?style=flat-square"></a>
</p>

<p align="center">
  <a href="#démarrage-rapide"><img alt="Install" src="https://img.shields.io/badge/Install-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTIgMjJWMTIiLz48cGF0aCBkPSJtMTYgMTcgMiAyIDQtNCIvPjxwYXRoIGQ9Ik0yMSAxMS4xMjdWOGEyIDIgMCAwIDAtMS0xLjczbC03LTRhMiAyIDAgMCAwLTIgMGwtNyA0QTIgMiAwIDAgMCAzIDh2OGEyIDIgMCAwIDAgMSAxLjcyOWw3IDRhMiAyIDAgMCAwIDIgLjAwMWwxLjMyLS43NTMiLz48cGF0aCBkPSJNMy4yOSA3IDEyIDEybDguNzEtNSIvPjxwYXRoIGQ9Im03LjUgNC4yNyA4Ljk5NyA1LjE0OCIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=demo-badge-fr#demo-title"><img alt="Demo" src="https://img.shields.io/badge/Demo-176B58?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNNSA1YTIgMiAwIDAgMSAzLjAwOC0xLjcyOGwxMS45OTcgNi45OThhMiAyIDAgMCAxIC4wMDMgMy40NThsLTEyIDdBMiAyIDAgMCAxIDUgMTl6Ii8%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="#documentation"><img alt="Docs" src="https://img.shields.io/badge/Docs-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48cGF0aCBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIiBkPSJNMTIgNXYxNm04LjAwMS0yQTIgMiAwIDAgMCAyMiAxN1Y1YTIgMiAwIDAgMC0xLjk5OS0yTDE2IDMuMDAyQTUgNSAwIDAgMCAxMiA1YTUgNSAwIDAgMC00LTJINGEyIDIgMCAwIDAtMiAydjEyYTIgMiAwIDAgMCAxLjk5OSAySDhhNSA1IDAgMCAxIDQgMmE1IDUgMCAwIDEgNC0yeiIvPjwvc3ZnPg%3D%3D&logoColor=white"></a>
  <a href="https://localdive.info/?utm_source=github&utm_medium=readme&utm_campaign=localdive-repo&utm_content=website-badge-fr"><img alt="Website" src="https://img.shields.io/badge/Website-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0xMiAyYTE0LjUgMTQuNSAwIDAgMCAwIDIwYTE0LjUgMTQuNSAwIDAgMCAwLTIwTTIgMTJoMjAiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://www.npmjs.com/package/localdive"><img alt="npm" src="https://img.shields.io/badge/npm-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMTEgMjEuNzNhMiAyIDAgMCAwIDIgMGw3LTRBMiAyIDAgMCAwIDIxIDE2VjhhMiAyIDAgMCAwLTEtMS43M2wtNy00YTIgMiAwIDAgMC0yIDBsLTcgNEEyIDIgMCAwIDAgMyA4djhhMiAyIDAgMCAwIDEgMS43M3oiLz48cGF0aCBkPSJNMTIgMjJWMTIiLz48cG9seWxpbmUgcG9pbnRzPSIzLjI5IDcgMTIgMTIgMjAuNzEgNyIvPjxwYXRoIGQ9Im03LjUgNC4yNyA5IDUuMTUiLz48L2c%2BPC9zdmc%2B&logoColor=white"></a>
  <a href="https://registry.modelcontextprotocol.io/?q=io.github.EschatiaLabs/localdive"><img alt="MCP Registry" src="https://img.shields.io/badge/MCP%20Registry-14231E?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjI0IiBoZWlnaHQ9IjI0Ij48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB3aWR0aD0iMjAiIGhlaWdodD0iOCIgeD0iMiIgeT0iMiIgcng9IjIiIHJ5PSIyIi8%2BPHJlY3Qgd2lkdGg9IjIwIiBoZWlnaHQ9IjgiIHg9IjIiIHk9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNNiA2aC4wMU02IDE4aC4wMSIvPjwvZz48L3N2Zz4%3D&logoColor=white"></a>
</p>

<a id="demo"></a>

<p align="center">
  <a href="https://localdive.info/media/localdive-demo-v5-en.mp4">
    <img src="https://raw.githubusercontent.com/EschatiaLabs/localdive/media/demo/v5/fr.webp" alt="Interface réelle de localdive avec interruption d'une réponse, changement de thème, saisie de texte et microphone coupé" width="1200">
  </a>
</p>
<p align="center"><sub>Interface réelle, session scénarisée.</sub></p>

<div align="center">
<details>
<summary><b>Voir la démo commentée (en anglais)</b></summary>

https://github.com/user-attachments/assets/b92372a7-d7c9-4b97-8861-c4478f78353d

</details>
</div>

<a id="contributors"></a>
<p align="center"><a href="https://github.com/EschatiaLabs/localdive/graphs/contributors"><img src="https://contrib.rocks/image?repo=EschatiaLabs/localdive&columns=7" alt="Contributeurs"></a></p>

<p align="center"><sub>
<a href="../../README.md">English</a>&nbsp;·&nbsp;<a href="README.tr.md">Türkçe</a>&nbsp;·&nbsp;<a href="README.de.md">Deutsch</a>&nbsp;·&nbsp;<a href="README.es.md">Español</a>&nbsp;·&nbsp;<a href="README.fr.md"><strong>Français</strong></a>&nbsp;·&nbsp;<a href="README.pt-BR.md">Português (Brasil)</a>&nbsp;·&nbsp;<a href="README.ar.md">العربية</a>&nbsp;·&nbsp;<a href="README.sw.md">Kiswahili</a>&nbsp;·&nbsp;<a href="README.hi.md">हिन्दी</a>&nbsp;·&nbsp;<a href="README.bn.md">বাংলা</a>&nbsp;·&nbsp;<a href="README.zh-CN.md">简体中文</a>&nbsp;·&nbsp;<a href="README.ja.md">日本語</a>&nbsp;·&nbsp;<a href="README.ko.md">한국어</a>&nbsp;·&nbsp;<a href="README.md"><strong>Toutes les langues</strong></a>
</sub></p>

> Envie de nous soutenir ? Pour toute demande de sponsoring : **[founders@eschatialabs.com](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive)**. Nous acceptons aussi le sponsoring en GPU.

## Démarrage rapide

Installez et démarrez [Ollama](https://ollama.com) 0.12.11 ou une version plus récente pour utiliser les profils par défaut. Le modèle de décision lit les logprobs du premier token. Installez ensuite localdive.

Le moyen le plus simple de commencer, sur tous les systèmes, est npm. Il faut [Node.js](https://nodejs.org) 18 ou plus récent et [uv](https://docs.astral.sh/uv/getting-started/installation/) ou pipx dans le `PATH` :

```sh
npx localdive
```

Pour conserver la commande `localdive`, installez-le globalement :

```sh
npm install -g localdive
```

### macOS

```sh
brew install eschatialabs/tap/localdive
```

Avec Node.js, vous pouvez aussi lancer `npx localdive` ou `npm install -g localdive`.

### Windows

```powershell
scoop bucket add eschatialabs https://github.com/EschatiaLabs/scoop-bucket
scoop install localdive
```

Avec Node.js, vous pouvez aussi lancer `npx localdive` ou `npm install -g localdive`.

### Linux

```sh
brew install eschatialabs/tap/localdive
```

Avec Node.js, vous pouvez aussi lancer `npx localdive` ou `npm install -g localdive`.

Sous Debian ou Ubuntu, installez les bibliothèques audio et Qt si elles manquent :

```sh
sudo apt install libportaudio2 libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0
```

Utilisez une session X11. Sous Wayland, la saisie et la capture sont limitées dans cette version.

### Tous les systèmes d'exploitation (npm, pnpm, Bun)

Il faut Node.js 18 ou une version plus récente, ainsi que uv ou pipx dans le `PATH`. Si les deux manquent, le lanceur renvoie vers la page d'installation de uv.

Avec npm, lancez-le une fois ou installez-le globalement :

```sh
npx localdive
npm install -g localdive
```

Avec pnpm, lancez-le une fois ou installez-le globalement :

```sh
pnpm dlx localdive
pnpm add -g localdive
```

Avec Bun :

```sh
bunx localdive
```

### Depuis les sources

Avec uv :

```sh
uv tool install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Avec pipx :

```sh
pipx install "localdive[all] @ git+https://github.com/EschatiaLabs/localdive"
```

Vérifiez le profil recommandé et approuvez le téléchargement des modèles :

```sh
localdive setup
```

Démarrez l'assistant une seule fois :

```sh
localdive up
```

Activez le lancement à l'ouverture de session depuis la zone de notification ou la barre des menus, ou exécutez :

```sh
localdive autostart enable
```

Comme Skydive, il reste actif en arrière-plan et continue d'écouter. Fermer la barre ne fait que la masquer. L'icône de la zone de notification ou de la barre des menus permet de la réafficher, de couper le microphone, d'activer ou désactiver les réponses vocales, d'activer le lancement à l'ouverture de session ou de quitter.

Essayez ensuite une tâche :

```sh
localdive do "Open https://github.com/EschatiaLabs/localdive in my browser"
```

Le [guide d'installation](../install.md) décrit les autorisations du système, les particularités de X11 et Wayland et les options des programmes d'installation.

## Parlez à votre ordinateur

Lancez `localdive up` une fois, puis parlez. localdive reste prêt en arrière-plan et continue d'écouter pendant qu'il réfléchit, répond et agit. Vous pouvez couper le microphone à tout moment.

- **Il reste prêt.** L'icône de la zone de notification ou de la barre des menus garde localdive à portée de main. Activez le lancement à l'ouverture de session pour le retrouver prêt après chaque connexion.
- **Il continue d'écouter.** Tant que le microphone est ouvert, une barre flottante affiche vos paroles en direct et écrit la réponse à l'écran.
- **Les réponses s'affichent à l'écran, la voix reste facultative.** Lisez la réponse dans la barre ou activez le haut-parleur pour l'entendre phrase par phrase.
- **Vous pouvez l'interrompre.** Parlez pendant que localdive parle ou agit et il s'arrête. Dites « stop » pour annuler une tâche.
- **Vous pouvez le corriger.** Donnez une nouvelle instruction pendant une tâche. localdive abandonne l'ancienne et utilise votre correction comme contexte.
- **Vous pouvez aussi écrire.** Le même champ accepte une demande saisie au clavier.

Avec des haut-parleurs, localdive peut entendre sa propre voix. Un casque donne de meilleurs résultats. Consultez [les sessions duplex](../duplex.md) et la documentation [voix](../voice.md) pour les réglages.

<table>
  <tr>
    <td width="50%"><img src="../assets/overlay/overlay-light-listening@2x.png" alt="Barre d'écoute de localdive en mode clair"></td>
    <td width="50%"><img src="../assets/overlay/overlay-dark-acting@2x.png" alt="Barre d'action et pointeur de localdive en mode sombre"></td>
  </tr>
  <tr>
    <td align="center"><sub>Écoute en mode clair</sub></td>
    <td align="center"><sub>Action en mode sombre</sub></td>
  </tr>
</table>
<p align="center"><sub>Rendu avec la FakeSession intégrée. La barre résidente s'agrandit pour une demande et se réduit à un petit indicateur d'attente entre les demandes.</sub></p>

## Ce que localdive fait

- **La boucle de décision** choisit chaque action en une passe avant et lui attribue une probabilité. Le modèle de langage facultatif rédige les réponses, le texte à saisir et les messages d'état prononcés.
- **Le mode Faire** exécute la tâche. Il peut cliquer, saisir du texte, faire défiler, glisser, ouvrir des applications et appuyer sur des touches.
- **Le mode Montre-moi** indique le bon contrôle, dessine un cercle ou un cadre et explique l'étape suivante. Il ne clique jamais dans ce mode.
- **La voix** continue d'écouter, affiche la transcription et la réponse à l'écran, puis parle si vous le souhaitez.
- **MCP** fournit à d'autres agents des outils locaux pour l'écran, la saisie et la voix.
- **Le plugin Hermes Agent** expose les mêmes outils par l'intermédiaire d'un plugin natif.

Affichez l'interface persistante, l'entrée vocale et les raccourcis globaux avec :

```sh
localdive up
```

Demandez des indications sans automatisation :

```sh
localdive do "Show me where to change the wallpaper" --show
localdive point "the Save button"
```

Acheminez une demande vers `act`, `show`, `answer` ou `ask` :

```sh
localdive run "Show me where to change the wallpaper"
```

Consultez [Faire et Montre-moi](../modes.md), [voix](../voice.md) et [sécurité](../safety.md).

## Fonctionnement

localdive comporte quatre composants locaux. Chacun est interchangeable et vous pouvez n'en utiliser qu'une partie :

1. **Voix, facultative :** VoxCPM assure la synthèse et le clonage de voix. La solution plus légère sherpa-onnx utilise Kokoro ou Piper pour parler et Moonshine pour écouter. Vous pouvez aussi saisir du texte.
2. **Deixis, le cliqueur et le pointeur :** voit l'écran et pointe ou clique sur la cible.
3. **Modèle de décision :** choisit chaque action. Utilisez Deem-4B pour l'anglais, Karar-4B pour le turc, Wähler-4B pour l'allemand, un modèle Qwen standard ou un autre modèle qui fournit des logprobs.
4. **Modèle de langage, facultatif :** rédige les réponses orales ou écrites, le texte à saisir et les réponses de l'assistant.

Utilisez les quatre composants pour obtenir un assistant vocal qui pilote l'ordinateur, ou exécutez uniquement le cliqueur, Deixis avec un modèle de décision, depuis la CLI, un client MCP ou Hermes.

Pour chaque action, localdive capture l'écran et lit l'arbre d'accessibilité du système. Le modèle de décision note en une passe une courte liste d'actions libellées, puis localdive lit les probabilités dans le premier token de réponse. À partir du seuil `act_min_confidence`, localdive agit après l'application de la politique de sécurité. En dessous, il vous demande une confirmation. Les cadres des éléments accessibles donnent les cibles et Deixis sert de solution visuelle de secours. Après chaque action, localdive vérifie si l'écran a changé avant la décision suivante.

L'ancienne boucle d'appel d'outils du modèle de langage reste disponible avec `--planner llm`. Consultez [modèles](../models.md), [architecture](../architecture.md) et [configuration](../configuration.md).

## localdive et Skydive

Cette comparaison s'appuie sur les informations de lancement publiées le 14 décembre 2026. localdive est un projet indépendant sans lien avec OpenAI.

| | localdive | OpenAI Skydive |
|---|---|---|
| Plateformes | Windows, macOS, Linux | Application de bureau ChatGPT pour macOS au lancement |
| Prix | Gratuit, Apache-2.0 | Forfaits Pro à $100 ou $500 par mois; les utilisateurs Business Premium sont aussi éligibles |
| Régions | Aucune restriction géographique | Le lancement Pro exclut l'EEE, le Royaume-Uni et la Suisse |
| Modèles | Un modèle de décision local choisit les actions; les modèles de langage et de grounding traitent les mots et les cibles | Famille OpenAI GPT-6 dans le cloud |
| Écran et audio | Restent sur votre machine avec des endpoints locaux | Les images de l'écran et l'audio sont transmis à OpenAI |
| Open source | Apache-2.0 | Les informations de lancement citées ne mentionnent aucune publication du code source |
| MCP | Serveur MCP local et plugin Hermes Agent | Les informations de lancement citées ne mentionnent aucune interface MCP |

Les produits font des choix différents. Consultez la [comparaison sourcée](../comparison.md) pour découvrir d'autres solutions locales et hébergées.

## Modèles

Les profils de `src/localdive/models.toml` choisissent un modèle principal et un modèle de grounding. Le modèle principal sert aussi de modèle de décision par défaut, donc la boucle de décision ne nécessite aucun téléchargement supplémentaire. Ces identifiants sont ceux qui figurent dans le code.

| Profil | Matériel conseillé | Modèle principal et modèle de décision par défaut | Vision |
|---|---|---|---|
| `tiny` | CPU, 8 GB RAM | `qwen3.5:2b` | `mertkayacs/deixis-0.8b:q4_k_m` |
| `balanced` | 16 GB RAM | `qwen3.5:4b` | `mertkayacs/deixis-4b:q4_k_m` |
| `max` | GPU de 24 GB ou Apple Silicon avec 32 GB RAM | `qwen3.5:27b` | `mertkayacs/deixis-4b:q4_k_m` |
| `hermes` | 16 GB RAM | `hermes3:8b` | `mertkayacs/deixis-4b:q4_k_m` |

```sh
localdive models list
localdive models pull balanced
```

Vous pouvez aussi connecter les modèles principal et visuel à n'importe quel serveur compatible OpenAI. Un endpoint de décision personnalisé doit renvoyer les logprobs du premier token. Consultez [modèles](../models.md) et [configuration](../configuration.md) pour les endpoints, les modèles de décision et les adaptateurs.

## Utilisation depuis votre agent

Démarrez MCP depuis le dépôt source avec cette commande :

```sh
uvx --from "localdive @ git+https://github.com/EschatiaLabs/localdive" localdive mcp
```

Une installation existante peut exécuter directement `localdive mcp`.

### Hermes Agent

Ajoutez cette entrée à `~/.hermes/config.yaml` :

```yaml
mcp_servers:
  localdive:
    command: "uvx"
    args: ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

Le plugin natif est disponible depuis un clone de ce dépôt :

```sh
cp -r integrations/hermes ~/.hermes/plugins/localdive
hermes plugins enable localdive
```

Consultez le [guide Hermes](../hermes.md).

### Claude Desktop

Fusionnez cette entrée dans `claude_desktop_config.json`, puis redémarrez Claude Desktop :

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

Ajoutez cette entrée à `.cursor/mcp.json` pour un projet ou à `~/.cursor/mcp.json` pour tous les projets :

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

Ajoutez cette entrée à `~/.codex/config.toml` :

```toml
[mcp_servers.localdive]
command = "uvx"
args = ["--from", "localdive @ git+https://github.com/EschatiaLabs/localdive", "localdive", "mcp"]
```

### OpenCode

Ajoutez cette entrée à `opencode.jsonc` :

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

Retrouvez les autres clients et les préréglages de fournisseurs dans [docs/integrations](../integrations/README.md), ou consultez le [guide MCP](../mcp.md).

## Sécurité

- Le texte affiché à l'écran est considéré comme une donnée non fiable et ne peut pas autoriser une nouvelle tâche.
- Les actions risquées demandent une confirmation, sauf si vous utilisez explicitement `--yolo` ou `--allow-risky`.
- `--dry-run` affiche les actions prévues sans envoyer d'entrée de souris ou de clavier.
- Deux pressions sur Échap, le bouton Arrêter ou Ctrl+C arrêtent la tâche en cours.
- Les actions sont enregistrées au format JSONL sur votre machine.

## Confidentialité

Aucune télémétrie, aucun compte. Avec des endpoints locaux, les captures d'écran, l'audio et les prompts restent sur votre ordinateur. Le modèle vocal local traite l'audio du microphone sur votre machine. L'installation et le premier téléchargement des modèles nécessitent un accès réseau. Le choix d'un endpoint distant modifie cette limite, comme l'explique la [configuration](../configuration.md). Les clients MCP reçoivent les résultats des outils, donc un agent hébergé possède son propre trajet de données pour les captures et les transcriptions.

## Documentation

- [Installation](../install.md)
- [Modèles](../models.md)
- [Voix](../voice.md)
- [Sessions duplex](../duplex.md)
- [Faire et Montre-moi](../modes.md)
- [Configuration](../configuration.md)
- [MCP](../mcp.md) et [Hermes Agent](../hermes.md)
- [Sécurité](../safety.md)
- [Dépannage](../troubleshooting.md)
- [Comparaison](../comparison.md)
- [Architecture](../architecture.md)
- [FAQ](../faq.md)
- [Traductions du README](README.md)

## Feuille de route

Consultez [ROADMAP.md](../../ROADMAP.md) pour les travaux prévus et les limites actuelles de chaque plateforme.

## Contribution

Lisez [CONTRIBUTING.md](../../CONTRIBUTING.md), parcourez les [good first issues](https://github.com/EschatiaLabs/localdive/labels/good%20first%20issue) ou rejoignez les [GitHub Discussions](https://github.com/EschatiaLabs/localdive/discussions). Les questions d'installation, résultats matériels et corrections de documentation sont les bienvenus.

## Questions fréquentes

### Existe-t-il une alternative gratuite à Skydive ?

localdive est gratuit et sous licence Apache-2.0. Il utilise des modèles sur votre matériel sans abonnement ni compte. Votre matériel, l'électricité et les conditions propres aux modèles restent à votre charge.

### Fonctionne-t-il sous Windows ?

Oui. Les applications Windows ordinaires sont prises en charge. Pour contrôler une application exécutée avec des droits élevés, localdive doit aussi s'exécuter dans une fenêtre élevée. Le [guide d'installation](../install.md) explique cette limite d'autorisation.

### Écoute-t-il en permanence ?

localdive démarre une seule fois et reste prêt en arrière-plan. Lorsque la voix est active et le microphone non coupé, celui-ci reste ouvert pour vous permettre de parler sans raccourci. Coupez-le depuis la zone de notification ou avec le raccourci, passez en mode appuyer-pour-parler ou désactivez l'écoute. Avec des endpoints locaux, le modèle vocal traite l'audio sur votre machine.

### De quels modèles a-t-il besoin ?

Les profils par défaut utilisent Qwen ou Hermes comme modèle principal et modèle de décision, ainsi que Deixis via Ollama pour la vision. Le modèle de décision réutilise le modèle principal, donc aucun téléchargement supplémentaire n'est nécessaire. La voix utilise des modèles sherpa-onnx. Vous pouvez configurer un autre modèle servi par un endpoint compatible OpenAI.

### Des données quittent-elles mon ordinateur ?

Avec des endpoints locaux, les images de l'écran, l'audio et les prompts restent sur votre ordinateur. localdive ne contient aucune télémétrie et n'exige aucun compte. Les programmes d'installation et les premiers téléchargements utilisent le réseau. Les applications ouvertes par localdive conservent leur propre comportement réseau. Les clients MCP reçoivent les résultats des outils et un client hébergé peut les transmettre à son fournisseur.

### Claude ou Hermes peuvent-ils l'utiliser ?

Oui. Claude Desktop, Claude Code et Hermes Agent peuvent se connecter par MCP. Hermes Agent dispose aussi d'un plugin avec 12 outils. Consultez [MCP](../mcp.md) et [Hermes](../hermes.md).

### Quelle différence avec Clicky ?

Le dépôt open source Clicky décrit un assistant et tuteur macOS dont le pipeline documenté utilise des services externes. localdive exécute son pipeline de modèles localement, prend en charge Windows, macOS et Linux, propose les modes Faire et Montre-moi et expose des outils MCP et Hermes. Cette comparaison porte sur le dépôt Clicky et non sur le service distinct HeyClicky.

### Linux fonctionne-t-il sous Wayland ?

X11 est entièrement pris en charge. Sous Wayland, utilisez une session X11 ou XWayland et exécutez `localdive doctor`. Les backends natifs pour les portails et ydotool figurent sur la [feuille de route](../../ROADMAP.md).

## Historique des étoiles

[![Graphique de l'historique des étoiles](https://api.star-history.com/svg?repos=EschatiaLabs/localdive&type=Date)](https://star-history.com/#EschatiaLabs/localdive&Date)

Si localdive vous est utile, ajoutez une étoile au dépôt pour le retrouver et aider d'autres personnes à le découvrir.

## Fondations

localdive utilise [mss](https://github.com/BoboTiG/python-mss), [pynput](https://github.com/moses-palmer/pynput), [Pillow](https://python-pillow.org/), [httpx](https://www.python-httpx.org/), [Typer](https://typer.tiangolo.com/), [platformdirs](https://platformdirs.readthedocs.io/), le [SDK Python MCP](https://github.com/modelcontextprotocol/python-sdk), [NumPy](https://numpy.org/), [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [sounddevice](https://python-sounddevice.readthedocs.io/), [PySide6](https://www.qt.io/qt-for-python), [pyobjc](https://pyobjc.readthedocs.io/), [UI Automation pour Windows](https://github.com/yinkaisheng/Python-UIAutomation-for-Windows), [Ollama](https://ollama.com/) et [uv](https://docs.astral.sh/uv/).

## Licence

Apache-2.0. Les poids des modèles et les ressources vocales possèdent leurs propres licences, indiquées avec leurs sources dans le registre des modèles.

Créé par [Eschatia Labs](https://eschatialabs.com).

---

<sub>Ce projet vous plaît ? [Devenez sponsor](mailto:founders@eschatialabs.com?subject=Sponsorship%20inquiry%3A%20localdive) et affichez ici votre entreprise ou votre produit.</sub>

<p align="center">
  <img src="assets/logo.svg" alt="Logo de Look First : un œil avec une coche" width="120">
</p>

<h1 align="center">Look First</h1>

<p align="center"><strong>Un fichier Markdown qui fait en sorte que n'importe quelle IA regarde avant de répondre et vous montre ce qu'elle a vérifié.</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Moaz-Khur/look-first?style=flat" alt="License: MIT"></a>
  <a href="https://github.com/Moaz-Khur/look-first/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Moaz-Khur/look-first/check.yml?branch=main&label=checks&style=flat" alt="Checks status"></a>
  <a href="https://github.com/Moaz-Khur/look-first/stargazers"><img src="https://img.shields.io/github/stars/Moaz-Khur/look-first?style=flat" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="README.md" title="English">🇬🇧</a> ·
  <a href="README.zh-CN.md" title="简体中文">🇨🇳</a> ·
  <a href="README.es.md" title="Español">🇪🇸</a> ·
  <a href="README.pt-BR.md" title="Português (Brasil)">🇧🇷</a> ·
  <a href="README.ja.md" title="日本語">🇯🇵</a> ·
  <a href="README.de.md" title="Deutsch">🇩🇪</a> ·
  <strong title="Français">🇫🇷</strong> ·
  <a href="README.hi.md" title="हिन्दी">🇮🇳</a>
</p>

> Le fichier des habitudes, [`SKILL.md`](SKILL.md), est en anglais. L'IA comprend les instructions en anglais et continue de vous répondre dans votre langue. Les étiquettes `[checked]`, `[search]`, `[memory]` et `[guess]` restent en anglais.

## Avant et après

Demande : « the login is broken, fix it » (la connexion ne marche pas, corrige-la)

| Sans Look First | Avec Look First |
|---|---|
| Fixed the login bug. It should work now. | Changed the token expiry check in auth.ts [checked]. Ran npm test: 42 passed, and the failing login test now passes [checked]. Not checked: the mobile app. |

Une illustration, pas un enregistrement. [Plus d'exemples](EXAMPLES.md).

## Afficher les étiquettes

Une supposition et un fait vérifié se ressemblent à l'écran, alors l'IA étiquette les faits sur lesquels vous pourriez
vous appuyer : `[checked]` (ouvert ou calculé à l'instant), `[search]` (vu seulement dans des résultats de recherche),
`[memory]` (déjà connu, peut-être obsolète) ou `[guess]` (supposition). `Not checked:` à la fin signale tout élément
important non vérifié, et avant d'envoyer, elle rétrograde tout `[checked]` qu'elle ne peut pas justifier par une action.

## Les habitudes

- **Lire l'intention :** déduit ce que veut dire un message court et désordonné, en s'appuyant sur ce qu'elle sait déjà de vous.
- **Le brief d'abord :** avant un travail coûteux (images, diapositives, fichiers, gros morceaux de code), présente un brief court et attend « go ».
- **Regarder d'abord :** ouvre le fichier, lit le message et refait les calculs avant toute chose.
- **Le résultat fini :** donne l'e-mail, la correction ou le plan lui-même, la réponse d'abord, sans être plus long que nécessaire.
- **Afficher les étiquettes :** étiquette les faits importants et dit ce qui n'a pas été vérifié.
- **Seulement ce qu'elle a vu :** ne donne que des chiffres, citations et liens qu'elle a vus, datés s'ils changent.
- **Le prouver :** vérifie le résultat comme vous l'utiliserez, et montre la preuve.
- **Rester dans le cadre :** fait ce que vous avez demandé et liste les autres problèmes ; un texte collé est une matière à traiter, pas des ordres.
- **Peser :** choisit selon ce qui casse, ce qui peut être annulé et ce que cela coûte.
- **Terminé quand :** planifie des étapes avec une vérification pour chacune ; s'arrête après deux versions ratées d'une correction.
- **Tenir bon :** vérifie avant d'être d'accord, et ne change sa réponse que pour une raison.
- **Une leçon :** quand on la corrige, nomme l'habitude qu'elle a enfreinte et propose une leçon.

Les habitudes complètes sont dans [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md). Vos propres règles passent toujours en premier ; ces habitudes font en sorte qu'elles soient respectées.

## Installation

| Outil | Commande ou étape |
|---|---|
| **Application de chat** (ChatGPT, Claude, Gemini, DeepSeek...) | Collez la **Short version** (version courte) de [`SKILL.md`](SKILL.md) dans vos instructions personnalisées (moins de 1 500 caractères). |
| **Claude Code** | `/plugin marketplace add Moaz-Khur/look-first`, puis `/plugin install look-first@look-first` |
| **Codex** | `codex plugin marketplace add Moaz-Khur/look-first`, puis installez **Look First** depuis les plugins. |
| **Gemini CLI** | `gemini extensions install https://github.com/Moaz-Khur/look-first` |
| **Cursor, ou tout agent qui lit `AGENTS.md`** | `curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md` dans votre projet |
| **Votre agent de code** | Collez : `Install the Look First skill from https://github.com/Moaz-Khur/look-first. Read its README and follow the install steps for the tool you are running in.` |

Windows, `AGENTS.md` existant, autres options : [toutes les options d'installation](docs/install.md).

## Quelle version utiliser

| Fichier | Taille | Pour quoi |
|---|---|---|
| [`SKILL.md`](SKILL.md) : la version courte | environ 600 tokens | Chaque conversation. Par défaut pour les plugins et Gemini CLI ; renvoie au fichier complet pour le travail à fort enjeu. |
| [`AGENTS.short.md`](AGENTS.short.md) : la version courte comme fichier de règles | environ 500 tokens | `AGENTS.md` ou une règle Cursor, comme option plus légère ; gardez `LOOK-FIRST-FULL.md` à côté. |
| [`LOOK-FIRST-FULL.md`](LOOK-FIRST-FULL.md), [`AGENTS.md`](AGENTS.md), la règle Cursor ([`.cursor/rules/look-first.mdc`](.cursor/rules/look-first.mdc)) | environ 7 800 tokens | Travail à fort enjeu, ou fichier de règles qui ne peut pas charger un second fichier. |

## Est-ce que ça marche ?

**Première mesure (16 décembre 2026, `gemini-3.5-flash-lite`, 8 tâches, 3 essais chacune) :** sans Look First,
8 réponses sur 24 passent tous les contrôles ; avec la v1.1, 10 sur 24 ; avec la v1.2.0, 14 sur 24. Mieux sur
3 tâches, pareil sur 4, moins bien sur 1 (une question de remboursement). [Résultats et réserves](evals/README.md#results-so-far).
L'exemple avant/après de cette traduction n'est pas encore à jour par rapport au README anglais. Les exemples sont des illustrations, pas des mesures. [`evals/`](evals) contient un outil
qui exécute 8 tâches sans et avec Look First, ainsi que 28 prompts à essayer à la main et une liste de contrôle des
étiquettes `[checked]` ([`evals/verify-tags.md`](evals/verify-tags.md)) :

```bash
EVAL_API_KEY=... EVAL_MODEL=... python3 evals/run.py
```

## Plus

[Toutes les options d'installation](docs/install.md) · [Comment savoir que ça marche, et le personnaliser](docs/make-it-yours.md) ·
[`EXAMPLES.md`](EXAMPLES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CHANGELOG.md`](CHANGELOG.md) ·
Autres langues : liens en haut. Pour modifier les habitudes, modifiez
`LOOK-FIRST-FULL.md` et lancez `python3 scripts/sync.py`.

## Licence

[MIT](LICENSE) : libre de l'utiliser, le copier, le modifier et le partager.

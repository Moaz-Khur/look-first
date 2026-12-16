# Changelog

All notable changes to Look First are listed here. Versions follow the tags on the
[releases page](https://github.com/Moaz-Khur/look-first/releases).

## [Unreleased]

### Changed

- The Spanish, Portuguese (Brazil), Chinese (Simplified) and Japanese READMEs now follow the shorter English
  README: the coding before and after first, then the tags, the habits under their short names, and the compact
  install table.
- README: a coding before and after now comes straight after the one-line pitch, the source tags come next, and
  the page is about a quarter of its old length. The full install instructions, "How to know it is working",
  "Make it yours" and the list of files moved to `docs/install.md` and `docs/make-it-yours.md`.
- The habits have short names, used in the README, the full file and the short version: Read the intent, Use what's
  known, Brief first, Look first, The finished thing, Show the tags, Only what you've seen, Prove it, Stay in scope,
  Weigh it, Done when, Hold your ground, Stop and notice, One lesson.

### Added

- README in German (`README.de.md`), French (`README.fr.md`) and Hindi (`README.hi.md`), linked from the language
  bar in every README.
- `AGENTS.short.md`: the short version as a rules file (about 500 tokens), for a lighter `AGENTS.md` or Cursor rule.
  It is built by `scripts/sync.py`, and `--check` fails if it drifts.
- A square icon for plugin listings (`.claude-plugin/icon.png`, with the SVG source beside it), referenced from
  the Claude plugin manifest and the Codex plugin manifest.
- `EXAMPLES.md`: a spreadsheet request with a wrong total.

## [1.1.0] - 2026-12-16

### Changed

- `SKILL.md` is now the short version (about 600 tokens), with a rule to read the full habits once at the start
  of high-stakes work: code changes, money, legal or health questions, anything published or sent to others, and
  anything hard to undo. The full habits moved to `LOOK-FIRST-FULL.md`. The plugins and the Gemini extension load
  the short version; the full file sits beside it.
- `AGENTS.md` and the Cursor rule still hold the full habits, because a single downloaded file can't load a
  second one.
- The Codex skill install command downloads both files.
- README: Look First is described as the layer that makes your own instructions stick, with a guide to which
  version to use.

### The habits

- Before sending, back each `[checked]` tag with an action from the task, or downgrade it. Also in the Short
  version.
- Before costly work, state the expected time, generations or files in one line.
- One more example each for the minimal-diff and reproduce-first coding rules.
- A "Which version to use" guide, and how to load the full file per tool.

### Checks and evals

- `scripts/sync.py` builds every copy from `LOOK-FIRST-FULL.md`; `--check` runs in CI and also checks that the
  translations share the install commands and language bar. `scripts/check_links.py` checks relative links.
- `evals/run.py`: 8 tasks run without and with the habits against any OpenAI-compatible API in one command, graded
  automatically, with a `--dry-run` mode, unit tests, a fixture project with a failing test, and a results
  template. There are still no results.
- `evals/verify-tags.md` and `evals/list_checked.py`: check `[checked]` tags against the conversation trace.

## [1.0.0] - 2026-12-16

First release.

### The habits

- `SKILL.md`: the habits, plus a Short version for chat apps (under 1,500 characters).
- Ready-made files for coding agents: `AGENTS.md`, a Cursor rule, and plugin or extension manifests for Claude Code,
  Codex and Gemini CLI.
- `EXAMPLES.md`: before-and-after examples.

### Documentation

- README in English, Chinese, Spanish, Portuguese (Brazil) and Japanese.
- README first screen: a one-line pitch, an "Install in 30 seconds" section with the command for each tool, a checks
  status badge, and a note that the before-and-after answers are illustrative.
- Optional pinned-version install line.
- Contributing guide, security policy, and issue and pull request templates.

### Checks and evals

- A check that the copies of `SKILL.md` stay in sync and the Short version stays under 1,500 characters.
- `evals/`: 28 prompts for comparing answers with and without the habits, with instructions for running them.
  There are no results yet.

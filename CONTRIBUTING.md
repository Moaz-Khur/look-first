# Contributing to Look First

Thank you for helping. You don't need to write code: most useful contributions are plain text.

New here? Look for issues labelled
[`good first issue`](https://github.com/Moaz-Khur/look-first/labels/good%20first%20issue).

## Ways to help

### 1. Translate the README

1. Copy `README.md` to `README.<language code>.md`, for example `README.fr.md` or `README.ko.md`.
2. Translate the text. Keep these exactly as they are:
   - every command and code block
   - the file names and links
   - the tags `[checked]`, `[search]`, `[memory]` and `[guess]`
   - the `## About me`, `## My rules` and `## My lessons` example block
3. Add your language to the language bar near the top of your new file (the row of flags under the badges). You don't need to edit the other READMEs: the
   maintainer adds your language to them after merging.
4. Run `python3 scripts/sync.py --check`. It checks that your file has the same install commands as `README.md`
   and links to the other languages.
5. Open a pull request titled `Translation: <language>`.

The habits themselves (`LOOK-FIRST-FULL.md` and `SKILL.md`) stay in English, so they are the same for everyone.

### 2. Add a before-and-after example

Add it to the end of `EXAMPLES.md`, in the same shape as the others:

- **Request:** typed the way people really type.
- **Without the habits:** a typical weak answer.
- **With the habits:** the better answer.
- **Habit:** which habit made the difference, with its section number in `LOOK-FIRST-FULL.md`.

Keep it short, realistic and free of real names, companies and personal details.

### 3. Run the evals

[`evals/`](evals) runs 8 tasks with and without the habits in one command (`python3 evals/run.py`, with an API key),
and has 28 more prompts to run by hand. There are no results yet. Run them as described in
[`evals/README.md`](evals/README.md) and share what you find, including mixed or negative results.

### 4. Report a mistake the habits don't cover

[Open an issue](https://github.com/Moaz-Khur/look-first/issues/new/choose) with what you asked, what the AI did,
and which habit would have stopped it. Remove anything private first.

### 5. Tell us how it worked in your tool

Tried Look First in a chat app or coding agent? [Open an issue](https://github.com/Moaz-Khur/look-first/issues/new/choose)
with the tool, how you installed it, and what changed. Install problems are especially useful.

### 6. Change the habits themselves

Edit only `LOOK-FIRST-FULL.md`. Say in the pull request what went wrong without the change, ideally with a real example. Keep
it general: rules for one tool or one company belong in your own copy, not here.

`SKILL.md` (the short version), `AGENTS.md`, `AGENTS.short.md`, `.cursor/rules/look-first.mdc` and the files in `skills/look-first/` are
built from `LOOK-FIRST-FULL.md`. Don't edit them by hand. After changing `LOOK-FIRST-FULL.md`, run:

```bash
python3 scripts/sync.py
```

### Changing the install commands or links in README.md

The translated READMEs are written by people, so no script rewrites them. When you change an install command or the
language bar in `README.md`, make the same change in each `README.<language>.md`, then check:

```bash
python3 scripts/sync.py --check
```

If you can't write the other languages, copy the command across and say so in the pull request; a translator can
fix the words around it later.

### Checks to run before a pull request

The same checks run on every push and pull request. They need only Python 3:

```bash
python3 .github/check.py          # the Short version stays under 1,500 characters
python3 scripts/sync.py --check   # the copies match LOOK-FIRST-FULL.md, translations share the install commands
python3 scripts/check_links.py    # relative links and #anchors point somewhere real
python3 evals/validate.py         # the eval prompts are valid
python3 -m unittest discover -s evals -p "test_*.py"   # the eval harness and its grader
python3 evals/run.py --dry-run    # the eval harness runs end to end, without a model
```

## Good to know

- **One topic per pull request.** Small pull requests are reviewed faster.
- **Plain words.** Write for someone who is not technical and may not be a native English speaker.
- **Better, not longer.** A new rule should prevent a real mistake. If it only adds words, it will not be merged.
- **If an AI helped you, check every line yourself** before opening the pull request. You are responsible for what
  you submit.
- **Be kind.** Everyone is welcome here, whatever their language or experience.

By contributing, you agree that your contribution is shared under the [MIT licence](LICENSE).

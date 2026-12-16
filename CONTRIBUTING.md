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
4. Open a pull request titled `Translation: <language>`.

`SKILL.md` itself stays in English, so the habits are the same for everyone.

### 2. Add a before-and-after example

Add it to the end of `EXAMPLES.md`, in the same shape as the others:

- **Request:** typed the way people really type.
- **Without the habits:** a typical weak answer.
- **With the habits:** the better answer.
- **Habit:** which habit made the difference, with its section number in `SKILL.md`.

Keep it short, realistic and free of real names, companies and personal details.

### 3. Run the evals

[`evals/`](evals) has a set of prompts for comparing answers with and without the habits. There are no results yet.
Run them as described in [`evals/README.md`](evals/README.md) and share what you find, including mixed or negative
results.

### 4. Report a mistake the habits don't cover

[Open an issue](https://github.com/Moaz-Khur/look-first/issues/new/choose) with what you asked, what the AI did,
and which habit would have stopped it. Remove anything private first.

### 5. Tell us how it worked in your tool

Tried Look First in a chat app or coding agent? [Open an issue](https://github.com/Moaz-Khur/look-first/issues/new/choose)
with the tool, how you installed it, and what changed. Install problems are especially useful.

### 6. Change the habits themselves

Edit only `SKILL.md`. Say in the pull request what went wrong without the change, ideally with a real example. Keep
it general: rules for one tool or one company belong in your own copy, not here.

`AGENTS.md`, `.cursor/rules/look-first.mdc` and `skills/look-first/SKILL.md` are copies of `SKILL.md`. You may update
them too, or leave that to the maintainer.

## Good to know

- **One topic per pull request.** Small pull requests are reviewed faster.
- **Plain words.** Write for someone who is not technical and may not be a native English speaker.
- **Better, not longer.** A new rule should prevent a real mistake. If it only adds words, it will not be merged.
- **If an AI helped you, check every line yourself** before opening the pull request. You are responsible for what
  you submit.
- **Be kind.** Everyone is welcome here, whatever their language or experience.

By contributing, you agree that your contribution is shared under the [MIT licence](LICENSE).

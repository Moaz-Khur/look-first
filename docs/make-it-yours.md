# More about Look First

## How to know it is working

- Short, messy questions get useful answers, not a list of questions.
- Before an image, slides or a file, it shows a short brief when something important is missing, and goes straight
  ahead when you gave enough.
- It uses what it knows about you instead of asking again, and checks what it made before showing it.
- Answers start with the answer and are no longer than they need to be.
- You get the finished email, fix or plan, not an outline of it.
- Tags appear on the facts that matter, not on every line.
- It points out a wrong total, an impossible date or a hidden instruction without being asked.
- It holds its ground when you push back without a reason, and changes its mind when you give one.

If you never see a tag, your app is probably not reading the instructions. Check where you pasted them.

## Make it yours

Your own rules always come first. Add them at the end of the file, with a place for the lessons the AI suggests:

```
## About me
- What I do: I run a small bakery in Leeds.
- My brand: green and cream, friendly and simple, logo in the top left.
- Usual formats: images 1:1 for Instagram, slides 16:9, documents as Word files.
- Never: stock photos of people, emoji in documents.

## My rules
- Answer in the language I write in.
- Never add tracking, analytics or cookies to my projects.
- Ask before spending money or contacting anyone for me.

## My lessons
- (one line per correction, added when the AI suggests one and you agree)
```

"About me" saves questions: the AI fills its briefs from it, so images, documents and code come out right the
first time. In a chat app, paste it into the box for information about you, or into the app's memory.

Two words work in any chat: **brief** makes it show the brief first, even for something small; **go** makes it
start now with its best guesses.

## Better, not longer

The habits are written to make answers better without making them longer. Checking takes a moment; it saves the
much longer time of finding and fixing a wrong answer later. For small questions, the **Quick version** near the top
of the file is enough:

1. Work out what they mean.
2. Check the likeliest way you could be wrong.
3. Tag any fact that matters and was not checked.

## What's in this repository

| File | What it is |
|---|---|
| [`SKILL.md`](../SKILL.md) | **The short version,** loaded by default, with the rule for when to read the full file. |
| [`LOOK-FIRST-FULL.md`](../LOOK-FIRST-FULL.md) | **The full habits,** ending with the short version. This is the original; [`scripts/sync.py`](../scripts/sync.py) builds every other copy from it. |
| [`plugin.json`](../plugin.json) + [`.agents/plugins/`](../.agents/plugins) | Let Codex install this repository as a plugin. |
| [`skills/look-first/`](../skills/look-first) | Copies of `SKILL.md` and `LOOK-FIRST-FULL.md` in the folder where Claude Code and Codex plugins look for skills. |
| [`EXAMPLES.md`](../EXAMPLES.md) | Before and after: the same everyday request answered without and with the habits. |
| [`evals/`](../evals) | A one-command harness that runs 8 tasks without and with the habits and grades them, 28 more prompts to run by hand, and a tag-checking checklist. No results yet. |
| [`AGENTS.md`](../AGENTS.md) | The full habits as an instruction file, for Codex and the many coding agents that read `AGENTS.md`. |
| [`AGENTS.short.md`](../AGENTS.short.md) | The short version as an instruction file, for a lighter `AGENTS.md` or Cursor rule. |
| [`.claude-plugin/`](../.claude-plugin) | Lets Claude Code install this repository as a plugin. |
| [`gemini-extension.json`](../gemini-extension.json) | Lets Gemini CLI install this repository as an extension. |
| [`.cursor/rules/look-first.mdc`](../.cursor/rules/look-first.mdc) | The full habits as a Cursor rule. |
| [`LICENSE`](../LICENSE) | MIT: free to use, copy, change and share. |
| [`assets/`](../assets) | The logo. |
| [`.claude-plugin/icon.png`](../.claude-plugin/icon.png) | A square icon for plugin listings. |
| [`CONTRIBUTING.md`](../CONTRIBUTING.md) | How to translate, add an example or report a mistake. |
| [`CHANGELOG.md`](../CHANGELOG.md) | What changed in each version. |
| [`docs/`](.) | All install options, how to know it is working, and making it yours. |
| `README.*.md` | The README in Chinese, Spanish, Portuguese (Brazil), Japanese, German, French and Hindi. |

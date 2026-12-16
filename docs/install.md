# Install Look First

Set it up once; it then works in every chat. Pick your tool below. The [README](../README.md#install) has the quick version.

### In a chat app (ChatGPT, Claude, Gemini, DeepSeek and others)

1. Open [`SKILL.md`](../SKILL.md) and scroll to **Short version** at the end.
2. Click the copy button on the box.
3. Paste it into your app's settings, in the box for custom instructions. Depending on the app, this is called custom
   instructions, personal preferences, saved info, or the instructions of a custom assistant or project.

The short version is under 1,500 characters, so it fits small instruction boxes. If your app has no such box, paste it
at the start of a new chat. After that, just type the way you normally do.

### Claude Code

Run this inside Claude Code:

```
/plugin install look-first --marketplace Moaz-Khur/look-first
```

On an older version, use two steps instead:

```
/plugin marketplace add Moaz-Khur/look-first
/plugin install look-first@look-first
```

### Codex

Add it as a plugin, then install **Look First** from the plugins directory in Codex:

```
codex plugin marketplace add Moaz-Khur/look-first
```

Without the plugin, Codex also reads `AGENTS.md` in your project (see **Any coding agent** below). Or install the habits as a skill for every project:

**Mac or Linux:**

```bash
mkdir -p ~/.agents/skills/look-first && curl -o ~/.agents/skills/look-first/SKILL.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/SKILL.md && curl -o ~/.agents/skills/look-first/LOOK-FIRST-FULL.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/LOOK-FIRST-FULL.md
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills\look-first" | Out-Null; curl.exe -o "$HOME\.agents\skills\look-first\SKILL.md" https://raw.githubusercontent.com/Moaz-Khur/look-first/main/SKILL.md; curl.exe -o "$HOME\.agents\skills\look-first\LOOK-FIRST-FULL.md" https://raw.githubusercontent.com/Moaz-Khur/look-first/main/LOOK-FIRST-FULL.md
```

### Gemini CLI

```
gemini extensions install https://github.com/Moaz-Khur/look-first
```

### Cursor

Run this in your project folder. Cursor also reads `AGENTS.md`, so the commands under **Any coding agent** work too.

**Mac or Linux:**

```bash
mkdir -p .cursor/rules && curl -o .cursor/rules/look-first.mdc https://raw.githubusercontent.com/Moaz-Khur/look-first/main/.cursor/rules/look-first.mdc
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force .cursor\rules | Out-Null; curl.exe -o .cursor\rules\look-first.mdc https://raw.githubusercontent.com/Moaz-Khur/look-first/main/.cursor/rules/look-first.mdc
```

### DeepSeek

DeepSeek has no coding agent of its own: its models run inside agents such as Codex, and DeepSeek's own documentation
shows how. Use the steps for that agent. In DeepSeek's chat app, follow **In a chat app** above.

### Any coding agent

Many coding agents read a file named `AGENTS.md` in your project. Run this in your project folder.

**Mac or Linux, new file:**

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md
```

**Mac or Linux, add to the file you already have:**

```bash
curl -s https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md >> AGENTS.md
```

**Windows (PowerShell), new file:**

```powershell
curl.exe -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md
```

**Windows (PowerShell), add to the file you already have:**

```powershell
curl.exe -s https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.md | Add-Content AGENTS.md
```

If your agent reads a different file name, save it under that name instead.

**Pin a version (optional):** the commands above always download the latest `main`. To stay on a released version,
replace `main` in the URL with its tag, for example `v1.0.0`:

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/v1.0.0/AGENTS.md
```

Released versions are listed on the [releases page](https://github.com/Moaz-Khur/look-first/releases).

### The short `AGENTS.md` option

`AGENTS.md` and the Cursor rule hold the full habits, about 7,800 tokens. If you want a lighter rules file, use
[`AGENTS.short.md`](../AGENTS.short.md) instead: it holds the short version, about 600 tokens, and tells the AI to read
`LOOK-FIRST-FULL.md` beside it for high-stakes work (code changes, money, legal or health questions, anything published
or sent to other people, anything hard to undo).

**Mac or Linux, new file:**

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.short.md && curl -o LOOK-FIRST-FULL.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/LOOK-FIRST-FULL.md
```

**Windows (PowerShell), new file:**

```powershell
curl.exe -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/AGENTS.short.md; curl.exe -o LOOK-FIRST-FULL.md https://raw.githubusercontent.com/Moaz-Khur/look-first/main/LOOK-FIRST-FULL.md
```

If `LOOK-FIRST-FULL.md` isn't there, the AI can still read it at
https://raw.githubusercontent.com/Moaz-Khur/look-first/main/LOOK-FIRST-FULL.md

Which to choose: use the full `AGENTS.md` when a single file must carry everything, or when your agent won't open a
second file. Use `AGENTS.short.md` when you want fewer tokens in every request and your agent can open
`LOOK-FIRST-FULL.md` when it matters.

### In another tool that supports skills

Put `SKILL.md` and `LOOK-FIRST-FULL.md` in a folder named `look-first` inside your tool's skills folder. The few lines between the `---`
marks at the top tell the tool when to use it. Tools that don't use skills simply read them as text.

### In any AI, just once

Paste the whole of `LOOK-FIRST-FULL.md` at the start of a chat and write: "Follow these habits in this chat."

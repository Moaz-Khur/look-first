"""Builds every copy of the habits from one source file, and checks that nothing has drifted.

The source is LOOK-FIRST-FULL.md: the full habits, ending with the Short version. Edit only that file, then run:

    python3 scripts/sync.py           # rewrite the copies
    python3 scripts/sync.py --check   # fail if a copy or a translation is out of date (CI runs this)

The translated READMEs are written by people, so they are never generated. --check only makes sure that the
parts they must share with README.md are still the same: the install commands and the language bar.

No dependencies: Python 3.8 or newer.
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = "LOOK-FIRST-FULL.md"
FULL_URL = "https://raw.githubusercontent.com/Moaz-Khur/look-first/main/LOOK-FIRST-FULL.md"

SKILL_FRONT_MATTER = (
    "---\n"
    "name: look-first\n"
    "description: Working habits for any AI assistant, on any request where the answer matters (questions, writing, research, decisions, plans and code). Work out what a short or messy message means, use what is already known about the user, show a short brief before making images, video, slides, files or big code, look at the real thing before answering, give the finished thing, check it before sending, and show what was checked and what was not.\n"
    "---\n"
    "\n"
)

# SKILL.md: the short version, loaded by default, and the rule for when to read the full file.
COMPACT = """# Look First

Working habits for better, checkable answers. This is the short version: follow it on every request.

**For high-stakes work, read the full habits once, at the start of the task:** code changes, money, legal or health
questions, anything that will be published or sent to other people, and anything hard to undo. They are in
`LOOK-FIRST-FULL.md`, in the same folder as this file, or at
{url}

## Short version (to paste into custom instructions)

{short}

<!-- Built from LOOK-FIRST-FULL.md by scripts/sync.py. Edit that file, not this one. -->
"""

# AGENTS.short.md: the short version as a rules file, for a lighter AGENTS.md or Cursor rule.
AGENTS_SHORT = """# Look First (short version)

Working habits for better, checkable answers. This is the short version: follow it on every request.

**For high-stakes work, read the full habits once, at the start of the task:** code changes, money, legal or health
questions, anything that will be published or sent to other people, and anything hard to undo. They are in
`LOOK-FIRST-FULL.md`, in the same folder as this file if it was downloaded with it, or at
{url}

## Short version

{short}

<!-- Built from LOOK-FIRST-FULL.md by scripts/sync.py. Edit that file, not this one. -->
"""

CURSOR_FRONT_MATTER = (
    "---\n"
    "description: Working habits for better, checkable answers. Work out what the user means, use what is already"
    " known about them, show a short brief before costly work, look before answering, give the finished thing,"
    " check it before sending, show what was checked, and change only what the task needs.\n"
    "alwaysApply: true\n"
    "---\n\n"
)


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def split_front_matter(text):
    """Returns (front matter including its --- lines, body)."""
    if text.startswith("---\n"):
        end = text.index("\n---\n", 4) + len("\n---\n")
        return text[:end], text[end:].lstrip("\n")
    return "", text


def short_version(text):
    """The last Short version block of the source, with its fences."""
    heading = list(re.finditer(r"^#+ .*Short version", text, re.M))
    if not heading:
        raise SystemExit(f"{SOURCE} has no Short version heading.")
    block = re.search(r"^```[^\n]*\n.*?^```$", text[heading[-1].start():], re.M | re.S)
    if not block:
        raise SystemExit(f"{SOURCE} has no Short version block.")
    return block.group(0)


def targets():
    """Every generated file, as {path: expected contents}."""
    _, full = split_front_matter(read(SOURCE))
    compact = SKILL_FRONT_MATTER + COMPACT.format(url=FULL_URL, short=short_version(full))
    return {
        "SKILL.md": compact,
        "skills/look-first/SKILL.md": compact,
        "skills/look-first/LOOK-FIRST-FULL.md": full,
        "AGENTS.md": full,
        "AGENTS.short.md": AGENTS_SHORT.format(url=FULL_URL, short=short_version(full)),
        ".cursor/rules/look-first.mdc": CURSOR_FRONT_MATTER + full,
    }


def fenced_blocks(text):
    return re.findall(r"^```[^\n]*\n(.*?)^```", text, re.M | re.S)


def translation_problems():
    """Checks the parts of README.<lang>.md that must stay the same as README.md."""
    problems = []
    english = read("README.md")
    readmes = sorted(name for name in os.listdir(ROOT) if re.fullmatch(r"README\.[A-Za-z-]+\.md", name))
    install = [block for block in fenced_blocks(english) if "Moaz-Khur/look-first" in block]
    for name in readmes:
        text = read(name)
        for block in install:
            if block not in text:
                first = block.strip().splitlines()[0]
                problems.append(f"{name}: install command differs from README.md: {first[:80]}")
        for other in ["README.md"] + readmes:
            if other != name and f'href="{other}"' not in text:
                problems.append(f"{name}: language bar has no link to {other}.")
    for name in readmes:
        if f'href="{name}"' not in english:
            problems.append(f"README.md: language bar has no link to {name}.")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="change nothing; exit 1 if anything is out of date")
    args = parser.parse_args()

    problems = []
    for path, expected in targets().items():
        full = os.path.join(ROOT, path)
        current = read(path) if os.path.exists(full) else None
        if current == expected:
            continue
        if args.check:
            problems.append(f"{path} is out of date. Edit {SOURCE}, then run: python3 scripts/sync.py")
        else:
            os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
            with open(full, "w", encoding="utf-8", newline="\n") as f:
                f.write(expected)
            print(f"Updated {path}")

    problems += translation_problems()
    for problem in problems:
        print(problem)
    if not problems:
        print("All copies match " + SOURCE + "; translations share the install commands and language bar.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

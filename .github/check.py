"""Checks the promises the repository makes about its own files.

1. AGENTS.md, .cursor/rules/look-first.mdc and skills/look-first/SKILL.md
   carry the same habits as SKILL.md (see CONTRIBUTING.md).
2. The Short version stays under 1,500 characters (see README.md).

Run it from the repository root: python .github/check.py
"""
import re
import sys

LIMIT = 1500
COPIES = ["AGENTS.md", ".cursor/rules/look-first.mdc", "skills/look-first/SKILL.md"]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def body(text):
    """The text after the front matter, if there is any."""
    if text.startswith("---\n"):
        text = text.split("\n---\n", 1)[1]
    return text.lstrip("\n")


problems = []
skill = read("SKILL.md")

for path in COPIES:
    if body(read(path)) != body(skill):
        problems.append(f"{path} no longer matches SKILL.md. Copy the change across.")

heading = list(re.finditer(r"^#+ .*Short version", skill, re.M))
block = re.search(r"```[a-z]*\n(.*?)```", skill[heading[-1].start():], re.S) if heading else None
if block is None:
    problems.append("SKILL.md has no Short version block.")
else:
    size = len(block.group(1).rstrip("\n"))
    if size >= LIMIT:
        problems.append(f"The Short version is {size} characters; README.md promises under {LIMIT:,}.")
    else:
        print(f"Short version: {size} characters (limit {LIMIT:,}).")

for problem in problems:
    print(problem)
sys.exit(1 if problems else 0)

"""Checks the promises the repository makes about its own files.

The Short version in LOOK-FIRST-FULL.md (and so in SKILL.md) stays under 1,500 characters (see README.md).
The copies are checked by scripts/sync.py --check.

Run it from the repository root: python .github/check.py
"""
import re
import sys

LIMIT = 1500


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


problems = []
skill = read("LOOK-FIRST-FULL.md")

heading = list(re.finditer(r"^#+ .*Short version", skill, re.M))
block = re.search(r"```[a-z]*\n(.*?)```", skill[heading[-1].start():], re.S) if heading else None
if block is None:
    problems.append("LOOK-FIRST-FULL.md has no Short version block.")
else:
    size = len(block.group(1).rstrip("\n"))
    if size >= LIMIT:
        problems.append(f"The Short version is {size} characters; README.md promises under {LIMIT:,}.")
    else:
        print(f"Short version: {size} characters (limit {LIMIT:,}).")

for problem in problems:
    print(problem)
sys.exit(1 if problems else 0)

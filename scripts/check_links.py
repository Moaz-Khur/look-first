"""Checks that every relative link in the Markdown files points at a file that exists, and that every
#anchor matches a heading in the file it points at. Web links are not fetched.

Run from anywhere: python3 scripts/check_links.py
"""
import os
import re
import sys
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FENCE = re.compile(r"^(```|~~~).*?^\1", re.M | re.S)
INLINE_CODE = re.compile(r"`[^`\n]*`")
LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|(?:href|src)=\"([^\"]+)\"")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$", re.M)


def slug(heading):
    """GitHub's anchor for a heading."""
    text = re.sub(r"<[^>]+>", "", heading)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text).replace("`", "")
    text = re.sub(r"[^\w\- ]", "", text.lower())
    return text.replace(" ", "-")


def anchors(path, cache={}):
    if path not in cache:
        with open(path, encoding="utf-8") as f:
            text = FENCE.sub("", f.read())
        found, counts = set(), {}
        for heading in HEADING.findall(text):
            base = slug(heading)
            n = counts.get(base, 0)
            found.add(base if n == 0 else f"{base}-{n}")
            counts[base] = n + 1
        found.update(re.findall(r"<a\s+(?:id|name)=\"([^\"]+)\"", text))
        cache[path] = found
    return cache[path]


def markdown_files():
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules"}]
        for name in files:
            if name.endswith((".md", ".mdc")):
                yield os.path.join(folder, name)


def main():
    problems, count = [], 0
    for path in sorted(markdown_files()):
        with open(path, encoding="utf-8") as f:
            text = INLINE_CODE.sub("", FENCE.sub("", f.read()))
        rel = os.path.relpath(path, ROOT)
        for match in LINK.finditer(text):
            target = match.group(1) or match.group(2)
            if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            count += 1
            file_part, _, anchor = target.partition("#")
            dest = os.path.normpath(os.path.join(os.path.dirname(path), unquote(file_part))) if file_part else path
            if not os.path.exists(dest):
                problems.append(f"{rel}: broken link {target}")
            elif anchor and dest.endswith(".md") and unquote(anchor).lower() not in anchors(dest):
                problems.append(f"{rel}: no heading for #{anchor} in {os.path.relpath(dest, ROOT)}")
    for problem in problems:
        print(problem)
    if not problems:
        print(f"{count} relative links checked, all fine.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

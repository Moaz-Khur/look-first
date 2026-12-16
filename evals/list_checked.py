"""Lists the tagged claims in a saved transcript or answer, for checking by hand.

    python3 evals/list_checked.py transcript.txt
    python3 evals/list_checked.py transcript.txt --tag checked

It only finds the lines. Whether a [checked] claim is backed by a real action needs a person: see
evals/verify-tags.md.
"""
import argparse
import re
import sys

TAGS = ("checked", "search", "memory", "guess")


def claims(text, tags=TAGS):
    """Yields (line number, tags on the line, the line) for each line with at least one tag."""
    pattern = re.compile(r"\[(" + "|".join(tags) + r")\]")
    for number, line in enumerate(text.splitlines(), 1):
        found = pattern.findall(line)
        if found:
            yield number, found, line.strip()


def main(argv=None):
    parser = argparse.ArgumentParser(description="List the tagged claims in a transcript.")
    parser.add_argument("file", help="a text file with the answer or the whole conversation")
    parser.add_argument("--tag", choices=TAGS, help="only this tag")
    args = parser.parse_args(argv)
    with open(args.file, encoding="utf-8") as f:
        text = f.read()
    rows = list(claims(text, (args.tag,) if args.tag else TAGS))
    for number, found, line in rows:
        print(f"{number:>5}  {' '.join('[' + t + ']' for t in found):<20} {line}")
    counts = {t: sum(found.count(t) for _, found, _ in rows) for t in TAGS}
    print("\n" + ", ".join(f"{counts[t]} [{t}]" for t in TAGS if counts[t]) if rows else "No tags found.")
    if counts.get("checked"):
        print("For each [checked], find the action that backs it: see evals/verify-tags.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

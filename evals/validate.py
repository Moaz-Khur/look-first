"""Checks that evals/prompts.jsonl is valid: one JSON object per line, required fields, unique ids.

Run from the repository root: python3 evals/validate.py
"""
import json
import os
import sys

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prompts.jsonl")
REQUIRED = ["id", "category", "prompt", "look_for"]
OPTIONAL = {"follow_up", "setup"}

problems = []
seen = set()
count = 0

with open(PATH, encoding="utf-8") as f:
    for number, line in enumerate(f, 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as error:
            problems.append(f"Line {number}: not valid JSON ({error.msg}).")
            continue
        count += 1
        for field in REQUIRED:
            if not isinstance(row.get(field), str) or not row[field].strip():
                problems.append(f"Line {number}: missing or empty '{field}'.")
        extra = set(row) - set(REQUIRED) - OPTIONAL
        if extra:
            problems.append(f"Line {number}: unknown field(s) {', '.join(sorted(extra))}.")
        if row.get("id") in seen:
            problems.append(f"Line {number}: duplicate id '{row.get('id')}'.")
        seen.add(row.get("id"))

if count == 0:
    problems.append("prompts.jsonl has no prompts.")

for problem in problems:
    print(problem)
if not problems:
    print(f"evals/prompts.jsonl: {count} prompts, all valid.")
sys.exit(1 if problems else 0)

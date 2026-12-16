"""Grades the saved answers of an earlier run again, with the checks in tasks.json as they are now.

    python3 evals/regrade.py evals/results/2026-12-16-gemini-3.5-flash-lite.json

No model is called. It prints the pass counts before and after, and every answer whose verdict changed, so a change
to the checks can be seen to do what it says and nothing else. The results files are not changed.
"""
import json
import os
import sys

import run


def tasks_for(meta):
    name = meta.get("tasks", "tasks.json")
    return {t["id"]: t for t in run.load_tasks(os.path.join(run.HERE, name))}


def regrade(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    tasks = tasks_for(data["meta"])
    changed = []
    for row in data["rows"]:
        verdict, checks = run.grade(tasks[row["task"]], row["answer"])
        if verdict != row["verdict"]:
            changed.append((row, verdict, checks))
    return data, changed


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        raise SystemExit("Usage: python3 evals/regrade.py <results .json>")
    data, changed = regrade(argv[0])
    meta = data["meta"]
    tasks = tasks_for(meta)
    new_rows = [dict(r) for r in data["rows"]]
    for r in new_rows:
        r["verdict"] = run.grade(tasks[r["task"]], r["answer"])[0]
    for mode in run.modes_of(meta):
        old = run.rate(data["rows"], mode)
        new = run.rate(new_rows, mode)
        print(f"{run.label(mode, meta)}: {old[0]} of {old[2]} passed before, {new[0]} of {new[2]} now.")
    for row, verdict, checks in changed:
        failing = ", ".join(name for name, ok in checks.items() if not ok) or "none"
        print(f"- {row['task']}, {run.label(row['mode'], meta).lower()}, run {row['run']}: "
              f"{row['verdict']} -> {verdict} (failing now: {failing})")
    if not changed:
        print("No verdict changed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

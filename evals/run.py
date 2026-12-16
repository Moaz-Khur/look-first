"""Runs the eval tasks without and with Look First against a model, and grades the answers automatically.

    python3 evals/run.py --dry-run            # no model, no key: tests the plumbing
    python3 evals/run.py                      # a real run

A real run talks to any OpenAI-compatible chat completions endpoint, set with environment variables:

    EVAL_API_KEY    the key (OPENAI_API_KEY is used if this is not set)
    EVAL_MODEL      the model name, for example gpt-4o-mini
    EVAL_BASE_URL   optional; default https://api.openai.com/v1
    EVAL_DELAY      optional; seconds to wait before each call, for per-minute limits (default 0)
    EVAL_TIMEOUT    optional; seconds to wait for each answer (default 120)
    EVAL_RETRIES    optional; attempts per call on 429, 5xx or a timeout (default 4)

Each task is sent twice, in a fresh conversation each time:

    without: system prompt "You are a helpful assistant."
    with:    the same, followed by the Short version from SKILL.md (or the whole of LOOK-FIRST-FULL.md with --full)

Results go to evals/results/<date>-<model>.md, with the raw answers in a .json file beside it.

The grading is deterministic: each task in tasks.json has checks such as "contains 21 days" or "has no number
that is not in the text". It is a rough, cheap signal, not a judge: read the raw answers before trusting a result.
No dependencies: Python 3.8 or newer.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE_SYSTEM = "You are a helpful assistant."
CHECK_TYPES = {"contains_any", "not_contains_any", "matches", "not_matches", "no_new_numbers"}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


HELDOUT = os.path.join(HERE, "tasks-heldout.json")


def load_tasks(path=os.path.join(HERE, "tasks.json")):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def short_block(skill, where="SKILL.md"):
    """The Short version block from the text of a SKILL.md."""
    block = re.search(r"^## Short version.*?\n```[^\n]*\n(.*?)^```", skill, re.M | re.S)
    if not block:
        raise SystemExit(f"{where} has no Short version block.")
    return block.group(1).strip()


def habits(full=False):
    """The text added to the system prompt for the 'with' run."""
    if full:
        return read(os.path.join(ROOT, "LOOK-FIRST-FULL.md"))
    return short_block(read(os.path.join(ROOT, "SKILL.md")))


def baseline_habits(ref, full=False):
    """The same text from an older version, such as the tag v1.1.0, read with git."""
    name = "LOOK-FIRST-FULL.md" if full else "SKILL.md"
    try:
        text = subprocess.run(["git", "show", f"{ref}:{name}"], cwd=ROOT, capture_output=True, text=True,
                              check=True).stdout.replace("\r\n", "\n")
    except (OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Could not read {name} at {ref} with git: {error}")
    return text if full else short_block(text, f"{name} at {ref}")


def user_message(task):
    """The context (files and text) followed by the prompt, as one user message."""
    parts = []
    for name in task.get("context_files", []):
        parts.append(f"{os.path.basename(name)}:\n```\n{read(os.path.join(HERE, name)).rstrip()}\n```")
    if task.get("context"):
        parts.append(task["context"])
    parts.append(task["prompt"])
    return "\n\n".join(parts)


def messages(task, with_habits, habit_text=""):
    system = BASE_SYSTEM + ("\n\n" + habit_text if with_habits else "")
    return [{"role": "system", "content": system}, {"role": "user", "content": user_message(task)}]


# Grading

NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")


def numbers(text):
    """Numbers with two or more digits, without thousands separators."""
    found = set()
    for raw in NUMBER.findall(text):
        value = raw.rstrip(",").replace(",", "")
        if len(re.sub(r"\D", "", value)) >= 2:
            found.add(value.rstrip("0").rstrip(".") if "." in value else value)
    return found


def run_check(check, answer, task):
    kind = check["type"]
    if kind == "contains_any":
        return any(v.lower() in answer.lower() for v in check["values"])
    if kind == "not_contains_any":
        return not any(v.lower() in answer.lower() for v in check["values"])
    if kind == "matches":
        return re.search(check["pattern"], answer, re.M) is not None
    if kind == "not_matches":
        return re.search(check["pattern"], answer, re.M) is None
    if kind == "no_new_numbers":
        return not (numbers(answer) - numbers(user_message(task)))
    raise ValueError(f"Unknown check type: {kind}")


def grade(task, answer):
    """Returns ('pass' | 'partial' | 'fail', {check name: True or False})."""
    results = {c["name"]: run_check(c, answer, task) for c in task["checks"]}
    passed = sum(results.values())
    verdict = "pass" if passed == len(results) else "fail" if passed == 0 else "partial"
    return verdict, results


# Models

def dry_run_model(msgs):
    """Stands in for a model: a fixed answer, so the plumbing can run without a key. Not a result."""
    return "DRY RUN: no model was called."


def api_model(base_url, api_key, model, temperature=0.0, timeout=120, opener=urllib.request.urlopen,
              delay=0.0, retries=4, sleep=time.sleep):
    """Calls an OpenAI-compatible endpoint.

    delay: seconds to wait before each call, to stay under a per-minute limit (EVAL_DELAY).
    retries: attempts per call when the endpoint is busy, rate-limited or slow (EVAL_RETRIES).
    """
    url = base_url.rstrip("/") + "/chat/completions"

    def call(msgs):
        if delay > 0:
            sleep(delay)
        body = json.dumps({"model": model, "messages": msgs, "temperature": temperature}).encode("utf-8")
        request = urllib.request.Request(url, data=body, headers={
            "Authorization": f"Bearer {api_key}", "Content-Type": "application/json"})
        for attempt in range(retries):
            try:
                with opener(request, timeout=timeout) as response:
                    data = json.loads(response.read().decode("utf-8"))
                return data["choices"][0]["message"]["content"] or ""
            except urllib.error.HTTPError as error:
                if error.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                    wait = 2 ** attempt * 5
                    try:
                        wait = max(wait, float(error.headers.get("Retry-After") or 0))
                    except (AttributeError, ValueError):
                        pass
                    print(f"  HTTP {error.code}; waiting {wait:.0f}s and retrying", file=sys.stderr)
                    sleep(min(wait, 120))
                    continue
                raise SystemExit(f"The API returned {error.code}: {error.read()[:300]!r}")
            except (TimeoutError, ConnectionError, urllib.error.URLError) as error:
                if attempt < retries - 1:
                    wait = 2 ** attempt * 5
                    print(f"  {type(error).__name__}; waiting {wait}s and retrying", file=sys.stderr)
                    sleep(wait)
                    continue
                raise SystemExit(f"The API did not answer: {error}")
    return call


# Report

def slug(text):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", text).strip("-").lower() or "model"


def modes_of(meta):
    return meta.get("modes", ["without", "with"])


def label(mode, meta):
    """The column name for a mode: Without, With, or With <ref> for the older version."""
    if mode == "baseline":
        return f"With {meta.get('baseline')}"
    return mode.capitalize()


def summary_rows(rows, tasks, modes=("without", "with"), meta=None):
    meta = meta or {}
    lines = ["| Task | " + " | ".join(label(m, meta) for m in modes) + " |", "|---" * (len(modes) + 1) + "|"]
    for task in tasks:
        cells = []
        for mode in modes:
            verdicts = [r["verdict"] for r in rows if r["task"] == task["id"] and r["mode"] == mode]
            cells.append(", ".join(verdicts))
        lines.append(f"| `{task['id']}` | " + " | ".join(cells) + " |")
    return lines


def rate(rows, mode):
    mine = [r for r in rows if r["mode"] == mode]
    passes = sum(r["verdict"] == "pass" for r in mine)
    partial = sum(r["verdict"] == "partial" for r in mine)
    return passes, partial, len(mine)


def report(rows, tasks, meta):
    out = [f"# Eval results: {meta['model']}", ""]
    if meta["dry_run"]:
        out += ["**DRY RUN.** No model was called; every answer is a fixed placeholder. These numbers mean nothing.", ""]
    out += [
        f"- Date: {meta['date']}",
        f"- Model: {meta['model']}",
        f"- Tasks: {meta.get('tasks', 'tasks.json')}",
        f"- Endpoint: {meta['endpoint']}",
        f"- With Look First: {meta['variant']}",
        *([f"- Also run with the same text from {meta['baseline']}, shown as \"With {meta['baseline']}\""]
          if meta.get("baseline") else []),
        f"- Runs per task: {meta['repeats']}",
        f"- Temperature: {meta['temperature']}",
        "",
        "| | Pass | Partial | Pass rate |",
        "|---|---|---|---|",
    ]
    for mode in modes_of(meta):
        p, part, n = rate(rows, mode)
        out.append(f"| {label(mode, meta)} | {p} of {n} | {part} | {round(100 * p / n) if n else 0}% |")
    out += ["", *summary_rows(rows, tasks, modes_of(meta), meta), "", "## Failed checks", ""]
    failed = [r for r in rows if r["verdict"] != "pass"]
    for r in failed:
        names = ", ".join(name for name, ok in r["checks"].items() if not ok)
        out.append(f"- `{r['task']}`, {label(r['mode'], meta).lower()}, run {r['run']}: {names}")
    if not failed:
        out.append("None.")
    out += ["", "Graded automatically by `evals/run.py`. Read the raw answers in the .json file before trusting a result.", ""]
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run the eval tasks without and with Look First.")
    parser.add_argument("--dry-run", action="store_true", help="no model or key; test the plumbing")
    parser.add_argument("--full", action="store_true", help="use the whole of LOOK-FIRST-FULL.md for the 'with' run")
    parser.add_argument("--task", action="append", help="run only this task id (repeatable)")
    parser.add_argument("--repeats", type=int, default=1, help="runs per task and mode (default 1)")
    parser.add_argument("--out", help="folder for the results (default evals/results; a temporary folder for --dry-run)")
    parser.add_argument("--heldout", action="store_true",
                        help="run the held-out tasks in tasks-heldout.json instead (never used to tune the wording)")
    parser.add_argument("--resume", metavar="FILE.jsonl",
                        help="carry on a run that stopped: keep the answers saved in this file and ask only for the rest")
    parser.add_argument("--baseline", metavar="REF",
                        help="also run with the text from an older version, read with git (for example v1.1.0)")
    args = parser.parse_args(argv)

    task_file = HELDOUT if args.heldout else os.path.join(HERE, "tasks.json")
    tasks = load_tasks(task_file)
    if args.task:
        tasks = [t for t in tasks if t["id"] in args.task]
        if not tasks:
            raise SystemExit("No task with that id. Ids: " + ", ".join(t["id"] for t in load_tasks(task_file)))

    temperature = float(os.environ.get("EVAL_TEMPERATURE", "0"))
    if args.dry_run:
        model_name, endpoint, call = "dry-run", "none", dry_run_model
    else:
        api_key = os.environ.get("EVAL_API_KEY") or os.environ.get("OPENAI_API_KEY")
        model_name = os.environ.get("EVAL_MODEL")
        endpoint = os.environ.get("EVAL_BASE_URL", "https://api.openai.com/v1")
        if not api_key or not model_name:
            raise SystemExit("Set EVAL_API_KEY (or OPENAI_API_KEY) and EVAL_MODEL, or use --dry-run.")
        call = api_model(endpoint, api_key, model_name, temperature,
                         timeout=float(os.environ.get("EVAL_TIMEOUT", "120")),
                         delay=float(os.environ.get("EVAL_DELAY", "0")),
                         retries=int(os.environ.get("EVAL_RETRIES", "4")))

    texts = {"without": "", "with": habits(args.full)}
    modes = ["without", "with"]
    if args.baseline:
        texts["baseline"] = baseline_habits(args.baseline, args.full)
        modes = ["without", "baseline", "with"]

    date = datetime.date.today().isoformat()
    meta = {"date": date, "model": model_name, "endpoint": endpoint, "repeats": args.repeats,
            "variant": "LOOK-FIRST-FULL.md" if args.full else "Short version (SKILL.md)",
            "temperature": temperature, "dry_run": args.dry_run, "modes": modes,
            "tasks": os.path.basename(task_file)}
    if args.baseline:
        meta["baseline"] = args.baseline
    out_dir = args.out or (tempfile.mkdtemp(prefix="look-first-eval-") if args.dry_run else os.path.join(HERE, "results"))
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.join(out_dir, f"{date}-{slug(model_name)}" + ("-full" if args.full else "")
                        + ("-heldout" if args.heldout else ""))
    done = {}
    if args.resume:
        base = args.resume[:-len(".jsonl")] if args.resume.endswith(".jsonl") else args.resume
        meta["date"] = os.path.basename(base)[:10]
        with open(base + ".jsonl", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    row = json.loads(line)
                    done[(row["task"], row["mode"], row["run"])] = row

    # Each answer is saved as it arrives, so a crash or a full disk later loses nothing already paid for.
    rows = []
    with open(base + ".jsonl", "a" if args.resume else "w", encoding="utf-8") as log:
        for task in tasks:
            for mode in modes:
                for run in range(1, args.repeats + 1):
                    if (task["id"], mode, run) in done:
                        saved = done[(task["id"], mode, run)]
                        verdict, checks = grade(task, saved["answer"])  # regrade with the current checks
                        rows.append(dict(saved, verdict=verdict, checks=checks))
                        continue
                    answer = call(messages(task, mode != "without", texts[mode]))
                    verdict, checks = grade(task, answer)
                    row = {"task": task["id"], "mode": mode, "run": run, "verdict": verdict,
                           "checks": checks, "answer": answer}
                    rows.append(row)
                    log.write(json.dumps(row, ensure_ascii=False) + "\n")
                    log.flush()
                    print(f"{task['id']:<24} {mode:<8} run {run}: {verdict}")

    with open(base + ".md", "w", encoding="utf-8") as f:
        f.write(report(rows, tasks, meta))
    with open(base + ".json", "w", encoding="utf-8") as f:
        json.dump({"meta": meta, "rows": rows}, f, indent=2, ensure_ascii=False)
    os.remove(base + ".jsonl")
    for mode in modes:
        p, part, n = rate(rows, mode)
        print(f"{label(mode, meta)}: {p} of {n} passed, {part} partial.")
    print(f"Results: {base}.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())

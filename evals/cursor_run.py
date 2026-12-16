"""Runs the same tasks inside Cursor's command-line agent, with the rules file as the only difference.

    CURSOR_API_KEY=... python3 evals/cursor_run.py --model composer-2.5 --baseline ccfd8a4 --repeats 3
    CURSOR_API_KEY=... python3 evals/cursor_run.py --model composer-2.5 --baseline ccfd8a4 --repeats 3 --heldout

run.py sends the Short version to a bare model as its system prompt. This script tests what a Cursor user gets: the
agent keeps its own system prompt and tools, and look-first arrives the way the repo ships it, as
.cursor/rules/look-first.mdc. Each answer comes from a fresh, empty workspace that holds only that rules file:

    without   no rules file
    baseline  .cursor/rules/look-first.mdc from the --baseline ref, read with git
    with      .cursor/rules/look-first.mdc as it is in this checkout

The prompt is the same user message run.py sends (context files pasted in, then the context, then the prompt), the
agent runs in ask mode (read-only, so it answers instead of editing), and the answers are graded with the same checks.
The results file has the same shape as run.py's, so regrade.py works on it.
"""
import argparse
import concurrent.futures
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

import run

RULES = ".cursor/rules/look-first.mdc"
AGENT = os.environ.get("LOOK_FIRST_AGENT", os.path.expanduser("~/.local/bin/cursor-agent"))


def rules_at(ref=None):
    """The rules file as it is in this checkout, or at an older git ref."""
    if ref is None:
        return run.read(os.path.join(run.ROOT, RULES))
    try:
        return subprocess.run(["git", "show", f"{ref}:{RULES}"], cwd=run.ROOT, capture_output=True, text=True,
                              check=True).stdout
    except (OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Could not read {RULES} at {ref} with git: {error}")


def make_workspace(rules_text):
    """A fresh empty folder, with the rules file in it when there is one."""
    folder = tempfile.mkdtemp(prefix="look-first-cursor-")
    if rules_text:
        os.makedirs(os.path.join(folder, ".cursor", "rules"))
        with open(os.path.join(folder, RULES), "w", encoding="utf-8") as f:
            f.write(rules_text)
    return folder


def agent_answer(prompt, model, folder, timeout=600, runner=subprocess.run):
    """One answer from cursor-agent in ask mode. Raises RuntimeError when it fails."""
    cmd = [AGENT, "-p", prompt, "--model", model, "--mode", "ask", "--trust", "--output-format", "json",
           "--workspace", folder]
    done = runner(cmd, cwd=folder, capture_output=True, text=True, timeout=timeout)
    try:
        data = json.loads(done.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        raise RuntimeError(f"exit {done.returncode}: {(done.stderr or done.stdout).strip()[:300]}")
    if data.get("is_error") or not isinstance(data.get("result"), str):
        raise RuntimeError(f"agent error: {str(data)[:300]}")
    return data["result"]


def ask(task, mode, texts, model, retries=3, timeout=600, runner=subprocess.run, wait=10):
    folder = make_workspace(texts[mode])
    try:
        for attempt in range(retries + 1):
            try:
                return agent_answer(run.user_message(task), model, folder, timeout, runner)
            except (RuntimeError, subprocess.TimeoutExpired) as error:
                if attempt == retries or "not included in your" in str(error):
                    raise
                print(f"  {task['id']} {mode}: {error}; retrying", flush=True)
                time.sleep(wait * (attempt + 1))
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def main(argv=None, runner=subprocess.run):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--model", required=True, help="a model id from cursor-agent --list-models")
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--heldout", action="store_true", help="run tasks-heldout.json instead")
    parser.add_argument("--baseline", metavar="REF", help="also run with the rules file from an older version")
    parser.add_argument("--task", action="append", help="run only this task id (can repeat)")
    parser.add_argument("--jobs", type=int, default=4, help="answers to ask for at once")
    parser.add_argument("--no-without", action="store_true", help="skip the run with no rules file")
    parser.add_argument("--out", help="folder for the results (default evals/results)")
    parser.add_argument("--resume", metavar="FILE.jsonl", help="keep the answers saved in this file; ask for the rest")
    args = parser.parse_args(argv)

    task_file = run.HELDOUT if args.heldout else os.path.join(run.HERE, "tasks.json")
    tasks = run.load_tasks(task_file)
    if args.task:
        tasks = [t for t in tasks if t["id"] in args.task]
    texts = {"without": "", "with": rules_at()}
    modes = ["without", "with"]
    if args.baseline:
        texts["baseline"] = rules_at(args.baseline)
        modes = ["without", "baseline", "with"]

    date = datetime.date.today().isoformat()
    if args.no_without:
        modes = [m for m in modes if m != "without"]
    meta = {"date": date, "model": args.model, "endpoint": "cursor-agent (ask mode)", "repeats": args.repeats,
            "variant": f"in Cursor (agent with its own system prompt), {RULES}", "temperature": "agent default",
            "dry_run": False, "modes": modes, "tasks": os.path.basename(task_file)}
    if args.baseline:
        meta["baseline"] = args.baseline
    out_dir = args.out or os.path.join(run.HERE, "results")
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.join(out_dir, f"{date}-cursor-{run.slug(args.model)}" + ("-heldout" if args.heldout else ""))
    done = {}
    if args.resume:
        base = args.resume[:-len(".jsonl")] if args.resume.endswith(".jsonl") else args.resume
        meta["date"] = os.path.basename(base)[:10]
        with open(base + ".jsonl", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    row = json.loads(line)
                    done[(row["task"], row["mode"], row["run"])] = row

    order = [(t, m, r) for t in tasks for m in modes for r in range(1, args.repeats + 1)]
    todo = [key for key in order if (key[0]["id"], key[1], key[2]) not in done]
    answers = {k: v["answer"] for k, v in done.items()}
    with open(base + ".jsonl", "a" if args.resume else "w", encoding="utf-8") as log, \
            concurrent.futures.ThreadPoolExecutor(max(1, args.jobs)) as pool:
        futures = {pool.submit(ask, t, m, texts, args.model, runner=runner): (t, m, r) for t, m, r in todo}
        for future in concurrent.futures.as_completed(futures):
            task, mode, n = futures[future]
            answer = future.result()
            verdict, checks = run.grade(task, answer)
            answers[(task["id"], mode, n)] = answer
            log.write(json.dumps({"task": task["id"], "mode": mode, "run": n, "verdict": verdict,
                                  "checks": checks, "answer": answer}, ensure_ascii=False) + "\n")
            log.flush()
            print(f"{task['id']:<24} {mode:<8} run {n}: {verdict}", flush=True)

    rows = []
    for task, mode, n in order:
        answer = answers[(task["id"], mode, n)]
        verdict, checks = run.grade(task, answer)
        rows.append({"task": task["id"], "mode": mode, "run": n, "verdict": verdict, "checks": checks,
                     "answer": answer})
    with open(base + ".md", "w", encoding="utf-8") as f:
        f.write(run.report(rows, tasks, meta))
    with open(base + ".json", "w", encoding="utf-8") as f:
        json.dump({"meta": meta, "rows": rows}, f, indent=2, ensure_ascii=False)
    os.remove(base + ".jsonl")
    for mode in modes:
        p, part, n = run.rate(rows, mode)
        print(f"{run.label(mode, meta)}: {p} of {n} passed, {part} partial.")
    print(f"Results: {base}.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())

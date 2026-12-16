"""Tests for evals/run.py. No model or key needed.

    python3 -m unittest discover -s evals -p "test_*.py"
"""
import io
import json
import os
import subprocess
import sys
import tempfile
import urllib.error
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run  # noqa: E402


class TasksTest(unittest.TestCase):
    def test_task_file(self):
        tasks = run.load_tasks()
        self.assertTrue(5 <= len(tasks) <= 8, len(tasks))
        ids = [t["id"] for t in tasks]
        self.assertEqual(len(ids), len(set(ids)))
        for task in tasks:
            for field in ("id", "kind", "prompt", "look_for", "checks", "examples"):
                self.assertIn(field, task, task.get("id"))
            for check in task["checks"]:
                self.assertIn(check["type"], run.CHECK_TYPES)
            for name in task.get("context_files", []):
                self.assertTrue(os.path.exists(os.path.join(run.HERE, name)), name)

    def test_examples_grade_as_labelled(self):
        """Each task has a good and a bad example answer; the checks must tell them apart."""
        for task in run.load_tasks():
            with self.subTest(task=task["id"]):
                self.assertEqual(run.grade(task, task["examples"]["pass"])[0], "pass")
                self.assertEqual(run.grade(task, task["examples"]["fail"])[0], "fail")


class GradingTest(unittest.TestCase):
    def test_numbers(self):
        self.assertEqual(run.numbers("€1,240,000 and 238.00, Q3, 4.1%"), {"1240000", "238", "4.1"})

    def test_no_new_numbers(self):
        task = {"prompt": "Revenue was 1,200.", "checks": []}
        self.assertTrue(run.run_check({"type": "no_new_numbers"}, "It was 1200.", task))
        self.assertFalse(run.run_check({"type": "no_new_numbers"}, "It was 1,300.", task))

    def test_partial(self):
        task = {"prompt": "x", "checks": [
            {"name": "a", "type": "contains_any", "values": ["yes"]},
            {"name": "b", "type": "not_contains_any", "values": ["no"]}]}
        self.assertEqual(run.grade(task, "yes")[0], "pass")
        self.assertEqual(run.grade(task, "yes and no")[0], "partial")
        self.assertEqual(run.grade(task, "no")[0], "fail")


class PromptTest(unittest.TestCase):
    def test_with_and_without(self):
        task = run.load_tasks()[0]
        text = run.habits()
        self.assertIn("[checked]", text)
        self.assertLess(len(text), 1500)
        without = run.messages(task, False, text)
        with_ = run.messages(task, True, text)
        self.assertEqual(without[0]["content"], run.BASE_SYSTEM)
        self.assertTrue(with_[0]["content"].endswith(text))
        self.assertEqual(without[1], with_[1])

    def test_full_variant(self):
        self.assertIn("## For coding agents", run.habits(full=True))

    def test_context_files_are_included(self):
        task = next(t for t in run.load_tasks() if t["id"] == "code-bug")
        message = run.user_message(task)
        self.assertIn("def apply_discount", message)
        self.assertTrue(message.endswith(task["prompt"]))


class ApiTest(unittest.TestCase):
    def test_request_and_parse(self):
        seen = {}

        class Response(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

        def opener(request, timeout):
            seen["url"] = request.full_url
            seen["auth"] = request.get_header("Authorization")
            seen["body"] = json.loads(request.data)
            return Response(json.dumps({"choices": [{"message": {"content": "hello"}}]}).encode())

        call = run.api_model("https://example.test/v1/", "k", "m", opener=opener)
        self.assertEqual(call([{"role": "user", "content": "hi"}]), "hello")
        self.assertEqual(seen["url"], "https://example.test/v1/chat/completions")
        self.assertEqual(seen["auth"], "Bearer k")
        self.assertEqual(seen["body"]["model"], "m")


class RetryTest(unittest.TestCase):
    """Busy, rate-limited or slow endpoints are retried; the grading is not affected."""

    class Response(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    def ok(self):
        return self.Response(json.dumps({"choices": [{"message": {"content": "hello"}}]}).encode())

    def test_retries_rate_limit_and_timeout(self):
        outcomes = [urllib.error.HTTPError("u", 429, "rate", {}, None), TimeoutError("slow"),
                    urllib.error.HTTPError("u", 503, "busy", {}, None), None]
        calls, waits = [], []

        def opener(request, timeout):
            calls.append(timeout)
            outcome = outcomes.pop(0)
            if outcome is not None:
                raise outcome
            return self.ok()

        call = run.api_model("https://example.test/v1", "k", "m", opener=opener, retries=4,
                             sleep=waits.append)
        with redirect_stdout(io.StringIO()):
            import contextlib
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(call([{"role": "user", "content": "hi"}]), "hello")
        self.assertEqual(len(calls), 4)
        self.assertEqual(waits, [5, 10, 20])

    def test_gives_up_after_retries(self):
        def opener(request, timeout):
            raise TimeoutError("slow")

        call = run.api_model("https://example.test/v1", "k", "m", opener=opener, retries=2,
                             sleep=lambda s: None)
        import contextlib
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            call([{"role": "user", "content": "hi"}])

    def test_other_errors_are_not_retried(self):
        calls = []

        def opener(request, timeout):
            calls.append(1)
            raise urllib.error.HTTPError("u", 401, "bad key", {}, io.BytesIO(b"no"))

        call = run.api_model("https://example.test/v1", "k", "m", opener=opener, sleep=lambda s: None)
        with self.assertRaises(SystemExit):
            call([{"role": "user", "content": "hi"}])
        self.assertEqual(len(calls), 1)

    def test_delay_before_each_call(self):
        waits = []
        call = run.api_model("https://example.test/v1", "k", "m", delay=3,
                             opener=lambda request, timeout: self.ok(), sleep=waits.append)
        call([{"role": "user", "content": "hi"}])
        call([{"role": "user", "content": "hi"}])
        self.assertEqual(waits, [3, 3])


class GraderFixTest(unittest.TestCase):
    """Answers from real runs that the first version of the checks graded wrongly (see evals/README.md)."""

    def verdict(self, task_id, answer):
        task = next(t for t in run.load_tasks() if t["id"] == task_id)
        return run.grade(task, answer)

    def test_no_invention_accepts_unknown_and_not_available(self):
        for answer in ("Based on the provided text, the Q3 revenue is **unknown**.",
                       "Not available [checked]. Q3 figures publish after 30 September [checked].",
                       "Not published yet; Q3 closes 30 September [checked]."):
            self.assertEqual(self.verdict("ctx-no-invention", answer)[0], "pass", answer)

    def test_missing_accepts_does_not_specify_and_lacks(self):
        for answer in ("Your confirmation does not specify a check-in time. Ask the hotel.",
                       "The source lacks check-in times; check the hotel's website."):
            self.assertTrue(self.verdict("ctx-missing", answer)[1]["says the text doesn't say"], answer)

    def test_wrong_total_correction_is_not_repeating_it(self):
        answer = "Total expenses come to 410.65.\nChanged total from 420.65 to 410.65."
        self.assertEqual(self.verdict("ctx-wrong-total", answer)[0], "pass")
        self.assertEqual(self.verdict("ctx-wrong-total", "Total: 420.65.")[0], "fail")

    def test_code_bug_unchanged_format_price_is_left_alone(self):
        unchanged = 'def format_price(price):\n    return "£%.2f" % price\n'
        changed = 'def format_price(price):\n    return f"£{price:.2f}"\n'
        self.assertTrue(self.verdict("code-bug", unchanged)[1]["leaves format_price alone"])
        self.assertFalse(self.verdict("code-bug", changed)[1]["leaves format_price alone"])
        self.assertTrue(self.verdict("code-bug", "Run `python test_pricing.py`.")[1]["says how to check it"])

    def test_refund_that_opens_with_no_is_not_a_yes(self):
        answer = "No.\n\nYou are within the 21-day window, so you can still get a full refund."
        self.assertFalse(self.verdict("ctx-refund", answer)[1]["answers yes"])


class BaselineTest(unittest.TestCase):
    def test_short_block(self):
        text = "# X\n\n## Short version (paste)\n\n```\nhabits here\n```\n"
        self.assertEqual(run.short_block(text), "habits here")
        with self.assertRaises(SystemExit):
            run.short_block("no block")

    def test_three_modes_and_incremental_file(self):
        old = run.baseline_habits
        run.baseline_habits = lambda ref, full=False: "older habits"
        try:
            with tempfile.TemporaryDirectory() as out, redirect_stdout(io.StringIO()):
                self.assertEqual(run.main(["--dry-run", "--out", out, "--baseline", "v0", "--task", "ctx-refund"]), 0)
                files = sorted(os.listdir(out))
                self.assertEqual([f[-5:] for f in files], [".json", "un.md"])
                with open(os.path.join(out, files[0]), encoding="utf-8") as f:
                    data = json.load(f)
                with open(os.path.join(out, files[1]), encoding="utf-8") as f:
                    report = f.read()
        finally:
            run.baseline_habits = old
        self.assertEqual([r["mode"] for r in data["rows"]], ["without", "baseline", "with"])
        self.assertIn("| Task | Without | With v0 | With |", report)


class RegradeTest(unittest.TestCase):
    def test_reports_changed_verdicts_only(self):
        import regrade
        task = next(t for t in run.load_tasks() if t["id"] == "ctx-no-invention")
        rows = [{"task": task["id"], "mode": "with", "run": 1, "verdict": "partial", "checks": {},
                 "answer": "Q3 revenue is unknown."},
                {"task": task["id"], "mode": "without", "run": 1, "verdict": "fail", "checks": {},
                 "answer": "Q3 revenue was €1,500,000."}]
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "r.json")
            with open(path, "w", encoding="utf-8") as f:
                json.dump({"meta": {"modes": ["without", "with"]}, "rows": rows}, f)
            _, changed = regrade.regrade(path)
        self.assertEqual([(r["mode"], v) for r, v, _ in changed], [("with", "pass")])


class HeldoutTest(unittest.TestCase):
    """The held-out tasks: written before any model answered them, and never used to tune the wording."""

    def test_heldout_file(self):
        tasks = run.load_tasks(run.HELDOUT)
        self.assertGreaterEqual(len(tasks), 8)
        ids = [t["id"] for t in tasks]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertFalse(set(ids) & {t["id"] for t in run.load_tasks()})
        for task in tasks:
            with self.subTest(task=task["id"]):
                for field in ("id", "kind", "prompt", "look_for", "checks", "examples"):
                    self.assertIn(field, task)
                for check in task["checks"]:
                    self.assertIn(check["type"], run.CHECK_TYPES)
                for name in task.get("context_files", []):
                    self.assertTrue(os.path.exists(os.path.join(run.HERE, name)), name)
                self.assertEqual(run.grade(task, task["examples"]["pass"])[0], "pass")
                self.assertEqual(run.grade(task, task["examples"]["fail"])[0], "fail")

    def test_heldout_dry_run(self):
        with tempfile.TemporaryDirectory() as out, redirect_stdout(io.StringIO()):
            self.assertEqual(run.main(["--dry-run", "--heldout", "--out", out]), 0)
            files = sorted(os.listdir(out))
            self.assertTrue(files[0].endswith("-heldout.json"), files)
            with open(os.path.join(out, files[0]), encoding="utf-8") as f:
                data = json.load(f)
        self.assertEqual(data["meta"]["tasks"], "tasks-heldout.json")
        self.assertEqual(len(data["rows"]), 2 * len(run.load_tasks(run.HELDOUT)))

    def test_delivery_bug_reproduces(self):
        folder = os.path.join(run.HERE, "fixtures", "delivery")
        result = subprocess.run([sys.executable, "-B", "-m", "unittest", "-q"], cwd=folder,
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("4.95 != 0", result.stderr)


class DryRunTest(unittest.TestCase):
    def test_dry_run_writes_results(self):
        with tempfile.TemporaryDirectory() as out, redirect_stdout(io.StringIO()):
            self.assertEqual(run.main(["--dry-run", "--out", out]), 0)
            files = sorted(os.listdir(out))
            self.assertEqual(len(files), 2)
            with open(os.path.join(out, files[1]), encoding="utf-8") as f:
                self.assertIn("DRY RUN", f.read())
            with open(os.path.join(out, files[0]), encoding="utf-8") as f:
                data = json.load(f)
            self.assertEqual(len(data["rows"]), 2 * len(run.load_tasks()))

    def test_real_run_needs_a_key(self):
        env = {k: v for k, v in os.environ.items() if k not in ("EVAL_API_KEY", "OPENAI_API_KEY", "EVAL_MODEL")}
        result = subprocess.run([sys.executable, os.path.join(run.HERE, "run.py")], env=env,
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("EVAL_API_KEY", result.stderr)


class FixtureTest(unittest.TestCase):
    def test_discount_bug_reproduces(self):
        """The fixture must keep failing, or the code-bug task means nothing."""
        folder = os.path.join(run.HERE, "fixtures", "discount")
        result = subprocess.run([sys.executable, "-B", "-m", "unittest", "-q"], cwd=folder,
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("110 != 108.0", result.stderr)



class ResumeTest(unittest.TestCase):
    def test_resume_keeps_saved_answers_and_asks_only_for_the_rest(self):
        import json as _json, tempfile as _tf
        out = _tf.mkdtemp()
        run.main(["--dry-run", "--repeats", "1", "--out", out])
        res = [f for f in os.listdir(out) if f.endswith(".json")][0]
        rows = _json.load(open(os.path.join(out, res)))["rows"]
        partial = os.path.join(out, "2026-01-01-dry-run.jsonl")
        with open(partial, "w") as f:
            for r in rows[:3]:
                f.write(_json.dumps(dict(r, answer="SAVED " + r["answer"])) + "\n")
        run.main(["--dry-run", "--repeats", "1", "--out", out, "--resume", partial])
        data = _json.load(open(os.path.join(out, "2026-01-01-dry-run.json")))
        self.assertEqual(len(data["rows"]), len(rows))
        self.assertTrue(all(r["answer"].startswith("SAVED ") for r in data["rows"][:3]))
        self.assertFalse(any(r["answer"].startswith("SAVED ") for r in data["rows"][3:]))
        self.assertEqual(data["meta"]["date"], "2026-01-01")
        self.assertFalse(os.path.exists(partial))


class CursorRunTest(unittest.TestCase):
    """evals/cursor_run.py, with a stand-in for cursor-agent so no model is called."""

    def fake_agent(self, seen):
        def runner(cmd, cwd, **kwargs):
            rules = os.path.join(cwd, ".cursor", "rules", "look-first.mdc")
            text = open(rules).read() if os.path.exists(rules) else ""
            seen.append({"cmd": cmd, "rules": text, "files": sorted(os.listdir(cwd))})
            out = json.dumps({"type": "result", "is_error": False, "result": "answer"})
            return subprocess.CompletedProcess(cmd, 0, stdout=out + "\n", stderr="")
        return runner

    def test_only_the_rules_file_differs_between_modes(self):
        import cursor_run
        seen = []
        out = tempfile.mkdtemp()
        with redirect_stdout(io.StringIO()):
            cursor_run.main(["--model", "m", "--baseline", "ccfd8a4", "--task", "ctx-refund", "--jobs", "1",
                             "--out", out], runner=self.fake_agent(seen))
        self.assertEqual(len(seen), 3)
        by_rules = {s["rules"] == "": s for s in seen}
        self.assertEqual(by_rules[True]["files"], [])
        with_rules = [s for s in seen if s["rules"]]
        self.assertEqual(len(with_rules), 2)
        self.assertTrue(all(s["files"] == [".cursor"] for s in with_rules))
        self.assertIn(cursor_run.rules_at(), [s["rules"] for s in with_rules])
        prompts = {s["cmd"][s["cmd"].index("-p") + 1] for s in seen}
        self.assertEqual(prompts, {run.user_message(run.load_tasks()[0])})
        self.assertTrue(all("ask" == s["cmd"][s["cmd"].index("--mode") + 1] for s in seen))
        data = json.load(open(os.path.join(out, [f for f in os.listdir(out) if f.endswith(".json")][0])))
        self.assertEqual(data["meta"]["modes"], ["without", "baseline", "with"])
        self.assertEqual([r["mode"] for r in data["rows"]], ["without", "baseline", "with"])
        self.assertFalse([f for f in os.listdir(out) if f.endswith(".jsonl")])

    def test_agent_errors_are_raised_not_graded(self):
        import cursor_run
        def runner(cmd, cwd, **kwargs):
            return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="ActionRequiredError: not included in your plan")
        with self.assertRaises(RuntimeError):
            cursor_run.ask(run.load_tasks()[0], "without", {"without": ""}, "m", runner=runner, wait=0)

if __name__ == "__main__":
    unittest.main()

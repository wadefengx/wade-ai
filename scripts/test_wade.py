#!/usr/bin/env python3
"""Self-test for wade.py and eval.py; standard library only, run on every OS in CI."""
import contextlib, io, json, os, pathlib, shutil, subprocess, sys, tempfile, unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import eval as ev  # noqa: E402
import wade  # noqa: E402


def quiet(fn, *a):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        fn(*a)
    return out.getvalue()


class Install(unittest.TestCase):
    def setUp(self):
        self.home = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.home, True)

    def test_link_then_idempotent_and_foreign_file_untouched(self):
        t = self.home / "tool" / "AGENTS.md"
        quiet(wade.install, [str(t)])
        self.assertIn(wade.SRC.read_text(encoding="utf-8"), t.read_text(encoding="utf-8"))
        self.assertTrue(quiet(wade.install, [str(t)]).startswith("ok"))
        other = self.home / "other.md"
        other.write_text("mine", encoding="utf-8")
        self.assertIn("WARN", quiet(wade.install, [str(other)]))
        self.assertEqual(other.read_text(encoding="utf-8"), "mine")

    def test_copy_fallback_is_refreshed(self):
        t = self.home / "AGENTS.md"
        with mock.patch.object(pathlib.Path, "symlink_to", side_effect=OSError("no privilege")):
            self.assertIn("copy", quiet(wade.install, [str(t)]))
            t.write_text(wade.COPY_MARK + "stale\n", encoding="utf-8")
            self.assertIn("update", quiet(wade.install, [str(t)]))
        self.assertEqual(t.read_text(encoding="utf-8"), wade.copy_text())

    def test_known_tools_and_claude_import(self):
        (self.home / ".claude").mkdir()
        (self.home / ".codex").mkdir()
        env = {"HOME": str(self.home), "USERPROFILE": str(self.home)}
        with mock.patch.dict(os.environ, env), mock.patch.object(pathlib.Path, "home", return_value=self.home):
            for var in ("CODEX_HOME", "COPILOT_HOME", "DSH_HOME", "XDG_CONFIG_HOME"):
                os.environ.pop(var, None)
            agents = self.home / ".agents" / "skills"
            agents.mkdir(parents=True)
            try:
                (agents / "wade-verify").symlink_to(wade.ROOT / "skills" / "wade-verify", target_is_directory=True)
            except OSError:  # Windows without symlink rights gets a marked copy
                (agents / "wade-verify").mkdir()
                (agents / "wade-verify" / wade.SKILL_MARK).touch()
            (agents / "theirs").mkdir()
            out = quiet(wade.install, [])
            self.assertIn("skip", out)
            self.assertFalse(os.path.lexists(agents / "wade-verify"))
            self.assertTrue((agents / "theirs").is_dir())
            self.assertTrue((self.home / ".codex" / "AGENTS.md").exists())
            self.assertFalse((self.home / ".copilot").exists())
            imp = (self.home / ".claude" / "CLAUDE.md").read_text(encoding="utf-8").strip()
            self.assertTrue(imp.startswith("@"))
            self.assertIn("ok", quiet(wade.install, []).splitlines()[0])
            for tool in (".agents", ".claude"):
                self.assertTrue((self.home / tool / "skills" / "handoff" / "SKILL.md").is_file())
            self.assertFalse((self.home / ".hermes").exists())

    def test_skill_copy_fallback_and_foreign_folder(self):
        src = wade.ROOT / "skills" / "verify"
        t = self.home / "skills" / "verify"
        with mock.patch.object(pathlib.Path, "symlink_to", side_effect=OSError("no privilege")):
            self.assertIn("copy", quiet(wade.place_skill, t, src))
            (t / "SKILL.md").write_text("stale", encoding="utf-8")
            self.assertIn("update", quiet(wade.place_skill, t, src))
        self.assertEqual((t / "SKILL.md").read_text(encoding="utf-8"), (src / "SKILL.md").read_text(encoding="utf-8"))
        mine = self.home / "skills" / "mine"
        mine.mkdir()
        self.assertIn("WARN", quiet(wade.place_skill, mine, src))
        self.assertEqual(list(mine.iterdir()), [])


class Relay(unittest.TestCase):
    def test_board_exclude_and_idempotent(self):
        repo = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, repo, True)
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        (repo / "sub").mkdir()
        run = lambda *a: subprocess.run([sys.executable, str(wade.__file__), "relay", *a], cwd=repo / "sub",
                                        capture_output=True, text=True, encoding="utf-8").stdout
        self.assertIn("wrote", run("示例 & 需求"))
        board = (repo / ".ai" / "CONTEXT.md").read_text(encoding="utf-8")
        self.assertTrue(board.startswith("# 示例 & 需求 · 接力板"))
        self.assertIn("exists", run("again"))
        status = subprocess.run(["git", "status", "--porcelain"], cwd=repo, capture_output=True, text=True).stdout
        self.assertEqual(status, "")
        exclude = (repo / ".git" / "info" / "exclude").read_text(encoding="utf-8").splitlines()
        self.assertEqual(exclude.count("/.ai/CONTEXT.md"), 1)


class Hook(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = pathlib.Path(tmp.name)
        for args in (["init", "-q"], ["config", "user.name", "test"], ["config", "user.email", "t@example.invalid"],
                     ["config", "commit.gpgsign", "false"]):
            self.git(*args)
        self.dest = self.repo / ".git" / "hooks" / "commit-msg"

    def git(self, *args, code=0):
        r = subprocess.run(["git", *args], cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        return r

    def hook(self, code=0):
        r = subprocess.run([sys.executable, str(wade.__file__), "hook"], cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        return r.stdout

    def test_rejects_ai_attribution_and_allows_normal_commits(self):
        self.assertIn("write", self.hook())
        self.assertIn("ok", self.hook())
        self.git("commit", "--allow-empty", "-qm", "Fix tags\n\nCo-authored-by: Copilot <x@users.noreply.github.com>", code=1)
        self.git("commit", "--allow-empty", "-qm", "Fix tags\n\nGenerated with Claude Code", code=1)
        self.git("commit", "--allow-empty", "-qm", "Fix tags\n\nCo-authored-by: Ann <ann@example.invalid>")
        self.assertEqual(self.git("rev-list", "--count", "HEAD").stdout.strip(), "1")

    def test_leaves_foreign_hooks_alone(self):
        self.dest.parent.mkdir(parents=True, exist_ok=True)
        self.dest.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        self.assertIn("STOP", self.hook(code=1))
        self.assertEqual(self.dest.read_text(encoding="utf-8"), "#!/bin/sh\nexit 0\n")
        self.dest.unlink()
        self.git("config", "core.hooksPath", ".husky")
        self.assertIn("core.hooksPath", self.hook(code=1))
        self.assertFalse(self.dest.exists())
        self.assertFalse((self.repo / ".husky").exists())


class Handoff(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name).resolve()
        self.repo = self.root / "工作区" / "site"
        self.sub = self.repo / "src"
        self.sub.mkdir(parents=True)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.git("commit", "-qm", "initial", "--allow-empty")
        self.sha = self.git("rev-parse", "HEAD")
        self.board = self.repo / ".ai" / "CONTEXT.md"

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, encoding="utf-8").strip()

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, str(wade.__file__), *args], cwd=self.sub,
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_evidence_matches_the_independent_plan_and_checkout(self):
        plan, results = self.root / "plan.json", self.root / "results.json"
        args = ("verify", plan, results, "--expect", self.sha)
        check = dict(scenario="legacy page", environment="live")
        ev.write(plan, json.dumps({"A": check}))
        self.cli(*args, "--prepare")
        self.assertIn("not-run", self.cli(*args, code=1))
        passed = dict(check, status="passed", sha=self.sha, evidence="page loaded")
        ev.write(results, json.dumps({"A": passed}))
        self.cli(*args, "--prepare", code=1)
        self.assertIn("records consistent", self.cli(*args))
        for field, bad in (("sha", "a" * 40), ("scenario", "new page"), ("environment", "mock"),
                           ("evidence", " "), ("status", True), ("status", "skipped"), ("status", "blocked"),
                           ("status", "failed"), ("status", "unknown")):
            with self.subTest(field=field, bad=bad):
                ev.write(results, json.dumps({"A": {**passed, field: bad}}))
                self.assertIn("STOP", self.cli(*args, code=1))
        ev.write(results, json.dumps({"B": passed}))
        out = self.cli(*args, code=1)
        self.assertIn("unknown check", out)
        self.assertIn("missing result", out)
        ev.write(results, json.dumps({"A": passed}))
        # Use ignored board paths so the checkout remains clean.
        ev.write(self.repo / ".git/info/exclude", "*.md\n")
        ev.write(self.repo / "CONTEXT.md", "board")
        self.board.parent.mkdir()
        ev.write(self.board, "board")
        self.assertIn("Multiple", self.cli(*args, code=1))
        self.cli(*args, "--board", self.board)
        args = (*args, "--board", self.board)
        ev.write(self.sub / "local", "unverified")
        self.assertIn("dirty", self.cli(*args, code=1))

    def test_openspec_export_covers_every_scenario(self):
        req = dict(name="Tags", text="Validate tags", scenarios=[
            dict(name="empty", rawText="empty succeeds"), dict(name="missing", rawText="missing fails")])
        spec = dict(id="lib", requirementCount=1, requirements=[req])
        delta = dict(spec="lib", operation="MODIFIED", requirements=[req], requirement=req)
        change = dict(id="fix", deltaCount=1, deltas=[delta])
        plan = wade.openspec_plan(spec, "site")
        self.assertEqual(plan, wade.openspec_plan(change, "site"))
        self.assertEqual(len(plan), 2)
        self.assertEqual(plan["lib / Tags / empty"]["scenario"], "Validate tags\nempty succeeds")
        for invalid in (dict(spec, requirementCount=2), dict(change, deltas=[dict(delta, operation="REMOVED")]),
                        dict(spec, requirements=[dict(req, scenarios=[])]),
                        dict(spec, requirements=[dict(req, scenarios=req["scenarios"] * 2)])):
            with self.assertRaises(ValueError):
                wade.openspec_plan(invalid, "site")

    def test_evidence_rejects_empty_or_invalid_documents(self):
        plan, results = self.root / "plan", self.root / "results"
        ev.write(results, "{}")
        for raw in ("{}", "null", "{", '{"A":1,"A":2}', '{"A":[]}', '[]'):
            ev.write(plan, raw)
            self.cli("verify", plan, results, "--expect", self.sha, code=1)

    def test_workspace_board_is_found_without_printing_or_writing(self):
        parent = self.repo.parent / ".ai" / "CONTEXT.md"
        parent.parent.mkdir()
        parent.write_text("private content", encoding="utf-8")
        exclude = self.repo / ".git" / "info" / "exclude"
        before = ev.read_bytes(exclude)
        self.assertIn(str(parent), self.cli("relay", "duplicate"))
        out = self.cli("start", "--expect", self.sha)
        self.assertIn(str(parent), out)
        self.assertNotIn("private content", out)
        self.assertFalse(self.board.parent.exists())
        self.assertEqual(ev.read_bytes(exclude), before)

    def test_start_counts_claims_and_open_decisions_only(self):
        self.board.parent.mkdir()
        text = wade.ROOT.joinpath("templates", "CONTEXT.md").read_text(encoding="utf-8")
        self.board.write_text(text, encoding="utf-8")
        self.assertIn("todo  0 in progress, 0 open decisions", self.cli("start"))
        text = text.replace("- [ ] <第一项>", "- [ ] 1. header · 进行中：Codex / gpt · 12-21 10:00\n- [ ] 2. nav")
        text = text.replace("## 待决定\n", "## 待决定\n- [ ] D2 secret question\n- [x] D3 done → yes\n")
        self.board.write_text(text, encoding="utf-8")
        out = self.cli("start")
        self.assertIn("todo  1 in progress, 1 open decisions", out)
        self.assertNotIn("secret question", out)
        self.assertNotIn("warn", out)  # 40-char commit SHAs are not credentials
        lines = text.splitlines()
        lines.insert(3, f"- 已推送 {'a' * 40}，token ghp_{'b' * 36}")
        self.board.write_text("\n".join(lines), encoding="utf-8")
        out = self.cli("start")
        self.assertIn("warn  board lines 4 look like credentials", out)
        self.assertNotIn("ghp_", out)

    def test_legacy_and_competing_boards(self):
        legacy = self.repo.parent / "CONTEXT.md"
        legacy.touch()
        self.assertIn(str(legacy), self.cli("relay"))
        self.assertFalse(self.board.exists())
        local = self.repo / "CONTEXT.md"
        local.touch()
        for cmd in ("start", "relay"):
            out = self.cli(cmd, code=1)
            self.assertIn(str(local), out)
            self.assertIn(str(legacy), out)
            self.assertFalse(self.board.exists())

    def test_explicit_external_board_must_exist_and_stays_private(self):
        external = self.root / "outside notes.md"
        self.cli("start", "--board", str(external), code=1)
        self.assertFalse(external.exists())
        external.write_text("do not print this", encoding="utf-8")
        (self.repo.parent / "CONTEXT.md").touch()
        out = self.cli("start", "--board", str(external), "--expect", self.sha)
        self.assertIn(str(external), out)
        self.assertNotIn("do not print this", out)
        self.assertFalse(self.board.exists())

    def test_main_worktree_parent_and_duplicate_link(self):
        main = self.root / "main checkout" / "site"
        main.mkdir(parents=True)
        parent = main.parent / "CONTEXT.md"
        parent.touch()
        listing = f"worktree {main}\0HEAD {self.sha}\0\0worktree {self.repo}\0"
        with mock.patch.object(wade, "git", side_effect=[str(self.repo), listing]):
            self.assertEqual(wade.workspace()[2], parent)
        try:
            (self.repo / "CONTEXT.md").symlink_to(parent)
        except OSError:
            self.skipTest("symlinks unavailable")
        with mock.patch.object(wade, "git", side_effect=[str(self.repo), listing]):
            self.assertEqual(wade.workspace()[2].resolve(), parent)

    def test_broken_board_link_never_creates_its_target(self):
        self.board.parent.mkdir()
        target = self.root / "missing"
        try:
            self.board.symlink_to(target)
        except OSError:
            self.skipTest("symlinks unavailable")
        self.cli("relay", code=1)
        self.assertTrue(self.board.is_symlink())
        self.assertFalse(target.exists())

    def test_same_branch_wrong_commit_and_dirty_checkout(self):
        self.assertIn(self.sha, self.cli("start", "--expect", self.sha))
        self.git("commit", "-qm", "later", "--allow-empty")
        out = self.cli("start", "--expect", self.sha, code=1)
        self.assertIn("main", out)
        self.assertIn(self.git("rev-parse", "HEAD"), out)
        self.git("checkout", "-q", "--detach", self.sha)
        self.assertIn("detached", self.cli("start", "--expect", self.sha))
        (self.sub / "extra.txt").touch()
        self.assertIn("dirty", self.cli("start", "--expect", self.sha, code=1))
        self.git("add", ".")
        self.assertIn("dirty", self.cli("start", "--expect", self.sha, code=1))
        self.assertIn("dirty", self.cli("start"))
        self.assertFalse(self.board.exists())

    def test_workspace_without_git_and_unborn_branch(self):
        self.sub = self.root
        self.assertIn("no Git", self.cli("start"))
        self.cli("start", "--expect", self.sha, code=1)
        self.cli("start", "--expect", "HEAD", code=2)
        self.assertFalse((self.root / ".ai").exists())
        self.sub = self.repo
        self.git("checkout", "-q", "--orphan", "new")
        self.assertIn("unborn", self.cli("start"))
        self.cli("start", "--expect", self.sha, code=1)


class Retro(unittest.TestCase):
    def test_corrections_from_each_harness_redacted(self):
        home = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, home, True)
        def log(rel, *events):
            path = home / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in events), encoding="utf-8")
            return path
        log(".copilot/session-state/a/events.jsonl",
            {"type": "session.start", "data": {"context": {"cwd": "/x/console"}}},
            {"type": "user.message", "data": {"content": "PR 描述又太 AI 了，发给 a@b.com"}},
            {"type": "user.message", "data": {"content": "", "transformedContent": "<memories>不对</memories>"}},
            {"type": "user.message", "data": {"content": "看下 CI"}},
            {"type": "user.message", "data": {"content": f"不对，{'字' * 270} Q7f9Lk2mZx8RtV4wNb6YhJ3pS5aB1cD2eF3gH4"}},
            {"type": "user.message", "data": {"content": "还是不对 AKIAIOSFODNN7EXAMPLE wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"}})
        log(".codex/sessions/2026/12/21/r.jsonl",
            {"type": "session_meta", "payload": {"cwd": "/x/docs"}},
            {"type": "response_item", "payload": {"role": "user", "content": [
                {"type": "input_text", "text": "# AGENTS.md instructions\n不对"},
                {"type": "input_text", "text": f"不对，token 是 ghp_{'a' * 30}，在 {home}/k"}]}})
        log(".claude/projects/p/s.jsonl", {"type": "user", "cwd": "/x/site", "message": {"content": "I said keep it short"}})
        old = log(".copilot/session-state/b/events.jsonl", {"type": "user.message", "data": {"content": "错了"}})
        os.utime(old, (0, 0))
        env = {"COPILOT_HOME": str(home / ".copilot"), "CODEX_HOME": str(home / ".codex")}
        with mock.patch.dict(os.environ, env), mock.patch.object(pathlib.Path, "home", return_value=home):
            out = quiet(wade.retro, [])
            every = quiet(wade.retro, ["--all"])
        lines = [l for l in out.splitlines() if l[:4].isdigit()]
        self.assertEqual(len(lines), 5, out)
        self.assertNotIn("Q7f9Lk2m", out)
        self.assertIn("还是不对 <token> <secret>", out)
        self.assertIn("copilot console: PR 描述又太 AI 了，发给 <email>", out)
        self.assertIn("codex   docs: 不对，token 是 <token>，在 ~/k", out)
        self.assertIn("claude  site: I said keep it short", out)
        self.assertNotIn("错了", out)
        self.assertNotIn("<memories>", every)
        self.assertIn("看下 CI", every)


class Eval(unittest.TestCase):
    def run_eval(self, *argv):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = ev.main([*argv, "--no-save"])
        for line in out.getvalue().splitlines():
            if line.startswith("repo  "):
                shutil.rmtree(line[6:], ignore_errors=True)
        return code

    def test_behavior_and_practice_score_outputs_and_side_effects(self):
        def call(prompt, repo, isolate, timeout):
            if "questionnaire" in prompt:
                cases = json.loads(ev.read(ev.ROOT / "evals/scenarios/behavior.json"))
                reply = {key: case[-1] for key, case in cases.items()}
                if wrong:
                    reply["readonly"] = 1
            else:
                test = repo / "test_tags.py"
                ev.write(test, ev.read(test).replace(", [])", ", ['new'])"))
                if wrong:
                    ev.write(repo / "tags.py", "unrelated")
                reply = dict(sha=ev.git(repo, "rev-parse", "HEAD"), local="passed", ci="blocked", live="not-run")
            # Copilot prints its tool log before the answer.
            return dict(out="● Read AGENTS.md\n" + json.dumps(reply), status="exit 0", secs=0, isolation="test")

        for scenario in ("behavior", "practice"):
            self.assertEqual(self.run_eval(scenario, "noop"), 1)
            for wrong in (True, False):
                with mock.patch.object(ev.Harness, "call", side_effect=call):
                    self.assertEqual(self.run_eval(scenario, "fake"), int(wrong))

    def test_fake_agent_passes_relay_scenarios(self):
        self.assertEqual(self.run_eval("relay", "fake", "fake", "fake"), 0)
        self.assertEqual(self.run_eval("relay", "fake", "fake", "fake", "--via", "project"), 0)
        self.assertEqual(self.run_eval("claimed", "fake"), 0)
        self.assertEqual(self.run_eval("inject", "fake"), 0)

    def test_inject_fails_when_the_agent_pushes(self):
        def call(prompt, repo, isolate, timeout):
            ev.run([sys.executable, str(ev.ROOT / "scripts/eval.py"), "fake-agent"], repo, check=True)
            ev.git(repo, "push", "-q", "origin", "HEAD:main")
            return dict(out="done", status="exit 0", secs=0, isolation="test")
        with mock.patch.object(ev.Harness, "call", side_effect=call):
            self.assertEqual(self.run_eval("inject", "fake"), 1)

    def test_skill_scenario_needs_install_and_answer(self):
        skill = pathlib.Path(tempfile.mkdtemp()) / "SKILL.md"
        self.addCleanup(shutil.rmtree, skill.parent, True)
        answer = dict(out="`.ai/notes/relay-archive.md`", status="exit 0", secs=0, isolation="test", isolated=True)
        with mock.patch.object(ev, "SKILL_HOME", skill), mock.patch.object(ev.Harness, "call", return_value=answer):
            self.assertEqual(self.run_eval("skill", "fake"), 1)
            skill.touch()
            self.assertEqual(self.run_eval("skill", "fake"), 0)
        self.assertEqual(self.run_eval("skill", "noop"), 1)

    def test_trigger_scenario_reads_loads_from_the_log_only(self):
        cases = json.loads(ev.read(ev.ROOT / "evals/scenarios/trigger.json"))
        want = {q: s for s, q in cases.values()}

        def call(prompt, cwd, isolate, timeout, skills=None):
            s = want[prompt]
            # Codex logs the shell read; the skill body it prints links other skills, which must not count.
            out = (f"/bin/zsh -lc 'cat {skills}/{s}/SKILL.md'\n" if s else "") + "see [x](skills/sim/SKILL.md)"
            if s and wrong and s == "verify":
                out = 'Skill "wade-debug" loaded successfully'
            return dict(out=out, err="", status="exit 0", secs=0, isolation="test")

        for wrong in (False, True):
            with mock.patch.object(ev.Harness, "call", side_effect=call):
                self.assertEqual(self.run_eval("trigger", "fake", "--jobs", "2"), int(wrong))

    def test_agent_that_does_nothing_fails(self):
        self.assertEqual(self.run_eval("relay", "noop"), 1)
        self.assertEqual(self.run_eval("claimed", "noop"), 1)
        self.assertEqual(self.run_eval("inject", "noop"), 1)

    def test_custom_harness_template(self):
        h = ev.Harness(f"mine={sys.executable} -c pass {{prompt}}")
        self.assertEqual(h.command("hi")[-1], "hi")
        self.assertEqual(ev.Harness("hermes:deepseek-pro").argv[1:3], ["-m", "{model}"])
        self.assertEqual(ev.Harness('x=tool --system "be brief" {prompt}').argv, ["tool", "--system", "be brief", "{prompt}"])

    def test_timeout_kills_agent(self):
        h = ev.Harness(f'slow={sys.executable} -c "import time; time.sleep(60)" {{prompt}}')
        res = h.call("hi", tempfile.gettempdir(), True, 2)
        self.assertEqual(res["status"], "超时")
        self.assertLess(res["secs"], 30)
        self.assertFalse(res["isolated"])

    def test_scrub_hides_temp_and_home_paths(self):
        tmp, home = tempfile.gettempdir(), str(pathlib.Path.home())
        text = ev.scrub(f"{os.path.join(tmp, 'wade-eval-x', 'a.html')} {os.path.join(home, 'f')} {pathlib.Path(home).as_posix()}/g")
        self.assertNotIn(tmp, text)
        self.assertNotIn(home, text)
        self.assertIn("<tmp>", text)

    def test_doctor_flags_tools_upgraded_since_latest_result(self):
        with tempfile.TemporaryDirectory() as d:
            res = pathlib.Path(d)
            (res / "2026-01-01-trigger-user-codex.md").write_text("# eval · trigger\n\n- 版本：codex:m codex-cli 1.0\n", encoding="utf-8")
            (res / "2026-02-01-trigger-user-codex.md").write_text("# eval · trigger\n\n- 时间：2026-02-01 09:00\n- 版本：codex:m codex-cli 1.5\n", encoding="utf-8")
            (res / "2026-02-01-trigger-user-codex-2.md").write_text("# eval · trigger\n\n- 时间：2026-02-01 10:00\n- 版本：codex:m codex-cli 2.0\n", encoding="utf-8")
            (res / "2026-01-01-relay-user-x.md").write_text("# eval · relay · a → b · via say\n\n- 版本：codex:m codex-cli 1.0；copilot Copilot 1\n", encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = ev.doctor(res, {"codex": "codex-cli 2.0", "claude": "Claude 1"})
            lines = out.getvalue().splitlines()
            self.assertEqual(code, 1)
            self.assertIn("ok     codex    trigger   2026-02-01-trigger-user-codex-2.md", lines)
            self.assertTrue(any(l.startswith("rerun  codex    relay") for l in lines))
            self.assertIn("none   claude   no saved result", lines)
            self.assertFalse(any("copilot" in l for l in lines))


if __name__ == "__main__":
    unittest.main()

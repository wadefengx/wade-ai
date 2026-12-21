#!/usr/bin/env python3
"""wade-ai helper, standard library only (macOS, Linux, Windows).

  wade.py install [PATH ...]  link AGENTS.md and skills into user-level tool entries
  wade.py start [--expect SHA] [--board PATH]  show checkout and board without writing
  wade.py relay [NAME]        create .ai/CONTEXT.md (relay board) in the current git project
  wade.py hook                install a commit-msg hook that rejects AI attribution in this repo
  wade.py verify PLAN RESULTS --expect SHA  check evidence against a clean checkout
  wade.py check               check docs: relative links, anchors, entry file length
"""
import argparse, json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "AGENTS.md"
COPY_MARK = "<!-- wade-ai copy of "
SKILL_MARK = ".wade-ai-copy"
HOOK = ROOT / "scripts" / "hooks" / "commit-msg"


def say(tag, msg):
    print(f"{tag:<6}{msg}")


def place(target):
    """Symlink target -> AGENTS.md; copy with a marker where symlinks are not allowed (Windows)."""
    target = pathlib.Path(target).expanduser()
    if target.is_symlink():
        if target.resolve() == SRC.resolve():
            return say("ok", target)
        return say("WARN", f"{target} links elsewhere; left untouched")
    if target.exists():
        head = target.read_text(encoding="utf-8", errors="replace")
        if not head.startswith(COPY_MARK):
            return say("WARN", f"{target} exists; merge it into wade-ai or remove it, then rerun")
        copy = copy_text()
        if head == copy:
            return say("ok", f"{target} (copy)")
        target.write_text(copy, encoding="utf-8")
        return say("update", f"{target} (copy)")
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        target.symlink_to(SRC)
        say("link", f"{target} -> {SRC}")
    except OSError:
        # ponytail: Windows without Developer Mode cannot symlink; a marked copy is refreshed by rerunning install.
        target.write_text(copy_text(), encoding="utf-8")
        say("copy", f"{target} (rerun install after git pull)")


def copy_text():
    return f"{COPY_MARK}{SRC.as_posix()}; rerun wade.py install after git pull -->\n" + SRC.read_text(encoding="utf-8")


def place_skill(target, src):
    """Symlink a skill folder; same fallback as place() with a marker file inside the copy."""
    if target.is_symlink():
        if target.resolve() == src.resolve():
            return say("ok", target)
        return say("WARN", f"{target} links elsewhere; left untouched")
    if target.exists():
        if not (target / SKILL_MARK).exists():
            return say("WARN", f"{target} exists; left untouched")
        shutil.rmtree(target)
        shutil.copytree(src, target)
        (target / SKILL_MARK).touch()
        return say("update", f"{target} (copy)")
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        target.symlink_to(src, target_is_directory=True)
        say("link", f"{target} -> {src}")
    except OSError:
        shutil.copytree(src, target)
        (target / SKILL_MARK).touch()
        say("copy", f"{target} (rerun install after git pull)")


def claude_import(home):
    """Claude Code reads ~/.claude/CLAUDE.md; an @import survives sessions that skip symlinks."""
    claude = home / ".claude"
    if not claude.is_dir():
        return say("skip", f"{claude / 'CLAUDE.md'} (tool not installed)")
    md = claude / "CLAUDE.md"
    try:
        line = "@~/" + SRC.relative_to(home).as_posix()
    except ValueError:
        line = "@" + SRC.as_posix()
    if not md.exists():
        md.write_text(line + "\n", encoding="utf-8")
        return say("write", md)
    lines = md.read_text(encoding="utf-8", errors="replace").splitlines()
    if line in lines or "@" + SRC.as_posix() in lines:
        return say("ok", md)
    say("WARN", f"{md} exists; add this line yourself: {line}")


def install(paths):
    if paths:
        for p in paths:
            place(p)
        return 0
    home = pathlib.Path.home()
    env = os.environ.get
    claude_import(home)
    xdg = pathlib.Path(env("XDG_CONFIG_HOME") or home / ".config")
    for tool_home, rel in [
        (env("CODEX_HOME") or home / ".codex", "AGENTS.md"),
        (env("COPILOT_HOME") or home / ".copilot", "instructions/wade-ai.instructions.md"),
        (xdg / "opencode", "AGENTS.md"),
        (env("DSH_HOME") or home / ".dsh", "AGENTS.md"),
    ]:
        tool_home = pathlib.Path(tool_home)
        if tool_home.is_dir():
            place(tool_home / rel)
        else:
            say("skip", f"{tool_home / rel} (tool not installed)")
    # ~/.agents/skills is read by Codex and Copilot CLI; Claude Code and Hermes use their own folders.
    homes = [home / ".agents" / "skills"] + [home / t / "skills" for t in (".claude", ".hermes") if (home / t).is_dir()]
    srcs = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
    for skills in homes:
        for old in sorted(skills.iterdir()) if skills.is_dir() else []:
            # Skills were once named wade-*; drop our links and copies that no longer match a skill.
            ours = os.readlink(old).startswith(str(ROOT / "skills")) if old.is_symlink() else (old / SKILL_MARK).exists()
            if ours and old.name not in {s.name for s in srcs}:
                old.unlink() if old.is_symlink() else shutil.rmtree(old)
                say("drop", f"{old} (renamed)")
        for src in srcs:
            place_skill(skills / src.name, src)
    if (home / ".hermes").is_dir():
        say("note", "Hermes has no user-level instruction file; it reads the project AGENTS.md (see skills/handoff)")
    return 0


def git(*args):
    r = subprocess.run(["git", "--no-optional-locks", *args], capture_output=True, encoding="utf-8",
                       errors="replace")
    return r.stdout.rstrip("\n") if r.returncode == 0 else None


def workspace(board=None):
    """Find board candidates without reading their contents or following a broken link."""
    cwd = pathlib.Path.cwd()
    root = git("rev-parse", "--show-toplevel")
    top = pathlib.Path(root).resolve() if root else cwd
    roots = [top]
    if root:
        listing = git("worktree", "list", "--porcelain", "-z")
        if not listing or not listing.startswith("worktree "):
            raise ValueError("Cannot identify the main worktree")
        roots.append(pathlib.Path(listing.split("\0", 1)[0][len("worktree "):]).resolve())
    elif git("rev-parse", "--git-dir") or any((p / ".git").exists() for p in (cwd, *cwd.parents)):
        raise ValueError("Cannot identify the Git working tree")

    if board is not None:
        path = pathlib.Path(board).expanduser()
        if not path.is_file():
            raise ValueError(f"Not a board file: {path}")
        return top, bool(root), path.resolve()

    boards = {}
    for folder in dict.fromkeys(p for base in roots for p in (base, *base.parents)):
        for path in (folder / ".ai" / "CONTEXT.md", folder / "CONTEXT.md"):
            if path.is_file():
                boards.setdefault(path.resolve(), path)
            elif path.is_symlink() or path.exists():
                raise ValueError(f"Invalid board path: {path}")
    if len(boards) > 1:
        print(*boards.values(), sep="\n")
        raise ValueError("Multiple possible boards; check project instructions, then use start --board PATH")
    return top, bool(root), next(iter(boards.values()), None)


def start(args):
    parser = argparse.ArgumentParser(prog="wade.py start", allow_abbrev=False)
    parser.add_argument("--board", help="use a specific existing handoff file instead of discovery")
    parser.add_argument("--expect", help="require a clean checkout at this full commit ID")
    options = parser.parse_args(args)
    expected = options.expect
    if expected is not None and not re.fullmatch(r"[a-fA-F0-9]{40}(?:[a-fA-F0-9]{24})?", expected):
        parser.error("--expect requires a full commit ID")
    top, in_git, board = workspace(options.board)
    print(f"root  {top}")
    head, clean = None, False
    if in_git:
        branch = git("symbolic-ref", "--short", "-q", "HEAD")
        head = git("rev-parse", "--verify", "HEAD")
        status = git("status", "--porcelain", "--untracked-files=normal", "--ignore-submodules=none")
        if status is None or not (branch or head):
            raise ValueError("Cannot verify the checkout")
        clean = status == ""
        print(f"git   {branch or '(detached)'}  {head or '(unborn)'}  {'clean' if clean else 'dirty'}")
    else:
        print("no Git working tree")
    print(f"board {board or '(none found)'}")
    if board:
        # Counts only; the board itself stays private.
        text = board.read_text(encoding="utf-8", errors="replace")
        busy = sum("进行中：" in row for row in section(text, "进度").splitlines())
        gates = len(re.findall(r"^- \[ \]", section(text, "待决定"), flags=re.M))
        print(f"todo  {busy} in progress, {gates} open decisions")
    if expected and (expected.lower() != head or not clean):
        print(f"STOP  expected a clean checkout at {expected}")
        return 1
    return 0


def section(text, name):
    match = re.search(rf"^## {name}[^\n]*\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
    return match.group(1) if match else ""


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def openspec_plan(doc, environment):
    """Import OpenSpec show --json. Require explicit checks for removals and renames."""
    if not fields(doc, "id") or not environment.strip():
        raise ValueError("Expected an OpenSpec export and an environment")
    change = "deltas" in doc
    items = doc.get("deltas" if change else "requirements")
    count = doc.get("deltaCount" if change else "requirementCount")
    if not isinstance(items, list) or not items or type(count) is not int or count != len(items):
        raise ValueError("Incomplete OpenSpec export")
    plan = {}
    for item in items:
        spec, requirement = doc["id"], item
        if change:
            if (not fields(item, "spec") or item.get("operation") not in ("ADDED", "MODIFIED")
                    or item.get("requirements") != [item.get("requirement")]):
                raise ValueError("Unsupported delta, supply an explicit acceptance plan")
            spec, requirement = item["spec"], item["requirement"]
        if not fields(requirement, "name", "text"):
            raise ValueError("Invalid OpenSpec requirement")
        scenarios = requirement.get("scenarios")
        if not isinstance(scenarios, list) or not scenarios:
            raise ValueError(f"No scenarios for {requirement['name']}")
        for case in scenarios:
            if not fields(case, "name", "rawText"):
                raise ValueError("Invalid OpenSpec scenario")
            key = " / ".join((spec, requirement["name"], case["name"]))
            if key in plan:
                raise ValueError(f"Duplicate scenario: {key}")
            plan[key] = dict(scenario=requirement["text"] + "\n" + case["rawText"], environment=environment)
    return plan


def verify(args):
    """Compare a separately reviewed acceptance inventory with per-check observations."""
    parser = argparse.ArgumentParser(prog="wade.py verify", allow_abbrev=False)
    parser.add_argument("plan", type=pathlib.Path)
    parser.add_argument("results", type=pathlib.Path)
    parser.add_argument("--board", help="select an existing handoff file if discovery is ambiguous")
    parser.add_argument("--openspec", metavar="ENV", help="read openspec show --json for one environment")
    parser.add_argument("--prepare", action="store_true", help="create a new unverified results file")
    parser.add_argument("--expect", required=True, help="independently obtained full target commit")
    options = parser.parse_args(args)
    board = ["--board", options.board] if options.board is not None else []
    if start(["--expect", options.expect, *board]):
        return 1
    plan = json.loads(options.plan.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)
    if options.openspec is not None:
        plan = openspec_plan(plan, options.openspec)
    if not isinstance(plan, dict) or not plan:
        raise ValueError("Expected a nonempty plan")
    for key, requirement in plan.items():
        if not key.strip() or not fields(requirement, "scenario", "environment"):
            raise ValueError(f"{key}: invalid requirement")
    if options.prepare:
        pending = {key: dict(scenario=item["scenario"], environment="", sha="", status="not-run", evidence="")
                   for key, item in plan.items()}
        with options.results.open("x", encoding="utf-8") as out:
            json.dump(pending, out, indent=2, ensure_ascii=False)
            out.write("\n")
        print(f"created {len(plan)} pending checks, no verification performed")
        return 0
    results = json.loads(options.results.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)
    if not isinstance(results, dict):
        raise ValueError("Expected a results object")
    errors = []
    for key in sorted(results.keys() - plan.keys()):
        errors.append(f"{key}: unknown check")
    for key, requirement in plan.items():
        row = results.get(key)
        if not fields(row, "status", "scenario"):
            errors.append(f"{key}: missing result or status")
            continue
        if row["scenario"] != requirement["scenario"]:
            errors.append(f"{key}: scenario changed")
        if row["status"] != "passed":
            status = row["status"]
            if status not in ("failed", "blocked", "skipped", "not-run"):
                status = "invalid status"
            errors.append(f"{key}: {status}")
        if not fields(row, "environment", "sha", "evidence"):
            errors.append(f"{key}: incomplete evidence")
            continue
        if row["sha"].lower() != options.expect.lower():
            errors.append(f"{key}: stale commit")
        if row["environment"] != requirement["environment"]:
            errors.append(f"{key}: expected {requirement['environment']}, saw {row['environment']}")
    for error in errors:
        print("STOP ", error)
    if not errors:
        print(f"records consistent: {len(plan)} checks (evidence not executed)")
    return int(bool(errors))


def fields(obj, *names):
    return isinstance(obj, dict) and all(isinstance(obj.get(k), str) and obj[k].strip() for k in names)


def relay(name):
    top, in_git, board = workspace()
    if board:
        print(f"exists {board}")
        return 0
    dest = top / ".ai" / "CONTEXT.md"
    if dest.parent.is_symlink():
        raise ValueError(f"Refusing to create a board through {dest.parent}")
    tpl = (ROOT / "templates" / "CONTEXT.md").read_text(encoding="utf-8")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with open(dest, "x", encoding="utf-8", newline="\n") as f:
        f.write(tpl.replace("<需求名>", name or "<需求名>", 1))
    ex = git("rev-parse", "--git-path", "info/exclude") if in_git else None
    if ex:
        ex = pathlib.Path(ex)
        ex.parent.mkdir(parents=True, exist_ok=True)
        old = ex.read_text(encoding="utf-8") if ex.exists() else ""
        # Only the relay files; a project may commit other things under .ai/.
        add = [p for p in ("/.ai/CONTEXT.md", "/.ai/notes/") if p not in old.splitlines()]
        if add:
            with open(ex, "a", encoding="utf-8", newline="\n") as f:
                f.write(("" if not old or old.endswith("\n") else "\n") + "\n".join(add) + "\n")
    print(f"wrote {dest}")
    return 0


def hook():
    """Install scripts/hooks/commit-msg into this repo without touching hooks owned by others."""
    if git("rev-parse", "--git-dir") is None:
        raise ValueError("Not in a Git repository")
    custom = git("config", "--get", "core.hooksPath")
    if custom:
        raise ValueError(f"core.hooksPath is {custom}; call {HOOK} from that hook setup yourself")
    dest = pathlib.Path(git("rev-parse", "--git-path", "hooks/commit-msg"))
    text = HOOK.read_text(encoding="utf-8")
    if dest.exists():
        old = dest.read_text(encoding="utf-8", errors="replace")
        if "wade-ai commit-msg" not in old:
            raise ValueError(f"{dest} exists; merge {HOOK} into it yourself")
        if old == text:
            return say("ok", dest) or 0
    dest.parent.mkdir(parents=True, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    dest.chmod(0o755)
    say("write", dest)
    return 0


HTML_TAGS = {"br", "details", "summary", "sub", "sup", "kbd", "img", "a", "p", "b", "i"}
LIMITS = {"AGENTS.md": 80, "skills/complex/SKILL.md": 120}


def slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def anchors(path):
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    return {slug(h) for h in re.findall(r"^#+ (.+)$", text, flags=re.M)}


def check():
    errors = []
    for md in sorted(ROOT.rglob("*.md")):
        rel = md.relative_to(ROOT).as_posix()
        if {".git", "node_modules"} & set(md.parts) or rel.startswith(("evals/results/", "site/")):  # raw agent output, site deps
            continue
        text = md.read_text(encoding="utf-8")
        if md.name == "SKILL.md" and not re.match(rf"---\nname: {md.parent.name}\ndescription: \S.*\n---\n", text):
            errors.append(f"{rel}: frontmatter needs name: {md.parent.name} and a description")
        elif md.name == "SKILL.md" and re.search(r"^description: .*(: | #)", text, re.M):
            errors.append(f"{rel}: description has ': ' or ' #', which breaks YAML; quote it or rephrase")
        if rel in LIMITS and text.count("\n") > LIMITS[rel]:
            errors.append(f"{rel}: {text.count(chr(10))} lines > {LIMITS[rel]}")
        prose = re.sub(r"```.*?```|`[^`]*`", "", text, flags=re.S)
        for tag in set() if rel.startswith(".ai/") else set(re.findall(r"<([a-z][\w-]*)>", prose)) - HTML_TAGS:
            errors.append(f"{rel}: <{tag}> outside code is swallowed as HTML; wrap it in backticks")
        for target in re.findall(r"\]\(([^)\s]+)\)", prose):
            if re.match(r"[a-z]+:", target):
                continue
            file, _, anchor = target.partition("#")
            dest = (md.parent / file).resolve() if file else md
            if not dest.exists():
                errors.append(f"{rel}: missing {target}")
            elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
                errors.append(f"{rel}: missing anchor {target}")
    print("\n".join(errors) or "docs ok")
    return 1 if errors else 0


def main(argv):
    cmd, args = (argv[0], argv[1:]) if argv else ("", [])
    if cmd == "install":
        return install(args)
    if cmd in ("start", "relay", "verify", "hook"):
        try:
            if cmd == "verify":
                return verify(args)
            if cmd == "hook":
                return hook()
            return start(args) if cmd == "start" else relay(" ".join(args))
        except (OSError, ValueError) as error:
            print(f"STOP  {error}")
            return 1
    if cmd == "check":
        return check()
    print(__doc__)
    return 2


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))

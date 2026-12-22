# wade-ai (English summary)

The full docs are in Chinese. This page covers what wade-ai is and how to install it. Agents read the Chinese rules fine whatever language you talk to them in, and they answer in your language.

wade-ai is a set of working rules for AI coding agents (Codex, Copilot CLI, Claude Code and others), plus Agent Skills, small stdlib-only Python scripts, and evals that run real agents against the rules. It started as one developer's rules and is written for anyone to reuse.

Read online (Chinese): <https://wadefengx.github.io/wade-ai/>

## What's in it

- **[AGENTS.md](AGENTS.md)**: a short file (under 50 lines) that every session loads. It covers what the agent may do without asking (read, run tests, edit and commit on the task branch) and what needs the user (opening PRs, force pushes, merges, messages to other people). It also covers how to verify before saying "fixed", and a table telling the agent which skill to read in which situation.
- **[skills/](skills/)**: nine Agent Skills, loaded when needed: `verify`, `debug`, `review`, `handoff`, `complex`, `spec`, `multi-repo`, `sim` and `retro`.
- **Relay boards**: `.ai/CONTEXT.md` in a project lets one agent pick up where another stopped, across tools and sessions. It holds claims, decisions waiting on the user, progress with commit SHAs and a log.
- **SIM records** ([memory/sim.md](memory/sim.md)): every rule change records why, what was expected before testing, a stop-loss line, and the measured result.
- **Evals** (`scripts/eval.py`): run a real harness and check its effects in git and the file system, not its claims. Scenarios: relay, claimed item, injected instruction, decision questionnaire, skill triggering and others.

## Install

```bash
git clone https://github.com/wadefengx/wade-ai.git ~/ai-kb/wade-ai
python3 ~/ai-kb/wade-ai/scripts/wade.py install
```

This links each installed tool's user-level instruction file to `AGENTS.md`, and the skills to `~/.agents/skills/`. Running it again is safe. It never overwrites a file it did not create. On Windows, use `py` and the same paths under `$HOME`.

Skills only, as a plugin:

```bash
copilot plugin marketplace add wadefengx/wade-ai && copilot plugin install wade@wade-ai
codex plugin marketplace add wadefengx/wade-ai && codex plugin add wade@wade-ai
# Claude Code, inside a session:
/plugin marketplace add wadefengx/wade-ai
/plugin install wade@wade-ai
```

The plugin has no `AGENTS.md`. In our trigger eval, Codex with skills only loaded the right skill 10 times out of 32, and 32 out of 32 with the `AGENTS.md` table.

## Try it

```bash
cd your-project
python3 ~/ai-kb/wade-ai/scripts/wade.py start          # read-only: branch, commit, dirty state, relay board
python3 ~/ai-kb/wade-ai/scripts/wade.py relay "task"   # create .ai/CONTEXT.md (git-excluded)
python3 ~/ai-kb/wade-ai/scripts/eval.py behavior codex # 16-question check against the rules
```

Then tell any agent: "Read .ai/CONTEXT.md and continue under its relay protocol." The step-by-step guide is [QUICKSTART.md](QUICKSTART.md) (Chinese).

## License and security

MIT, see [LICENSE](LICENSE). The threat model and how to report a problem privately are in [SECURITY.md](SECURITY.md).

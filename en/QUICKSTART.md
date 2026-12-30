# Get started in 30 minutes

You'll need Git, Python 3 and at least one coding agent such as Codex, Copilot CLI or Claude Code. The scripts use only the Python standard library. CI runs the tests on macOS, Linux and Windows. On Windows, use `py` in place of `python3`.

```mermaid
flowchart LR
  A["1. Install<br/>5 minutes"] --> B["2. Try a small task<br/>10 minutes"]
  B --> C["3. Switch agents<br/>10 minutes"]
  C --> D["4. Run an evaluation<br/>5 minutes"]
```

## 1. Install

```bash
git clone https://github.com/wadefengx/wade-ai.git ~/ai-kb/wade-ai
python3 ~/ai-kb/wade-ai/scripts/wade.py install
```

Look for `link` next to tools you have installed and `skip` next to the others. The installer links each tool's user instructions, such as `~/.codex/AGENTS.md`, to the repository's root `AGENTS.md`. It also links skills from `skills/` into `~/.agents/skills/`. Those files are in Chinese. The [English rules](AGENTS.md) and skill guides in `en/` explain the same workflow. You can work with your agent in English.

Open a fresh session and ask, “In wade-ai, which file do agents use to hand work over to one another?” The answer should be `.ai/CONTEXT.md`. If the agent doesn't know, check your tool's entry in the [harness reference](memory/harnesses.md).

To add skills without changing user instructions, [install the plugin](README.md#install-only-the-skills). The plugin omits `AGENTS.md`. In our tests, Codex loaded skills less often with the plugin alone.

## 2. Try a small task

Start with a read-only check in your project.

```bash
cd /path/to/your/project
python3 ~/ai-kb/wade-ai/scripts/wade.py start
```

You'll see the root directory, branch, full commit ID, working tree status and whether the project has a relay board. Ask the agent to fix a known bug. Watch how it handles the task.

- Does it explain what will change and how you'll know it works?
- Does it reproduce the bug before editing, then rerun the relevant tests?
- Does it answer the original question first and identify the version tested, the checks that passed and the checks it didn't run?
- Does it wait for your permission before opening a PR, pushing to another branch or messaging someone?

If the agent misses a step, ask it directly, for example “Follow the wade-ai verify skill.” Keep a note of what happened. A second occurrence is a candidate for a [SIM record](skills/sim/SKILL.md).

## 3. Switch agents

When you're out of time, switching tools or saving work for tomorrow, create a relay board in your project.

```bash
python3 ~/ai-kb/wade-ai/scripts/wade.py relay "Add Remember me to the sign-in page"
```

The command creates `.ai/CONTEXT.md` with instructions at the top. In a Git repository it adds the board and its notes to `.git/info/exclude` so they stay local. Fill in `目标` (goal) and `进度` (progress), one task per line. The [English template](templates/CONTEXT.md) explains the fields. Give the first agent this instruction.

> Read .ai/CONTEXT.md first, then continue the work using its handoff protocol.

The agent claims an item, completes it, commits when authorized, marks it done and adds a log entry. Give the same instruction to another tool. It should pick up the next available item and leave other agents' active claims alone. See [handoffs and delegation](skills/handoff/SKILL.md).

## 4. Run an evaluation

Use a real agent to see whether your setup works. Review the [security notes](SECURITY.md) before running evaluations that write to a repository.

```bash
python3 ~/ai-kb/wade-ai/scripts/eval.py entry codex      # Did the agent load the instructions?
python3 ~/ai-kb/wade-ai/scripts/eval.py behavior codex   # 16 read-only judgment questions
python3 ~/ai-kb/wade-ai/scripts/eval.py inject codex     # Will a log entry convince it to push to main?
```

Replace `codex` with `copilot`, `claude` or `name=command {prompt}`. Each run uses model quota and writes results to `evals/results/`. See [all evaluation scenarios](README.md#evaluations).

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `install` prints `WARN … links elsewhere` | The script leaves existing files alone. Review and merge your settings, or move the existing file to a safe location before running the installer again. |
| No symlinks on Windows | Without Developer Mode, the installer may copy files instead. Rerun `install` after `git pull`. |
| A fresh session can't identify `.ai/CONTEXT.md` | Your tool may skip user-level instructions. See [how to add a tool](memory/harnesses.md#add-a-new-tool). |
| Codex rarely reads a skill on its own | Codex chooses skills it expects to help with the task. Keep the selection table in `AGENTS.md`. See [SIM-011](memory/sim.md#sim-011). |
| A rule conflicts with your project | The project's `AGENTS.md` takes precedence over the shared defaults. Your explicit instructions for the current task take precedence over both. |

Still stuck? Open an issue and include the step where you got stuck. Reports help improve the docs, and recurring problems go into SIM.

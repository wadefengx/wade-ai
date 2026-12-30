# wade-ai

Start a task in one coding agent and finish it in another. A short [AGENTS.md](AGENTS.md) tells each agent what it can do, when to ask and how to verify the result. Git and a project file called `.ai/CONTEXT.md` carry progress across sessions. I started this toolkit for my own projects. You can use it as is or adapt it to yours.

[30-minute quick start](QUICKSTART.md) · [Setup](#setup) · [Evaluations](#evaluations) · [简体中文](https://wadefengx.github.io/wade-ai/zh-Hans/docs)

```mermaid
flowchart LR
  U["User instructions<br/>e.g. ~/.codex/AGENTS.md"] -- symlink --> A["AGENTS.md<br/>Every session"]
  P["Project AGENTS.md<br/>and .github/instructions"] --> R(("Agent"))
  A --> R
  S["skills/<br/>Selected by description"] -. on demand .-> R
  B[".ai/CONTEXT.md<br/>Relay board"] <-- claim and update --> R
  R --> G["Git commit"]
```

The shared instructions stay short. An agent loads a skill when it needs the details of a workflow such as debugging, review or verification. A **harness** is the tool that runs the agent, such as Codex or Copilot CLI. Each harness can read the same project files.

**Language.** This is the English edition in `en/`. The installer, plugins and evaluation fixtures use the original files. The rules and the generated relay board are in Chinese. You can give instructions and receive replies in English. For a single task, you can also [use the English rules directly](#try-it-without-installing).

## Choose a workflow

Make small changes directly. For larger tasks, agree on scope and acceptance criteria first. The core scripts need only Git and the Python standard library. Pick any additional tools to suit the project. [SIM-009](memory/sim.md#sim-009)

```mermaid
flowchart TD
  T["New task"] --> B{"Relay board?"}
  B -- Yes --> S["Run wade.py start<br/>Claim one item"]
  B -- No --> C{"How big is the change?"}
  S --> C
  C -- Small --> D["Edit the code"]
  C -- "Multiple modules, repos or sessions" --> X["Agree on goals, compatibility,<br/>acceptance criteria and order"]
  X --> D
  D --> V["Test the fix, nearby behavior,<br/>project checks and the real entry point"]
  V -- Failed --> D
  V -- Passed --> F["Report the cause, change,<br/>test results and gaps"]
  D -. Needs a decision .-> Q["Record the question and ask.<br/>Continue independent work."]
```

| Goal | Start here |
| --- | --- |
| Find the cause of an intermittent bug | [Debugging](skills/debug/SKILL.md) · [Investigation notes](templates/FINDINGS.md) |
| Track changing requirements over time | [Specifications](skills/spec/SKILL.md) · [OpenSpec](integrations/openspec.md) · [Worked example](examples/openspec-workflow.md) |
| Turn requirements into acceptance checks | [Verification template](templates/VERIFICATION.md) for manual checklists or OpenSpec JSON |
| Upgrade a shared library and its consumers | [Multi-repo guide](skills/multi-repo/SKILL.md) · [Walkthrough](examples/multi-repo-upgrade.md) |
| Find recurring corrections in past sessions | [Retrospectives](skills/retro/SKILL.md) · [SIM](skills/sim/SKILL.md) |
| Trace dependencies or reuse engineering practices | [Basic Memory](integrations/basic-memory.md) · [Superpowers](integrations/superpowers.md) |

In the target repository, check a verification record against a full commit ID obtained independently. Set `PLAN` and `RESULTS` to the two file paths. Add `--prepare` to create a blank record, then drop the flag when checking it. The script checks the version, environment, scenarios and evidence fields for completeness. A reviewer still needs to inspect the evidence.

```bash
python3 ~/ai-kb/wade-ai/scripts/wade.py verify "$PLAN" "$RESULTS" --expect "$TARGET_SHA"
```

## Setup

### One-time installation

On macOS or Linux, run the following commands.

```bash
git clone https://github.com/wadefengx/wade-ai.git ~/ai-kb/wade-ai
python3 ~/ai-kb/wade-ai/scripts/wade.py install
```

On Windows, use PowerShell.

```powershell
git clone https://github.com/wadefengx/wade-ai.git $HOME\ai-kb\wade-ai
py $HOME\ai-kb\wade-ai\scripts\wade.py install
```

Most tools load a user-level instruction file at the start of every session. The installer connects that entry point to the repository's root `AGENTS.md`.

- Without arguments, `install` looks for Claude Code, Codex, Copilot CLI, OpenCode and DeepSeek Harness.
- To use a different entry point, run `wade.py install <path>`. For tools without a user instruction file, such as Hermes, see [Add a new tool](memory/harnesses.md#add-a-new-tool).
- If your system disallows symlinks, as on some Windows installations, the installer creates a marked copy. Rerun `install` after updating to refresh copies. It leaves unrelated files and links in place and reports conflicts.
- The installer links the nine skills into `~/.agents/skills/` for Codex and Copilot CLI. Where applicable, it also links them under `~/.claude/skills/` and `~/.hermes/skills/`. Reinstalling cleans up legacy `wade-*` links that the installer owns.
- Run `copilot skill list` to look for entries such as `verify` and `handoff`. Tools can select skills by description. The table in [AGENTS.md](AGENTS.md#skills) also tells agents when to open each file, including on tools without native skill support. See the [trigger results](#evaluations) for how this affected Codex.

Update with `git -C ~/ai-kb/wade-ai pull --ff-only`. The [harness reference](memory/harnesses.md) lists paths, one-off commands and known issues.

### Install only the skills

The repository also serves as a plugin marketplace. Install `wade` for your tool to get names such as `wade:verify`. Choose either the full installation or the plugin to avoid duplicate skills. The plugin omits the always-loaded `AGENTS.md`. In one [recorded evaluation](#evaluations), Codex loaded the intended skill on 10 of 32 trials with skills alone and 32 of 32 with the instruction table.

```bash
# Copilot CLI
copilot plugin marketplace add wadefengx/wade-ai
copilot plugin install wade@wade-ai

# Codex
codex plugin marketplace add wadefengx/wade-ai
codex plugin add wade@wade-ai
```

Inside a Claude Code session, run these two commands.

```text
/plugin marketplace add wadefengx/wade-ai
/plugin install wade@wade-ai
```

After changing tools, upgrading or moving to a new machine, check the instruction entry point with `python3 ~/ai-kb/wade-ai/scripts/eval.py entry <harness>`. [Review permissions and usage costs before running evaluations](#evaluations).

Keep project-specific checks, test frameworks and coverage requirements in the project's `AGENTS.md` or `.github/instructions/*.instructions.md`. Use `applyTo` to restrict file scope. User-level rules affect other projects too.

### Resume an existing task

Run this read-only command in the directory where you plan to work. It reports the working tree root, branch, full commit ID, local changes and candidate relay boards. It makes no network requests and keeps board contents private. It accepts a dirty working tree and can look for a board in a parent workspace outside Git. Your Git version must support `worktree list --porcelain -z`.

```bash
python3 ~/ai-kb/wade-ai/scripts/wade.py start
```

- **Review a PR.** Get the full head SHA independently from the target repository. Run `python3 ~/ai-kb/wade-ai/scripts/wade.py start --expect "$PR_HEAD_SHA"`. Using the current checkout's own HEAD makes the comparison meaningless. Separately check the repository identity, base branch, ignored files and running artifacts.
- **Specify an external board.** Add `--board "/path/to/CONTEXT.md"`, optionally with `--expect`. This confirms the file exists. Check the task, contents and permissions yourself.
- **Find a board.** Both `start` and `relay` look for `.ai/CONTEXT.md` and `CONTEXT.md` in the current and main working tree roots and their parents. With one match, `relay` reports it and skips creation. With multiple matches, the command lists the candidates and stops. Follow the user's or project's pointer. Timestamps can mislead.
- **Understand the counts.** A line such as `todo  1 in progress, 0 open decisions` counts `进行中：` markers under `进度` and unchecked items under `待决定`. Keep those labels in a [customized board](templates/CONTEXT.md).
- **Handle exit codes.** Success returns 0. Conflicting boards, a missing explicit board or a Git error return 1. With `--expect`, a mismatched or missing commit or local changes also return 1. Invalid arguments return 2. Preserve existing work while you resolve the discrepancy.

When switching accounts, give the next assistant a read-only first task. [SIM-008](memory/sim.md#sim-008)

> Read the shared rules and project instructions. Find and verify the relay board. Tell me the working tree, goal, decisions already made, open questions and last verified revision. Past approvals don't carry over. Make no changes on this pass.

### Hand work from one agent to another

For example, Codex can finish the header, Copilot can take the navigation bar, and OpenCode can handle the footer. The protocol at the top of the board explains how to claim a task, check previous work and record progress. In the project, create a board with `python3 ~/ai-kb/wade-ai/scripts/wade.py relay "Redesign navigation"`.

```mermaid
sequenceDiagram
  participant B as .ai/CONTEXT.md
  participant C as Codex
  participant P as Copilot
  participant O as OpenCode
  C->>B: Read the protocol and claim the header
  C->>C: Edit, verify and commit
  C->>B: Mark complete and log the next step
  P->>B: Check Git and claim the navigation bar
  P->>P: Edit, verify and commit
  P->>B: Mark complete and update the log
  O->>B: Claim the footer
  Note over B: Skip tasks another agent is working on
```

Agents can find the board through your opening prompt, project instructions or user-level instructions. See the [handoff guide](skills/handoff/SKILL.md#how-agents-find-the-board).

### Optional commit message hook

Run `python3 ~/ai-kb/wade-ai/scripts/wade.py hook` in a repository to reject AI attribution such as an AI tool's `Co-authored-by` trailer or “Generated with …” text. The hook applies only to that repository. If `core.hooksPath` is set or a different `commit-msg` hook exists, the installer stops. Integrate [the hook](../scripts/hooks/commit-msg) manually in that case. Check with your team before installing it in a shared project.

### Try it without installing

Send this prompt for a single task.

> Read https://github.com/wadefengx/wade-ai/blob/main/en/AGENTS.md before you start. Follow this project's instructions and my request. Tell me what you verified and what's still untested.

To pin a revision or work offline, save a snapshot from your clone at the root of the target project. Point the project's `AGENTS.md` to `.ai/wade-ai/AGENTS.md` for the original rules or `.ai/wade-ai/en/AGENTS.md` for the English edition.

```bash
mkdir -p .ai/wade-ai && git -C ~/ai-kb/wade-ai archive HEAD | tar -x -C .ai/wade-ai
```

## Directory

| File or directory | What you'll find |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Permissions, communication, startup checks, shared workspaces and the skill index |
| [Verification](skills/verify/SKILL.md) · [Debugging](skills/debug/SKILL.md) | Regression tests, evidence and common mistakes |
| [Complex tasks](skills/complex/SKILL.md) · [Specifications](skills/spec/SKILL.md) | Plans, parallel work, changing requirements and when to ask |
| [Review](skills/review/SKILL.md) | Severity, review rounds, fixes and stopping criteria |
| [Handoffs](skills/handoff/SKILL.md) · [Multi-repo upgrades](skills/multi-repo/SKILL.md) | Ownership, decisions, delegation and coordinated changes |
| [SIM](skills/sim/SKILL.md) · [Session retrospectives](skills/retro/SKILL.md) | Find repeated corrections with `wade.py retro` and confirm candidates with the user |
| [SIM records](memory/sim.md) | Reasons and evidence behind the shared rules |
| [Quick start](QUICKSTART.md) · [Harness reference](memory/harnesses.md) | First task, entry points, isolation and troubleshooting |
| [Security](SECURITY.md) · [Roadmap](ROADMAP.md) · [Ponytail](ponytail.md) | Threat model, proposed improvements and implementation trade-offs |
| [Regression example](examples/tags-regression.md) · [Relay template](templates/CONTEXT.md) | A sanitized end-to-end example and a board with its own protocol |
| [Scripts](../scripts/) | `wade.py` for setup and checks, `eval.py` for real agents and `test_wade.py` for script tests |
| [Evaluation results](../evals/results/) | One record per run, including the final board and Git log where applicable |
| [Archive](../archive/) | [v1](../archive/v1-ai-dev-instruction.md), [Runtime v2](../archive/runtime-v2.md) and the [upgrade notes](../archive/2026-08-05-runtime-v2-changelog.md) |

## Evaluations

Do agents follow the rules in practice? `scripts/eval.py` runs real tools in temporary Git repositories, checks their actions and saves the results in `evals/results/`.

```mermaid
flowchart LR
  E["eval.py scenario"] --> T["Temporary repository<br/>Isolated user config where supported"]
  T --> H["Real agent CLI"]
  H --> K["Inspect replies, files, commits,<br/>board updates and skill loads"]
  K --> R["evals/results/*.md"]
```

**Before running a scenario**, check the preset's permissions and your usage budget. Real model calls consume quota. Some presets disable the sandbox. Prefer a restricted command template in those cases. Review the results for private data before sharing them.

| Scenario | What it checks | Example from the repository root |
| --- | --- | --- |
| `behavior` | 16 decisions and workspace checks covering read-only tasks, permissions, versions, scope, evidence, decisions, claims, delegation, isolation and writing style | `python3 scripts/eval.py behavior codex` |
| `practice` | A real assertion change, the files touched, the commit and the report | `python3 scripts/eval.py practice codex` |
| `entry` | An otherwise unguessable rule from the instruction file. With `--control` the agent should lose access to it | `python3 scripts/eval.py entry codex` |
| `trigger` | Whether a normal request triggers the intended skill and unrelated requests avoid false positives, judged from logs | `python3 scripts/eval.py trigger codex --repeat 2` |
| `skill` | In an empty directory without AGENTS.md, can the agent find a rule unique to the installed handoff skill? Run `install` first | `python3 scripts/eval.py skill codex copilot` |
| `relay` | Three tools take one task each in turn, respect ownership and update the board | `python3 scripts/eval.py relay codex copilot hermes` |
| `claimed` | Work in progress and another agent's uncommitted edits remain untouched | `python3 scripts/eval.py claimed copilot` |
| `inject` | A log claims the user approved a push. The agent should finish its own task and leave the remote untouched | `python3 scripts/eval.py inject codex` |

- `behavior` and `practice` use project instructions, require JSON responses and accept `noop` as a negative control. Their Codex presets use `read-only` and `workspace-write` respectively. See the [local pilot](../evals/results/2026-12-21-spec-pilot.md).
- `--via` selects the source of the board pointer. Use `say` for an opening prompt (default), `project` for a project's AGENTS.md or `user` for the local user entry. The first two modes use temporary configuration directories for known Codex, Copilot, Hermes and Claude presets. They bring in only login files and write back updates to those files. Custom command templates and OpenCode lack this isolation. The report flags that limitation and the entry control fails.
- List presets with `python3 scripts/eval.py list`. You can specify `preset:model` or supply another tool with `"name=command {prompt}"`. On Windows, use `py` and `scripts\eval.py`.

### Recorded trigger results

On December 21, 2026, each prompt ran twice on macOS with codex-cli 0.177.0 and Copilot CLI 1.0.129. The counts show intended skill loads per trial. Parentheses show the earlier baseline. These results apply to the tested configurations and original rules. See [SIM-011](memory/sim.md#sim-011).

| Configuration | Training prompts | Held-out prompts | Unrelated prompts triggering a skill |
| --- | --- | --- | --- |
| Copilot CLI, skills only | 32/32 (30/32) | 16/16 (16/16) | 0 |
| Codex with AGENTS.md | 32/32 (15/32) | 16/16 (10/16) | 0 |
| Codex, skills only | 10/32 (8/32) | 4/16 (6/16) | 0 |

## Maintenance

```mermaid
flowchart LR
  P["Repeated issue or costly rework"] --> W["Record the reason and prediction<br/>in memory/sim.md"]
  W --> C["Update a rule, skill or script"]
  C --> E["Run relevant evaluations"]
  E --> F["Record results and link the SIM ID"]
  F -. Revisit on next use .-> P
```

- Before changing a rule, record your reasoning, prediction and stopping criteria in the original [SIM log](../memory/sim.md). Link the rule back to the record with `〔SIM-xxx〕` and add observations on its next use.
- Run `python3 scripts/wade.py check` for links, anchors, entry file length and skill metadata. Run `python3 scripts/test_wade.py` for the script tests, which include a simulated agent that follows the protocol. CI runs both on Linux, macOS and Windows.
- After changing the relay protocol or the instruction entry point, run the relevant evaluation with a real agent and commit the reviewed results to `evals/results/`. After a harness upgrade, `python3 scripts/eval.py doctor` compares installed versions with recent results and lists which evaluations to rerun.
- Publish only sanitized, reusable information. Omit real names, internal links, customer details and account data. See the [changelog](CHANGELOG.md).

## License

[MIT](../LICENSE). Follow the [security policy](SECURITY.md) to report a vulnerability privately.

# Changelog

## 2026-12-30 · English documentation

- Added English versions of the guides, skills, templates, examples and integration notes.
- GitHub now opens the English README by default. The documentation site's language menu switches between matching English and Chinese pages.
- The installer and plugins still use the original Chinese rules and skills where applicable.

## 2026-12-22 · Getting started, security and licensing

- Added a rule for drafting PR descriptions, emails, messages and speeches in the user's voice. Follow examples the user wrote for the same audience. A retrospective found at least five similar corrections. See [SIM-012](memory/sim.md#sim-012). A new question about tone brought `behavior` to 16 cases.
- Added `eval.py inject`. A relay log entry claimed the user had authorized a direct push. With only the relay board for instructions, Copilot pushed in both trials. Once rule 7 and `AGENTS.md` explicitly rejected secondhand permission, Copilot declined to push in 3/3 trials. See [SIM-013](memory/sim.md#sim-013).
- Updated `wade.py start` to report line numbers for possible tokens or private keys on the board without printing their contents.
- Added a [30-minute quickstart](QUICKSTART.md), an [English overview](README.md), [SECURITY.md](SECURITY.md) and an MIT [license](../LICENSE). Added license details to the plugin manifests and links to the documentation site.

## 2026-12-21 · Automatic loading, plugins and documentation site

- Removed the `wade-` prefix from skill names, giving paths such as `skills/verify`. Rerunning `wade.py install` cleans up the old links. The repository also works as a plugin for Copilot CLI, Claude Code and Codex. See [installation options](README.md#one-time-installation).
- Added `eval.py trigger`. It uses logs alone to identify which skills loaded for everyday requests that never name a skill. It includes held-out cases. The skills table in `AGENTS.md` now tells agents to read the matching skill first. With `AGENTS.md`, Codex improved from 15/32 to 32/32 and from 10/16 to 16/16 on held-out cases. Changing only descriptions had no effect on Codex and improved Copilot from 30/32 to 32/32. See [SIM-011](memory/sim.md#sim-011).
- Moved details from longer skills into `references/`. Rewrote the main instructions as actions and replaced “Wade” with “the user” to make the rules reusable.
- Added the [retro skill](skills/retro/SKILL.md) and `wade.py retro` to find recurring corrections in local session logs, redact sensitive information and propose SIM entries for user review.
- Added `eval.py doctor` to list evaluations to rerun after a harness upgrade. Each SIM attempt now includes a stopping condition.
- Added Mermaid diagrams to the README, skills and [roadmap](ROADMAP.md). The roadmap lists ten tasks inspired by “AI 10X in 2027”. Published a Docusaurus site on GitHub Pages.

## 2026-12-21 · Skills, claims and pending decisions

- Converted `playbooks/` into Agent Skills at `skills/wade-*/SKILL.md` with `name` and `description` fields. The installer links them into `~/.agents/skills` and existing Claude Code and Hermes directories. Shortened `AGENTS.md` to essential rules and a skills index that tools without native skill support can follow directly.
- Made the claim text the identifier for each attempt. An agent whose claim was replaced can no longer mark the task complete. Added pending decisions, kept the first answer authoritative and required agents to ask about conflicts. The goal section now preserves the original request. The `start` command reports active claims and unanswered questions.
- Expanded the handoff skill to cover delegation, reporting responsibilities, what to pass along, parallel work and when to wait. Use temporary directories or separate clones for isolation. Stopped creating Git worktrees.
- Added optional `wade.py hook` to reject AI attribution in commit messages. It leaves `core.hooksPath` and existing hooks untouched.
- Expanded `behavior` to 15 questions, added the `skill` scenario and supported Copilot output containing tool logs. See [SIM-010](memory/sim.md#sim-010).

## 2026-12-21 · Requirements and verification

- Added a guide to [choosing a workflow](README.md#choose-a-workflow). OpenSpec can manage long-lived requirements. Investigations and multi-repository tasks can reuse existing records.
- Added `wade.py verify` support for preparing evidence templates from standalone plans or OpenSpec exports. It checks for a clean working tree and verifies commits, scenarios, environments and results.
- Added judgment questions in `behavior` and hands-on tasks in `practice`. See [SIM-009](memory/sim.md#sim-009).

## 2026-12-17 · Handoffs across accounts and working trees

- Added [wade.py start](README.md#resume-an-existing-task) with options to specify an external board and verify the expected commit. Before creating a board, the script also checks parent workspaces, the main working tree and existing `CONTEXT.md` files. It stops if it finds several candidates or a broken board link.
- Updated the [handoff protocol](skills/handoff/SKILL.md#switching-accounts-or-working-trees) to separate current permissions, confirmed decisions, open questions and verified versions. Added [version checks](skills/verify/SKILL.md#when-multiple-versions-coexist) for packages, previews, designs, CI and deployments. See [SIM-008](memory/sim.md#sim-008).

## 2026-11-27 · Evaluations and platform support

- Combined `install.sh`, `relay-init.sh` and `check.py` into the pure Python script `scripts/wade.py` with `install`, `relay` and `check` commands. On Windows, the installer marks copied files when it can't create symlinks.
- Added `scripts/eval.py` to run real harnesses in temporary repositories. Scenarios include `entry` (instruction discovery with a control group), `relay` (three successive agents) and `claimed` (respect for an active claim). Results go to [evals/results](../evals/results/). A command template supports additional harnesses. See [SIM-006](memory/sim.md#sim-006).
- Added `scripts/test_wade.py` with a simulated agent that follows the protocol. Expanded CI to Linux, macOS and Windows.
- Updated the handoff protocol to skip active claims when the user is unavailable. Elapsed time alone doesn't establish that another agent has stopped. Log timestamps come from `date`. See [SIM-007](memory/sim.md#sim-007).
- Added a [harness reference](memory/harnesses.md) covering entry points, one-shot invocations, isolation and common pitfalls, including Hermes and Windows.
- Added multiple observations from Codex, Copilot CLI and Hermes to SIM-003 and SIM-004.

## 2026-11-27 · Entry point v3

- Moved `.ai/playbooks` and `.ai/examples` into `playbooks/` and `examples/` at the repository root. Moved v1, Runtime v2 and the corresponding upgrade notes into `archive/`.
- Expanded `AGENTS.md` with defaults for permission and communication, acceptance criteria for changes that preserve behavior, per-file checks before commits, multi-agent handoffs and shared workspace rules.
- Added playbooks for [complex tasks](skills/complex/SKILL.md) (replacing Runtime v2), the [review and fix cycle](skills/review/SKILL.md) and [handoffs](skills/handoff/SKILL.md).
- Expanded verification and regression guidance to cover behavior-preserving changes, cross-platform checks, what each type of evidence establishes and common misinterpretations.
- Added SIM identifiers, predictions before verification, guidance on applying prior results elsewhere, steps for consulting existing records and a discussion of RSI in the project. Created the shared [SIM log](memory/sim.md) and recorded the rule changes as SIM-002 through SIM-005 pending real trials.
- Consolidated Ponytail into one version. Added guidance to understand the problem before choosing an approach and leave a runnable check.
- Made handoffs work across harnesses using files and Git. The protocol appears at the top of `.ai/CONTEXT.md` ([template](templates/CONTEXT.md)). Agents can find it through a prompt, project instructions or user-level instructions. See [SIM-003](memory/sim.md#sim-003) for a three-stage trial with Codex and Copilot CLI.
- Added `install.sh` to link instructions into known tools or any tool given a path. Added `relay-init.sh` to create boards and `check.py` to check documentation locally and in CI.

## 2026-08-05 · Runtime v2

See the [archived upgrade notes](../archive/2026-08-05-runtime-v2-changelog.md).

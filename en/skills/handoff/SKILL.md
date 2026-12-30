---
name: handoff
description: Use this when work will continue in another session, agent or harness, when picking up an existing task or .ai/CONTEXT.md, or when delegating work to a subagent or another agent. Manage claims, pending decisions, handoffs, delegation, waiting and reassignment on the relay board.
---

# Handoffs and delegation

If a task tracker already exists, link to its items by ID instead of duplicating the list. Keep claims, blockers and next steps on the relay board. Link to [investigation notes](../../templates/FINDINGS.md) for long investigations. [SIM-009](../../memory/sim.md#sim-009)

Use this workflow when different agents or harnesses work on the same request in succession, or when the task spans sessions, depends on upstream work or is likely to take more than a day. It works with Codex, Claude Code, Copilot, OpenCode, DeepSeek Harness, Hermes and future tools.

Conversation history can be compressed or lost when a harness closes. Files and Git history persist. A handoff therefore depends only on Git and one Markdown file in the project, `.ai/CONTEXT.md`. Any agent that can read and write files and run Git can resume work from it. [SIM-003](../../memory/sim.md#sim-003)

## Shared assumptions

- **Keep the protocol in the file.** The relay board starts with a handoff protocol explaining how to resume work and update the board. Agents can follow it without installing or configuring wade-ai.
- **Rely only on files and Git.** You can use hooks, slash commands, session recovery, built-in task lists, memory and MCP. Copy the conclusions back to the board because the next harness cannot see them.
- **Identify agents in plain text.** Use `<harness> / <model>` for each session. Even a new tool can participate without registration.

## How agents find the board

Any one of these three layers is enough. A direct opening prompt takes precedence over a project instruction, which takes precedence over a user-level default.

| Layer | How to set it up | Coverage |
| --- | --- | --- |
| Opening prompt | “Read `.ai/CONTEXT.md` first and continue according to its protocol.” | Any agent that can read files |
| Project instructions | Add the line below to the project's existing agent instructions. | Most harnesses support the open `AGENTS.md` convention. For tools that read only a file such as `CLAUDE.md`, put the same line there. |
| User-level entry point | The wade-ai [AGENTS.md](../../AGENTS.md) already tells agents to read `.ai/CONTEXT.md` first if present. Follow the [setup instructions](../../README.md#setup). | Tools configured on this machine. For tools without user-level instruction files, such as Hermes, use persistent memory. See the [harness reference](../../memory/harnesses.md#add-a-new-tool). This layer is optional. |

Add this line to the project instructions.

```markdown
- If `.ai/CONTEXT.md` exists, read it before starting work. Follow its handoff protocol and update it as you progress.
```

This line goes into the project's Git history. To keep it out of version control, skip this layer and use the other two.

**Create a relay board.** The script `wade.py` lives at `scripts/wade.py` in the wade-ai repository and uses only the Python standard library. A clone normally puts it in `~/ai-kb/wade-ai/scripts/`. For a plugin installation, look in `scripts/` under the plugin root, two levels above the skill directory. If you cannot find the script, follow the same steps manually. From the project, run `python3 wade.py relay "<task name>"` (use `py` on Windows). It generates `.ai/CONTEXT.md` at the Git root from the [template](../../templates/CONTEXT.md) and adds `/.ai/CONTEXT.md` and `/.ai/notes/` to `.git/info/exclude`. This preserves the team's `.gitignore` and lets contributors commit other `.ai/` files as usual. Without wade-ai, use the [example](references/example.md) to write a board by hand. If the project already has a `.ai/` structure or handoff file, preserve it and add only missing sections.

## Switching accounts or working trees

Preserve the original goal, behavior that must remain unchanged and acceptance criteria. Answer four questions at handoff. [SIM-008](../../memory/sim.md#sim-008)

1. **Which code are you taking over?** Check the working tree, repository and branch specified for the task. For a PR review, fetch the head independently from the target repository. Another clone with the same name, a demo branch and a deployment mirror may all serve different purposes.
2. **Which decisions still apply?** Check the latest confirmed decisions and their sources first. Distinguish drafts, unresolved exceptions and temporary implementations. For example, permission to switch repositories on one platform does not imply permission to switch platforms.
3. **What are you allowed to do now?** Record the authorization date, task, target, actions, conditions and stopping point. Permission to push to a specified branch after verification leaves opening a PR, syncing mirrors, changing shared environments and sending messages subject to separate approval. Permissions expire when the old task ends.
4. **What did the previous agent verify?** Record the commit or uncommitted diff, commands, environment and results. Separate local simulations, real writes, deployment and manual acceptance. Give the next agent a reproducible command and its expected result.

Use personal long-term memory only for relevant background and verify it against the repository and latest decisions. The board and Git must be enough to continue without personal memory or in another tool. [SIM-008](../../memory/sim.md#sim-008)

**Find an existing board**

- Start with paths specified by the user or project, including files outside the repository. Otherwise, use [start](../../README.md#resume-an-existing-task) to list candidates. When searching manually, check the current and main working tree roots and their parent directories. Resolve multiple candidates using the task and project pointers. Ignore timestamps for this decision. Confirm the role of a legacy `CONTEXT.md` because it may just be ordinary documentation. [SIM-008](../../memory/sim.md#sim-008)
- For work across repositories, put the board in the parent workspace directory, list each repository in the baseline and launch the harness there. Many harnesses restrict file access to the launch directory and its descendants. Give the actual path in each repository's pointer, such as `../.ai/CONTEXT.md`.
- When switching machines or moving to the cloud, transfer a minimal summary through an approved private channel. Remove credentials, personal details and unrelated project information first. Ignored boards and notes stay local by default. Commit reviewed content only with explicit permission and only when the target repository is an appropriate place for it. Deleting a file later leaves its Git history intact. [SIM-008](../../memory/sim.md#sim-008)

## Each session

**Start**

1. Read the task's entire relay board and follow its protocol. [SIM-008](../../memory/sim.md#sim-008)
2. Run `python3 wade.py start`. This read-only command shows the branch, HEAD, whether there are uncommitted changes, boards found and counts of active claims and pending decisions. Add `--expect <SHA>` to check a specific commit. Then inspect `git status`, `git log --oneline -10` and, if needed, `git diff`. When the file and Git disagree, trust Git and CI and log the discrepancy.
3. If another agent has an item marked `进行中` (in progress) under Progress but no `已收尾` (finished) entry in the relay log, it may still be running or may have been shut down. Leave its claim and uncommitted files untouched and ask the user. If no answer is available, take the next unclaimed item. If none remain, log the reason and stop. Only an `已收尾` entry establishes completion, regardless of elapsed time. [SIM-007](../../memory/sim.md#sim-007)
4. Mark the item you claim with `进行中：<harness> / <model> · MM-DD HH:mm`. This string identifies the attempt. Reference it in the log when checking off the item.
5. Skip items blocked by unanswered questions under Pending decisions. Work on something else or stop. [SIM-010](../../memory/sim.md#sim-010)

**During the work**

- For each item, verify the result, commit if authorized, mark the item complete with the commit SHA if applicable, then add a relay log entry. A sudden shutdown can then cost at most one item's progress.
- Reread the item before checking it off. If the claim has changed hands, perhaps because the user thought you had stopped and reassigned it, leave the new claim and changes intact. Record only your progress in the log. An expired attempt cannot close an item.
- For a decision the user or someone else needs to make, add `- [ ] D1 <question> · Owner – <decision maker> · Blocks – item N · Raised by – <harness> <time>` under Pending decisions. Continue with unaffected items.
- Immediately add new conventions and corrections from the user to Decisions. Always include anything mentioned twice.

**Finish**

- Review the user's decisions and corrections from this session one by one. Check that each appears under Decisions, Progress or Current status, or explain its omission.
- Update Current status, add a relay log entry and remove your own `进行中` marker.
- For any uncommitted changes, list the files and reason under Current status.
- Log any mistaken assumption from the previous session, gap in a rule or rework in one sentence. Follow [SIM](../sim/SKILL.md) when its criteria apply.

## Delegating to another agent

Before assigning work to a subagent, another harness or a worker such as Orca, read [references/delegate.md](references/delegate.md). Specify whether the agent takes over or reports back. Include goals, permissions, required evidence and stopping conditions. At most 4 agents may write code in parallel. [SIM-010](../../memory/sim.md#sim-010)

## Rules

- Keep the sections from Goal through Current status to 40 lines total. Describe only the current situation. Put process details and long notes in `.ai/notes/YYYY-MM-DD-<topic>.md` and leave a link on the board.
- Keep only the current dated authorization. Replace it when it changes.
- Put the newest relay log entries first. Use 1 to 6 lines for each entry, covering time, harness / model, work done, verification and what the next agent needs to know. When there are more than 15 entries, move older ones to `.ai/notes/relay-archive.md`.
- Keep keys, tokens, passwords and personal information off the board. Record only where they are stored.
- The first answer under Pending decisions stands. Record it as `- [x] D1 … → answer (source, date)` and copy the conclusion to Decisions. Flag later conflicting answers alongside the original and ask the user. Keep answered items through the end of the task so the next agent can check them.
- Under Goal, quote the user's original request verbatim or link to it. Write any summary separately. If agents disagree about the requirement later, refer to the original.
- The file serves as an index. Use Git and the CI platform for the actual code, commit and CI status. Keep HEAD out of the baseline and use `git log` to find the latest commit. Attach the SHA at the time to completed items and verification records. Describe the diff for uncommitted versions. [SIM-008](../../memory/sim.md#sim-008)

## Filled example

See the [blank template](../../templates/CONTEXT.md) and the [completed example](references/example.md). Keep the Chinese headings `## 进度` (Progress) and `## 待决定` (Pending decisions) and the exact marker `进行中：` so `start` can count items.

## Multi-repository workspaces

For cross-repository work or tasks with many rules, you can also place an `AGENT.md` file in the workspace directory. Use it for relatively stable information such as a repository table with paths, branches and purposes, task-specific rules and common commands. Link to it at the top of `CONTEXT.md`.

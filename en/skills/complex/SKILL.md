---
name: complex
description: Use this before starting large or risky work, including migrations, changes across several modules, public API or contract changes with downstream consumers, and work spanning sessions. Investigate, write a spec, plan and sequence steps, verify each one, choose what can run in parallel and decide when to ask the user.
---

# Complex tasks

Manage long-term contracts through [requirements changes](../spec/SKILL.md). If you have an actionable checklist, add any missing dependencies and acceptance criteria. For changes across repositories, see [multi-repository upgrades](../multi-repo/SKILL.md). [SIM-009](../../memory/sim.md#sim-009)

Use this workflow for work that spans modules, changes a public contract, migrates data, involves multiple repositories or agents working in parallel, or is likely to span sessions. For small changes, follow [AGENTS.md](../../AGENTS.md) directly.

This guide replaces the archived [Runtime v2](../../../archive/runtime-v2.md). [SIM-005](../../memory/sim.md#sim-005) Follow the workflow provided by the project or tool, such as spec-kit, superpowers or a project-specific `.ai/` directory. Use this guide to fill gaps.

## Workflow

```text
Investigate → Write a spec → Plan → Implement and verify each step → Review → Deliver → Hand off and record SIM lessons
```

Combine steps for smaller tasks. Always define acceptance criteria up front, collect verification evidence at each step and use it to decide when the work is complete.

## Investigate

- Read the target repository's conventions, relevant specs, ADRs, architecture documents and SIM records. Check old records against the current code before relying on them.
- List the intent, constraints, current implementation, risks and unknowns. State assumptions and proceed with reversible choices. Ask the user to decide when a choice affects the outcome, expands the scope or is hard to undo. Continue independent work while waiting.

## Write a spec

Include all of the following in the project's existing spec file or in the PR description.

- Problem and goal
- Observable acceptance criteria that can be checked individually
- Behavior to preserve and compatibility requirements
- Constraints on versions, platforms, dependencies and permissions
- Affected modules, interfaces, data and consumers
- Risks and rollback plan

Look for unresolved items such as TBDs, vague language, contradictions and sentences with more than one interpretation. Check that the scope fits in a single plan. When the latest confirmed decision differs from the spec, update the spec before starting implementation.

## Plan

- Make each step independently verifiable. For a bug, reproduce it, apply the smallest fix at the root cause, then rerun the same case.
- Give exact file paths. Identify which earlier steps each step depends on and which later steps use its outputs, including interfaces, commands and data formats.
- Replace placeholders such as “add appropriate error handling” or “test the code above” with enough detail for someone to implement the step without asking for clarification.
- Copy constraints that apply to every step verbatim from the spec, including minimum versions, naming conventions and platforms.
- Specify the acceptance commands and expected results for each step.

## Implement

- Make one meaningful change at a time and verify it immediately. If a check fails, investigate why before deciding what to change next.
- After two unsuccessful fixes for the same issue, stop to investigate again or bring the evidence to the user.
- If the plan conflicts with the spec, show the user both positions and their consequences, then ask for a decision.

## Parallel work and subagents

- Work in parallel only when the file sets are disjoint and the spec already defines the interfaces. Assign each shared file to one owner.
- Give subagents the full context, including goals, files, constraints, acceptance commands and stopping conditions. They cannot see your conversation history.
- When a subagent reports completion, inspect the diff and rerun the checks yourself.
- Follow the tool's conventions when choosing a model or deciding whether to use subagents.
- When several agents share a workspace, follow “Handoffs and shared workspaces” in [AGENTS.md](../../AGENTS.md).

## Review and deliver

- Check each acceptance criterion against the spec before delivery. Report each status according to [verification and regression testing](../verify/SKILL.md).
- For self-review or simulated maintainer review, observe the round limits in the [review and revision cycle](../review/SKILL.md).
- If work is likely to span sessions, maintain a [handoff](../handoff/SKILL.md) file from day one.
- At the end, look for rework, mistaken assumptions and changes to rules or tools worth recording in [SIM](../sim/SKILL.md).

## When to stop and ask the user

- An external dependency blocks progress and no independent work remains.
- The plan conflicts with the spec, or the requirement has two reasonable interpretations.
- A review stopping condition applies and remaining issues affect the outcome.
- An action exceeds the current permissions. See “Permissions and communication” in [AGENTS.md](../../AGENTS.md).

Otherwise, proceed with the agreed plan without asking for confirmation at every step.

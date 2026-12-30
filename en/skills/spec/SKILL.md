---
name: spec
description: Use this whenever requirements or acceptance criteria change, a spec or acceptance checklist must be written or updated, or a finished change should be incorporated into the current specs and archived. Track long-term contracts and acceptance IDs with one task list, with or without OpenSpec.
---

# Changing and archiving requirements

Read this for long-term contracts, cross-repository work, migrations or handoffs between contributors. Follow the project's existing specs, ADRs, Spec Kit or task system. Plain Markdown works without additional tools. [SIM-009](../../memory/sim.md#sim-009)

1. Check the current specs and confirmed decisions. Follow [complex tasks](../complex/SKILL.md) to document impact, compatibility and rollback. Separate additions, modifications and removals. Preserve scenarios that still apply when editing a requirement. For design disagreements, record discarded options and the reasons. Resolve conflicting requirements first.
2. Give each requirement an observable input and result. Assign separate IDs to success cases, error cases and legacy behavior. Give each environment its own item, such as TAG-01-cli and TAG-01-build. Map each original requirement to the [acceptance checklist](../../templates/VERIFICATION.md) or the project's existing tests. Inferring the checklist solely from tests already run can miss requirements.
3. Keep a single task list. Specify files, prerequisites, acceptance IDs, commands and expected results for each task. If `tasks.md` exists, keep the active task link, claim, blockers, version and next step on the relay board and check off items only in `tasks.md`. Otherwise use the board itself.
4. Implement and verify one item before starting anything that depends on it. When requirements change, update the spec, checklist and plan first, then collect fresh evidence wherever the old results no longer apply. Put investigation details in [findings](../../templates/FINDINGS.md) as needed. Keep decisions in `design.md` or an ADR.
5. Before delivery, compare each requirement with the code, tests and actual evidence. Distinguish implementation, published package, deployment and user retest results. Keep the change active while required items are blocked. Once the project's archive criteria are met, incorporate the change into the current specs and preserve the change history. Recheck legacy scenarios, removals and the archive diff. Wait for permission to merge, publish or send anything externally.

When using [OpenSpec](../../integrations/openspec.md), let it manage the change directory. If several repositories share a change, read [cross-repository verification](../multi-repo/SKILL.md) too.

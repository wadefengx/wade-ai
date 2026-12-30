---
name: review
description: Use this when reviewing a PR, diff or branch, simulating a maintainer review, addressing comments on your own PR or deciding whether to keep fixing issues after several rounds. Define the scope, classify findings and apply stopping conditions.
---

# Review and revision cycle

Use this when the user asks for a PR review from a particular maintainer's perspective, when reviewing your own substantial changes or when handling PR feedback.

Without a stopping condition, each round of edge-case handling invites another round of review. The solution grows until someone has to trim it back. [SIM-002](../../memory/sim.md#sim-002)

## Before starting

- **Scope.** Specify the base and target, such as `base..head`, and the repositories and directories under review. State whether the diff covers this round of changes, uncommitted work, the entire branch or a single commit.
- **Goals and priorities.** Establish whether the priority is catching every issue, maintainability, a minimal diff or a quick merge. If goals conflict, ask the user to rank them before starting.
- **Maintainer perspective.** Base the simulation only on the maintainer's actual PR comments and repository conventions. Clearly label the review as an AI simulation and avoid impersonating the maintainer.

## For each finding

| Field | What to include |
| --- | --- |
| Severity | A **blocker** prevents merging. A **required fix** needs attention this round. A **nit** is optional. A **question** needs an answer from the author. When in doubt, use **question**. |
| Location | `file:line` |
| Evidence | Use code, command output or reproduction steps to demonstrate the problem. Lower the severity by one level if the concern is speculative. |
| Recommendation | Prefer deleting code, reusing existing implementations or narrowing the scope. Identify the real use case that justifies any new mechanism. |

## One round of fixes

- A round consists of one batch of fixes for all findings followed by a follow-up review. Limit that review to the previous findings and the diff for the fixes.
- Follow [Ponytail](../../ponytail.md) when making fixes. If a requested solution is clearly disproportionate to the problem, explain the concern before deciding whether to implement it.
- When evidence disproves a finding, such as a compiler error after following the recommendation, withdraw the finding and record the reason in the report.

## When to stop

Stop as soon as any condition applies and bring the remaining items to the user.

1. The follow-up review finds no new blockers or required fixes.
2. You have completed 3 rounds of fixes. If the user asks you to continue, the limit is 5 rounds.
3. Two rounds have failed to resolve the same root cause. Present options and their costs.
4. The production diff has grown by 30% or more since the previous round, or the change introduces a new dependency or platform-specific code. Explain the real use case requiring it.
5. Two review goals conflict and the user needs to decide.

## Report

```markdown
## Conclusion
<Is it ready to merge? How many items remain and what blocks each one?>

## Scope
<repo · base..head · review goals · maintainer perspective (AI simulation)>

## Findings
| ID | Severity | Location | Issue | Resolution (fixed / withdrawn / deferred / awaiting user decision) |

## Verification
<commands rerun after fixes and their results, with one status per check>
```

Draft PR replies in English in the user's voice and leave sending to the user.

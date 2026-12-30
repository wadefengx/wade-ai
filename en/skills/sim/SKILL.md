---
name: sim
description: Use Self-Improvement Memory (SIM) when a problem or root cause recurs, after costly rework or a missed check, or when recording lessons to avoid repeating mistakes. Use it to measure whether changes to agent rules, skills, tools, CI or the harness helped. Record the prediction and observed results.
---

# SIM · Self-Improvement Memory

SIM groups attempts by recurring problem. For each change, record why you made it, what you predicted before the change, what you observed and the evaluation context. In the next round, decide whether to keep, adjust, replace or withdraw it. Recording just the problem and root cause gives mixed results. Include the changes you tried, predictions and actual outcomes, even for failed attempts. In wade-ai, the harness consists of the rules agents read (`AGENTS.md` and skills). Project rules, tests, CI checks and scripts also serve as a harness. See [references/background.md](references/background.md) for the source, research findings and connection to handoffs.

## When to write a record

- The same root cause appears a second time.
- A mistake leads to costly rework or a missed check, for example when the user points it out or you discover it after pushing.
- You change a rule, tool, CI workflow, test framework or harness, including wade-ai's own rules.
- The same approach produces different results in another project, model or environment.

Keep one-off typos and details specific to this task in the delivery notes. Leave them out of SIM.

## Where to write

- Use the project's existing engineering notes. If there are none, default to `.ai/memory/sim.md`. Follow the project's conventions on committing it to Git.
- Redact reusable lessons and add them to [wade-ai's SIM records](../../memory/sim.md). Omit real names, internal links, customer details and account information.

## Before using an old record

1. Search the index by symptom or root cause, such as “build succeeded but the target artifact went unchecked.”
2. Compare the record's scope and evaluation context with the current project, entry point, tool version and model.
3. Start with an earlier diagnosis when it explains the current failure.
4. Retry a withdrawn approach only when new evidence warrants it.
5. If the contexts differ significantly, treat case-specific conclusions as leads. Follow the record's “Retest in another project” steps before deciding whether to apply them.

## Recording an attempt

1. **Before making the change**, add an attempt subsection to the record. Give the rationale and prediction, including what should be fixed, what should stay the same and what would count as failure. Set a stopping condition such as “If one more try misses the target, roll back and mark this approach abandoned.” Stop when you reach that condition. Start with a status of “Pending.” Save the prediction to the file before running checks so you can make a meaningful comparison.
2. **After verification**, fill in the actual results. State what was fixed, what remains broken, what new issues appeared and what remains unverified. Include evidence.
3. **Decision.** Keep, adjust, replace or withdraw the change, or leave it pending. Retain records for changes that were merged and later withdrawn so the next agent can avoid repeating them.
4. **Transferability.** Choose one category.
   - Reuse directly. The approach works unchanged in another project.
   - Adapt and reuse. The mechanism applies, but parameters or commands need project-specific changes.
   - Extend. Use the approach as a starting point in another project and build on it.
   - Environment-specific. The conclusion applies only to the original platform, version or configuration.
5. **Link back.** Append `〔SIM-xxx〕` to the changed rule so readers can find out why it exists.
6. For older events recorded after the fact, label the subsection “Retrospective” and write “No prediction recorded at the time” for the prediction.

## Template

Use [references/template.md](references/template.md) for new records. If two records share the same root cause, merge them, list the old ID under Aliases and keep an index entry pointing from the old ID to the merged record.

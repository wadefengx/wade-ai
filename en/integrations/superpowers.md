# Choosing engineering practices

Use [Superpowers](https://github.com/obra/superpowers) where the target project's conventions allow it. This repository incorporates individual practices into existing guides. The trial used no global plugin. See [SIM-009](../memory/sim.md#sim-009).

| Situation | What to do |
| --- | --- |
| Requirements are unclear | Find constraints that could change the choice. List the options, costs and recommendation. Once the scope is clear, follow the [plan](../skills/complex/SKILL.md). |
| Investigating a problem or adding behavior | Follow the [debugging guide](../skills/debug/SKILL.md). Observe the failure, implement the change, rerun the check and test nearby paths. |
| Giving or receiving feedback | Turn each comment into a reproducible case and provide evidence using the [review guide](../skills/review/SKILL.md). Confirm permission before sending anything externally. |
| Isolating changes | Inspect `git worktree list`, the directories and uncommitted changes. If isolation is necessary, use a separate branch and working directory, such as a separate clone. Confirm the target version. Remove only temporary working directories you created after checking for changes worth keeping. |
| Finishing a task | Check the [acceptance criteria](../skills/verify/SKILL.md). Treat local commits, pushes, merges and deployments as separate permissions. |

If the project already uses Spec Kit, BMAD or Planning with Files, link directly to its requirements, tasks or investigation files. Keep one source of project state and skip duplicate initialization.

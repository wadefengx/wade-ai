# Delegating to another agent

The relay board carries work across sessions. This guide covers delegating part of the work to a subagent, another harness or a worker such as Orca while the current session is active. [SIM-010](../../../memory/sim.md#sim-010)

**Decide who finishes the work**

- **Hand over.** The other agent takes responsibility through completion. Record the transfer on the board, assign the claim to that agent and wrap up your part without waiting for a result.
- **Report back.** The other agent returns the results to you. You verify and integrate the work and remain accountable to the user. Treat the other agent's conclusions as leads until you check them.

**Give the full brief** because the other agent cannot see your context.

1. State the goal, what to change and what to return, such as a diff, report or command output. Include the original request alongside your summary.
2. Specify which files the agent can edit and whether it can commit or push. Stay within your own permissions.
3. Require a status for each check — passed, failed, skipped, not run or blocked. Identify mock, local and CI results.
4. Specify where to stop and what requires a question before proceeding. Keep the agent within scope.

A failing test can itself be the evidence the task calls for. Check the scope and version before deciding what to do next.

**Parallel work and waiting**

- At most 4 agents may write code in one clone at a time. Give them disjoint file sets and have only one agent commit. For full isolation, use temporary directories or separate clones. Do not create Git worktrees.
- Use the tool's completion notifications and avoid repeated polling. Slow tasks can still be running. Confirm the previous attempt has stopped before reassigning work so two agents cannot edit the same files.
- Retry a failed launch at most 3 times. Then mark it blocked and record the reason.

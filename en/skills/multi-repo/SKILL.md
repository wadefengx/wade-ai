---
name: multi-repo
description: Use this when a shared package, library or SDK is upgraded or published and several consumer repositories must adopt it. Verify the producer first, plan the rollout, replace local links with a clean install of the published version, and verify each consumer and its rollback path. Use complex first to plan a contract change.
---

# Multi-repository upgrades

Keep shared requirements and dependency order in the approved project workspace. Use only synthetic examples in the public tooling repository. [SIM-009](../../memory/sim.md#sim-009)

- Use one change record for the upstream contract, compatibility window, rollback plan and consumer list. Use the existing parent relay board and specify it explicitly with `start --board` when needed. Check the remote, working tree, branch and full SHA for each repository. Prior permissions do not carry across repositories.
- Verify the producer first. Build a local package and exercise the first consumer's actual entry point. Record the package version and digest, lockfile and resolved path. Until publication, report only results for the local artifact.
- Once the published package is available, install it in a clean environment, recheck the source and version, then verify the first consumer before rolling it out further. Work in parallel only when interfaces are stable and file sets are independent. Keep separate evidence of tests, builds, PRs, CI, deployments and retests for each repository. Act within the permissions for this task.
- Run [verify](../../templates/VERIFICATION.md) separately for each repository. Bind each result to that repository's target commit only. Reference the individual results and upstream package digest in the shared record. When the upstream contract or artifact changes, rerun checks for affected consumers. Before rolling back, confirm that older consumers work with the new service. Restore in reverse dependency order and verify again.

See the [example](../../examples/multi-repo-upgrade.md). A separate spec repository can use [Stores](../../integrations/openspec.md). The same sequence works without it.

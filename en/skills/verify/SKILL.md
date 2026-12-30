---
name: verify
description: Use this before claiming a task is done, a bug is fixed or checks passed, and when reporting verification, test or CI results, even if CI status is inaccessible. Choose checks after bug fixes, refactors, upgrades, migrations, package releases or UI changes. Tie each result to the exact version and evidence.
---

# Verification and regression testing

For a complex delivery, you can use the [acceptance checklist](../../templates/VERIFICATION.md) and `wade.py verify` to check the evidence record. The script lives in the repository's `scripts/` directory. See [Choose a workflow](../../README.md#choose-a-workflow). Inspect the actual test coverage and outputs for every item as well. [SIM-009](../../memory/sim.md#sim-009)

## Before editing

1. Write down observable success criteria. For a bug, start with the user's error, test case or CI entry point. When a comparison is possible, capture a baseline with the same inputs and configuration.
2. Read the project scripts, CI workflows and nearby callers. Identify the real entry point, expected outputs and behavior that must stay intact. Start with the smallest effective test set and expand it according to risk.
3. For tests-only changes, leave production code untouched. Compare each assertion and snapshot change with the existing contract. Use the project's coverage tool, scope and metric. Confirm whether the threshold applies to all code or just changed code.
4. Use the port, environment or account specified by the user. Do not start an extra service or switch environments.

## Choose checks by impact

| Change | Check first |
| --- | --- |
| Bug or behavior change | Show that the original reproduction fails before and passes after. Exercise other entry points affected by the same cause. If necessary, temporarily restore the defect in isolation to prove the regression test catches it, then restore the fix. |
| Refactor, upgrade, migration or tests-only change meant to preserve behavior | Compare the same inputs before and after. Check affected screens, interactions, styling, logic branches, unit tests and build outputs. Include screenshots, snapshots, artifact diffs or test results to support visual judgments. |
| API, routing, configuration or data migration | Check the contract with current input, historical data, both flag states, missing input and invalid input. Exercise affected consumers, retry paths and rollback. |
| CLI, CI or build | Run real positive and negative commands. Verify the intended task ran. Check exit codes, diagnostics and artifacts. Even with exit code 0, confirm what actually ran and what it checked. [SIM-001](../../memory/sim.md#sim-001) |
| Shared package or SDK | Try a local link or packaged artifact in a real consumer first. If the package has a release process, wait for an installable version, install it in that same consumer and retest before expanding the rollout. |
| UI | Compare the actual preview with the current design. Check key interactions, content states and affected existing flows. Capture the page before and after an action to demonstrate the effect. Include narrow screens, themes, keyboard navigation and accessibility as applicable. |
| Tests, coverage or CI fixes | Reproduce from the original logs and metric definition. Confirm the tests ran. After verification, inspect snapshot, generated file and configuration changes in the diff. |
| Windows, Linux, containers or CI | Report what actually ran on each platform. If a target is unavailable, name the platforms checked and provide steps to reproduce the original problem 100% of the time on the target and verify the fix there. |

After the core cases, run the relevant lint, type checks, builds, adjacent suites and CI checks. For comparisons, pin the commit, inputs and environment. Investigate timeouts, missing services and existing failures first. Finish independent checks and record commands and conditions for rerunning the rest.

## What the evidence supports

| Claim | Evidence required for this version | Insufficient evidence |
| --- | --- | --- |
| Tests passed | Intended cases actually ran, with scope and results | A previous run or a run with 0 cases |
| Build succeeded | The expected task finished with exit code 0 and the required outputs were inspected | Lint passed or a command exited without doing work |
| Bug fixed | The original reproduction now passes | A plausible code change |
| Subagent or tool completed the work | The diff contains the expected changes and you reran verification | A success report alone |
| Requirements met | Each acceptance criterion was checked | The available tests passed |
| CI passed | The CI page or API shows success for this commit | Local success or an unauthorized CLI that could not fetch status |

## When multiple versions coexist

| What can be confused | How to check |
| --- | --- |
| Local checkout and PR | Fetch the PR head from the specified repository. Check the full SHA and working changes in the target directory. For a full PR review, verify the base and the entire diff. |
| Preview and source code | Identify the listening process, working directory and port. Check a page feature or resource version. Verify ownership again before stopping a service. |
| Local link and published package | Remove the link's effect in the test environment, install cleanly from the lockfile, check the actual resolved version and exercise each consumer's real workflow. |
| Design and screenshots | List the design nodes, attachments and browser coverage you actually checked. Identify gaps if you only have old exports or limited access. Check transitions for flicker. |
| CI, scanning and deployment | Distinguish success, neutral results, skipped jobs and running checks. Inspect the target image and scan findings. After checks pass, verify the deployed version and repeat the user's original action. |
| Baseline failure and new regression | Run both versions under the same conditions and compare diagnostics. Report remaining failures even when there are no new errors. |

Record the revision you tested. Rerun relevant checks when commits, dependencies or the environment change. [SIM-008](../../memory/sim.md#sim-008)

## Common mistakes

- **Empty checks.** A filter can match no tests, a suite can skip every case, or a change list can be empty while the process returns exit code 0. Inspect counts and artifacts. [SIM-001](../../memory/sim.md#sim-001)
- **Simulation artifacts.** Browser emulation can change the device pixel ratio and make a page look oversized. Running an amd64 image under emulation on Apple Silicon is slower and can cause intermittent timeouts. Class name hashes can differ between CI and local builds, causing snapshot mismatches. Check whether the issue also occurs in the real environment before treating it as a product bug. Normalize environment-dependent parts of snapshots in the tests.
- **Incomplete CI checkout.** A shallow clone or missing comparison base can leave a diff empty, cause an error or substitute commit time for content modification time. Compare CI with a local run.
- **Stale processes and caches.** Dev servers, hot reload, build caches and installed packages can serve older code. Confirm the running version before retesting.
- **Inaccessible status.** A CLI may return 401 or 404 when permissions are missing. Mark CI as blocked and check the web UI or ask the user to confirm.

## Reporting results

- Give the revision or working changes, command or case, environment and observed result. Attach relevant CI links, screenshots, artifact paths or log excerpts.
- Give each check one status — **passed**, **failed**, **skipped**, **not run** or **blocked**. Specify the scope of partial runs and label platforms, containers and simulations accurately.
- For an unavailable dependency, state what you need, where to run the check, what input to use and what to expect. Deliver the completed parts and verify the rest once the dependency is available.
- For example, “Local unit tests and the production build passed. The consumer smoke test passed in a container. The separate scan was skipped. Once the new version is deployed, I still need to verify the live flow through both a legacy link and a new link.”

See the [Tags regression example](../../examples/tags-regression.md).

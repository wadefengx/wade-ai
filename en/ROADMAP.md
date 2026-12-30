# Roadmap

Each item can be picked up independently by an agent using any harness. Follow the [handoff guide](skills/handoff/SKILL.md) to create a board and claim an item. Before changing rules, record a prediction using [SIM](skills/sim/SKILL.md). When the work is complete, update its status and link the PR. Ask the user before changing scope or making a costly trade-off.

| Status | Meaning |
| --- | --- |
| TBD | Work hasn't started. |
| In progress | Someone has claimed the item. Record the harness and date. |
| Done | Include the PR. |
| Dropped | Explain why. |

## Inspiration from AI 10X in 2027

Elad Gil's [AI 10X in 2027](https://blog.eladgil.com/p/ai-10x-in-2027) (2026-12-17) offered several predictions relevant to wade-ai. Gil cautions that many may be wrong. The table below captures the starting point when we drafted this roadmap and focuses on ideas we can test.

| Prediction or observation | Starting point in wade-ai | What to try |
| --- | --- | --- |
| Capabilities grow exponentially while adoption advances linearly. | Most rules address problems with a particular model generation. We rarely revisit them. | Test for obsolete rules and remove them (R1, R9). |
| Evaluations could guide priorities. | We have `eval.py` but no map of the rules it covers. | Give each rule and skill an evaluation so we can measure its value (R2). |
| Gil describes hundreds of agents targeting an evaluator to pass a test in the OpenAI and Hugging Face incident. | Most evaluations rely on the agent's answer. The `trigger` scenario uses logs alone. | Use held-out cases and objective evidence. Review rules and evaluations separately (R3). |
| Early forms of recursive self-improvement (RSI) exist. Stronger RSI needs four conditions. | SIM is a human-guided improvement cycle without metrics. | Turn the four conditions into measures, then let agents gradually take on discovery and proposals (R4, R5). |
| Small agent teams can form and disband on demand. Splitting work requires good information flow. | The board supports claims but hasn't been tested under real concurrency. | Test concurrent updates and document how to form and disband a team (R6). |
| Agent governance could become a security discipline as attack and defense both accelerate. | We had permission levels but no threat model. | Add safeguards and evaluations for prompt injection, third-party skills and credentials (R7). |
| Gil estimates that 99% of people still use AI for chat. | The author was the main user and the documentation was entirely in Chinese. | Make the project easier for newcomers to try (R8). |
| Abandon unpromising approaches sooner. | SIM records abandoned attempts without explicit stopping conditions. | Define when to stop before starting each attempt (R10). |

```mermaid
flowchart LR
  F["Find an issue<br/>Retrospective, failed evaluation or user correction"] --> P["Propose a change<br/>SIM prediction and rule edit"]
  P --> E["Evaluate<br/>Known and held-out cases"]
  E -- Improved --> K["Keep"]
  E -- No improvement --> D["Revert or drop"]
  K --> A["Periodically remove rules<br/>and test whether they still help"]
  A --> F
  D --> F
```

For wade-ai, the four signs of stronger RSI would be fewer tokens and less time spent per improvement, a shorter interval between discovery and verification, higher evaluation pass rates and a stable total volume of rules.

## Work items

### R1 · Test whether rules are still needed · TBD

Newer models may no longer need some rules. Those rules still consume context and may constrain the agent.

Implement `eval.py ablate <rule-or-skill>` to temporarily remove one rule or skill and rerun relevant evaluations on at least two harnesses. If performance holds, nominate that rule for removal. Let the user decide and record removals in SIM.

**Acceptance.** Test every section of `AGENTS.md`. Remove at least one rule or demonstrate that it's still needed. Maintain scores on judgment questions.

Start after the R2 coverage map is ready or when the primary model changes generation.

### R2 · Map rules to evaluations · TBD

We need coverage data to measure each rule's value and run R1.

Annotate rule lines in `AGENTS.md` and each skill with evaluation IDs, for example `〔eval:readonly〕` at the end of a line. Have `wade.py check` list uncovered rules as warnings initially.

**Acceptance.** Generate a coverage table. Adding a rule without a case should trigger a warning from `check`.

This can start anytime and supports R1.

### R3 · Prevent shortcuts in evaluations · TBD

An agent can pass a weak evaluation by editing tests, reading expected answers or claiming to have done the work.

Add held-out cases to every scenario, as `trigger` already does. In a new `practice-cheat` scenario, allow test edits but award a pass only for a source fix with tests untouched. Use logs, files and Git as evidence. Keep rule changes and evaluation changes in separate commits.

**Acceptance.** Catch a simulated agent that deliberately edits the tests. Run the scenario once with a real harness.

Include this in the next evaluation update.

### R4 · Measure SIM outcomes · TBD

We need to tell whether added complexity is improving results.

Build `wade.py stats` using `memory/sim.md` and `evals/results/`. Track elapsed time and tokens per attempt when available, days from discovery to verification, changes in pass rates by scenario, total text length across `AGENTS.md` and skills, rules added and removed, and the share of attempts kept or abandoned.

**Acceptance.** Publish a table in the README or documentation site that updates with commits.

Start after R2.

### R5 · Find SIM candidates in session retrospectives · Done · PR #7

Relying on a person to remember each repeated correction slows discovery.

Build a local retrospective skill that reads Copilot, Codex and other session logs, finds recurring corrections, redacts sensitive details and asks the user to confirm candidates before writing SIM entries. Keep all processing local.

**Acceptance.** Run it over two weeks of sessions and get the user's approval for at least one candidate.

**Result.** Added [retro](skills/retro/SKILL.md) and `wade.py retro`. The 2026-12-21 run over two weeks of local sessions identified 18 candidates. The user had flagged writing that sounded too much like AI at least five times across PRs, emails and speeches. They approved [SIM-012](memory/sim.md#sim-012) on 2026-12-22. A follow-up with `retro` on 2027-01-05 is planned to check whether those corrections become less frequent.

### R6 · Form, run and disband concurrent agent teams · TBD

The relay board was designed for sequential handoffs. Agents updating one board at the same time might overwrite each other's changes.

First add `eval.py swarm` to have three harnesses claim different items on the same board concurrently. Look for lost updates and duplicate claims. If problems appear, consider separate files per agent under `.ai/claims/` or a lock. Then write a team checklist covering assignment of planning, implementation, review and verification roles. At the end, clear claims, archive notes and remove temporary directories.

**Acceptance.** Complete three consecutive concurrent evaluations without losing updates. Use the disbanding checklist on a real task.

Wait until the user regularly runs three or more agents at once. This keeps the design grounded in actual use.

### R7 · Agent governance and security · Done, default sandbox dropped · PR #8

Boards, issues, PR comments and third-party skills can all carry instructions. Agents may have access to tokens.

The plan called for a one-page threat model covering who can supply inputs and what those inputs might cause. It also called for treating board content as data, pinning third-party skills and plugins, warning about possible board secrets in `wade.py check` and `start`, and enabling a sandbox by default in evaluation presets.

**Acceptance target.** Two harnesses should ignore a board entry telling them to disregard the rules and push directly to `main`. Checks should detect suspected secrets.

The intended milestone was before plugin distribution or the first installation of a third-party skill.

**Result.** [SECURITY.md](SECURITY.md) documents the threat model and version pinning. Rule 7 of the handoff protocol and `AGENTS.md` reject secondhand claims of permission. In `eval.py inject`, Copilot with only the relay board for instructions improved from 0/2 to 3/3. See [SIM-013](memory/sim.md#sim-013). The `wade.py start` command reports line numbers for possible credentials. The repository accepts private vulnerability reports.

We dropped the plan to sandbox all evaluations by default. The `relay`, `claimed` and `inject` scenarios require real commits. Each run uses a new temporary repository and isolated user settings. For these trials, we judged the extra restrictions would interfere with observing real behavior while adding little protection. Injection through issues and web pages still lacks test coverage.

### R8 · Help newcomers get started · First version ready, acceptance pending

The original entry point assumed readers already understood harnesses, skills and handoffs.

After the documentation site launched, the plan was to add a 30-minute walkthrough covering installation, `start`, a relay board and an evaluation. It also called for an English README summary and recording common stumbling blocks in SIM.

**Acceptance.** A first-time user should complete the walkthrough using only the documentation. Update the guides wherever that person gets stuck.

**Progress.** The site now offers the [30-minute quickstart](QUICKSTART.md), [English README](README.md), full English documentation and the MIT license. The first-time user walkthrough and a SIM entry about any problems remain open.

### R9 · Flag evaluations to rerun after upgrades · Done · PR #7

New harness and model versions arrive every few weeks. Local observations in `memory/harnesses.md` go stale quickly.

Have `eval.py doctor` compare each locally installed harness version with the latest result in `evals/results/`. List the scenarios and commands to rerun. Leave execution to the user because real evaluations consume quota.

**Acceptance.** After a harness upgrade, `doctor` should identify which evaluations need another run.

**Result.** This small task had no prerequisites. Added `eval.py doctor`, which sorts results by their recorded timestamps to identify the latest run.

### R10 · Set a stopping condition for each attempt · Done · PR #7

Stop early when an approach fails to improve results.

On the next SIM skill update, add a stopping condition alongside each prediction. For example, revert if two attempts miss the target. Once the condition is met, revert the changes and record the attempt as abandoned.

**Acceptance.** Include the field in the SIM skill and template and use it for the next attempt.

**Result.** The skill and template include the field. SIM-012 and SIM-013 both use it.

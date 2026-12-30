# Where SIM comes from and how it fits a project

SIM comes from a paper by researchers at Google Cloud AI and Pennsylvania State University ([arXiv 2611.18856](https://arxiv.org/html/2611.18856v1), [Huxiu commentary in Chinese](https://www.huxiu.com/article/4907380.html)). In the paper, an optimizer repeatedly modifies an agent's harness, which includes its context, tools, execution process and acceptance checks. SIM groups attempts by recurring problem and records the rationale, prediction before the change, observed results and evaluation context. In the next round, the optimizer decides whether to keep, adjust, replace or revert each change.

Several findings apply to everyday development.

- Recording only the problems and root causes gave mixed results. Full SIM performed better across all comparison settings. Include the changes attempted, predictions and observed results, even for attempts that failed.
- On coding tasks, SIM performed better in 9 of 10 comparisons. A run without SIM mistakenly attributed an inherited completion check to its own first round, then kept tightening and patching that check.
- Evidence from a specific case carries more weight in similar circumstances. When both the benchmark and model change, give it less weight. Many lessons about the underlying mechanism still transfer directly or with adjustments (Table 8 in the paper).

## One session per round

In the paper, recursive self-improvement (RSI) involves many offline rounds. An optimizer changes the harness, runs benchmarks for a score, then decides what to keep. Everyday development has no fixed benchmark, but the process follows a similar pattern.

| In the paper | In a project |
| --- | --- |
| Harness | The project's `AGENTS.md`, conventions in `.ai/CONTEXT.md`, tests, lint, CI checks and scripts |
| One optimization round | One agent session in a series of handoffs |
| Evaluator and score | Project tests, regression cases, user acceptance checks and corrections |
| Optimizer modifies the harness | An agent changes rules, adds tests or writes scripts after identifying a recurring problem |
| SIM | The project's `.ai/memory/sim.md` |
| Further optimization after switching benchmarks or models | Moving to another project or continuing from Codex in Copilot or OpenCode |

The [relay board](../../handoff/SKILL.md) in `.ai/CONTEXT.md` tracks progress. SIM records why rules and checks changed and how they performed. The next agent reads the board to resume work, then consults SIM when a relevant issue arises. This helps avoid retrying a discarded approach or removing a useful rule whose purpose is unclear.

Everyday development has fewer samples and no automatic scoring, so changing rules every session would be excessive. Wait for one of the [conditions for writing a record](../SKILL.md#when-to-write-a-record), write down the prediction before making a change and add the observed result the next time a similar task occurs.

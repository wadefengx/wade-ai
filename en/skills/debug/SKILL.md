---
name: debug
description: Use this to investigate bugs or unexpected behavior, including flaky failures, problems you cannot reproduce locally, issues only users encounter and bug reports in review comments. Establish a reproduction, compare with a working path, test a falsifiable hypothesis and show the same case failing before the fix and passing after.
---

# Debugging and regression testing

Use this for reproducible bugs, intermittent failures and issues raised during review. Reuse an existing failing case if it catches the defect. For read-only tasks, investigate without changing code or creating records. [SIM-009](../../memory/sim.md#sim-009)

1. Pin down the version, entry point, input, environment and expected result. Save the shortest failing command and key diagnostics. For intermittent issues, record the counts of attempts and failures. A single successful run cannot establish a fix.
2. Find a working path for comparison. Trace the user's entry point to the first boundary where the output diverges from the contract. Record actual values, defaults and how errors propagate along the way. Check whether all consumers share that boundary.
3. Write a falsifiable hypothesis, predict the outcome of changing one variable, then run the experiment. For example, if you suspect a caller converts a missing manifest to an empty array, compare what reaches the validator for a missing manifest and an explicitly empty one. If the values remain distinct, investigate the validator next.
4. First make the regression test fail for the original reason. Rule out fixture, permission and missing-dependency failures. Make the smallest fix and rerun the same command. Then run the working case, neighboring entry points and [repository checks](../verify/SKILL.md). Limit refactoring to what the fix requires.
5. If you cannot reproduce the problem, preserve the evidence and next experiment. If two fixes fail, retrace the call chain and check your assumptions. For long investigations, record what you ruled out in the project's investigation notes or [findings](../../templates/FINDINGS.md). Keep only a link and the next step on the relay board.

For review feedback, first restate the observable failure conditions and check the version, contract and counterexamples. Add a regression test for a confirmed issue. Provide evidence if the claim is false, or identify missing evidence if uncertain. Follow the [review cycle](../review/SKILL.md) to control scope.

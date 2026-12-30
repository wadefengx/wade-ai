# SIM record template

```markdown
| ID | Problem | Status | Related rule |   ← Index at the top of the file, one row per record

## SIM-00N

**<Recurring problem or root cause>**

Scope: <Task, entry point, environment>
Baseline: <Original symptom, comparison version or evidence>
Related rule: <Link>
Aliases: <Old IDs merged into this record, omit if none>

### YYYY-MM-DD · Attempt N · <What changed>

- Rationale:
- Prediction: <What should be fixed, what should stay the same and what would count as failure>
- Stopping condition: <When to roll back or abandon the attempt>
- Evaluation context: <Project, version, environment, case, command and, if relevant, agent and model>
- Results: Fixed … Unresolved … New issues … Unverified …
- Decision: <Keep / adjust / replace / withdraw / pending>
- Transferability: <Reuse directly / adapt and reuse / extend / environment-specific, with a one-sentence reason>
- Retest in another project: <Input to use, checks to run and outcomes to look for>
```

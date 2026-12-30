# Verification records

Obtain the full target SHA from an independent source, such as the PR head. Enter a clean checkout of that commit. If several boards exist, pass `--board PATH`. For uncommitted changes, capture working directory evidence using the [verification guide](../skills/verify/SKILL.md), then rerun the checks after committing. Keep verification files outside the repository or in the board's existing local `.ai/notes/` directory. See [SIM-009](../memory/sim.md#sim-009).

## Write a plan by hand

Build `plan.json` from confirmed requirements. Give each check a unique ID and use a separate entry for each environment.

```json
{
  "TAG-01": {"scenario": "Empty change list succeeds", "environment": "local-cli"},
  "TAG-02": {"scenario": "Old HTML opens after build", "environment": "site"}
}
```

```bash
WADE="$HOME/ai-kb/wade-ai/scripts/wade.py"
python3 "$WADE" verify plan.json observed.json --expect "$TARGET_SHA" --prepare
# Fill in observed.json after checking the actual outputs.
python3 "$WADE" verify plan.json observed.json --expect "$TARGET_SHA"
```

## Import from OpenSpec

Export the active change with `openspec show check-tags --json` or the current spec with `openspec show tag-validation --json`. Exports include local paths. Use an existing private directory outside the repository for `$RUN`. Refresh the export before each check and confirm the source, version and scenario count.

```bash
openspec show check-tags --json > "$RUN/change.json" &&
python3 "$WADE" verify "$RUN/change.json" "$RUN/observed.json" --expect "$TARGET_SHA" --openspec local --prepare
# Collect results, refresh the export and check the same environment.
openspec show check-tags --json > "$RUN/change.json" &&
python3 "$WADE" verify "$RUN/change.json" "$RUN/observed.json" --expect "$TARGET_SHA" --openspec local
```

Each scenario gets one entry with the original requirement and scenario text. Use one target environment per run. Save separate records for other environments. The importer supports current specs and `ADDED` and `MODIFIED` changes in OpenSpec 2.4.1. For removals, renames or mixed environments, write a plan by hand. Include checks for removed behavior. A change covers only the delta, so verify existing contracts separately.

## Record observations

`--prepare` creates a blank file and leaves any existing file untouched. Keep the original keys and `scenario` values. Fill in the actual environment, full SHA, evidence and status. The SHA below illustrates the format.

```json
{
  "TAG-01": {
    "scenario": "Empty change list succeeds",
    "environment": "local-cli",
    "sha": "0123456789abcdef0123456789abcdef01234567",
    "evidence": "python3 -m unittest test_tags.EmptyList, 1 test passed, zero paths returned",
    "status": "passed"
  }
}
```

Valid statuses are `passed`, `failed`, `skipped`, `not-run` and `blocked`. Missing or extra entries, duplicate keys, empty evidence, a changed version or scenario, an environment mismatch or any status other than `passed` produce exit code 1. The example above deliberately omits `TAG-02` and should fail. Invalid arguments return 2. Consistent records return 0.

The verifier checks Git-visible state and record consistency. It never runs commands from the evidence field. It can't detect fabricated results, requirements missing from the plan or ignored build artifacts. Always inspect the original evidence.

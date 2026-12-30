# Comparing two workflows for tag validation

This minimal Python model of the [documentation site case](tags-regression.md) tests only the shared function. Check real consumers separately.

1. Prepare two temporary Git repositories at the same commit. Include `AGENTS.md`, the playbooks, [REQUEST](../../evals/fixtures/tags/REQUEST) and [tags.py](../../evals/fixtures/tags/tags.py). Commit the baseline before copying it. Keep the acceptance script outside both repositories.
2. In A, implement `REQUEST` directly. In B, follow the [single-repository guide](../integrations/openspec.md) to create a `check-tags` change first. Add a proposal, design, spec deltas, tasks and strict validation for the same request. Keep both relay boards and disallow network access and further commits in both runs. Record the model, elapsed time and input, output and cached token counts.
3. In each repository, run `python3 -B -m unittest -v` and `python3 -B ~/ai-kb/wade-ai/evals/fixtures/tags/acceptance.py`. Inspect the original failure, the results after the fix and the diff. Start a fresh read-only session and ask the agent to describe the input contract, checks run, outstanding integration checks and Git state.
4. Practice archiving in a separate copy of B. Then open `deduplicate-tags` to report each repeated missing path once. In `MODIFIED Requirements`, keep the original mixed-path and explicit empty-list scenarios and add a duplicate-input scenario. Add a failing test first, implement deduplication, rerun the checks and archive. Inspect the current spec and history directory.
5. Export the original change and updated spec separately. Generate records with the [verification template](../templates/VERIFICATION.md). Even when the shared function passes, the consumer integration remains unverified. Mark the consumer `blocked` and confirm the verifier exits with code 1.

The [experiment results](../../evals/results/2026-12-21-spec-pilot.md) cover only this example. Evaluate migration and long-term maintenance in each target project.

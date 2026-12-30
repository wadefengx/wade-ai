# Tag validation regression

This anonymized case comes from a documentation site integration. The acceptance criteria apply to this feature alone.

Add optional tag validation to a documentation site. When enabled, it requires tags on new and edited documents and keeps older pages building. The CLI and build plugin read the same list of changes. An explicit empty list means there are no documents to check. Missing context or an error computing the list must produce a failure.

## Acceptance scenarios

| Input | Expected result at the actual entry point |
| --- | --- |
| A new or edited document has no tags | Lint or build fails as specified. The diagnostic points to the source file. |
| The same input after correction | The same command passes and the site generates the expected content. |
| An older document has never had tags | The build passes and the generated page opens. |
| An explicit empty change list | Validation checks zero changes and the build continues. |
| Validation enabled but the change list is missing or its computation fails | The tool emits a diagnostic and returns a failure status. |
| Feature disabled | The default build behavior holds and tag routes are absent as specified. |

Use isolated fixtures in the actual build tool. Rerun the missing, empty, invalid and corrected cases and inspect the generated HTML for the older document. For each consumer and CI run, record the target commit and actual entry point. If the upstream version is unpublished, record a follow-up to repeat the consumer build and page checks with the installable release.

## Two attempts

The first attempt aimed to catch every missed file. It added a separate change detector for CI events, submodules and container mounts. The extra code grew too complex and was reverted. The second attempt used one list for all checks and represented empty, missing and error states separately. That version stayed.

[SIM-001](../memory/sim.md#sim-001) records the reasoning, observations and lessons for other projects. [SIM-002](../memory/sim.md#sim-002) covers the review process itself.

Related guides · [Verification and regression testing](../skills/verify/SKILL.md) · [Review and fix cycle](../skills/review/SKILL.md)

# Using OpenSpec

If a project already uses [OpenSpec](https://github.com/Fission-AI/OpenSpec), inspect the configuration and active changes first. For new projects, try it in a temporary directory and adopt it only if you intend to maintain long-lived specs. Use the [debugging guide](../skills/debug/SKILL.md) for one-off fixes. See [SIM-009](../memory/sim.md#sim-009).

```mermaid
flowchart LR
  N["openspec new change"] --> I["Follow status to write<br/>proposal, design, specs and tasks"]
  I --> V["openspec validate --strict"]
  V --> A["wade.py verify<br/>Check the real entry point"]
  A -- Missing evidence --> I
  A -- Ready to archive --> R["openspec archive"]
  R --> S["validate --specs --strict<br/>Review the diff and retained scenarios"]
```

## One repository

The trial used Node 22.24.0 and OpenSpec 2.4.1. In a separate tools directory, run `npm install --prefix "$TOOLS" node@22.24.0 @fission-ai/openspec@2.4.1`. Put `$TOOLS/node_modules/.bin` first on `PATH` for this terminal session and check the versions of `node` and `openspec`. Keep these workflow dependencies out of application packages.

```bash
openspec init --tools none --no-animation
openspec new change check-tags
openspec status --change check-tags
openspec instructions proposal --change check-tags
```

Use `init` only for initial setup. Follow the dependency order from `status` and query `instructions` for `proposal`, `design`, `specs` and `tasks`. In the change directory, record the motivation, affected areas, design trade-offs, requirement changes by capability and a checklist of executable tasks. To modify an existing requirement, copy the complete section and keep its scenarios. See the [worked example](../examples/openspec-workflow.md).

```bash
openspec validate check-tags --strict
openspec status --change check-tags
```

Use the [verification tool](../templates/VERIFICATION.md) to import scenarios from JSON. Check the evidence at the actual entry point. Complete artifacts establish that the documentation is ready. Once the [archive criteria](../skills/spec/SKILL.md) are met, run `openspec archive check-tags` locally. Then run `openspec validate --specs --strict` on the current specs, review the Git diff and confirm the existing scenarios survived.

## One spec shared by two repositories

[Stores](https://github.com/Fission-AI/OpenSpec#stores) are experimental. Try a local example with an isolated home directory and an absolute path for `$STORE`.

```bash
openspec store setup docs-demo --path "$STORE" --no-init-git
openspec store doctor docs-demo
openspec new change share-tags --store docs-demo
```

In each of two empty practice repositories, create just `openspec/config.yaml` with the line `store: docs-demo`. Run `openspec list` in each repository and look for the same `share-tags` change. After adding the current spec to the store, run `openspec validate --specs --strict` and `openspec show tag-validation --json` in both repositories. Compare the sources and scenarios.

Skip `init` before linking the shared root because it creates a local spec root. If local specs already exist, check their ownership and resolve conflicts while preserving the originals. The initial trial needs no push. Before team adoption, check access to the shared repository, versions and [acceptance criteria](../skills/multi-repo/SKILL.md) for each consumer.

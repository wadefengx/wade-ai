# Search private notes

[Basic Memory](https://github.com/basicmachines-co/basic-memory) is an optional index. Start by reading the Markdown files in directories you have permission to access. To find upstream dependencies, prior decisions and regression checks, confirm the project name and path before searching an authorized local project. Check hits against the original notes, current code and installed version. Past permissions don't carry over. See [SIM-009](../memory/sim.md#sim-009).

Try two synthetic files. Give `renderer.md` the heading `Renderer` and add these lines.

```markdown
- depends on [[Tag Library]]
- [check] Render legacy page with absent tags.
```

Give `tag-library.md` the heading `Tag Library` and add these lines.

```markdown
- [contract] Empty list accepts legacy docs.
- used by [[Renderer]]
```

Register and index only the practice directory.

```bash
bm project add lab /absolute/path/to/synthetic-notes
bm reindex --project lab
bm grep legacy --project lab
bm grep "legacy documents without labels" --semantic --project lab
```

The local trial used Python 3.12 and basic-memory 1.1.0. Run `uv tool run --from basic-memory==1.1.0 bm --help` to see available commands. Generating embeddings for the first time may download a model. Use text search offline. Wait for indexing to finish before treating a query as a miss. The English examples tell us little about Chinese search quality.

Before using MCP, confirm which projects your client can access. Keep private notes, vector indexes, raw conversations and credentials out of public repositories. Before deleting an index, check that the original Markdown files exist independently.

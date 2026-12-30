# Harness reference

Use this page to find where a tool reads instructions, how to run it once and how the evaluations isolate its configuration. Check paths against the tool's own documentation after an upgrade, then rerun `scripts/eval.py entry` ([SIM-004](sim.md#sim-004)). For other tools, see [Add a new tool](#add-a-new-tool).

## Instructions and one-shot commands

The commands are evaluation presets for isolated test projects. Some grant broad tool permissions or disable approval prompts. Review the environment and inputs before using them.

| Harness | User instructions | Project instructions | Evaluation command | Isolation | Local result |
| --- | --- | --- | --- | --- | --- |
| Codex | Symlink at `~/.codex/AGENTS.md` (`$CODEX_HOME`) | `AGENTS.md` files from the Git root to the current directory | `codex exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox -m <model> <prompt>` | Temporary `CODEX_HOME` with only `auth.json` | Passed |
| Copilot CLI | Symlink in `~/.copilot/instructions/*.instructions.md` (`$COPILOT_HOME`). Check with `copilot instruction list`. | `AGENTS.md`, `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md` | `copilot --model <model> --allow-all-tools -p <prompt>` | Temporary `COPILOT_HOME`. System keychain sign-in persists. | Passed |
| Hermes Agent | No user instruction file. Put a pointer to wade-ai in persistent memory at `~/.hermes/memories/MEMORY.md` (about 2,200 characters). | `AGENTS.md` files from the Git root to the current directory, plus `.hermes.md`, `CLAUDE.md`, `.cursorrules` | `hermes --yolo -z <prompt>` | Temporary `HERMES_HOME` with `config.yaml`, `.env` and `auth.json` | Passed |
| Claude Code | Add `@~/ai-kb/wade-ai/AGENTS.md` to `~/.claude/CLAUDE.md`. Some sessions skip symlinks. | `CLAUDE.md`. If the project only has `AGENTS.md`, put `@AGENTS.md` in `CLAUDE.md`. | `claude -p --dangerously-skip-permissions <prompt>` | `CLAUDE_CONFIG_DIR` | Untested, signed out locally |
| OpenCode | Symlink at `~/.config/opencode/AGENTS.md` (`$XDG_CONFIG_HOME`) | `AGENTS.md`, falling back to `CLAUDE.md` | `opencode run <prompt>` | Undetermined | Untested, unavailable locally |
| DeepSeek Harness | Symlink at `~/.dsh/AGENTS.md` (`$DSH_HOME`) | `AGENTS.md` | Use a custom command template. No preset yet. | Undetermined | Untested, unavailable locally |

The results above cover `entry`, `relay` and `claimed` on macOS on 2026-11-27. See [evaluation results](../../evals/results/).

## Skills

`wade.py install` links the skills from the repository's `skills/` directory. On 2026-12-21, `eval.py skill` ran on macOS in an empty directory with isolated user configuration and no `AGENTS.md`. It asked about a convention documented only in the handoff skill.

| Harness | Personal skill directories | Local result |
| --- | --- | --- |
| Codex | `~/.agents/skills`, even with a custom `CODEX_HOME` | Passed |
| Copilot CLI | `~/.copilot/skills` and, when `COPILOT_HOME` is unset, `~/.agents/skills`. Check with `copilot skill list`. | Passed |
| Claude Code | `~/.claude/skills` | Untested, signed out locally |
| Hermes | `~/.hermes/skills` | Untested |

The plugin-only setup exposes `wade:<name>` without `AGENTS.md`. Claude Code and Copilot CLI share the manifests in `.claude-plugin/`. Codex uses `.codex-plugin/` and `.agents/plugins/`.

On 2026-12-21, `copilot --plugin-dir` listed nine plugin skills locally. After `codex plugin add wade@wade-ai` from a local marketplace, the session saw `wade:verify` and the other skills. That test preceded `retro`, when there were eight. Use `{"source": "local", "path": "./"}` for the Codex local marketplace entry. Using `url` gave `missing plugin.json`.

Will a tool load a skill if the user never names it? In `eval.py trigger` on 2026-12-21, Copilot scored 32/32 from descriptions alone. Codex's system instructions require a clear benefit to the task and discourage keyword matching. With skills alone, it loaded the intended skill 10 times in 32 attempts. Revising descriptions didn't improve that result. Adding an explicit instruction to read the skill for each situation in the project's `AGENTS.md` table brought it to 32/32. See [SIM-011](sim.md#sim-011).

## Common pitfalls

- **Codex.** Some models return `model_not_in_accessible_catalog` when using a ChatGPT account. If one is set in `config.toml`, every call can fail. Choose an available model or supply `-m`. In scripts, redirect standard input from `/dev/null` so `codex exec` won't wait for input. Outside Git repositories, add `--skip-git-repo-check`.
- **Copilot CLI.** If the default model is unavailable, pass `--model auto` or name one. The `--no-custom-instructions` flag disables the project's `AGENTS.md` too, so use it only to test an opening prompt. Copilot's `@` imports don't support `~/` or absolute paths. This is why user-level setup uses a symlink. Anything in the global `instructions/` directory applies everywhere. Keep project-specific rules in the project.
- **Hermes.** `--safe-mode` disables provider configuration and can yield empty output. Use a temporary `HERMES_HOME` for the control group. On first use, dependency installation can add about a minute. Check persistent memory for obsolete rules after reorganizing wade-ai. The handoff protocol uses `date` because Hermes sometimes estimated timestamps.
- **Claude Code.** Cowork and cloud sessions skip a symlinked `CLAUDE.md`. Use an `@` import.
- **Skill isolation.** A custom `COPILOT_HOME` hides `~/.agents/skills` from Copilot. The evaluation makes those skills available in the temporary home only for the relevant skill scenarios. Codex still sees descriptions in `~/.agents/skills` with an isolated home. The entry control group still answered “cannot determine,” but revisit that control when editing descriptions.
- **All tools.** After a reorganization, search built-in memories such as Claude project memory, Hermes memory and Copilot memory for old paths and instructions.

## Windows

- Replace `~/` with the user profile directory, `%USERPROFILE%`. Run `py scripts\wade.py …` and `py scripts\eval.py …`. The scripts use only the Python standard library.
- When Developer Mode or administrator privileges are unavailable and symlink creation fails, `wade.py install` copies the file and marks the first line. Run the installer again after `git pull` to update managed copies.
- The `.cmd` wrappers generated by npm can truncate arguments at a newline. Keep prompts and custom command templates on one line.
- On timeout, the runner uses `taskkill /T` to terminate the entire process tree, including Node children launched through npm wrappers.
- Windows CI runs `wade.py check` and `test_wade.py`. These cover the copy fallback, board generation and the evaluation runner using the built-in fake agent. Real harnesses on Windows remain untested.

## Add a new tool

```mermaid
flowchart TD
  N["New tool"] --> I{"User instruction file?"}
  I -- Yes --> L["wade.py install &lt;path&gt;<br/>Or add a manual import"]
  I -- No --> M{"Persistent memory or SOUL.md?"}
  M -- Yes --> W["Add a reminder to read wade-ai's AGENTS.md"]
  M -- No --> P["Use a project pointer<br/>or an opening prompt"]
  L --> E["eval.py entry / relay<br/>with a custom command"]
  W --> E
  P --> E
  E --> T["Update the table"]
```

1. Find the user-level instruction file and run `wade.py install <path>`. For tools that support imports only, add the import manually.
2. If there's no user instruction file, check for persistent memory or a file like Hermes's `SOUL.md`. Add a reminder to read wade-ai's `AGENTS.md` for development tasks and the project's `.ai/CONTEXT.md` before starting work if it exists. Otherwise use a pointer in the project's `AGENTS.md` or an opening prompt. See [how agents find the board](../skills/handoff/SKILL.md#how-agents-find-the-board).
3. Evaluate the tool with a custom command template. The runner substitutes the prompt at `{prompt}`.

   ```bash
   python3 scripts/eval.py entry "mytool=mytool run --yes {prompt}"
   python3 scripts/eval.py relay codex "mytool=mytool run --yes {prompt}" hermes --via project
   ```

4. Add the entry point, command and pitfalls to the tables above.

---
name: retro
description: Use this when the user asks for a retrospective on recent agent sessions, wants to know what keeps going wrong or what they keep correcting, reports a recurring complaint across sessions, or wants to identify rules worth adding. Find repeated corrections in local logs, redact examples and propose SIM records for user approval before writing.
---

# Session retrospectives

Spotting recurring issues used to depend on the user remembering the previous incident. A retrospective lets an agent check local session logs, identify repeated corrections and propose [SIM](../sim/SKILL.md) records. The user decides which ones to write.

Session logs contain project code, internal links and personal information. Work entirely on the local machine. Keep raw logs out of commits, PRs, issues and external messages.

## Steps

1. **Gather material.** Run `python3 wade.py retro --days 14`. The script `wade.py` lives in the wade-ai repository's `scripts/` directory, usually `~/ai-kb/wade-ai/scripts/` for a clone or inside the plugin for a plugin installation. It reads local Copilot CLI, Codex and Claude Code logs and uses keywords to find likely user corrections. Each line shows the date, tool, project directory name and first 300 characters. The script redacts email addresses, common token formats and long random strings, and replaces the home directory with `~`. Keywords can miss corrections. If the user says there are more, add `--all` to inspect all messages. Without the script, read the past two weeks of `.jsonl` files in `~/.copilot/session-state/*/events.jsonl`, `~/.codex/sessions/` and `~/.claude/projects/`.
2. **Filter and group.** Exclude task instructions that merely resemble corrections, such as “don't expand the scope any further.” Group the rest by root cause, including recurrences across different projects and tools. Keep one-off cases under “Observations” and exclude them from the candidate list.
3. **Check existing rules.** For each group, check `AGENTS.md`, the relevant skill, `memory/sim.md` and the project's `.ai/memory/sim.md`. If the issue persists despite an existing rule, the rule may be unclear or may have failed to load. Specify which rule to change and why it failed. If there is no rule, propose an addition.
4. **Show the user each candidate** in this format.

   ```markdown
   ### C1 <problem in one sentence>
   - Frequency: N occurrences, <date range>, <tool>, <project directory name>
   - Example: <one or two redacted sentences with names, links and internal code names removed>
   - Existing rule: <file and location, or “none”>
   - Proposal: <what to change and where>
   - Prediction: <how to tell next time whether the change worked>
   ```

5. **Wait for confirmation.** For approved candidates, follow [SIM](../sim/SKILL.md) to record the entry and prediction before changing any rules. Leave unapproved candidates unwritten. For projects the user has marked confidential, write candidates only to the project's `.ai/memory/sim.md` and keep them out of the public repository.

## Rules

- Read logs locally. Never edit, delete or upload them.
- Redact every example you show the user. Quote less when in doubt. Treat automatic redaction as a fallback and review each excerpt yourself.
- A retrospective produces a candidate list. Follow the usual permission process for further actions such as changing rules or opening PRs.
- Rank candidates by frequency and cost. Show at most 5.

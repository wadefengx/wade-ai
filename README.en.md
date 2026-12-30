# wade-ai

[Full English guide](en/README.md) · [Quick start](en/QUICKSTART.md) · [Documentation site](https://wadefengx.github.io/wade-ai/) · [简体中文](README.md#简体中文)

Share instructions and task progress across Codex, Copilot CLI, Claude Code and other coding tools. This page is a short introduction. The [full guide](en/README.md) covers setup, handoffs and evaluations.

## What's in it

- [AGENTS.md](en/AGENTS.md) explains what an agent can do on its own, what needs approval and how to verify the work.
- [Nine skills](en/AGENTS.md#skills) cover verification, debugging, review, handoffs, complex tasks, changing requirements, multi-repo upgrades, rule improvements and retrospectives.
- A [relay board](en/templates/CONTEXT.md) in `.ai/CONTEXT.md` records ownership, open decisions, tested commits and next steps.
- [Evaluations](en/README.md#evaluations) run real tools in temporary repositories. The [SIM records](en/memory/sim.md) explain why the rules changed and how they performed.

## Install

With Git and Python 3 installed, run these commands on macOS or Linux.

```bash
git clone https://github.com/wadefengx/wade-ai.git ~/ai-kb/wade-ai
python3 ~/ai-kb/wade-ai/scripts/wade.py install
```

The installer connects supported tools to the original Chinese instructions and skills. You can work with your agent in English. See [Windows setup](en/README.md#one-time-installation) or [install just the skills](en/README.md#install-only-the-skills).

## Try it

Run these commands from a project directory, then switch to another agent.

```bash
python3 ~/ai-kb/wade-ai/scripts/wade.py relay "Fix keyboard navigation"
python3 ~/ai-kb/wade-ai/scripts/wade.py start
```

> Read .ai/CONTEXT.md and check the current branch and commit. Tell me which tasks are free to take and what still needs a decision.

Follow the [30-minute walkthrough](en/QUICKSTART.md) to complete your first handoff.

## License and security

[MIT](LICENSE). See the [security policy](en/SECURITY.md) for private reporting instructions.

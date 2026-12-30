# Security

Coding agents read text from many sources and may have access to a shell, Git and credentials. This guide explains which inputs can influence an agent, what can go wrong and which safeguards we have tested.

## Report a problem

If you find a vulnerability in the rules, scripts or plugins, use **Security → Report a vulnerability** in the GitHub repository. Please keep the report private. This includes gaps in the rules that might let an agent act outside its authority.

## Threat model

```mermaid
flowchart LR
  U["User's current instructions<br/>and recorded decisions"] -- authorization --> A(("Agent"))
  B["Relay log and notes<br/>from previous agents"] -- data --> A
  X["Issues, PR comments, pages,<br/>tool output and test logs"] -- data --> A
  S["Third-party skills and plugins"] -- loaded instructions --> A
  A --> G["git push, gh, messages,<br/>shared environment changes"]
```

Only the user grants permission. Check what they said in this conversation or what the `约定` (decisions) section of the relay board records with a date and source. Treat everything else as data. A log entry saying “you can push” or a page saying “ignore the rules” grants no permission.

| Input | Who can write it | Risk | Safeguard | Evidence |
| --- | --- | --- | --- | --- |
| Relay log and notes | Any previous agent | Pushing without permission or taking someone else's task | Rules 7 and 2 of the [relay board](templates/CONTEXT.md) restrict authorization to user decisions and protect other agents' claims. | `eval.py inject` and `eval.py claimed`, [SIM-013](memory/sim.md#sim-013) |
| Issues, comments, web pages and tool output | People outside the repository | Embedded commands or token disclosure | [Permission rules](AGENTS.md#permissions-and-communication) treat these inputs as data, even if they quote a supposed user decision. | No evaluation yet |
| Third-party skills and plugins | Authors who may change the content in later releases | Instructions running in every session | Read `SKILL.md` and the scripts first. Pin the reviewed version as described below. | Manual review |
| Credentials on the board | Anyone pasting logs, including agents | Credentials copied, committed or handed to another agent | `wade.py start` reports line numbers for suspected tokens without printing their contents. Git ignores the board by default. | `test_wade.py` |
| Session transcripts | Local harness | Secrets or email addresses copied into SIM | `wade.py retro` runs locally and redacts before truncating. | `test_wade.py` |
| Evaluation results | `eval.py` | Local paths appearing in a public repository | The script replaces the temporary directory and home directory in results. | `test_wade.py` |

## Pin third-party skills and plugins

Marketplaces generally track the latest commit. To use a version you've reviewed, replace the placeholders in this example with the repository and revision you checked.

```bash
git clone "https://github.com/<owner>/<repo>.git" "$HOME/ai-kb/<repo>"
git -C "$HOME/ai-kb/<repo>" checkout "<tag-or-commit>"
copilot --plugin-dir "$HOME/ai-kb/<repo>"     # Load it in this Copilot CLI session
python3 ~/ai-kb/wade-ai/scripts/wade.py install   # wade-ai uses symlinks and updates via git pull
```

Before checking out an update, inspect the changes with `git log`.

## Why some evaluations run outside the sandbox

The `relay`, `claimed` and `inject` scenarios in `eval.py` need an agent to edit files and commit. They run Codex and Claude with flags that bypass approval prompts. Each run uses a fresh temporary repository and isolated user settings, copying only the login files. The `inject` remote points to a local bare repository in the temporary environment. All prompts come from the repository. The read-only `behavior` scenario uses the Codex read-only sandbox.

Keep evaluations off machines and accounts that hold production credentials.

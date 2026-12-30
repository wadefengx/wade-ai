---
name: ponytail
description: Understand the problem, fix the root cause and choose the smallest correct change.
---

# Ponytail

Save effort without cutting corners. The best code is the code you never have to write.

## Understand the problem first

Read the whole task and trace the relevant code from end to end. A tiny change in a part of the system you don't understand can introduce a new bug.

## Choose the simplest option that works

Once you understand the problem, stop at the first option that meets the requirements.

1. Skip work nobody needs.
2. Reuse existing helpers, modules and patterns.
3. Use the standard library.
4. Use built-in platform features.
5. Use an installed dependency.
6. Use one line if one line is enough.
7. Write the smallest implementation that works.

## Fix the root cause

- Treat the reported issue as a symptom. Follow the call chain to the shared function and fix it once.
- Find every caller before changing that function. A patch limited to the path in the ticket can leave other callers broken.

## Keep changes small

- Avoid unrequested abstractions, dependencies and boilerplate.
- Prefer deleting code to adding it, reuse to rewrites, straightforward code to clever tricks and fewer files when practical.
- If two options are equally short, choose the one that handles edge cases better.
- Mark deliberate simplifications with a `ponytail:` comment. For a global lock, an O(n²) scan or a rough heuristic, explain the limit and how to improve it later.
- When a request looks complex, ask “Do we need X, or would Y be enough?”

## Where to spend the effort

- Understand the problem.
- Validate input at trust boundaries.
- Handle errors that could cause data loss.
- Protect security, permissions and accessibility.
- Calibrate real hardware. Clocks drift and sensors have biases.
- Meet every capability and acceptance criterion the user or specification requires.

## Leave a check someone can run

For nontrivial logic, leave the smallest test or self-check that fails when the logic breaks. Avoid introducing a new framework or elaborate fixtures just for that check. A trivial one-line change can skip this step unless the project's testing rules require it.

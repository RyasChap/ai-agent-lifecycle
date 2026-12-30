---
description: "Tidy branches, commits, version numbers and the change list"
argument-hint: "optional: what you want, such as a release"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/SKILL.md` if you haven't in this session. Its guides and scripts sit
beside it, in `references/` and `scripts/`.

Run `lifecycle used git` and fit what you suggest to what it says.
Do what the user asked with `references/git.md`, and follow the project's own habits first. Nothing asked? Look at the open branches, what isn't committed and what changed since
the last version, then suggest one step. Ask before you push, tag, delete or change history.

The user said: $ARGUMENTS

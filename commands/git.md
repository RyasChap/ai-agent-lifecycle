---
description: "Tidy branches, commits, version numbers and the change list"
argument-hint: "optional: what you want, such as a release"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts
it names are in that skill's `references/` and `scripts/`.

Run `lifecycle used git` along with your first other command. If it prints something, fit what you suggest to that.
Do what the user asked with `references/git.md`, and follow the project's own habits first. Nothing asked? Look at the open branches, what isn't committed and what changed since
the last version, then suggest one step. Ask before you push, tag, delete or change history.

The user said: $ARGUMENTS

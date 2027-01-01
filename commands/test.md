---
description: "Write the tests that are missing, and try it like a person would"
argument-hint: "what to test"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts
it names are in that skill's `references/` and `scripts/`.

Run `lifecycle used test` along with your first other command. If it prints something, fit what you suggest to that.
Test what the user named, or what changed last, with `references/testing.md`. Find out how this project runs its tests before you write one. Find what nothing tests, and the tests there that can't fail, starting with
what would hurt most. For a new behaviour, see the test fail first. Use it yourself too. If a test finds a bug, report it, and fix it only if they ask.

The user said: $ARGUMENTS

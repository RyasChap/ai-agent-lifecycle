---
description: "Write the tests that are missing, and try it like a person would"
argument-hint: "what to test"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md` and the guides you need below, and run `lifecycle used test`, in one go.
Test what the user named, or what changed last, with `references/testing.md`. Find out how this project runs its tests before you write one. Find what nothing tests by breaking it in a copy, and the tests there that can't fail, starting with
what would hurt most. For a new behaviour, see the test fail first. Use it yourself too. If a test finds a bug, report it, and fix it only if they ask.

The user said: $ARGUMENTS

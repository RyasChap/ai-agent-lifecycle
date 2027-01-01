---
description: "Put a question to a senior product manager, developer, go-to-market lead and support lead"
argument-hint: "the question"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md` and the guides you need below, and run `lifecycle used committee`, in one go.
Call the **committee** on the user's question, with `references/committee.md`. Show where they disagree, then one
recommendation. If there's no question, use the biggest open choice in the current work and say which one you picked.

The user said: $ARGUMENTS

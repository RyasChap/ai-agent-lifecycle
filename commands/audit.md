---
description: "Check the whole project for bugs, leaks and code to delete, worst first"
argument-hint: "optional: what worries you most"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md` and the guides you need below, and run `lifecycle used audit`, in one go.
**Check the whole project**, with `references/audit.md`. Read only. Give one list, worst first, say how sure you are of each, and what you
didn't look at. Fix nothing until the user picks. Then turn their picks into tasks, or into a prompt for another agent.

The user said: $ARGUMENTS

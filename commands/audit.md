---
description: "Check the whole project for bugs, leaks and code to delete, worst first"
argument-hint: "optional: what worries you most"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts
it names are in that skill's `references/` and `scripts/`.

Run `lifecycle used audit` along with your first other command. If it prints something, fit what you suggest to that.
**Check the whole project**, with `references/audit.md`. Read only. Give one list, worst first, say how sure you are of each, and what you
didn't look at. Fix nothing until the user picks. Then turn their picks into tasks, or into a prompt for another agent.

The user said: $ARGUMENTS

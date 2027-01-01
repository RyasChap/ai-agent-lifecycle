---
description: "Security review of the whole project, not just one change"
argument-hint: "optional: what worries you most"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts
it names are in that skill's `references/` and `scripts/`.

Run `lifecycle used security` along with your first other command. If it prints something, fit what you suggest to that.
Do a **security review of the whole project**, with `references/security-project.md`. Change nothing in the project. Before you
attack a copy with `references/attack.md`, say what you will try and wait for a yes. Report the findings, worst
first, and say what you didn't look at. Fix nothing until the user picks.

The user said: $ARGUMENTS

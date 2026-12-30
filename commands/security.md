---
description: "Security review of the whole project, not just one change"
argument-hint: "optional: what worries you most"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/SKILL.md` if you haven't in this session. Its guides and scripts sit
beside it, in `references/` and `scripts/`.

Run `lifecycle used security` and fit what you suggest to what it says.
Do a **security review of the whole project**, with `references/security-project.md`. Change nothing in the project. Before you
attack a copy with `references/attack.md`, say what you will try and wait for a yes. Report the findings, worst
first, and say what you didn't look at. Fix nothing until the user picks.

The user said: $ARGUMENTS

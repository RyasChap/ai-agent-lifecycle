---
description: "Security review of the whole project, not just one change"
argument-hint: "optional: what worries you most"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md` and the guides you need below, and run `lifecycle used security`, in one go.
Do a **security review of the whole project**, with `references/security-project.md`. Change nothing in the project. First read every handler to the end, with its eight questions. Then attack a copy with
`references/attack.md`: say what you will try and wait for a yes. In the same question, offer two more fresh readers. No yes? Finish the reading and report that. Give every finding, worst
first, and say what you didn't look at. Never call an area fine. Fix nothing until the user picks.

The user said: $ARGUMENTS

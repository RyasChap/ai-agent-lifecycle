---
description: "Plan the time: what fits in a sprint, when everything should be done, and how fast it's going"
argument-hint: "optional: how many days or points, or 'roadmap'"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/SKILL.md` if you haven't in this session. Its guides and scripts sit
beside it, in `references/` and `scripts/`.

Run `lifecycle used sprint` and fit what you suggest to what it says.
Read Sprints and The roadmap in `references/board.md`, and `references/stories.md` if pieces have no points or are too big. A sprint is going? Run `lifecycle sprint` and say what it means in three lines. None?
Agree on days and capacity, start it, and show what's in and what isn't.
Then say about when the whole plan is done, and whether that's a guess. They only want the dates? `lifecycle sprint --roadmap`, with no sprint.

The user said: $ARGUMENTS

---
description: "Plan the time: what fits in a sprint, when everything should be done, and how fast it's going"
argument-hint: "optional: how many days or points, or 'roadmap'"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts
it names are in that skill's `references/` and `scripts/`.

Run `lifecycle used sprint` along with your first other command. If it prints something, fit what you suggest to that.
Read Sprints and The roadmap in `references/board.md`, and `references/stories.md` if pieces have no points or are too big. A sprint is going? Run `lifecycle sprint` and say what it means in three lines. None?
Agree on days and capacity. The plan's order is what goes first, so check that nothing comes before what it needs. Start it, and show what's in and what isn't.
Then say about when the whole plan is done, and whether that's a guess. They only want the dates? `lifecycle sprint --roadmap`, with no sprint.

The user said: $ARGUMENTS

---
description: "Track the work: clear work items with story points, as a task list, a board or a roadmap, and in sprints if you want them"
argument-hint: "optional: where to track it, how many days or points, or 'roadmap'"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md` and the guides you need below, and run `lifecycle used sprint`, in one go.
Do the part they asked for. They didn't say? Start with the work items, then ask once where they want to follow them. Sprints are for those who want them.

- **Work items:** each piece of the plan gets a title, a description for its kind (feature, bug or chore), what "done" means, and points: `references/stories.md`. No spec or plan yet? Make them with the user first.
- **A task list** is the plan itself. It needs nothing else.
- **A board:** `references/board.md`. They plan in Jira, Linear, Asana or ClickUp? That one's guide too: `references/jira.md`, `references/linear.md`, `references/asana.md` or `references/clickup.md`.
  None yet: say what will be made and where, and wait for a yes. One already: bring it up to date, then say what's being built, what's waiting for them, and which cards aren't in the plan.
- **A roadmap:** `lifecycle sprint --roadmap`. Say about when the whole plan is done, and whether that's a guess: `references/sprints.md`.
- **Sprints:** the same guide. One is going? Run `lifecycle sprint` and say what it means in three lines. None? Agree on days and capacity. The plan's order is what goes first, so check that nothing comes before what it needs. Start it,
  and show what's in and what isn't.

The user said: $ARGUMENTS

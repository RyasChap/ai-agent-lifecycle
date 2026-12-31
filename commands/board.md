---
description: "Put the plan on a GitHub sprint board, or in Jira, Linear, Asana or Azure DevOps, and keep the cards up to date"
argument-hint: "optional: a board you already have, or a piece that changed type"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/SKILL.md` if you haven't in this session. Its guides and scripts sit
beside it, in `references/` and `scripts/`.

Run `lifecycle used board` and fit what you suggest to what it says.
Read `references/board.md`. A piece turned out to be another type, such as a bug that's really a feature? `lifecycle board --change`, with the reason, then rewrite its lines. They want forms for features and bugs? `lifecycle board --forms`. They plan in Jira, Linear, Asana or Azure DevOps? `references/jira.md`, `references/linear.md`, `references/asana.md`, `references/azure-devops.md`. No board yet: check that there's a spec and a plan, and make them with the user first if not. Then say what will be made
and where, and wait for a yes. A board already: bring it up to date, then say what's being built, what's waiting for them, and which cards aren't in the plan.

The user said: $ARGUMENTS

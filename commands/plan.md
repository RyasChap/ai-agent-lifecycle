---
description: "Split what you want into small pieces, with stories and points"
argument-hint: "optional: what to plan, or where the spec is"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts
it names are in that skill's `references/` and `scripts/`.

Run `lifecycle used plan` along with your first other command. If it prints something, fit what you suggest to that.
Write the plan with `references/stories.md`: small pieces someone could try, in the order they depend on each other, riskiest first. No spec? Take what the user said, list
what you assumed, and ask only what would change the plan. Never replace a plan that still has open pieces: add to it, or ask. Show it and wait for a yes. Write no code.
Next is `/lifecycle:code`.

The user said: $ARGUMENTS

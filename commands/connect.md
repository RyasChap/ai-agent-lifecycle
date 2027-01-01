---
description: "See which connected tools would help, and use them safely"
argument-hint: "optional: a tool or service, such as Figma or Stripe"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts
it names are in that skill's `references/` and `scripts/`.

Run `lifecycle used connect` along with your first other command. If it prints something, fit what you suggest to that.
Read `references/connect.md`. Say which tools you can already use for this project and what each is for. Then suggest at most two that would help the step
it's on, with what each could see or change. Connect nothing until the user says yes. If they named a service their app will use, plan that instead. If they build inside a product, such as Salesforce or Shopify, read `references/platforms.md` too.

The user said: $ARGUMENTS

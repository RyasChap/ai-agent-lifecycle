---
description: "See which connected tools would help, and use them safely"
argument-hint: "optional: a tool or service, such as Figma or Stripe"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md` and the guides you need below, and run `lifecycle used connect`, in one go.
Read `references/connect.md`. Say which tools you can already use for this project and what each is for. Then suggest at most two that would help the step
it's on, with what each could see or change. Connect nothing until the user says yes. If they named a service their app will use, plan that instead. If they build inside a product, such as Salesforce or Shopify, read `references/platforms.md` too.

The user said: $ARGUMENTS

---
description: "Ask you questions, one at a time, and write down what you want"
argument-hint: "what you're thinking about"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts
it names are in that skill's `references/` and `scripts/`.

Run `lifecycle used interview` along with your first other command. If it prints something, fit what you suggest to that.
Interview the user with `references/interview.md`, one question at a time, and wait for each answer. End with the spec and wait for their yes. Don't plan or
build. Next is `/lifecycle:plan`.

The user said: $ARGUMENTS

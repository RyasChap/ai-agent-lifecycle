---
description: "Agree what 'good enough' means here, and have it checked"
argument-hint: "optional: what matters most to you"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts
it names are in that skill's `references/` and `scripts/`.

Run `lifecycle used standards` along with your first other command. If it prints something, fit what you suggest to that.
Set it up with `references/standards.md`: look first, four questions at most, then `STANDARDS.md` and the checks behind it. No type check or linter yet, or they want a rule for a mistake that keeps coming back? `references/guardrails.md`. Is there a file already? Read it, run `lifecycle standards --all` and report. Never
lower a number unless the user asks for that.

The user said: $ARGUMENTS

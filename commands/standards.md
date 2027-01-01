---
description: "Agree what 'good enough' means here, and have it checked"
argument-hint: "optional: what matters most to you"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md` and the guides you need below, and run `lifecycle used standards`, in one go.
One mistake that keeps coming back? `references/guardrails.md` alone: that rule, seen failing once, and no questions. Otherwise set it up with `references/standards.md`: look first, four questions at most, then `STANDARDS.md` and the checks behind it. No type check or linter yet? `references/guardrails.md` too. Is there a file already? Read it, run `lifecycle standards --all` and report. Never
lower a number unless the user asks for that.

The user said: $ARGUMENTS

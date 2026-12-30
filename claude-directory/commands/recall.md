---
description: "Ask what was decided and why, and get the answer from the project's own notes and history"
argument-hint: "a question, such as why we dropped sign-in with email"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/SKILL.md` if you haven't in this session. Its guides sit beside it,
in `references/`.

Read `references/memory.md`. Search the notes and the history. Answer first, in plain words, then say where each part
came from and when. Check the code still matches. If the notes disagree, say what changed and why. If nothing turns up, say so and don't guess.
Then offer to log a decision nobody wrote down.

The user said: $ARGUMENTS

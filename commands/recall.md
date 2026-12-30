---
description: "Ask what was decided and why, and get the answer from the project's own notes, history and past chats"
argument-hint: "a question, such as why we dropped sign-in with email"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/SKILL.md` if you haven't in this session. Its guides and scripts sit
beside it, in `references/` and `scripts/`.

Run `lifecycle used recall` and fit what you suggest to what it says.
Read `references/memory.md`. Search with `lifecycle recall "<words>"`, and Funes if it's installed. Answer first, in plain words, then say where each part
came from and when. Check the code still matches. If the notes disagree, say what changed and why. If nothing turns up, say so and don't guess.
Then offer to log a decision nobody wrote down.

The user said: $ARGUMENTS

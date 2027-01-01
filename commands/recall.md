---
description: "Ask what was decided and why, and get the answer from the project's own notes, history and past chats"
argument-hint: "a question, such as why we dropped sign-in with email"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md`, unless you've read it or `SKILL.md` in this session. The guides and scripts
it names are in that skill's `references/` and `scripts/`.

Run `lifecycle used recall` along with your first other command. If it prints something, fit what you suggest to that.
Read `references/memory.md`. Search with `lifecycle recall "<words>"`, and Funes if it's installed. Answer first, in plain words, then say where each part
came from and when. Check the code still matches. If the notes disagree, say what changed and why. If nothing turns up, say so and don't guess.
Then offer to log it if it isn't written down anywhere, commits included.

The user said: $ARGUMENTS

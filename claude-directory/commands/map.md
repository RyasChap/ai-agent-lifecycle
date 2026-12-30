---
description: "The project's memory: its features, their code, data and rules"
argument-hint: "optional: a feature, a file, or nothing to make or check the map"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/SKILL.md` if you haven't in this session. Its guides sit beside it,
in `references/`.

Read `references/map.md`. If the user names a feature or a file, look it up there and answer from that and the
code. If there's no map, make one and show the user the features and rules before you rely on it. If there is one, check
that it still matches the code, and fix what's no longer true.

The user said: $ARGUMENTS

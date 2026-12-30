---
description: "The project's memory: its features, their code, data and rules, and a map of the code"
argument-hint: "optional: a feature, a file, or nothing to make or check the map"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/SKILL.md` if you haven't in this session. Its guides and scripts sit
beside it, in `references/` and `scripts/`.

Run `lifecycle used map` and fit what you suggest to what it says.
Read `references/map.md`. If the user names a feature or a file, look it up with `lifecycle map <name>` and answer from that and the
code. If there's no map, make one and show the user the features and rules before you rely on it. If there is one, run
`lifecycle map --check` and `lifecycle map --suggest`, and fix what's no longer true. Then `lifecycle map --code` for the code itself.

The user said: $ARGUMENTS

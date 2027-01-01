---
description: "The project's memory: its features, their code, data and rules, and a map of the code"
argument-hint: "optional: a feature, a file, or nothing to make or check the map"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md` and the guides you need below, and run `lifecycle used map`, in one go.
Read `references/map.md`. If the user names a feature or a file, look it up with `lifecycle map <name>` and answer from that and the
code. If there's no map, make one and show the user the features and rules before you rely on it. If there is one, run
`lifecycle map --check` and `lifecycle map --suggest`, and fix what's no longer true. Is graphify installed? Then `lifecycle map --code` for the code itself too.

The user said: $ARGUMENTS

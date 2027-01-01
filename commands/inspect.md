---
description: "Test it, then have senior reviewers look, matched to the risk"
argument-hint: "optional: anything to look at closely"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/references/alone.md` and the guides you need below, and run `lifecycle used inspect`, in one go.
Do the **Inspect** step, with `references/inspect.md`. If a reviewer rejects, show the findings and go back to Code. When `lifecycle ready` passes, commit, push
the branch and open the pull request with the report as its body. No remote? Say where the branch and the report are. Don't merge. Once it's merged, next is
`/lifecycle:release`.

The user said: $ARGUMENTS

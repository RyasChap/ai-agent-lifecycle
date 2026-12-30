---
description: "Test it, then have senior reviewers look, matched to the risk"
argument-hint: "optional: anything to look at closely"
disable-model-invocation: true
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-agent-lifecycle/SKILL.md` if you haven't in this session. Its guides and scripts sit
beside it, in `references/` and `scripts/`.

Run `lifecycle used inspect` and fit what you suggest to what it says.
Do the **Inspect** step. If a reviewer rejects, show the findings and go back to Code. When `lifecycle ready` passes, commit, push
the branch and open the pull request with the report as its body. Don't merge. Once it's merged, next is
`/lifecycle:release`.

The user said: $ARGUMENTS

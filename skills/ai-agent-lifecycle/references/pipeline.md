# Automatic checks and deployments

Two jobs, set up in this order. **Checks** run on every pull request, so a mistake is caught before it's merged. **Deployment** gets the
merged version to people the same way every time, with a way back. Adding either changes the project's machinery, so show the plan first.

1. **Look before you add.** Is there a workflow already, a host that builds from git by itself (Vercel, Netlify, Cloudflare, Xcode Cloud), or
   a deploy command in the README? Improve what's there. Never run a second one beside it.
   Nothing yet? GitHub Actions for the checks, and Vercel for a website or web app, are good first picks: `references/tools.md`.
2. **Read the current official docs** of the host and the CI service before you write a line. Commands, versions and what each plan
   includes all change.

## Checks on every pull request

Run the same thing as `full` in `.ai-agent-lifecycle/config.json`, so "it passed here" and "it passed there" mean the same. Install from the lockfile.
On GitHub, `.github/workflows/checks.yml` looks like this, with the project's own setup and command:

```yaml
name: checks
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  checks:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@<full commit> # <version>
        with:
          persist-credentials: false
      # set up the language, install from the lockfile, run the full check
```

- Pin every outside action to a full commit, and look the commit up. Never make one up.
- No live keys here. Tests use fake services or a test account. Never put text from a stranger, such as a pull request title, into a script.
- Slow? Cache downloads, then run independent jobs side by side. Don't drop a check to save time.
- **Prove it works.** On a branch, break one test on purpose and see the check go red. Undo it and see green. A check nobody has seen fail
  proves nothing.
- **Make it count.** The user turns on the rule that blocks merging while checks fail. Give them the steps. On GitHub, private repositories need
  a paid plan for that. If they don't have one, say that the check only warns.

**A review on every pull request.** Ask first, because each one costs money or uses their plan. Pick one:

- **Claude's Code Review:** hosted, for Team and Enterprise plans. An owner turns it on for each repository. [How it works](https://code.claude.com/docs/en/code-review)
- **The agent's own action in CI:** such as Claude Code's [GitHub Action](https://code.claude.com/docs/en/github-actions). It needs a key in the secret store. Never run it with that key on a pull request from a stranger.
- **By hand:** `/lifecycle:review` before each merge. Nothing to set up.

The first one and Claude Code's `/code-review` read the same `REVIEW.md` as this plugin. An automatic review helps, but it doesn't replace the tests or a person's yes.

A check fails later? Read its log, make it happen on this machine, and fix the cause. Don't rerun until it's green.

## Getting it live

| What | A good first setup | The way back |
|---|---|---|
| Website or web app | The host's own git connection: a preview for each pull request, live from the main branch | Put the last deployment back |
| Server or container | Build once, name it by commit, and run that same build in test and then live | Run the last build again |
| iPhone, iPad or Mac app | Build and sign in CI, then a TestFlight group. The user submits it | None once it's installed, so a fix must be ready |
| Android app | Build and sign in CI, then an internal test track. The user releases it | Stop the rollout and send a fix |
| Package | Publish from a version tag, with the registry's trusted publishing instead of a stored key | Mark it withdrawn, publish a new number |

- **A person says go.** Going live waits for the user's yes each time, unless they decide that merging is their yes. Write that choice down with
  `lifecycle decide`. GitHub can hold a deployment for approval, but not in private repositories on Free, Pro or Team. There, start it
  by hand with `workflow_dispatch`.
- **Keys** live in the host's or CI's secret store, one set for each place. The user types them in. Never ask for one in the chat. Short-lived
  sign-in (OIDC) beats a stored key where both sides support it.
- **Database changes** run as their own step before the new code, and the old code must still work after them. Never undo one automatically.
- **One at a time.** Two deployments must not overlap.
- **Check it after.** The last step opens the live thing and fails loudly if the main page or a health address doesn't answer.
- **Try the way back once,** somewhere safe, before the first real release. Write the exact command in the release log.

Have the operations and security reviewers look at it: `lifecycle risk --ask operations`, `lifecycle risk --ask security`. Then `references/watching.md`, so someone
finds out when it breaks.

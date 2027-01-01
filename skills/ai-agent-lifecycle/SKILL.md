---
name: ai-agent-lifecycle
description: >
  The whole software development lifecycle (SDLC) for coding agents, from first idea to after launch: validate an
  idea against rivals and their bad reviews, scope, design (mockups, diagrams), architect, code, inspect, release (CI/CD, deployment) and monitor, plus a
  committee for hard choices and a map of the features. Use to build something end to end, take it to production, learn from a launch, find bugs,
  to track the work on a GitHub sprint board, or run a team of agents. Also one job on its own: interview; reverse engineer a product; get app reviews out of a store; choose a host or database; plan; test;
  review a pull request; debug; simplify; speed, or whether a benchmark is right; security, or whether a package is safe; accessibility; what a page requests; how code works, or why something was decided;
  a page that looks AI-made; Apple's and Google's app rules; Salesforce or Shopify work; docs; standards and lint rules; SEO; pricing and payments; evals for AI features. Not for quick questions or small edits.
license: MIT
---

# AI Agent Lifecycle

Eight steps, each with its own guide. **Read only the guide for the step you're in,** and the ones you need together in one go. Start where the work is: a new product at Validate, a feature or fix at Scope,
something already merged at Release. Say which step you're starting at and why.

- `lifecycle` means `python3 <this skill's folder>/scripts/lifecycle.py`, and `reviews` means `scripts/reviews.py` beside it. It needs a git repository. **Lost, resumed or compacted? `lifecycle next`.** It knows what's missing.
- **Put every rule as high as it will go:** the code's own shape, then types, lint rules and tests, then showing that it works, then a written rule, then a person. Each one down costs more: `references/guardrails.md`.
- **The map is the project's memory.** Every project you take through the steps gets one, small ones too. Before you change anything, `lifecycle map <feature or file>` prints its code, data and rules, and what else could break. None yet?
  Write the file for the feature you're changing (`references/map.md`), and tell the user in a line.
- **A rough or messy request?** Make it a clear one first, without losing what they meant: `references/asking.md`.

| Step | Do | Guide |
|---|---|---|
| 1. Validate | Is it worth building? Rivals, their low-star reviews, what you'd do better | `validate`. Still vague: `idea`. They bring a product: `reverse`. Reviews out of a store: `exporting-reviews`. What people say elsewhere: `listening` |
| 2. Scope | `lifecycle init` once, when there is a test to run. Read the code, then `lifecycle start "<goal>" --done "<something you can watch happen>"`, a `--done` for each, `--feature <name>` for each on the map | `scope` if it's new or unclear, and `interview` before a stack or a database is chosen |
| 3. Design | Docs, a diagram, a mockup or none, with a reason for each. A small fix: `lifecycle design rest --skip "<why>"` | `design` |
| 4. Architect | Parts, data, risks, order. Touches money, sign-in, people's data, deletion or outside code? `lifecycle risk --raise high`, show the plan, and record their answer with `lifecycle approve "<their words>"` before writing code | `architect` for more than one small change, `api` if others call it, `moving` to replace, remove or change stored data |
| 5. Code | The smallest change that fully works, every caller reached, and a test that would have caught the problem. Types and lint after each edit | `code`. Screens: `screens`, `controls` and `accessibility`. Phone or Mac app: `apps`. AI inside: `evals`. Payments: `pricing` |
| 6. Inspect | Use it, run the script's checks, then fresh reviewers. `lifecycle ready`, then a pull request. GitHub's checks green too (`lifecycle ci`)? The user merges, then `lifecycle finish` | `inspect` |
| 7. Release | Live with a way back, a few people at a time if it could hurt | `release`. No automatic checks or deployment: `pipeline` |
| 8. Monitor | Bugs, feedback, what people really do. Did it work, and what's next? | `monitor` |

A name in a guide column, here and below, is a file: `references/<name>.md`.

**Broken for real users right now?** Skip the steps: `outage`. **Building inside Salesforce, Shopify or a product like them?** `platforms` before Scope.

## Any time

- **A close, costly or hard-to-undo choice:** offer the committee, `committee`. They asked for it to decide? `lifecycle used --decide-by committee`.
- **Support** starts before launch: what will people ask, and does the screen answer it? `support`. **Security** runs through every step. The whole project: `security-project`. Break into a copy the way an attacker would: `attack`.
- **More than three pieces?** Spec, then plan (`stories`), then offer once a board (`board`, or `jira`, `linear`, `asana`, `clickup`) and dates: `lifecycle sprint --roadmap` (`sprints`). Split an 8 before anyone starts. What's new or missing: `lifecycle update` (`updates`).
- **Keep going alone,** or build the whole plan: `loop`. Several agents at once: `team`. Nobody asked for that? Do one step, and say what's next.
- **Several people,** each with an agent: `sharing`. **Which host, database or service?** `tools`. What's connected: `connect`. Nothing here needs one. **Long output or a new session:** `context`.

## One job on its own

No task to open, no steps before or after: `alone` says how, then the guide for the job. Nothing of ours stays in the project unless `.ai-agent-lifecycle/` is already there or they ask.

Find bugs: `audit`. Why it broke: `fix`, `hard-bugs`. How it works: `understand`. What was decided: `memory`. What could break: `impact`. Tests: `testing`. Review a change: `review`. Simpler code: `simplify`, `refactor`. Faster: `speed`,
`speed-fixes`, `numbers`. Close a hole: `security-fixes`. A package: `packages`. Logs and alerts: `watching`, `alerts`. Release in steps: `rollout`. Mend accessibility: `accessibility-fixes`. Getting found: `seo`. Store icon and screenshots: `store`. Apple's and Google's design rules: `apps`.
Price: `pricing`. Docs: `docs`. Standards: `standards`. Types and lint rules: `guardrails`. Inside a web page: `browser`. Git and versions: `git`. A look: `restyle`. Product pictures: `showcase`. Videos: `launch-video`. Another company's model: `second-opinion`.

**Every step works alone.** Something missing from an earlier one? Do the smallest version yourself, say so in a line and go on. `lifecycle used <step>` says how this person works: fit what you suggest to it, and record a no with
`lifecycle used --no <what>`. That never changes the checks.

## Deciding without stopping

1. Already in the project's docs or `.ai-agent-lifecycle/decisions.md`? Follow it.
2. On the `ask_owner` list in `.ai-agent-lifecycle/config.json`, or impossible to undo? Ask, with your recommendation, and carry on with the rest.
3. Anything else: decide, and log it with `lifecycle decide`.

Exit code 3 means stop: the same failure three times, three rejections in a row, or a loop that's finished its part. Say what you tried, what you think the cause is, and what you need. Never weaken a test, waive a check or record an
approval to get past one.

Lead with the answer. Then what they need to do, and what you did not check. Keep what you saw apart from what you believe.

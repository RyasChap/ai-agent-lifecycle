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

Eight steps, each with its own guide. **Read only the guide for the step you're in.** Start where the work is: a new
product starts at Validate, a feature or fix at Scope, something already merged at Release. Say which step you're
starting at and why.

**Put every rule as high as it will go:** the code's own shape, then types, lint rules and tests, then showing that it works, then a written rule, then a person. Each one down costs more: `references/guardrails.md`.

`lifecycle` below means `python3 <this skill's folder>/scripts/lifecycle.py`, and `reviews` means `scripts/reviews.py`
beside it. `lifecycle` needs a git repository. **Lost, resumed or compacted? Run `lifecycle next`.**

**The map is this project's memory. Every project you take through the steps gets one, small ones too,** so no session has to work the project out again. One small file per feature
in `.ai-agent-lifecycle/map/`. Before you change anything, run `lifecycle map <feature or file>`: it prints that feature's code, data and rules, and
what else could break. No map yet? Write the file for the feature you're about to change, and add the rest as you reach them. Tell the user in one line.
`lifecycle map --code` does the same for the code itself: what's in a file, and who calls what. Both: `references/map.md`.

**A rough or messy request?** Before the first step, turn it into a clear one without losing what they meant: `references/asking.md`. Already clear? Go straight on.

## Before the code

1. **Validate.** Still a rough idea? Shape it first: `references/idea.md`. Is it worth building? Rivals, their low-star reviews, and what you'd do better.
   Read `references/validate.md`. They bring a product instead of an idea, theirs or a rival's? Work out what it is first: `references/reverse.md`. Need reviews out of a store? `references/exporting-reviews.md`. What people say in forums and threads? `references/listening.md`.
2. **Scope.** Set up once per project with `lifecycle init`, and check the commands it found really test the project. New product
   with no code yet? Write the spec first, and do this once there is a test to run.
   Read the code first. Then `lifecycle start "<goal>" --done "<something you can watch happen>"`, with a `--done` for each
   one, and `--feature <name>` for each feature on the map it changes. New product, or unsure what the user wants? Read `references/scope.md`, and interview them
   before you choose a stack or a database: `references/interview.md`.
3. **Design.** Decide whether this needs docs, a diagram, a mockup or none, give a reason for each, and tell the user so
   they can overrule it. Read `references/design.md`, unless it's a small fix that needs none:
   `lifecycle design rest --skip "<why>"`.
4. **Architect.** The parts, the data, the risks and the order of work. Read `references/architect.md` if it's more
   than one small change, `references/api.md` if other code will call it, and `references/moving.md` to replace or remove something, or change stored data. If it touches money, sign-in, people's data, deletion or outside code: `lifecycle risk --raise
   high`, show the user the plan, and record their answer with `lifecycle approve "<their words>"` before writing code.

## The code

5. **Code.** Make the smallest change that fully works: reuse what the project has, then the standard library, then
   what's installed. Reach every caller it affects. Write a test that would have caught the problem. Read
   `references/code.md` for a bug or code you don't know, `references/guardrails.md` to let types and lint rules catch it, `references/shaping.md` before a new part, `references/testing.md` for tests, `references/screens.md` for screens, `references/restyle.md` to change how one feels, `references/apps.md` if they belong to an iPhone, iPad, Mac or Android app, and
   `references/speed.md` for speed, and `references/accessibility.md` for any screen people will use. AI inside the product? `references/evals.md`. Payments? `references/pricing.md`. When output gets long, or you hand over to a new session: `references/context.md`.
6. **Inspect.** First use it yourself, then the script, then people.
   - Use it the way a person would, and show that each "done" point works: `lifecycle tried "<what you did>" --run "<command>" --expect "<text>" --done 1`, or `--saw "<what happened>"` for what only eyes can judge.
     Takes more than one step to start? Write down how once: `references/driving.md`. After a fix, `lifecycle tried --again` repeats the commands. In a browser, that's Playwright: `references/testing.md`. What happens underneath, such as requests, leaks and slow parts: `references/browser.md`.
   - While you work, run only the tests for what you changed. Then `lifecycle check` runs the full check, once. If this version already passed, it costs nothing. It failed? Rerun only
     what failed and what the fix touches, then check once more. Never repeat a test on code that already passed it: `references/testing.md`.
   - `lifecycle guard` lists tests or checks you made weaker. Undo each, or give a reason the user will see.
   - `lifecycle bite` runs your new tests on the old code. If they pass there too, they prove nothing: fix them.
   - It touches sign-in, permissions, money, files, personal data or an AI model that can act? Attack a copy of it on this machine, the way someone breaking in would: `references/attack.md`.
   - One reviewer or several? `lifecycle next` says. For a small change it's `lifecycle brief all`: one fresh agent takes every seat.
   - `lifecycle risk` picks the senior reviewers from the change: developer, security, ux, operations, support. If one is missing that
     should look, add them: `lifecycle risk --ask security`. When unsure about security, ask. For each one, give
     the output of `lifecycle brief <role>`, unchanged, to a fresh agent that hasn't seen this conversation. Start them
     together, and don't say what you hope to hear. No agents? Do it yourself and say it wasn't independent.
   - Check each finding against the code before you act on it. Fix what was rejected in one pass, the smallest way that works, then start Inspect again. Only the reviewer
     who sent it back looks again, unless the script names others. Before an extra test or another round, name the everyday problem it prevents. Can't? One line in
     `.ai-agent-lifecycle/later.md`, and move on. Damaged data and private information getting out always count. Don't add
     a feature to answer a note: new code brings new bugs. Put it in the plan. If a finding is wrong, show the case that proves it:
     `lifecycle answer <role> "<why>"`.
   - `lifecycle ready` prints the report, or what's missing. Open the pull request with it. The user merges.
     Then `lifecycle finish`, or `lifecycle finish --merged` if the main branch has moved on.
   - Merged the main branch into yours? `lifecycle sync`, so other people's work isn't counted as this task.

## After the code

7. **Release.** Get it to real users with a way back, a few at a time if it could hurt. Read `references/release.md`, and `references/rollout.md` for the steps. No automatic checks or deployment yet, or they need work?
   `references/pipeline.md`. Nobody would notice if it broke? `references/watching.md`. Nobody would find it? `references/seo.md`.
8. **Monitor.** Bugs, feedback and what people really do: did it work, and what's next? Read `references/monitor.md`.

**Broken for real users right now?** Skip the steps and read `references/outage.md`.

## The committee

A senior product manager, developer, go-to-market lead and customer support lead take one question, show where they disagree and give one
recommendation. Offer it at any step for a choice that's close, costly or hard to undo. Read `references/committee.md`.

## Support

It starts before launch. For each feature people will use, work out what they'll ask, make the screen answer it, and write the Help line on the
map. A support lead reviews every new feature: `references/support.md`.

## Security

It runs through every step: threats at Architect, a security engineer at Inspect, secrets and access at Release. For a review
of the whole project, before a first release or when asked, read `references/security-project.md`.

## The whole project

Asked to find bugs, or what to fix first? Read `references/audit.md`.

## Connected tools

**Building inside Salesforce, Shopify, HubSpot, ServiceNow or a product like them?** Read `references/platforms.md` before Scope: it changes how you test and go live.
No host, database or design references yet, or they ask what to use? `references/tools.md`.
Issues, designs, errors, hosting: if a connected tool would help this step, or the app needs an outside service, read `references/connect.md`. Use what's
there, and offer a new one once. Nothing here needs one.

## The spec and the board

Interview, spec, plan, board, in that order. The interview ends in `.ai-agent-lifecycle/spec.md`, which the user says yes to. The plan splits it into user stories
with points, first as the product manager and then as the engineer: `references/stories.md`.
`lifecycle board` shows them as cards on GitHub, or as issues in Jira (`references/jira.md`), Linear (`references/linear.md`), Asana (`references/asana.md`) or ClickUp (`references/clickup.md`). Offer a board once when there are more than three pieces, or when they ask for one: `references/board.md`.
Once there is one, it follows the work by itself, with test notes on each card. A bug that's really a feature: `lifecycle board --change`.
A piece of 8 points or more is split before anyone starts. Bugs are pieces too. They work in sprints, or ask about velocity or capacity? `lifecycle sprint`.
A yes to a plan of more than three pieces, or "how long will it take?": `lifecycle sprint --roadmap` puts about when on each piece.
Wants to be kept up to date, or asks what's missing? `lifecycle update`, in the same guide.

## Running by itself

Asked to keep going, or to build the whole plan? Read `references/loop.md`. `lifecycle loop` says after each round whether to go on, stop for the user, or
finish. Asked for several agents at once, or a team? `references/team.md`. Without that ask, do one step and say what's next.

## Several people

More than one person builds this, each with their own copy and agent? `references/sharing.md`: who has which piece, who says yes, and the team's own rules. `lifecycle share`
turns it on. Working alone, leave it off.

## One job on its own

No task to open, no steps before or after. Do the job, report and stop. **Leave nothing of ours in the project:** no map, no config, no notes, unless `.ai-agent-lifecycle/` is already there or
they ask. It may be a whole team's project. No config means `check`, `guard` and `bite` don't work, so use the project's own tests. Inside Salesforce, Power Platform or another product, read
`references/platforms.md` for this too.

| They ask to | Read |
|---|---|
| Shape a rough idea, or be interviewed | `references/idea.md`, `references/interview.md` |
| Split work into pieces | `references/stories.md` |
| Take an existing product apart: what it does, and how | `references/reverse.md` |
| Explain how code works, or why it's like that | `references/understand.md` |
| Ask what was decided before, or why | `references/memory.md` |
| Say what a change could break | `references/impact.md` |
| Find out why something broke | `references/fix.md`, `references/hard-bugs.md` |
| Write or improve tests | `references/testing.md` |
| Review a pull request or a change | `references/review.md` |
| Make code simpler, or give it a new shape | `references/simplify.md`, `references/refactor.md` |
| Make it faster | `references/speed.md`, `references/speed-fixes.md`, `references/numbers.md` |
| Look for security holes, or close one | `references/security-project.md`, `references/security-fixes.md` |
| Add a package safely, or sort out an audit | `references/packages.md` |
| Set up error tracking, logs and alerts | `references/watching.md`, `references/alerts.md` |
| Release in steps | `references/rollout.md` |
| Check that everyone can use it, or fix a part that some can't | `references/accessibility.md`, `references/accessibility-fixes.md` |
| Check that its AI gives good answers | `references/evals.md` |
| Get found in search, AI answers or a store | `references/seo.md` |
| Check an app against Apple's or Google's design rules, or prepare a store listing | `references/apps.md`, `references/seo.md` |
| Decide a price, or take payments | `references/pricing.md` |
| Write or check the docs | `references/docs.md` |
| Agree what good enough means | `references/standards.md` |
| Stop the same mistake from coming back: types, lint rules, a stricter compiler | `references/guardrails.md` |
| Look inside a web page: requests, errors, leaks | `references/browser.md` |
| Branches, commits, versions, a change list | `references/git.md` |
| Plan a sprint, see velocity, or say when it will be done | `references/board.md` |
| Set it up for several people, or for the team's own rules | `references/sharing.md` |
| Ask another company's model | `references/second-opinion.md` |

## People who use only part of it

Using one command, or a few, is using it right. **Every step works alone.** Something missing from an earlier step? Do the smallest version of it
yourself, say so in a line and go on. Don't send them back, and don't say they skipped something.

`lifecycle used <step>`, at the start of each, says how this person works here. Once it's clear they only use a few, stop naming the next step. When they turn down an
offer, such as a board, a map or a tool, record it with `lifecycle used --no <what>`, and don't ask again. This changes what you suggest, never the checks: risky work still
needs their yes, and tests still have to pass.

## Deciding without stopping

1. Already answered in the project's docs or `.ai-agent-lifecycle/decisions.md`? Follow it.
2. On the `ask_owner` list in `.ai-agent-lifecycle/config.json`, or impossible to undo? Ask the user, with your
   recommendation. Carry on with whatever doesn't depend on the answer.
3. Anything else: decide, and log it with `lifecycle decide`.

Exit code 3 means stop: the same failure three times, three rejections in a row, or a loop that's finished its part. Tell the user what you tried, what
you think the cause is, and what you need. Never weaken a test, waive a check or record an approval just to get
past one. If a check is wrong, say so and let the user decide.

## Telling the user

Lead with the answer. Then what they need to do, if anything, and what you did not check. Keep apart what you saw
from what you believe, and give the source for anything you looked up.

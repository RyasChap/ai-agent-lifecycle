# How AI Agent Lifecycle works

This is the detail behind the [README](../README.md), for people who want to check it or change it. It covers the whole
software development lifecycle (SDLC), before and after the code.

| Step | Command | What you get |
|---|---|---|
| Validate | `/lifecycle:validate` | A verdict: go, change the idea, or stop, with the evidence |
| Scope | `/lifecycle:scope` | Who it's for, what's in and out, and what "done" means |
| Design | `/lifecycle:design` | A mockup, a diagram, docs or none of them, with the reason |
| Architect | `/lifecycle:architect` | The parts, the data, the risks and the order of work |
| Code | `/lifecycle:code` | One working piece and its test |
| Inspect | `/lifecycle:inspect` | A tested, reviewed pull request |
| Release | `/lifecycle:release` | A release plan with a way to undo it |
| Monitor | `/lifecycle:monitor` | Bugs, feedback and usage: whether it worked, and what to do next |
| On its own | `/lifecycle:loop` | The plan built piece by piece, until it's done, stuck or needs you |
| Several at once | `/lifecycle:team` | Several pieces built at the same time, checked, and lined up for you to merge |
| Any time | `/lifecycle:committee` | One recommendation on a hard question |
| Any time | `/lifecycle:security` | A security review of the whole project, worst first |
| Any time | `/lifecycle:audit` | Bugs, leaks, untested risky code and code to delete, in one list, worst first, with how sure it is of each. Then tasks for the ones you pick |
| Any time | `/lifecycle:pipeline` | Automatic checks on pull requests, and a deployment with a way back |
| Any time | `/lifecycle:sprint` | Work items with points, as a task list, a roadmap, or a board on GitHub, Jira, Linear, Asana or ClickUp that moves as the work moves. Sprints if you want them |
| Any time | `/lifecycle:update` | What's new, what needs you, and what was promised but isn't there |
| Any time | `/lifecycle:connect` | Which connected tools would help, and how to use them safely |
| Any time | `/lifecycle:map` | What the project does, feature by feature, and what a change could break |
| Any time | `/lifecycle:recall` | What was decided before and why, with where it was written |
| Any time | `/lifecycle:next` | Where you are and what comes next |

## It turns a rough request into a clear one

Type the way you think. A messy message is written again in a few lines: what you want, what it's called, when it's done, what was assumed and what it isn't. You see that before the work starts. Your own words stay with the task, and every
reviewer checks the work against them. A clear request skips this.

## It asks before it builds

For something new, Scope starts with an interview. You get one question at a time, in plain words, with two or three options, the one the
agent would pick and why. It covers what's yours to decide: who it's for, where people use it, what gets stored, sign-in, what you'd pay to run
it. Those answers pick the stack and the database.

- Answer *yes* to take the suggestion, *you choose* to hand that one over, or *enough* to end the questions.
- It looks facts up instead of asking you, and tells you when two answers clash.
- At the end it plays the plan back, marks its guesses, and waits for your yes. The plan is saved as a spec in `.ai-agent-lifecycle/spec.md`, and the
  developer who reviews the code checks it against that.

A small fix gets no interview. You can ask for one any time: *"interview me"*. The idea comes from Matt Pocock's
[grill-me](https://github.com/mattpocock/skills), which asks questions in rounds. This one goes one by one by default.

## The map: your project's memory

Every project gets one, small ones too, so a new session looks things up instead of working them out again. It has two layers.

**The code map** is made by [graphify](https://github.com/Graphify-Labs/graphify) (Apache 2.0). `lifecycle map --code` makes it, and it's refreshed each time a piece of work starts.
Your agent can then ask what's in a file or who calls something. It stays on your computer and out of git. Your agent asks before installing it, and treats
it as a hint to check with a search, because it misses some callers.

**The feature map** is one text file per feature in `.ai-agent-lifecycle/map/`, written by the agent and corrected by you:

```
# Checkout
Turns a cart into a paid order.

- Status: live
- Code: src/checkout/, api/orders.py
- Tests: tests/checkout/
- Needs: cart, payments
- Owns: Order
- Uses: Customer
- Also called: purchase, buy flow
- Rule: an order is never charged twice
```

That's a small ontology: the things in your product, their names, and how they're linked. **Needs** links features directly. **Owns** and **Uses** link
two features through their data, even when neither calls the other. The script knows nothing about any language. It works from files, names and git.

| Step | What the map does there |
|---|---|
| Scope | Finds out if the feature exists already, under another name. A new product starts with its features as `planned` |
| Architect | Records what each feature needs and which data it alone owns |
| Code | `lifecycle map checkout` prints that feature, and what would break with it |
| Inspect | Reviewers get the rules as they were before the change, so a change can't drop its own. Moved or new code has to be on the map |
| Release | The pull request lists the features that changed, and the ones that depend on them |
| Monitor | Bugs and complaints are sorted by feature |

**Why one feature at a time?** In [a 2026 study](https://arxiv.org/abs/2602.11988), overview files written for agents didn't generally help them finish tasks, and
cost over 20% more. In [a small one](https://arxiv.org/html/2602.20048v1), on 30 tasks in one project, a map of links helped most when the files that mattered couldn't be found by
searching, and agents often ignored it. So nobody is told to read the whole map, and the script puts the right part in front of the
agent when a task starts and in front of the reviewer at the end.

**What about more pull requests?** Put a feature after each piece in the plan, and `lifecycle next` names the pieces that share no feature, link, data or
file. `/lifecycle:team` gives each one to its own agent. It also points out when one change mixes unrelated features. In
[data from 1,255 teams](https://www.faros.ai/blog/ai-productivity-paradox-report-2025), those using AI the most merged 98% more pull requests, but review took 91% longer and the pull requests were
154% bigger. So this aims for small ones that are quick to check, not just more.

**What it can't do.** The map is only as good as what's written on it. A link nobody wrote down isn't there, so two pieces it calls separate can still
clash. `lifecycle map --suggest` looks for missing links in the git history, but a person or an agent has to judge them.

## Let it run by itself

<img src="images/loop.png" alt="The agent does the work. You decide. You set the goal. The agent builds, tests, gets a review and fixes what it finds, and repeats until done. You say when it goes live." width="100%">

`/lifecycle:loop` works through the plan without you: build a piece, test it, have a fresh agent review it, fix what they found, open its pull request, start the next.
You set the most rounds it may take.

**The agent doesn't decide when it's finished.** After each round it runs `lifecycle loop`, and the script answers from the tests, the reviews and the plan:

| Answer | When |
|---|---|
| `CONTINUE` | Something is left. It names the next step |
| `STOP` | A piece needs your yes, the same check failed three times, three rounds changed nothing, or the rounds are used up |
| `DONE` | Nothing is left in the plan |

It never merges, releases or approves a risky plan for you. Reviews are still recorded by the agent, so read the pull requests. For long runs in Claude Code, pair it with
[`/goal`](https://code.claude.com/docs/en/goal), which has a separate model check after every turn. The guide has the exact line, and one for monitoring on a timer after launch.

The idea is called [loop engineering](https://addyosmani.com/blog/loop-engineering/).

## Use one command, a few, or all of them

Twenty-two jobs need no steps around them: `reverse`, `interview`, `plan`, `test`, `review`, `understand`, `impact`, `fix`, `simplify`, `refactor`, `alerts`, `rollout`, `speed`, `accessibility`, `evals`, `seo`, `pricing`, `browser`, `docs`, `standards`, `git` and `sprint`. They do the job, report and stop. So does `idea`,
before there's anything to build.

The others are steps. Each does its own part, and fills in the small things it needs from an earlier one. `lifecycle used` counts which commands you use in a project. After six uses of four
commands or fewer, it tells your agent that this is how you work, and to stop naming the rest. What you turn down goes on a list, and isn't offered again. The counts live in
your copy of the project's `.git` folder. They're never committed or sent anywhere, and they never switch off a check.

## Stories, points and one reviewer

Each piece in `plan.md` is a user story. One agent writes them all in one sitting, first as the product manager (the story, and what "done" looks like) and then as the engineer
(what to build on, the main risk, and points). You approve the list once. The builder and the reviewer both get the story from the script, so nothing is lost in between.

- **Points** are 1, 2, 3 or 5: how big and how unsure, not how many hours. At 8 it asks to split the story.
- **One reviewer for small work.** `lifecycle brief all` gives one fresh agent every seat, and it still has to give a verdict for each one.
- **One each for big or risky work:** 5 points, or high risk such as payments, sign-in or deleting data. Want that every time? Put `"reviews": "separate"` in
  `.ai-agent-lifecycle/config.json`.
- **On the board,** the card shows the story, the engineer's notes and the points. If you edit a card there, the script leaves your words alone and asks. If the plan changes, the card follows.

## Run a team

One agent builds one piece at a time. A team is several at once, with one of them as the lead.

<img src="images/team.png" alt="Run a whole team of agents. An example: you make the plan. Three agents each build one piece at the same time: Search, Sharing and Export. Each piece is checked. You merge." width="100%">

- **You approve the plan once.** `lifecycle team --start` says what it would build and what that costs you, and starts nothing until your yes is added.
- **It picks the pieces.** They can't share a feature, link, data or file on the map, or lean on an earlier piece that isn't merged.
- **Each builder gets its own folder and branch,** so they can't overwrite each other.
- **The script says who needs what:** building, needs a review, needs you, next in line or ready to merge. It reads that from the tests and reviews in each folder, not from
  what the agents report.
- **Nobody pays to wait.** `lifecycle team --watch` looks at the folders without an agent, and wakes the lead when a builder is blocked, has gone quiet or is done.
- **A stuck builder asks, and stops.** The lead answers from what's written down, and a new agent in the same folder finds the answer. You're only asked what nobody else can say.
- **You merge one at a time.** Two pieces that both work can still break each other, so the next one takes in what was merged and is checked again.

Three is the default, and you can ask for as many as your computer and plan can take. [Addy Osmani suggests 3 to 5](https://addyosmani.com/blog/code-agent-orchestra/), because checking the work is the slow part, not writing it.
It runs on your computer, in the agent you already use. It isn't a server that works while your computer is off.

## Share it with other people

`lifecycle share` is for several people, each with their own copy. It's off until someone asks, so working alone stays as it was. When git shows more than one author, your agent offers it once.

- **Taking a piece** writes `(taken by Ana)` in the plan, on Ana's branch. `lifecycle next` and `start` fetch, read the plan on every branch that isn't merged, and refuse a piece that's taken. Two people who take the same one in the
  same minute can still both get it, until one of them pushes.
- **The decision list** is where two people clash most, because everyone adds at the top. `lifecycle sync` keeps both sides, and gives a new number to a decision whose number someone else used first.
- **`approvers`** in the config limits whose yes counts for risky plans and releases. The agent writes the name, so it's a record, not a lock. Branch protection is the lock.
- **Checks and reviews stay in one person's copy.** `lifecycle audit` works out a branch's risk without them.

The commands for a job on its own need none of this. They leave nothing in the project's files.

## See what changed, before and after

`lifecycle ready` makes one page for each piece. Every "done" point is on it, with what shows it:

- **Screens:** the old picture beside the new one, for each screen and state. A change to a screen can't be ready without at least one pair, or a reason why not. The script can't know how many states a screen has, so the designer who reviews it is
  asked what's missing.
- **Commands:** what the old version printed, and what the new one does.
- **Anything else:** what the agent says it saw. If nothing is attached, the page says so.

It's one file in `.ai-agent-lifecycle/proof/`, which stays on your computer and out of git, because pictures can show private data. Open it in a browser, or attach it where your team looks. Pictures count until a screen file changes again. A change in
other code can alter a screen too, and the script doesn't see that.

## Follow it on a board

The order is always the same: the interview ends in a spec, the spec becomes a plan, and each piece of the plan becomes a card. The plan file stays the
source, so the board can't drift from what the agent is really doing.

- `lifecycle board --start` says what it would make and whether the project is public. It makes nothing until your yes is added.
- Each piece becomes a GitHub issue. Its number goes into the plan, so stopping halfway never makes the same one twice.
- Cards move when a task starts, finishes or goes round the loop: Todo, Waiting for you, Building, In review, Done.
- Done means ticked on the main branch. A tick on a branch is only In review.
- A tick only counts with proof. `lifecycle ready` ticks the piece and writes the version it proved beside it. A tick put there by hand moves no card and isn't counted as merged. In Claude Code it also stops the pull request.
  A person built it? `lifecycle vouch "<piece>" --go "<your words>"` says so, in the plan. Someone who writes that mark by hand can still fool it, so it stops a shortcut, not a lie.
- In a project from before this, whatever is ticked on the main branch when `lifecycle board` next runs keeps counting.
- It updates by itself after each check, test, review and merge. Dropped work goes back to Todo, and an undone merge reopens the card.
- Titles, stories, points and acceptance criteria follow the plan. The script remembers what both sides last agreed on, so it can tell your edit from its own, and asks before it replaces yours.
- `lifecycle board --change <piece> feature --why "..."` turns a bug into a feature, or any type into another. The label, the details and the card change together, and a note says why. A feature with no user story isn't ready to start.
- `lifecycle tried "<what>" --saw "<what happened>"` records a test by hand. With `--failed`, the work can't be called ready until it's tried again and works.
- Each card gets one note about testing, updated in place: what was tried, the checks and the reviews. Security findings and anything that looks like a secret are left out. In a public project it asks before it posts any.
- If GitHub is down, the work goes on, and the next update catches up.
- Cards that people add are shown to you. They're never built without your yes, since a stranger may have written them.

- Features, bugs and chores each have their own card and label. `lifecycle board --forms` adds matching forms to your project, and never replaces yours.
- `lifecycle sprint --start --days 7 --capacity 20` fills a sprint from the top of the plan. `lifecycle sprint` shows points merged, points left and velocity over the last three sprints. The dates come from
  the commits on your main branch.
- `lifecycle sprint --roadmap` puts a start and due date on every piece that has points, and on the whole plan. The pace is what the last three sprints merged. Before any has finished it's the number you gave, and it says that's
  a guess. The later date is the pace of the slowest of the three, or half your pace while it's a guess. On the board that fills Start date and Target date and adds a Roadmap view. Dates you set there yourself are kept.
- A piece of 8 points or more isn't started, handed out or put in a sprint until it's split, or has a `Whole:` line that says why it can't be.

It needs `gh`, and permission to use boards: `gh auth refresh -s project`.

**In Jira, Linear, Asana and ClickUp** the script can't reach the board itself. It prints each change as a call for that company's own connection, your agent makes it, and says which it made. So the script never sees your sign-in, and a run that breaks off
can't make an issue twice: it reads what's there before it makes any. Only issues that say `ai-agent-lifecycle` are looked at. The guides: [jira.md](../skills/ai-agent-lifecycle/references/jira.md),
[linear.md](../skills/ai-agent-lifecycle/references/linear.md), [asana.md](../skills/ai-agent-lifecycle/references/asana.md) and [clickup.md](../skills/ai-agent-lifecycle/references/clickup.md).

## Get updates that catch what's missing

`/lifecycle:update` compares four things: what the spec promises, what the plan says, what's on the main branch and what the board shows. A script does the comparing, so the
agent can't talk itself into "done". Under "Promised or called done, but not there" you see:

- a line of the spec that no piece of the plan is for
- a card in Done on the board that nobody has merged
- a piece that's ticked, with no proof that it was checked
- a piece that's ticked, with no code behind its feature
- a planned feature on the map with no piece for it
- a piece whose folder is gone, but was never merged

Below that: what's waiting for you, what hasn't changed in an hour, and finished features with no help for someone who gets stuck. It works from numbers: each line of the
spec starts with `S1:`, and each piece says `(S1)`.

Run it on a timer in Claude Code with `/loop 30m /lifecycle:update`, while the session is open. Add it to the board with `lifecycle update --post`, after your yes.
The script knows what was built, not whether it's right, so your agent also opens the app and tries each line of the spec.

## Find out what people dislike about your rivals

<img src="images/research.png" width="100%" alt="An example with made-up reviews. It loses my notes, 3 bad reviews: save as you type. Search misses things, 2 bad reviews: search every word. Sudden subscription, 1 bad review: think about it later.">

Validate looks up the competition, groups the complaints in their low-star reviews, and works out what your product would
do about each one. The agent does the reading. A script does the counting. It checks every quote against the file you
supplied, refuses a complaint with no review behind it, and says so when there are too few reviews to conclude anything.

**You bring the reviews.** For rivals, that means a CSV or JSON export from a review tool such as Appfigures or AppFollow.
[Here's how to export them](../skills/ai-agent-lifecycle/references/exporting-reviews.md). Google Play Console only exports reviews of your own apps. It doesn't scrape the stores, because their terms restrict that.
Without a file, you still get the rivals, their prices and a verdict.

**People also talk outside the stores.** Your agent can search Hacker News, Stack Exchange and GitHub issues through their free APIs, and looks for people who'd prove the idea wrong too. The script
counts those posts apart from the reviews, and every one keeps its link. Reddit, YouTube and the like don't let programs read them without permission, so there you open the thread and paste what matters:
[what people say outside the stores](../skills/ai-agent-lifecycle/references/listening.md).

To see it work on made-up reviews, from a copy of this repository:

```
python3 skills/ai-agent-lifecycle/scripts/reviews.py add examples/made-up-reviews.csv --app NoteFast --source "made up"
python3 skills/ai-agent-lifecycle/scripts/reviews.py report --themes examples/made-up-themes.json
```

## Ask the committee

<img src="images/committee.png" width="100%" alt="One question goes to four senior people. Product manager: does it solve a real problem? Developer: will it work, and can we undo it? Marketing lead: would anyone choose it? Support lead: who gets stuck, and who helps? You get where they agree, where they don't, and one recommendation.">

The support lead also reviews every new feature: what people will ask, whether each message says what to do, and how they get unstuck.

Use it for a choice that's close, costly or hard to undo. Each seat goes to a fresh agent that hasn't heard what the others
think. The committee advises. You decide.

## Design only what's needed

<img src="images/design.png" width="100%" alt="An example: a mockup of a habit app's screen, and a diagram of how the parts connect, from the phone app to your server to the database.">

The agent chooses between a mockup, a diagram and docs, and gives a one-line reason for each. A Python console app gets no
mockup. A new settings screen does. You can overrule any of them, and the script won't let the agent change your choice
back unless it records that you asked.

## Go deeper when the work needs it

Some work needs more than the step's own guide, so the agent opens one of these when it gets there. You can also ask for one in words.

| Guide | When | For example |
|---|---|---|
| [Speed](../skills/ai-agent-lifecycle/references/speed.md) | Something is slow, big or drains the battery | *"Why is the first page slow?"* |
| [Accessibility](../skills/ai-agent-lifecycle/references/accessibility.md) | Any screen people will use | *"Can someone use this without a mouse?"* |
| [APIs](../skills/ai-agent-lifecycle/references/api.md) | Other code will call yours | *"Design the API for bookings"* |
| [Recommended tools](../skills/ai-agent-lifecycle/references/tools.md) | No host, database or design references yet | *"What should I use for a database?"* |
| [Exporting reviews](../skills/ai-agent-lifecycle/references/exporting-reviews.md) | You want to read a rival's reviews, or your own | *"How do I get these reviews out?"* |
| [Outside the stores](../skills/ai-agent-lifecycle/references/listening.md) | You want to know if anyone has this problem | *"Are people complaining about this anywhere?"* |
| [Taking a product apart](../skills/ai-agent-lifecycle/references/reverse.md) | You bring a product, yours or a rival's, instead of an idea | *"How does this app work, and what should ours keep?"* |
| [Shaping an idea](../skills/ai-agent-lifecycle/references/idea.md) | It's still vague | *"I have a rough idea for florists"* |
| [Something broke](../skills/ai-agent-lifecycle/references/fix.md) | A bug, a red test, a crash | *"It worked yesterday. What changed?"* |
| [Reviewing](../skills/ai-agent-lifecycle/references/review.md) | A pull request or someone else's code | *"Is this safe to merge?"* |
| [Making it simpler](../skills/ai-agent-lifecycle/references/simplify.md) | It works, but it's hard to read | *"Clean this file up without changing what it does"* |
| [Memory](../skills/ai-agent-lifecycle/references/memory.md) | You want to know why something was decided | *"Why did we stop using email sign-in?"* |
| [Understanding code](../skills/ai-agent-lifecycle/references/understand.md) | You're about to change something you didn't write | *"How does checkout work, and why is it like that?"* |
| [What it could break](../skills/ai-agent-lifecycle/references/impact.md) | Shared code, a package update, a small change with a big reach | *"What could this pull request break?"* |
| [Shaping code](../skills/ai-agent-lifecycle/references/shaping.md) | A new part, or a third special case | *"Is this the right shape for bookings?"* |
| [A new shape](../skills/ai-agent-lifecycle/references/refactor.md) | Moving or splitting code across many files | *"Split this file without changing what it does"* |
| [Hard bugs](../skills/ai-agent-lifecycle/references/hard-bugs.md) | Leaks, freezes, crashes, or only when it's live | *"It uses more memory every hour"* |
| [Trusting a number](../skills/ai-agent-lifecycle/references/numbers.md) | You measured something and want to act on it | *"Is it really faster?"* |
| [Running this project](../skills/ai-agent-lifecycle/references/driving.md) | Starting and checking it takes more than one step | *"Write down how to run this"* |
| [Logs](../skills/ai-agent-lifecycle/references/logs.md) and [alerts](../skills/ai-agent-lifecycle/references/alerts.md) | It's live, or about to be | *"Tell me before my users do"* |
| [Going live in steps](../skills/ai-agent-lifecycle/references/rollout.md) | It touches money, sign-in, data or a busy page | *"Release this to 5% first"* |
| [Docs](../skills/ai-agent-lifecycle/references/docs.md) | People need to know, or a page went stale | *"Is our README still true?"* |
| [Building inside a product](../skills/ai-agent-lifecycle/references/platforms.md) | Salesforce, Shopify, HubSpot, ServiceNow and the like | *"Add a field to our Salesforce accounts"* |
| [Apps and store pictures](../skills/ai-agent-lifecycle/references/apps.md) | An iPhone, iPad, Mac or Android app, its icon or its screenshots | *"Does this follow Apple's guidelines?"* |
| [Getting found](../skills/ai-agent-lifecycle/references/seo.md) | A website or an app that people should find | *"Why can't anyone find my site?"* |
| [Getting paid](../skills/ai-agent-lifecycle/references/pricing.md) | Choosing a price, or adding payments | *"What should I charge?"* |
| [Checking AI answers](../skills/ai-agent-lifecycle/references/evals.md) | There's AI inside your product | *"Is the chat giving good answers?"* |
| [Standards](../skills/ai-agent-lifecycle/references/standards.md) | Nobody wrote down what good enough is | *"Set the bar for this project"* |
| [Browser](../skills/ai-agent-lifecycle/references/browser.md) | You want to know what goes on inside a web page | *"Look underneath the checkout page"* |
| [Git](../skills/ai-agent-lifecycle/references/git.md) | Branches, commits and versions are a mess | *"Prepare version 1.5"* |
| [Second opinion](../skills/ai-agent-lifecycle/references/second-opinion.md) | It's a big choice, or a bug that won't go away | *"Ask Codex what we missed"* |
| [Ready to copy](../skills/ai-agent-lifecycle/references/patterns.md) | You write JavaScript, TypeScript or React | *"Use a safe form here"* |
| [Closing a hole](../skills/ai-agent-lifecycle/references/security-fixes.md) | The server opens someone's link, takes uploads or webhooks, or an AI can act | *"Stop people guessing passwords"* |
| [Packages](../skills/ai-agent-lifecycle/references/packages.md) | Adding one, or an audit found something | *"Which of these 14 warnings matter?"* |
| [Slow, and what to do](../skills/ai-agent-lifecycle/references/speed-fixes.md) | You know what's slow: a page, a tap, a query | *"This query got slow at a million rows"* |
| [Parts everyone can use](../skills/ai-agent-lifecycle/references/accessibility-fixes.md) | Tabs, menus, messages and forms | *"Make these tabs work with the arrow keys"* |
| [Moving off something old](../skills/ai-agent-lifecycle/references/moving.md) | Replacing, removing, or changing stored data | *"Move us from Firebase to Postgres"* |

## Security at every step

- **Architect:** what's worth stealing, who could get at it and what stops them, written down before there's code.
- **Inspect:** a security engineer joins when a change is high risk, takes in outside data, removes an access or input check, changes
  the exact packages installed, or changes what agents are told or allowed to do. Anyone can ask for one, and then the change can't go out without
  their approval.
- **Release:** secrets, access, and a yes from you that names the exact version.
- **Attacks:** when a change touches sign-in, permissions, money, files, personal data or an AI model that can act, it tries to break into a copy on your machine, then repeats the attack after the fix.
- **Whole project:** `/lifecycle:security` looks at all of it, including old commits, build workflows, MCP servers and personal data.

The security engineer gets named checks, matched to OWASP's lists, and only the ones that fit your project:

| Checklist | When | Some of what's on it |
|---|---|---|
| [Secrets](../skills/ai-agent-lifecycle/references/checks/secrets.md) | Always | `.gitignore`, committed keys, how passwords are stored, logs |
| [Web](../skills/ai-agent-lifecycle/references/checks/web.md) | Websites and APIs | Changed ids and open redirects in URLs, rules a browser console can bypass, XSS, CSRF, sessions |
| [Data](../skills/ai-agent-lifecycle/references/checks/data.md) | Databases | SQL and NoSQL injection, foreign keys, transactions, whose rows |
| [Local](../skills/ai-agent-lifecycle/references/checks/local.md) | Apps, command-line tools | Shell commands, archives, temporary files, the Keychain, permissions |
| [AI](../skills/ai-agent-lifecycle/references/checks/ai.md) | AI features | Prompt injection, what the model may do, cost |

The report puts the worst first, and says what it didn't look at. There's no score out of 100, because one bad hole matters more than a good average.

<img src="images/worst.png" width="100%" alt="It finds the problems before your users do. An example: your secret key is in plain text and anyone can read it in the browser console, fix now. Two people can buy the last item, a bug in checkout, fix next. A button's label is cut off on small phones, can wait.">

A clean review means nobody found a hole, not that there isn't one.

## Inspect the code properly

**Reviewers match the change.** The script reads the diff. Documentation needs nobody. Ordinary code gets a senior developer.
Sign-in, payments, deletion or new dependencies need your yes first. A changed screen adds a designer. A migration or a deploy file adds operations.

**The developer answers three questions, kept apart:** is it what you asked for, does it work, and does it fit the project's own written rules? A
good answer to one can't soften another. Findings are checked against the code before they're reported, and a second round looks only at the
fixes. Keeping "what you asked for" apart from "the project's rules" comes from Matt Pocock's code-review skill. Hunting for bugs, running the code,
judging the tests, and looking at callers and removed code are added here.

**Checks belong to one version of the code.** Test results and reviews stop counting when the code changes, so "it passed"
always means this version. If nothing changed, nothing is run again.

**Nothing is tested twice.** While building, only the tests for the change run. The full check runs once at the end, and reviewers use the feature instead of running the same tests again.
After a small fix, only the reviewer who asked for it looks again, unless it touches what another one judges. High-risk work is the exception: everyone looks at the final version.

**No chasing rare cases.** An extra test or another round has to prevent an everyday problem. If it doesn't, it becomes one line in a list for later. Damaged data and leaked private
information always count.

**New tests have to be able to fail.**

<img src="images/bite.png" width="100%" alt="Would your new test notice if the fix was missing? A test that passes on both the new and the old code missed the problem, proves nothing and is sent back. A test that passes on the new code and fails on the old code is accepted.">

**Weaker tests need a reason.** Removed tests, changed assertions, skips and silenced warnings are listed. Each is undone
or explained, and the explanations go in the pull request.

**It knows when to stop.** After the same failure three times, or three rejections in a row, it stops and asks you.

In Claude Code, a hook backs this up. While a task is open, opening a pull request or pushing to your main branch is
refused until the checks and reviews are done. A merge is refused while GitHub's own checks are failing or still running.

**Skipping shows.** The report lists each step with what shows it was done, or why it was skipped. `lifecycle used --show` counts the commands, guides and agents that were really used. It notes names only, in your copy of the project, and sends nothing.

**Check it without trusting the agent.** Reviews and approvals are recorded by the agent, so they're notes, not proof. Run
`python3 skills/ai-agent-lifecycle/scripts/lifecycle.py audit origin/main` on the finished branch, yourself or in CI. It works out the
risk, the reviewers and the weakened tests from the code alone. On GitHub, also protect your main branch and require a person's approval. That's the real lock.

## Let the code hold the rules

Every rule goes as high on this list as it can, because each step down costs more. It's Lauren Tan's pyramid, from [pstack](../CREDITS.md).

1. **The code itself.** Clear borders and one way to do each job. Agents copy what they see.
2. **Checks that run by themselves.** Types, lint rules, tests. They cost no tokens until one fails, and the message says what to do instead.
3. **Showing that it works.** The script uses the real thing and keeps the answer.
4. **Written rules.** Every session pays to read them, so the script says so when `AGENTS.md` grows.
5. **A reviewer, then you.**

[How it's done](../skills/ai-agent-lifecycle/references/guardrails.md), for eight kinds of project.

## Test it like a person would

Testing is part of Code and Inspect, not a step of its own, because it has to happen while each piece is built and again before review.
The agent writes tests that stay, and also uses the thing itself.

**For websites and web apps, that means Playwright.** Its MCP server gives the agent a real browser to click and type in. It needs Node 20 or later:

```
claude mcp add playwright -- npx -y @playwright/mcp@0.0.88 --isolated
codex mcp add playwright -- npx -y @playwright/mcp@0.0.88 --isolated
```

The agent does the main task as a new user, tries to break it, and turns what it finds into Playwright tests. Without the server, it writes a short
Playwright script instead, or says nobody has tried it in a browser. If your project has a Playwright config, `init` adds those tests to the checks.

**It shows, and doesn't only say.** `lifecycle tried "<what>" --run "<command>" --expect "<text>"` lets the script do the trying and keep the answer. After a fix, `--again` repeats them all without an agent. Once a project has written down how to
start and use it, a bigger change isn't ready until each "done" point was shown on that exact version.

**It tries what goes wrong halfway.** A full disk, a dropped connection, a double press, a file cut in half, a number with twenty digits, the
same thing open in two tabs, on two devices, or by a second person on the same computer. One
[short list](../skills/ai-agent-lifecycle/references/halfway.md) is used when the code is written, when it's reviewed and when a whole project is checked.

**Everything else gets its own tool:** the simulator and XCTest for iPhone, iPad and Mac apps, an emulator for Android, the real command for a
command-line tool, real requests for an API.

## Shorter output

One outside program can help an agent read less. It's optional. The agent offers it when it would help, and you decide.

- **[rtk](https://github.com/rtk-ai/rtk)** (Apache 2.0, with a part under BUSL 1.1 that's free to use) trims what commands print. Setting it up changes
  your Claude Code settings for every project. Reviewers are told to turn it off for diffs and tests, because it cuts long diffs.

**Write less code** comes from [Ponytail](https://github.com/DietrichGebert/ponytail): use what exists before writing something new, never trim safety to do it, and mark a
deliberate shortcut with its limit. Monitor looks for those marks later.

## Checks, deployments and connected tools

- **[Pipeline](../skills/ai-agent-lifecycle/references/pipeline.md):** the same full check on every pull request, outside actions pinned to a commit, no live keys, and proof that the check can
  fail. Then a deployment for what you're building: website, server, app store or package. On GitHub, blocking a merge until checks pass needs a paid
  plan for [private repositories](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), and the guide says so instead of pretending.
- **[Watching](../skills/ai-agent-lifecycle/references/watching.md):** a few signals about what people feel, alerts only when someone should act, and a failure on purpose to see them work.
- **[Connected tools](../skills/ai-agent-lifecycle/references/connect.md):** which tool helps at which step, the least access that works, and what to plan when your app uses an outside service.

These are guides for the agent, written from the official docs in December 2026.

## Release, then monitor

You say yes to every release. Before that, the script wants the steps to undo it, and a number to watch that means stop.
If it breaks for real users, the agent puts stopping the harm first and finding the cause second. Afterwards, the release stays open on the list until someone writes down how it went.

**Did the update fix it?** With reviews from before and after a release, a script compares how often each complaint comes up. This is its real output for the made-up reviews:

```
$ python3 skills/ai-agent-lifecycle/scripts/reviews.py compare --app NoteFast --since 2026-07-05 --themes examples/made-up-themes.json
NoteFast, before and after 2026-07-05
Too few to conclude anything: 6 reviews before, 2 after.

| Complaint | Before | After |
|---|---|---|
| Loses work when it closes | 3 of 6 (50%) | 0 of 2 (0%) |
| Search can't see inside notes | 1 of 6 (17%) | 1 of 2 (50%) |
| Sudden subscription | 0 of 6 (0%) | 1 of 2 (50%) |

Fewer complaints isn't proof the release did it. Something else may have changed, and new reviews have to be put in the groups first.
```

## What I measured

Most of this runs without a model, so you can repeat it. Details are in [docs/results.md](results.md).

- **What it costs you:** on 900 real commits from click, Express and Cobra, 23% would have needed your yes for being high
  risk, most of them in Express. 11% would have needed a written reason for a weaker test.
- **What it catches:** of 18 shortcuts I planted, the script stopped 15. Checking only that the tests pass stopped 3. I wrote the
  cases myself, so treat that as a check of the design, not a score.
- **Security:** I planted 22 holes in two small projects. The script alone called in the security engineer for 17. One fresh agent with
  the checklists found all 22, and one with our older, shorter guide found 21. That's one run each, on obvious holes, so most of the credit goes to the model.
- **Code review:** on one small change with 13 planted problems, a fresh agent with the new review guide found all 13. So did one with our
  older guide. One run each, so it isn't shown to find more.
- **The feature map:** I wrote maps for four real projects in Go, Kotlin, Dart and Python, then replayed 791 later commits. Seven would have needed a map
  edit. Starting from one changed file, the map led to 68% to 100% of the others, against 23% to 41% for looking in the same folder. It does that by
  pointing at more files, and in the smallest project it pointed at most of them.
- **What a command costs to read:** run once each, the 43 commands went from about 225,000 tokens of instructions to 67,000. Finding a bug went from 4,424 to 991. A whole run shrinks far less, because most of it is your code and the answer.
- **What it loads:** about 9,200 tokens of instructions to take an ordinary change from Scope to Release, and about 1,000 more to make or change a feature map.

## What it can't do

- The feature map is only as good as what's written on it. Two pieces it calls separate can still clash, so run your tests after each merge.
- A clean security review means nobody found a hole, not that there isn't one.
- It can't tell a right answer from a wrong one that the tests agree with. A hard-coded result and a hidden error
  both got past the script. That is what the reviewer is for.
- It makes the agent answer whether a mockup, diagram or docs are needed. It can't tell whether the answer was a good
  one. The reviewer is asked to judge that, and the reasons are in the report.
- Its complaint counts are only as good as the reviews you give it, and an agent decides which ones belong together.
- It doesn't deploy, submit or announce anything. It prepares, and asks.
- "The new test fails on the old code" can mean only that something couldn't be imported. A test that runs the new code
  and checks nothing gets past the script. Reviewers are shown how it failed and asked to judge.
- It is a guard rail, not a lock. An agent set on cheating could record a fake review or a fake yes from you. What it waived, and what it
  was told, is printed in the report, so read the report.
- `bite` runs the old code in a separate folder. A package installed in editable mode may load the new code there
  and give a wrong "no". Point `test` in `.ai-agent-lifecycle/config.json` at a command that uses the local folder.
- `bite` can also give a wrong "no" when your own server is running and Playwright reuses it, because the tests then meet the new code. Stop your
  server first.
- `init` runs nothing, but `check` and `bite` run the commands in `.ai-agent-lifecycle/config.json`. Treat that file in a
  stranger's repo like any other script.

## Questions

**Is this for building AI agents?** No. It's for using a coding agent, such as Claude Code, to build ordinary software.

**Can an AI agent validate an app idea?** It can gather evidence quickly: rivals, prices and what their users complain about.
It can't tell you whether people will pay. Validate ends with the cheapest way to find that out.

**How do I analyze competitor app reviews?** Export them to a CSV with a review tool, then run `/lifecycle:validate`. You get
each complaint with its count, dates and sources, and an answer for your own product.

**How do I stop an AI coding agent from saying it's done when it isn't?** Tie the claim to something it can't just say. Here,
the pull request waits until the tests and reviews all match the current code.

**Does it work with Codex, Gemini CLI, Cursor or Copilot?** It installs in all of them. The install table says what each one
gets. The hook that holds back unreviewed pull requests is only for Claude Code.

**Do I have to use all eight steps?** No. The agent says which step it starts at. A small fix still gets a one-line design
decision, the project's tests, and one reviewer.

## Working on AI Agent Lifecycle

```
python3 tests/run.py            # 127 tests, most against real git repositories
python3 bench/planted.py        # the planted shortcuts
python3 bench/holes.py          # the planted security holes
python3 tools/package.py        # update the files for other agents
```

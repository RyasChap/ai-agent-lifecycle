<div align="center">

<img src="docs/images/icon.png" alt="AI Agent Lifecycle logo, a white face between two curly braces, on black with an orange and blue glow" width="112">

# AI Agent Lifecycle

*Take your idea to launch, one step at a time.*

<img src="docs/images/badges.svg" alt="Works with Claude Code, Codex, Cursor and 70+ more. MIT license.">

</div>

<img src="docs/images/banner.png" alt="AI Agent Lifecycle. The whole software development lifecycle for coding agents, from first idea to after launch. The eight steps are listed beside it: /Validate, /Scope, /Design, /Architect, /Code, /Inspect, /Release and /Monitor." width="100%">

**It's one plugin for the entire job.** Not a pile of separate skills to find and install. You install it once, use all of it or a single command, and it does the research, the plan, the mockups, the code, the tests, the security checks, the launch and the user feedback. It knows which part comes next, so you don't have to.

**Bring any idea:** an app, a website, a single web page, an online shop, a tool or an API.

**Use any agent:** Claude Code, Codex, Cursor, Gemini, Copilot, Windsurf, Cline, OpenCode and [70 more](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

<img src="docs/images/one.png" alt="One plugin for the entire job. Before you build: rival research, what reviews say, mockups, architecture plan. While it builds: code, tests, bug checks, security. Launch and after: deployments, user feedback, alerts, what's next." width="100%">

AI Agent Lifecycle gives your coding agent the commands and skills to work like an entire team: product, design, engineering, security, operations, support and go-to-market. It covers the entire software lifecycle: checking the idea, planning, design, code, tests, reviews, launch and what comes after. It's built so you can move quickly and trust the work your agent does.

Use it to start something new or on an app you already have. For a new idea, your agent asks who it's for, whether it already exists, what could go wrong and how you'll know it works. For an existing app, it reads your code before changing anything.

It only loads the guide for the step you're on, so having everything in one place doesn't fill up your agent's memory.

## Start here

You need git and Python 3.9 or later. It's free, there's no account, and its scripts only go online for the GitHub board, to open a page you ask them to check, or to see what your teammates pushed.

1. Install it. This works for more than 70 agents, needs [Node](https://nodejs.org), and asks which of yours to add it to:

   ```
   npx skills add RyasChap/ai-agent-lifecycle
   ```

   Only want one step? [Pick it here](#just-one-step).

   In Claude Code, install the plugin instead, and you get the slash commands too:

   ```
   /plugin install lifecycle --marketplace RyasChap/ai-agent-lifecycle
   ```

2. Tell it your idea, in your own words:

   ```
   Use AI Agent Lifecycle to validate a habit tracker for shift workers
   ```

   With slash commands, that's `/lifecycle:validate a habit tracker for shift workers`.

3. Lost, or coming back later? Ask *"What's next?"*, or use `/lifecycle:next`.

### Use the commands you need, on their own or together

Every command does one job and works by itself. Pick one, pick a few, or go through all eight steps.

| You want to | Use |
|---|---|
| Shape a rough idea | `/lifecycle:idea` |
| Be asked the right questions | `/lifecycle:interview` |
| Take an existing product apart, and learn how it works | `/lifecycle:reverse` |
| Check if it's worth building | `/lifecycle:validate` |
| Split it into small pieces | `/lifecycle:plan` |
| Build the next piece | `/lifecycle:code` |
| Prove it works | `/lifecycle:test` |
| Understand code you didn't write | `/lifecycle:understand` |
| Ask why you decided something | `/lifecycle:recall` |
| Find out why it broke | `/lifecycle:fix` |
| See what a change could break | `/lifecycle:impact` |
| Review a change before you merge | `/lifecycle:review` |
| Make the code simpler | `/lifecycle:simplify` |
| Give it a better shape across many files | `/lifecycle:refactor` |
| Make it faster | `/lifecycle:speed` |
| Check that everyone can use it | `/lifecycle:accessibility` |
| Check that your AI gives good answers | `/lifecycle:evals` |
| See what goes on inside a web page | `/lifecycle:browser` |
| Find bugs and leaks, worst first | `/lifecycle:audit`, `/lifecycle:security` |
| Write the docs, and keep them true | `/lifecycle:docs` |
| Set the bar for "good enough" | `/lifecycle:standards` |
| Keep branches, commits and versions tidy | `/lifecycle:git` |
| Track the work as a list, a board or a roadmap, and in sprints if you like | `/lifecycle:sprint` |
| Decide what to charge, and take payments | `/lifecycle:pricing` |
| Get found in search and the app stores | `/lifecycle:seo` |
| Go live, with a way back | `/lifecycle:release` |
| Release to a few people first | `/lifecycle:rollout` |
| Hear about problems first | `/lifecycle:alerts` |
| See what to fix or build next | `/lifecycle:monitor` |

It notices, too. Once it's clear that you only use a few, it stops suggesting the others. Say no to something, like the board, and it won't ask again. That memory stays on your computer.

You don't have to remember commands. Asking in words works too: *"Use AI Agent Lifecycle to add CSV export."* That's how it works in every agent without slash commands. [Every way to install it](#every-agent).

## The eight steps

| | Step | What you get |
|---|---|---|
| 1 | **Validate** | Your rivals, how they work, what people dislike about them, and whether it's worth building |
| 2 | **Scope** | Who it's for, what's in, what's out, and what "done" means |
| 3 | **Design** | Mockups, diagrams or docs, only the ones you need |
| 4 | **Architect** | The parts it's made of, the risks, and what to build first |
| 5 | **Code** | One small working piece at a time, each with a test |
| 6 | **Inspect** | The work tested and reviewed, with security checks where they matter |
| 7 | **Release** | Automatic checks, a deployment you say yes to, and a way to undo it |
| 8 | **Monitor** | What broke, what people say, what they really do, and what to fix or build next |

Start wherever you are, and stop when you have what you need. A small fix can start at Scope and skip most of this.

## Before you build

### Find out if it's worth building

`/lifecycle:validate` looks up your rivals: what they cost, what they do well, when they were last updated and what none of them does well. Then it reads their bad reviews, groups the complaints and says what yours would do about each one.

<img src="docs/images/research.png" alt="Find out what people dislike about your rivals. An example with made-up reviews. It loses my notes, 3 bad reviews: save as you type. Search misses things, 2 bad reviews: search every word. Sudden subscription, 1 bad review: think about it later." width="100%">

A script does the counting and checks every quote, so your agent can't make up a complaint. You end with a yes, a no or "change the idea", and the cheapest way to check it with real people.

**You bring the reviews,** because the app stores' terms restrict copying them automatically. Your agent walks you through it, or you can do it now:

| Whose reviews | How to export them |
|---|---|
| **A rival's,** App Store or Google Play | Sign up for [Appfigures](https://appfigures.com), go to **Manage**, **Tracked Apps**, **Add Competitors**, then download its reviews as CSV. Or use the **Export** button in [AppFollow](https://appfollow.io)'s Reviews Feed. Check that the plan you pick exports rivals' reviews |
| **Yours,** Google Play | In [Play Console](https://play.google.com/console), go to **Manage account**, **Play apps reports**, **Reviews**, then pick the app and month |
| **Yours,** App Store | App Store Connect has no download button that I could find. Use one of the two tools above, or your agent can help you use Apple's own API |
| **A website or service** | Paste what people say on places like G2, Trustpilot or Product Hunt |

Then give your agent the file: *"Here are the reviews for my biggest rival."* [All the steps are here](skills/ai-agent-lifecycle/references/exporting-reviews.md). No file? You still get the rivals and a verdict. The examples in the picture are made up.

**People complain outside the stores too.** Your agent searches Hacker News, Stack Exchange and GitHub issues, which have free APIs, and looks for people who'd prove your idea wrong as well. Each post keeps its link, and the script counts them apart from the reviews. Reddit and YouTube don't let programs read them without permission, so you open those threads and paste what matters. [How it works](skills/ai-agent-lifecycle/references/listening.md).

### Start from a product you already know

Have an app you love, a rival to beat, or an old product of your own with no source code left? Bring that instead of an idea.

<img src="docs/images/reverse.png" alt="Bring a product. Learn how it works. An example with a to-do app. Turns a note into tasks: keep. Reads one note at a time: do better. Sorts by date: leave out. Each one says how your agent knows: tried it, read it in the code, or a guess." width="100%">

```
/lifecycle:reverse how does this app decide what to show first?
```

Your agent uses the product, reads what's public and looks at what the page loads. If it's yours, or you have permission, your agent can open it up too, with [REA](https://github.com/morluto/rea). You get one page: what the product does, the rules behind it, and what to keep, do better or leave out. That goes straight into Validate and Scope.

The guide tells your agent to learn from how a product behaves, never to copy its code or get past a login or copy protection. [How it works](skills/ai-agent-lifecycle/references/reverse.md).

### See how the best ones look

Before you design anything, look at how good products handle the same moment, such as signing up or paying. Start with one of these:

| | Good for |
|---|---|
| [Mobbin](https://mobbin.com) | Screens and whole flows from phone and web products |
| [Refero](https://refero.design) | Websites, landing pages and dashboards |
| [ScreensDesign](https://screensdesign.com) | Recordings of iPhone apps, including first-run screens and paywalls |
| [21st.dev](https://21st.dev) | App screens, websites and ready React parts |
| [SaaSpo](https://saaspo.com) | Software websites: landing pages, pricing pages, first screens |
| [Land-book](https://land-book.com) | Websites of every kind, down to single sections |
| [Toolfolio](https://toolfolio.com) | Finding a tool for almost any job |

Browse them yourself, or connect one so your agent can search it, which needs a paid plan. It compares three to five products, and notes what they share and what they all get wrong. It borrows ideas, not artwork.

### It asks before it builds

You know things your agent doesn't: who it's for, what you can spend, which tools you already use. So for something new, Scope starts with an interview. It asks one question at a time, in plain words, and gives you the answer it would pick and why. For example, which database to use, and what that choice means later.

Say "you choose" when you don't mind, or "enough" when you're done. Then it writes a short **spec**: who it's for, what version one does, what's left out, what you decided and what's still a guess. Nothing gets built until you say yes to it. The plan comes from the spec, and reviewers check the work against it. You can also start it yourself by saying *"interview me"*.

### See it before it's built

If there's a new screen or page, your agent makes a mockup you can open in your browser, and waits for your yes before it builds. If several parts have to work together, it draws how they connect. You get a choice of looks, and your own taste beats its suggestions.

<img src="docs/images/design.png" alt="See it before it's built. An example: a mockup of a habit app's screen, and a diagram of how the parts connect, from the phone app to your server to the database." width="100%">

`/lifecycle:design` picks what's worth drawing, and `/lifecycle:architect` plans the parts, where your data lives, what could go wrong and what to build first. A tiny fix gets neither.

Not happy with a screen? Say `/lifecycle:design make it bolder`, or calmer, simpler, easier to read or livelier. Your agent changes that one thing and leaves the rest alone. It can also draw a picture or a short demo of your product for a landing page, and point out the habits that make a page look AI-made.

## While it builds

### It can run by itself

<img src="docs/images/loop.png" alt="The agent does the work. You decide. You set the goal. The agent builds, tests, gets a review and fixes what it finds, and repeats until done. You say when it goes live." width="100%">

Once there's a plan, your agent can work through it without you:

```
/lifecycle:loop
```

It builds a piece, tests it, has a second agent review it, fixes what that one found, and goes on to the next. It stops when the plan is done, when it's stuck, when it has used up the rounds you gave it, or when something needs your yes. Merging and going live always do.

A script decides whether to go round again, not the agent that did the work.

### It plans like a small, senior team

<img src="docs/images/story.png" alt="Every piece is a clear hand-off. An example card: Download my list, 2 points. Product manager: I want my list as a file, so I can share it. Engineer: reuse the list we already save. Tester: does the file open? What if it fails?" width="100%">

Your spec becomes user stories. Your agent writes them as the product manager first: who wants it, why, and how you'll know it works. Then as the engineer: what to reuse, what to look out for, and how big it is in points. Anything that comes out at 8 points or more gets split before anyone starts, or has to say why it can't be. So a fresh agent can pick up a story and build it without asking you everything again.

**It keeps the team small.** Planning takes no extra agents. A small story gets one builder and one reviewer, who looks at it as a developer, a security engineer, a designer and support. Only big or risky work gets a separate reviewer for each.

### Or run several agents at once

<img src="docs/images/team.png" alt="Run a whole team of agents. An example: you make the plan. Three agents each build one piece at the same time: Search, Sharing and Export. Each piece is checked. You merge." width="100%">

```
/lifecycle:team
```

You say yes to the plan. Then the agents build at the same time, each on its own piece and in its own copy of the code. The team can be as big as your computer and your plan allow. Different agents check each piece, and the finished ones line up for you to merge, one at a time.

- It only hands out pieces that don't touch each other on the feature map.
- If two agents change the same file anyway, it tells you.
- After each merge, the next piece is brought up to date and checked again.

**That last check matters.** The first time I ran it, on a small to-do app, three features were built and approved separately. Then the check after a merge found that two of them broke each other: a double tap on a task could start a download. It went back to be fixed before it was merged.

A team finishes sooner, but it uses your plan or credits faster too, because every builder and reviewer is an agent of its own. It tells you roughly how many runs to expect before you say yes. Not in a hurry? The loop does the same work one story at a time.

### Work on it with other people

Each person has their own copy of the project and their own agent. One can use Claude Code and another Codex or Cursor. Ask for it once, *"set this up for the three of us"*, and:

- **You see who has what.** Start a piece and the plan says it's yours. A teammate's agent sees that as soon as you push, and offers them something else.
- **You share the thinking.** The spec, the plan, the decisions and the map are files in your project, so nobody's agent starts from zero.
- **You choose who says yes** to risky plans and releases. Their name goes with it.
- **Your own rules win.** Write down how your team works, and every agent follows the same page.

One person's checks never count for someone else: a teammate still looks before you merge. It works through git, so there's no server and no account, and nobody sees a piece until it's pushed. [How it works](skills/ai-agent-lifecycle/references/sharing.md).

### You can track it, as loosely or as closely as you like

Each piece of work gets a title, a description and story points. Keep them as a plain task list, or follow them on a board or a roadmap. Want to be more agile? Run sprints, with a capacity and a velocity.

<img src="docs/images/board.png" alt="Follow the work on a sprint board. An example with four columns. Todo: Search. Building: Discount codes. Waiting for you: Pay by card. Done: Sign in, Cart." width="100%">

```
/lifecycle:sprint
```

**On a board,** it turns the plan into cards on GitHub, one for each story, with its points, and moves them as the work moves. So you can see from your phone what's being built and what's waiting for you. A card reaches Done only when its work is merged.

**The board keeps itself up to date.** After each check, test and review, your agent updates the card it belongs to:

- **Where it is.** Work that was dropped goes back to Todo, and a merge that was undone reopens the card.
- **What it says.** If the story, the points or the acceptance criteria change in the plan, the card changes too. If you edit a card yourself, your agent keeps your words and asks.
- **What it is.** A bug that turns out to be a feature becomes one, with the right label, the right details and a note saying why. That works between features, bugs and chores, in any direction.
- **How testing went.** One note on each card says what was tried, what happened, which checks passed and what the reviewers said. Security details and anything that looks like a password stay off the board.

It asks before it makes anything, because each card is a GitHub issue, and in a public project anyone can read those. Already have a board? It can use that one. You need GitHub's [`gh`](https://cli.github.com) tool.

**Plan in Jira instead?** Say so. Your agent turns the plan into Jira issues with story points and due dates, then moves them as the work moves. It goes through [Atlassian's own connection](https://github.com/atlassian/atlassian-mcp-server), so you sign in with Atlassian and this plugin never sees your login. Points need estimates turned on in your Jira project's settings. It's new, and has been tried on one real Jira project so far.

**Or in Linear?** The same, through [Linear's own connection](https://linear.app/docs/mcp). A label says whether an issue is a feature, a bug or a chore, because Linear has no types. Points need estimates turned on in your team's settings. It has been tried on one real Linear team so far.

**Or in Asana?** The same, through [Asana's own connection](https://developers.asana.com/docs/using-asanas-mcp-server). Each piece is a task that moves from section to section, and Asana's free plan is enough. Its points and type are in the text of the task. It has been tried on one real Asana project so far.

**Or in ClickUp?** The same, through [ClickUp's own connection](https://developer.clickup.com/docs/connect-an-ai-assistant-to-clickups-mcp-server). Each piece is a task whose status changes as the work moves. ClickUp's free plan is enough for a small plan, at 100 calls a day. Points and start dates changed in ClickUp don't come back to the plan. It has been tried on one real ClickUp list so far.

**Every card has what a builder needs:**

| | What's on it |
|---|---|
| **Feature** | The user story, acceptance criteria, how to build it, points |
| **Bug** | What happens, steps to see it, what should happen, where, how sure, acceptance criteria, points |
| **Chore** | The reason, acceptance criteria, points |

It can also add matching forms to your GitHub project, so the bugs and ideas other people send in arrive the same way.

**Work in sprints?** It fills one with what fits, then shows what's done, what's left and your velocity: the points finished each day. Only merged work counts, with dates from git. After a few sprints, it
plans the next one from what you really finished.

**How long will it take?** The same command makes a roadmap: a start and due date for each piece, worked out from its points and your pace, and about when the whole project is done. On a GitHub board it gets its own
Roadmap view. Until three sprints have finished it says it's a guess, and it always gives a later date too. Drag a date yourself and it stays yours.

### It keeps you posted, and catches what's missing

<img src="docs/images/update.png" alt="It catches what never got built. An example: you asked for search, nobody planned it. Discount codes, marked done, not merged. Sign in, built and merged." width="100%">

```
/loop 30m /lifecycle:update
```

Every half hour, for as long as your session is open, you hear what's new, what's stuck and what needs you. It checks the work against what you asked for in the spec. So if something was promised and never planned, or marked done and never merged, you find out now and not after launch. Nothing new? You get one line. It can post updates on your board too, if you say yes.

### It remembers your project

Start a new chat and your agent has forgotten everything. So it searches and reads its way back in, every time, and you pay for that in tokens. This gives every project a memory that outlives the chat, from a single page to a big app. It's kept in files, so a new session, another agent or another person can pick up where the last one stopped:

<img src="docs/images/memory.png" alt="Your project's memory, in layers. At the bottom, your code. Above it, the code map: what calls what, made by graphify. Then the feature map: what your product does. On top, your decisions: what you chose and why." width="100%">


- **A feature map:** what your product does. One short text file for each feature, with where its code is, what data it owns, what it needs and the rules it must never break.
- **A code map:** what's in each file, and what calls what. It's made by [graphify](https://github.com/Graphify-Labs/graphify), a free tool that reads code on your computer. Your agent asks before installing it, and keeps the map up to date.
- **Your decisions:** the spec, the plan, and what you chose and why, so nobody asks you twice. Change your mind and the old choice stays, marked with what replaced it.
- **Your past chats:** ask "why did we drop that?" and get what was said, with the day it was said. This part uses [Funes](https://github.com/huggingface/funes) by Hugging Face, a free tool that keeps your old sessions on your computer. Your agent asks before you add it.

Your agent looks things up there first, then opens only the files it needs.

<img src="docs/images/map.png" alt="Change one feature, see what it touches. An example shop: you're changing Checkout. Cart, Payments and Receipts are linked to it, so check them too. Search and Reviews aren't affected." width="100%">

- **Before a change,** your agent looks up that one feature and sees what else could break.
- **When you plan,** it tells you which pieces don't touch each other, which is how the team knows what to hand out.
- **At review,** the pull request says which features changed and which others to try.
- **It stays true.** New code has to belong to a feature before the work counts as ready.

It works for any platform, stack or language, because it's only text, file names and git. To make one, or to look something up:

```
/lifecycle:map
/lifecycle:map checkout
/lifecycle:recall why we dropped sign-in with email
```

It's meant to help you ship more, smaller pull requests.

### It works with your tools, and suggests some

<img src="docs/images/connect.png" alt="Works with whatever you use. A wall of product names that runs off every edge, such as Salesforce, Figma, Vercel, Shopify, Supabase, Jira, Stripe, Sentry and Notion." width="100%">

If your agent is connected to a tool, through MCP, a connector or a command such as `gh`, it uses it at the step where it helps. Haven't picked any yet? These are good places to start:

| For | Try first |
|---|---|
| Design ideas | [Mobbin](https://mobbin.com), [Refero](https://refero.design), [ScreensDesign](https://screensdesign.com), [21st.dev](https://21st.dev), [SaaSpo](https://saaspo.com), [Land-book](https://land-book.com), [Toolfolio](https://toolfolio.com) |
| Product videos and motion | [Prompt Motion](https://prompt-motion.com), [Remotion](https://www.remotion.dev), [HyperFrames](https://github.com/heygen-com/hyperframes), [Motion Canvas](https://motioncanvas.io), [Rive](https://rive.app) |
| Testing every change | [GitHub Actions](https://github.com/features/actions), [GitLab CI/CD](https://docs.gitlab.com/ci/), [CircleCI](https://circleci.com), [Buildkite](https://buildkite.com), [Bitrise](https://bitrise.io) |
| Putting a website or web app online | [Vercel](https://vercel.com), [Netlify](https://www.netlify.com), [Cloudflare](https://www.cloudflare.com), [Render](https://render.com), [Railway](https://railway.com), [Fly.io](https://fly.io) |
| Database and sign-in | [Supabase](https://supabase.com), [Firebase](https://firebase.google.com), [Neon](https://neon.com), [Convex](https://www.convex.dev), [PlanetScale](https://planetscale.com), [MongoDB Atlas](https://www.mongodb.com/atlas) |
| Hearing about errors | [Sentry](https://sentry.io), [Rollbar](https://rollbar.com), [Better Stack](https://betterstack.com), [GlitchTip](https://glitchtip.com), [BugSnag](https://www.bugsnag.com) |
| Seeing what people do | [PostHog](https://posthog.com), [Microsoft Clarity](https://clarity.microsoft.com), [Google Analytics](https://analytics.google.com), [Mixpanel](https://mixpanel.com), [Amplitude](https://amplitude.com), [Plausible](https://plausible.io) |
| Building inside a product | [Salesforce](https://developer.salesforce.com), [Shopify](https://shopify.dev), [HubSpot](https://developers.hubspot.com), [ServiceNow](https://servicenow.github.io/sdk/), [Power Platform](https://learn.microsoft.com/power-platform/developer/), [Jira and Confluence](https://developer.atlassian.com/platform/forge/) |

None come built in, you don't need all of them, and whatever you already use wins. [How to choose, and what to set up first](skills/ai-agent-lifecycle/references/tools.md). To see what would help your project:

```
/lifecycle:connect
```

It suggests at most two, says what each could see or change, and connects nothing until you say yes. It also plans the services your idea itself needs, such as payments or sign-in.

**Building inside Salesforce, Power Platform, Shopify or a product like them?** Your agent uses that product's own command line, MCP server or connector. It works in a test copy, runs the tests there, and touches the live one only after your yes. [How that works](skills/ai-agent-lifecycle/references/platforms.md).

### It tries your idea, not just its tests

Your agent writes tests as it builds. It also tries the result the way a person would. For a website, that means opening it in a real browser, clicking around and looking at what happens.

<img src="docs/images/browser.png" alt="Tests passed. The app didn't. A real screenshot of a tip calculator, where typing fifty gives Tip: $NaN." width="100%">

"NaN" means "not a number". I left this bug in a small example page on purpose, and you can [run it yourself](examples/tip-calculator/README.md).

The browser part is optional. It uses [Playwright's MCP server](https://github.com/microsoft/playwright-mcp) and needs Node.js 20 or later. To add it to Claude Code, paste this into your terminal:

```bash
claude mcp add playwright -- npx -y @playwright/mcp@0.0.88 --isolated
```

Without it, your agent writes a browser test script instead, or tells you that nobody has tried it in a browser.

**To see underneath the page,** `/lifecycle:browser` uses [Chrome's own developer tools](https://github.com/ChromeDevTools/chrome-devtools-mcp). It reads every request and error message, slows the connection down, goes offline halfway
and double-clicks every button that pays or saves. It also searches what the page sends, prints and stores for keys and personal data. What it finds becomes a test that stays.

Then the work gets reviewed, with three separate questions: is it what you asked for, does it work, and does it fit your project's rules?

**Your own review rules** go in a file called `REVIEW.md`: what counts as serious, what to skip and what to always check. Reviewers read it from your main branch, so a change can't loosen its own review. Claude Code's reviews read the same file.

**Want a second pair of eyes?** With your yes each time, it can ask a model from another company, such as Codex or Gemini, to look for what it missed. Then it checks every point itself.

**Not sure about a decision?** `/lifecycle:committee` asks a product manager, a developer, a marketing lead and a customer support lead, all played by your agent, then gives you one recommendation.

<img src="docs/images/committee.png" alt="One question. Four senior people. One recommendation. Product manager: does it solve a real problem? Developer: will it work, and can we undo it? Marketing lead: would anyone choose it? Support lead: who gets stuck, and who helps?" width="100%">

### It thinks about support while it builds

Every new feature gets a look from a customer support lead, played by your agent. What will people ask first? Does the error message tell them what to do? Is there a way out when they get stuck? The answers go on the feature map, so help is ready on launch day.

On the small to-do app I test with, three features had already passed every other review. The support lead turned the app off, pressed Download, and nothing on the page said what went wrong. That's a message to support, caught before anyone had to send it.

### It finds bugs and leaks, worst first

Every change is checked for bugs before it's called done. To check a whole project, `/lifecycle:audit` gives you one list: bugs, leaks, risky code with no test, and code you could delete. Each one says how sure the agent is: it made the bug happen, read it in the code, or only suspects it. Pick the ones you want fixed, and it turns them into tasks or a prompt for another agent. `/lifecycle:security` goes deeper on security before you launch.

<img src="docs/images/worst.png" alt="It finds the problems before your users do. An example: your secret key is in plain text and anyone can read it in the browser console, fix now. Two people can buy the last item, a bug in checkout, fix next. A button's label is cut off on small phones, can wait." width="100%">

The examples are made up. Real findings come with the file, the line and how it could really happen.

### It works like a careful senior engineer

Writing code is quick now. Knowing that it's right is the hard part, so that's where these guides go deep:

| | What your agent does |
|---|---|
| **Understands first** | Follows one real action through your code, and looks in the history for why it's like that |
| **Checks the reach** | Finds the one fact that makes a change safe, and proves it by running something |
| **Shapes the data** | Makes wrong states impossible, so there are fewer special cases to get wrong |
| **Hunts hard bugs** | Takes evidence from the running program for leaks, freezes and crashes, and stops guessing after two wrong fixes |
| **Moves code safely** | Records what it does now, changes it in small steps, and removes the old way at the end |
| **Doubts its numbers** | Runs before and after in turns, counts the errors, and names what still holds it back |
| **Learns from mistakes** | The second time something goes wrong, it adds a check that makes a third time hard |

There are more for speed, accessibility, APIs, moving off old systems, and apps that follow Apple's Human Interface Guidelines and Google's rules, down to the icon and store screenshots. Your agent opens one only when the work calls for it, so you get the depth without filling its memory on a small fix.

Some come ready to use:
- **An accessibility report.** One script opens your pages in light and dark, wide and narrow, and finds places the keyboard reaches that nobody can see. If it can't check a page, it says so.
- **A speed test.** One script opens a page as a mid-range phone would and names what people waited for. Give it the old and the new version, and it says whether the difference is real.
- **Your own rules, enforced.** Write down the numbers that matter to you. A script checks them, and catches an agent that lowers one to get past it.
- **Code to copy.** [Tested blocks](skills/ai-agent-lifecycle/references/patterns.md) for JavaScript, TypeScript and React: requests that don't hang, forms that don't pay twice, and saves that don't erase someone else's work. There's more for [security](skills/ai-agent-lifecycle/references/security-fixes.md), [speed](skills/ai-agent-lifecycle/references/speed-fixes.md) and [accessibility](skills/ai-agent-lifecycle/references/accessibility-fixes.md), and the security code is tested by attacking it.

### It aims for less code

Less code means less to read, less to break and less to fix later.

<img src="docs/images/lines.png" alt="Same job. Less code. An example: showing a price. 21 lines built by hand, 3 lines using what browsers have. Same answer 24 times out of 24." width="100%">

That's an example I wrote, and you can [run both versions](examples/less-code/check.mjs). To get there, your agent looks for a reason not to write anything new:

<img src="docs/images/less.png" alt="It looks before it writes. Nobody asked for it? Skip it. You already have it? Reuse it. Still need it? Write a little. It never trims security to save lines." width="100%">

- **It never cuts the important parts:** security, error handling, accessibility or the tests.
- **It marks its shortcuts.** Each one gets a note in the code saying when it stops being good enough, and the monthly upkeep looks for them.

These ideas come from [Ponytail](https://github.com/DietrichGebert/ponytail), which measured 53% less code [in its own tests](https://github.com/DietrichGebert/ponytail#numbers).

### It catches shortcuts

An agent that's stuck can skip the failing test, delete it, or change the answer it expects. The tests go green and nothing is fixed. A script looks for that, and asks for a reason you can read.

<img src="docs/images/shortcuts.png" alt="Tests can pass while the agent cheats, for example by deleting the test that failed. Out of 18 planted shortcuts, tests alone caught 3 and AI Agent Lifecycle caught 15. The author planted the shortcuts." width="100%">

[See all 18, including the three that got through](docs/results.md).

## Launch and after

### It checks every change, and you press go

<img src="docs/images/ship.png" alt="Every change is tested. You press go. Tests run, you try a copy, you say go live, it's watched, and if it's broken you go back." width="100%">

`/lifecycle:pipeline` sets up your CI/CD: tests that run by themselves on every pull request, and one repeatable way to go live. It works with what you have, whether that's GitHub Actions, a host such as Vercel, TestFlight or a package registry. It breaks a test on purpose to prove the check can fail, and it sorts out how to go back before you need to.

It never deploys without your yes and never asks for your keys in the chat.

### It goes live a few people at a time

<img src="docs/images/rollout.png" alt="Go live a few people at a time. An example: 5 percent, then 25, then 50, then everyone. At each step the new version is compared with the old one. Errors double? Take it back." width="100%">

`/lifecycle:rollout` plans it with you. A few people get the new version first. Your agent compares it with the old one, at the same hour, and you go on, wait or take it back. The numbers that mean "stop" are written down before you start, so nobody has to argue about them later.

It knows what Vercel, the App Store and Google Play can each do, and that a small site with few visitors doesn't need steps at all.

### You hear about problems first

`/lifecycle:alerts` sets up three things, as small as your project needs:

- **Errors:** what broke, for whom, and in which version.
- **Logs:** one line for each thing that happened, so one search tells the whole story. Never passwords or what people typed.
- **Alerts:** three to start with. It's down, it's failing, or the main thing stopped. Each has a card that says what it means, what to look at and how to undo it.

It sets each alert off once on purpose, so you know it reaches you.

**For errors, pick one.** All of these are free to start:

| | Good for | Free each month |
|---|---|---|
| [Sentry](https://sentry.io) | Most projects, in almost any language | 5,000 errors, one person |
| [Rollbar](https://rollbar.com) | A team, because the free plan doesn't limit people | 5,000 errors |
| [Better Stack](https://betterstack.com) | Errors, logs and "is it down?" checks in one place | 100,000 errors and 3 GB of logs, for personal projects |
| [GlitchTip](https://glitchtip.com) | Open source, and you can run it yourself | 1,000 errors hosted, or your own server |

### It monitors what you shipped

Going live is where you start learning. `/lifecycle:monitor` looks at three things together, because one alone misleads you:

| | Where it comes from |
|---|---|
| **Bugs:** what broke | Error reports and GitHub issues |
| **Feedback:** what people say | Store reviews, support messages and requests |
| **Usage:** what people really do | Your analytics: where they stop, and what nobody opens |

Then it groups what's the same problem and sorts it: broken for people now, fix next, worth building, or wait. The loudest person doesn't decide what you build. After an update, it checks whether the complaints stopped. A real pattern goes back to the first step, as the next thing that might be worth building.

<img src="docs/images/monitor.png" alt="After launch, it sorts what matters. Bug, checkout stopped working: fix now. Usage, most people quit at step two: fix next. Feedback, 11 people want dark mode: worth building?" width="100%">

**No analytics yet?** These three are popular and free to start. Pick one by what you want to know:

| | Tells you | Free |
|---|---|---|
| [PostHog](https://posthog.com) | What people do in your product: where they stop, who comes back, which feature nobody uses | 1 million events and 5,000 recordings a month |
| [Microsoft Clarity](https://clarity.microsoft.com) | Where people get stuck on a page, with heatmaps and recordings | All of it, with no traffic limit |
| [Google Analytics](https://analytics.google.com) | Where your visitors come from, and which ads or searches work | The standard version |

Your agent adds one only if you say yes. Then it helps you ask visitors for permission, keep personal info out of it, and track the few things that tell you if your idea is working. [How to choose](skills/ai-agent-lifecycle/references/tools.md).

It reads what you give it or have connected. It doesn't watch by itself, but [you can put it on a timer](skills/ai-agent-lifecycle/references/loop.md).

## What stays up to you

- **You say yes to every release,** and to risky changes such as sign-in, payments and deleting data.
- **You can overrule it.** If you don't want a mockup, say so.
- **It stops and asks** after failing the same way three times, instead of going round in circles.

## Good to know

- **It's broad, not the deepest at everything.** If you live in one framework, a skill made just for that will know more. The two work side by side.
- **It can't tell you if people will pay.** It ends the first step with the cheapest way to find out.
- **It's a guard rail, not a lock.** An agent that's set on cheating could record a fake review, so read its report.
- **Long output?** An optional tool, [rtk](https://github.com/rtk-ai/rtk), shortens what commands print. Your agent offers it when it would help.

[How it works](docs/how-it-works.md) has the measurements, and the full list of what it can't do.

## Every agent

| Agent | Install | What you get |
|---|---|---|
| Claude Code | `/plugin install lifecycle --marketplace RyasChap/ai-agent-lifecycle` | Everything: the skill, the slash commands and the hook |
| Codex | `codex plugin marketplace add RyasChap/ai-agent-lifecycle`, then `codex plugin add lifecycle@ai-agent-lifecycle` | The skill |
| Gemini CLI | `gemini extensions install https://github.com/RyasChap/ai-agent-lifecycle` | The skill and the slash commands |
| Copilot CLI | `copilot plugin marketplace add RyasChap/ai-agent-lifecycle`, then `copilot plugin install lifecycle@ai-agent-lifecycle` | The skill |
| Cursor, Windsurf, Cline, OpenCode, Kiro, Antigravity and [70 more](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) | `npx skills add RyasChap/ai-agent-lifecycle` | The skill |

Claude Code before 2.1.275 needs two steps: `/plugin marketplace add RyasChap/ai-agent-lifecycle`, then
`/plugin install lifecycle@ai-agent-lifecycle`.

Where there are no slash commands, ask in words: *"Use AI Agent Lifecycle to validate this idea."*

### Just one step

Each of the eight steps is also a skill of its own. It works alone, and brings the guides it needs:

| Step | Install |
|---|---|
| Validate | `npx skills add RyasChap/ai-agent-lifecycle --skill validate-idea` |
| Scope | `npx skills add RyasChap/ai-agent-lifecycle --skill scope-project` |
| Design | `npx skills add RyasChap/ai-agent-lifecycle --skill design-screens` |
| Architect | `npx skills add RyasChap/ai-agent-lifecycle --skill architect-system` |
| Code | `npx skills add RyasChap/ai-agent-lifecycle --skill code-feature` |
| Inspect | `npx skills add RyasChap/ai-agent-lifecycle --skill inspect-changes` |
| Release | `npx skills add RyasChap/ai-agent-lifecycle --skill release-safely` |
| Monitor | `npx skills add RyasChap/ai-agent-lifecycle --skill monitor-launch` |

The full plugin already has all eight, so pick one or the other. The full one also has the map, the board, the loop, the team and the slash commands.

## For developers

[How it works](docs/how-it-works.md) covers every command, the review and security checks, the hook, the measurements and the limits. [Results](docs/results.md) has the numbers in full. Ideas came from several projects, listed in [CREDITS.md](CREDITS.md).

**Want to help?** Try it on a real project and [tell me what went wrong](CONTRIBUTING.md). That's worth more than code right now.

[MIT licensed](LICENSE).

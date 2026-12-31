# AI Agent Lifecycle

*Take your idea to launch, one step at a time.*

AI Agent Lifecycle gives your coding agent the commands and skills to work like a senior engineering team. It covers the entire software lifecycle: checking the idea, planning, design, code, tests, reviews, launch and what comes after. It's built so you can move quickly and trust the work your agent does.

Use it to start something new or on an app you already have. For a new idea, your agent asks who it's for, whether it already exists, what could go wrong and how you'll know it works. For an existing app, it reads your code before changing anything. It's told to get your yes before anything is merged or goes live.

Use all of it, or only the commands you need, alone or with a team. Already building something, such as an app inside Salesforce or Power Platform? One command, such as `/lifecycle:review`, works in the project you have, with nothing to set up.

It's one skill with a guide for each job, and 43 slash commands. Your agent reads only the guides it needs.

## Try it

**Check an idea before you build it**

```text
/lifecycle:validate a habit tracker for shift workers
```

You get the rivals with links and dates, what people dislike about them, and a verdict: go, change the idea, or stop.

**Build one small piece, with a test**

```text
/lifecycle:scope add a CSV export to the task list
```

Your agent agrees with you what "done" means, then `/lifecycle:code` builds it and `/lifecycle:inspect` tests and reviews it.

**Find what's wrong in a project you already have**

```text
/lifecycle:audit
```

You get one list, worst first, with how sure your agent is of each. Nothing is fixed until you pick.

Asking in words works too: *"Use AI Agent Lifecycle to decide between these two designs."* Lost, or coming back later? Use `/lifecycle:next`.

## The eight steps

| | Step | What you get |
|---|---|---|
| 1 | **Validate** | Your rivals, what people dislike about them, and whether it's worth building |
| 2 | **Scope** | Who it's for, what's in, what's out, and what "done" means |
| 3 | **Design** | Mockups, diagrams or docs, only the ones you need |
| 4 | **Architect** | The parts it's made of, the risks, and what to build first |
| 5 | **Code** | One small working piece at a time, each with a test |
| 6 | **Inspect** | The work tested and reviewed, with security checks where they matter |
| 7 | **Release** | A deployment you say yes to, and a way to undo it |
| 8 | **Monitor** | What broke, what people say, what they really do, and what to do next |

Start wherever you are, and stop when you have what you need. Validate, Scope, Design, Architect, Code, Inspect, Release and Monitor are each a command, such as `/lifecycle:design`. Every command also works alone:

| You want to | Use |
|---|---|
| Shape an idea, or be interviewed | `/lifecycle:idea`, `/lifecycle:interview` |
| Learn how an existing product or code works | `/lifecycle:reverse`, `/lifecycle:understand` |
| Split work into pieces | `/lifecycle:plan`, `/lifecycle:sprint`, `/lifecycle:board` |
| Test, fix or review | `/lifecycle:test`, `/lifecycle:fix`, `/lifecycle:review`, `/lifecycle:impact`, `/lifecycle:browser` |
| Make code better | `/lifecycle:simplify`, `/lifecycle:refactor`, `/lifecycle:speed`, `/lifecycle:standards` |
| Check security, accessibility or AI answers | `/lifecycle:security`, `/lifecycle:accessibility`, `/lifecycle:evals` |
| Go live and stay live | `/lifecycle:pipeline`, `/lifecycle:rollout`, `/lifecycle:alerts` |
| Price it, and get found | `/lifecycle:pricing`, `/lifecycle:seo` |
| Remember what was decided | `/lifecycle:map`, `/lifecycle:recall`, `/lifecycle:docs` |
| Work with other people | Ask in words: *"Set this up for the three of us"* |
| Decide, or keep going | `/lifecycle:committee`, `/lifecycle:loop`, `/lifecycle:team`, `/lifecycle:update` |
| Tidy branches, or use the tools you have | `/lifecycle:git`, `/lifecycle:connect` |

## What this version is, and what it isn't

This is the guides-only version. It holds text and one picture: nothing that runs, and no server.

- **Nothing here can stop your agent.** The guides tell it to run the tests, look for weakened checks, get a review and wait for your yes. It writes down what it did, and you have only its word for it. Read the report before you merge.
- **It works by hand.** Your agent keeps the notes, counts the reviews and updates the board by hand, so it can make mistakes there.
- **It can't tell you if people will pay.** It ends the first step with the cheapest way to find out.

## What it reads, writes and sends

- **It sends nothing to its author.** There's no account, no analytics and no server behind it. Your chat and your code go to Claude as they always do.
- **It writes notes in your project,** in a folder called `.ai-agent-lifecycle/`: the plan, the decisions, the reviews you give it. They're ordinary text files that stay until you delete them. The guides say to keep secrets out.
- **It adds nothing to your computer.** No new programs or plugins, no changed settings, and nothing left running. If your project needs a new package, your agent says so first.
- **It can use what you already have.** When you ask, your agent may search the web, run your project's own tests, or read from tools you've connected, such as GitHub issues, app reviews or support messages. Those can include people's names.
- **It sends nothing by itself.** Pushing a branch, opening a pull request or releasing goes through your own accounts, and your agent asks first.
- **Security checks are for your own work.** The guide that tries to break in works only on a test copy on your computer, after your yes.

## Help

Something wrong, or an idea? [Open an issue](https://github.com/RyasChap/ai-agent-lifecycle/issues). Security problems: use "Report a vulnerability" on the repository's Security page. More at [aiagentlifecycle.com](https://aiagentlifecycle.com).

It was shaped by ideas from many projects, listed in the [credits](https://github.com/RyasChap/ai-agent-lifecycle/blob/main/CREDITS.md). MIT licensed.

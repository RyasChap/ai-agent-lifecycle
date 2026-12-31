# Several people on one project

Each person has their own copy, their own branch and their own agent, which can be a different one. Everything they have to agree on is in git, so nobody needs a server or an account.
For several agents working for one person, read `references/team.md` instead. Both together is fine.

**Only want a command or two?** Then skip this page. Nothing here is needed for `/lifecycle:review` or any other job on its own.

## Turn it on once

One person does this, after asking the others. No config yet? `lifecycle init` first.

    lifecycle share --approvers "Ana, Ben"

It changes `.ai-agent-lifecycle/config.json`. Commit that on a branch, and get it merged like any other change. `--approvers` is who can say yes to risky plans and releases. Leave it out, and anyone can, with their name on it.
`lifecycle share --off` turns it off.

**Everyone needs the skill, in the same version.** Pick one:
- **In the project.** `npx skills add RyasChap/ai-agent-lifecycle --project`, then commit the files it adds. Whoever pulls has it, whichever agent they use. One person updates it, for everyone.
- **Each person installs it** for their own agent. Less in git, but versions drift apart, and an older one won't show who took what.

## What's shared, and what isn't

| In git, for everyone | Only in one person's copy |
|---|---|
| The spec, the plan, the decisions, the map, the standards, the releases | The open task, its checks and its reviews |
| Who took which piece, and who may say yes | Which commands they use, and what they said no to |

So **one person's checks don't count for another.** They tell a colleague what was tried, in the pull request. They aren't proof.

## Every day

- **Before you start:** `lifecycle next`. It looks at what the others pushed, leaves out what's taken, and offers a piece that doesn't touch theirs.
- **Take it:** make a branch, then `lifecycle start "<piece>"`. That writes `(taken by Ana)` in the plan. Commit and push that right away, with the line it prints, after the user's yes to push. Until it's pushed, nobody
  can see it.
- **Taken already?** It says by whom, and stops. Pick another, offer to review theirs, or ask them. `--take-over` is for when they said yes, or left it.
- **Hand out work in a meeting?** Write `(taken by Ben)` in the plan on the main branch. Use the name in Ben's `git config user.name`.
- **Changed your mind?** `lifecycle finish --drop`, then commit and push the plan.
- **Going on with someone's branch:** check it out, `lifecycle start "<piece>" --take-over --base origin/main`, and run the checks yourself.

**When the main branch moves:** merge it into your branch, then `lifecycle sync`. It keeps what still counts, and gives your decision a new number if someone else's got there first.
**A conflict in `decisions.md`, `releases.md` or `later.md`** only means you both added something. Run `lifecycle sync` before you commit the merge: it keeps both. The website can't do that, so merge on your own computer and push.
In the plan, keep both names. In the map, two people changed the same feature: talk to them.

## Who says yes

- **Risky plans and releases:** one of the approvers. Write whose words they are: `lifecycle approve "<their words>" --by "Ana"`. Never write a yes that person didn't give.
- **Merging:** someone other than the person who built it reads the change. Their agent can help: `references/review.md`, and `lifecycle audit origin/main`, which works out the risk from the code and believes none of the builder's notes.
- **The real lock** is on GitHub or GitLab, not here: protect the main branch, ask for one approval, and run the checks there: `references/pipeline.md`. An agent can write any name in a file.

## The team's own rules

Rules live in the project, so every person's agent follows the same ones, and they change through a pull request.

| To change | Edit |
|---|---|
| How code should look, and what a reviewer must always check or skip | `REVIEW.md`, `CONTRIBUTING.md` or `AGENTS.md`. Reviewers get them, from the main branch |
| The bar, in numbers | `STANDARDS.md` and `standards.json`: `references/standards.md` |
| What needs a person's yes, how many rounds, and a separate reviewer each time | `ask_owner`, `max_rounds` and `"reviews": "separate"` in `.ai-agent-lifecycle/config.json` |
| Which files are risky here | `"risk": {"high": ["billing/**"]}` in the same file. It replaces the built-in list, so keep what you need from it |
| How this project is run and tested | `references/driving.md` |

Don't edit the skill itself for this. The next update would wipe it out.

**One person starts sprints and the board,** so two don't do it at once. Points plan the work. They never compare people.

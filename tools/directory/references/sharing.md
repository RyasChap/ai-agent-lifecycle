# Several people on one project

Each person has their own copy, their own branch and their own coding agent, which can be a different one. Everything they have to agree on is in git, so nobody needs a server or an account.
For one person with several sessions open, read `references/team.md` instead. Both together is fine.

**Only want a command or two?** Then skip this page. Nothing here is needed for a review or any other job on its own.

## Agree on it once

Write a short "How we work" at the top of `.ai-agent-lifecycle/decisions.md`: who builds here, and who can say yes to risky plans and releases. Everyone adds the plugin to their own coding agent.

## What's shared, and what isn't

| In git, for everyone | Only in one person's copy |
|---|---|
| The spec, the plan, the decisions, the map, the releases | `task.md`: the open task, its checks and its reviews |

So **one person's checks don't count for another.** They tell a colleague what was tried, in the pull request. They aren't proof.

## Every day

- **Before you start,** get the others' latest work, and look at the plan on the main branch and on the branches they pushed. A piece that says `(taken by Ana)` is Ana's. Offer one that shares no feature and no data with it.
- **Take it:** make a branch, add `(taken by <name>)` to that line of the plan, before the feature names, and commit. Ask, then push it right away. Until it's pushed, nobody can see it.
- **Taken already?** Say by whom, and stop. Pick another, offer to review theirs, or ask them.
- **Hand out work in a meeting?** Write the names in the plan on the main branch.
- **Changed your mind?** Take the name out, and push that.
- **Going on with someone's branch:** change the name to yours, and run the checks yourself.

**When the main branch moves:** merge it into your branch and run the full check again. Two people logged a decision with the same number? Keep both, and give the one that isn't merged yet the next free number. In the plan,
keep both names. In the map, two people changed the same feature: talk to them.

## Who says yes

- **Risky plans and releases:** the people named under "How we work". Write down whose words they are. Never write a yes that person didn't give.
- **Merging:** someone other than the person who built it reads the change. Their agent can help: `references/review.md`.
- **The real lock** is on GitHub or GitLab, not here: protect the main branch, ask for one approval, and run the checks there: `references/pipeline.md`. An agent can write any name in a file.

## The team's own rules

Keep them in the project: how code should look, what a reviewer must always check, what "good enough" means (`references/standards.md`), and how the project is run (`references/driving.md`). Then every person's agent follows
the same ones, and they change through a pull request. Don't edit the plugin for this. The next update would wipe it out.

**One person starts sprints and the board,** so two don't do it at once. Points plan the work. They never compare people.

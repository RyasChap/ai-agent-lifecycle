# The plan in Linear

The same as `references/jira.md`, for people who plan in Linear: the plan stays the source, each piece becomes an issue, and it moves as the work moves. Read "Make the changes" and "While you work" there too. This page is what's different.

**What it needs:** Linear's own connection. Not there? Offer it once, and get the setup from [Linear's page](https://linear.app/docs/mcp). The user signs in themselves. It acts as them, so an issue you make has their name on it.

## Start

1. There's a spec and a plan, as for any board: `references/board.md`.
2. Ask which team. Never guess between two. Then read it with `RetrieveEntities`, type `Team`, by its key: its `issueStates`, its `estimateScale` and its `url`. Read its labels with `ListIssueLabels`.
3. Say what you found, and run it. Without `--go` it says what it would make, for you to show the user:

       lifecycle board --start --on linear --site linear.app/acme --project PAY \
         --statuses "Backlog, Todo, In Progress, In Review, Done" \
         --fields "points=estimate" --go "<their words>"

4. After their yes, make the labels that team doesn't have yet with `CreateIssueLabel`, for that team only: `ai-agent-lifecycle`, and one for each type. Linear has no types, so a label says it: Feature, Bug or Chore. They use other names? `--types "chore=Maintenance"`.

- **No estimates?** They're off until someone picks a scale, in the team's settings under Estimates. Leave `--fields` out, and the points are in the text of each issue. Fibonacci fits, because pieces are 1, 2, 3 or 5 points. Turned on later? `lifecycle board --fields "points=estimate"`.
- **A team with no In Review:** that's how a new one comes. Leave it out, and a piece stays in In Progress until it's merged.
- **Start dates:** a Linear issue has none. The due date is filled in.

## What's different after that

- **The search** is `ListIssues`, 50 at a time. There's more when `hasMore` is true: ask again with `skip` 50 higher, and give every file to `--seen`. It looks in all their teams for the label, and only this team's issues are used.
- **A new issue** needs its key and its id, both in what `CreateIssue` gives back: `lifecycle board --did 1=PAY-12/5a19ff5a-691f-4208-9c8d-98d3aff62804`. Linear changes an issue by its id only.
- **Linear moves issues itself** when it's connected to GitHub, for example after a merge. Already where it should be? Say it with `--did`.
- **Your Linear tools have other names,** such as `save_issue` and `list_issues`? Read what they take, and give them the same values. Then save what comes back the way it's shown here, with `hasMore` false after the last page:

      {"issues": [{"id": "5a19ff5a-...", "identifier": "PAY-12", "title": "...", "status": "Todo", "estimate": 3, "dueDate": null, "labels": [{"name": "Bug"}]}], "page": {"hasMore": false}}

**What stays out of Linear:** cycles. The plan and `lifecycle sprint` keep the sprints, because a cycle belongs to the whole team. Never start, change or close one there, and never delete an issue or a label.

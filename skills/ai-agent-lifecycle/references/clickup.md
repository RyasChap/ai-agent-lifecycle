# The plan in ClickUp

The same as `references/jira.md`, for people who plan in ClickUp: the plan stays the source, each piece becomes a task, and its status changes as the work moves. Read "Make the changes" and "While you work" there too. This page is what's different.

**What it needs:** ClickUp's own connection. Not there? Offer it once, and get the setup from [ClickUp's page](https://developer.clickup.com/docs/connect-an-ai-assistant-to-clickups-mcp-server). The user signs in themselves. It acts as them, so a task you make has their name on it.

**The free plan allows 100 calls in 24 hours**, shared by every AI tool the user has connected. Each change here is one call. A long plan? Say so before you start, and make no call you don't need. Out of calls? Nothing is lost: read the list again later and go on.

## Start

1. There's a spec and a plan, as for any board: `references/board.md`.
2. Ask which list. Never guess between two. Then read it with `clickup_get_list`: its `url`, and the name of each status. In a board view, a status is a column.
3. Say what you found, and run it. The two long numbers in its link are the `--site` and the `--project`. Without `--go` it says what it would make, for you to show the user:

       lifecycle board --start --on clickup --site app.clickup.com/9000000001 --project 900000000002 \
         --statuses "to do, in progress, complete" --fields "start=start_date" --go "<their words>"

- **A new list has no status for review.** Leave it out, and a piece stays in progress until it's merged. They can add one in the list's settings.
- **A status with its own name:** `Building=dev`.
- **Points** are in the text of each task. The list has a number field for them? `clickup_get_custom_fields` gives its id: `--fields "points=<its id>,start=start_date"`. No field? Ask before you make one.

## What's different after that

- **Reading:** `clickup_filter_tasks`, about 100 at a time. There's more when `has_more` is true: ask again with `page` one higher, and give every file to `--seen`. An empty list still gives an answer. Save that too.
- **A task is ours** when it has the tag `ai-agent-lifecycle`. ClickUp makes that tag with the first task. The rest of the list is left alone.
- **A new task** is called by its id with CU- in front: `lifecycle board --did 1=CU-86abc1234`.
- **The type** is the last line of the text, because ClickUp's own types are for the whole workspace.
- **Points and start dates go one way.** ClickUp leaves them out of what you read, so the script can't see that somebody changed one there. Changed? Change it in the plan too.
- **A due date with a time on it** can be read as the day after. It's left alone either way.

**What stays out of ClickUp:** sprints. The plan and `lifecycle sprint` keep those. Never delete a task, a status or a tag.

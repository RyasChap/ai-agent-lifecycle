# The plan in Asana

The same as `references/jira.md`, for people who plan in Asana: the plan stays the source, each piece becomes a task, and it moves from section to section as the work moves. Read "Make the changes" and "While you work" there too. This page is what's different.

**What it needs:** Asana's own connection. Not there? Offer it once, and get the setup from [Asana's page](https://developers.asana.com/docs/using-asanas-mcp-server). The user signs in themselves. It acts as them, so a task you make has their name on it. The free plan is enough.

## Start

1. There's a spec and a plan, as for any board: `references/board.md`.
2. Ask which project. Never guess between two. Then read it with `get_project`, `include_sections` true: its `permalink_url`, and the number (`gid`) and name of each section. In a board view, a section is a column.
3. No sections for the work, such as To do, In progress and Done? Ask before you add them with `update_project`.
4. Say what you found, and run it. The two long numbers in its link are the `--site` and the `--project`. Without `--go` it says what it would make, for you to show the user:

       lifecycle board --start --on asana --site app.asana.com/1/1200000000000001 --project 1200000000000002 \
         --statuses "1200000000000003 To do, 1200000000000004 In progress, 1200000000000005 In review, 1200000000000006 Done" \
         --go "<their words>"

- **A section with its own name:** `Building=1200000000000004 Dev`. Renamed later? Nothing to do: it goes by the number.
- **Points** are in the text of each task. A paid plan can have a number field for them, on that project: `--fields "points=<its gid>"`. See one task with the user before you make the rest.
- **Start dates** aren't filled in. The due date is.

## What's different after that

- **Reading:** `get_tasks`, 50 at a time. There's more when `next_page` isn't null: ask again with its `offset`, and give every file to `--seen`. An empty project still gives a list. Save that too.
- **A task is ours** when its description has the word `ai-agent-lifecycle`. The last line of each says that and its type, because Asana's connection can't set a tag. The rest of the project is left alone.
- **A new task** is called by its number with ASANA- in front: `lifecycle board --did 1=ASANA-1200000000000007`.
- **It answers "failed" without an error.** Look at the `failed` list each time, and never say you made one that's in there.
- **Done** also ticks the task off, and moving it back unticks it. Somebody ticked one off that isn't merged? The script says so. Ask them.
- **A comment can't be changed** through this connection, so newer test notes are added under the older ones.

**What stays out of Asana:** sprints. The plan and `lifecycle sprint` keep those. Never delete a task or a section.

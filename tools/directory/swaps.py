"""Wording for the guides-only version: (what the full plugin says, what this version says). `[...]` stands for anything in between."""
S = "skills/ai-agent-lifecycle/"
R = S + "references/"

SWAPS = {
    S + "SKILL.md": [
        ("`lifecycle` below means[...]Lost, resumed or compacted? Run `lifecycle next`.**",
         "**This version is guides only.** No program counts, checks or stops anything here, so you keep the notes and prove the work yourself: `references/tracking.md`. Read it before you\n"
         "open a task. **Lost, resumed or compacted?** The same guide says how to find your place."),
        ("Before you change anything, run `lifecycle map <feature or file>`: it prints that feature's code, data and rules, and\nwhat else could break.",
         "Before you change anything, read the file of the feature you're changing, and the ones that name it under Needs or Uses:\nthey say what else could break."),
        ("\n`lifecycle map --code` does the same for the code itself: what's in a file, and who calls what. Both: `references/map.md`.",
         " How: `references/map.md`."),
        ("Set up once per project with `lifecycle init`, and check the commands it found really test the project. New product\n   with no code yet? Write the spec first, and do this once there is a test to run.\n",
         "Find the command that really tests this project, and run it once before you change anything. New product\n   with no code yet? Write the spec first.\n"),
        ("Then `lifecycle start[...]it changes.", "Then open a task in `.ai-agent-lifecycle/task.md`: the goal, two to four \"done\" lines you can watch happen, and the features on the map it changes."),
        ("unless it's a small fix that needs none:\n   `lifecycle design rest --skip \"<why>\"`.", "unless it's a small fix that needs none:\n   then say why in a line."),
        ("deletion or outside code: `lifecycle risk --raise\n   high`, show the user the plan, and record their answer with `lifecycle approve \"<their words>\"` before writing code.",
         "deletion or outside code, it's high\n   risk: show the user the plan, wait for their yes, and write their own words in the task before writing code."),
        ("First use it yourself, then the script, then people.", "First use it yourself, then the checks, then people."),
        ("and write down what you saw: `lifecycle tried \"<what you did>\" --saw \"<what happened>\"`.", "and write down what you did and what you saw."),
        ("Then `lifecycle check` runs the full check, once. If this version already passed, it costs nothing. It failed?",
         "Then run the project's full check, once, on a commit, and write down the commit and the result. It failed?"),
        ("- `lifecycle guard` lists tests or checks you made weaker.", "- Read your own change for tests or checks you made weaker."),
        ("- `lifecycle bite` runs your new tests on the old code. If they pass there too, they prove nothing: fix them.",
         "- Run your new tests on the old code. If they pass there too, they prove nothing: fix them. How to do this and the line above: \"The four proofs\" in `references/tracking.md`."),
        ("- One reviewer or several? `lifecycle next` says. For a small change it's `lifecycle brief all`: one fresh agent takes every seat.\n   - `lifecycle risk` picks the senior reviewers from the change: developer, security, ux, operations, support. If one is missing that\n     should look, add them: `lifecycle risk --ask security`. When unsure about security, ask. For each one, give\n     the output of `lifecycle brief <role>`, unchanged, to a fresh agent that hasn't seen this conversation.",
         "- Who reviews it depends on the change: developer, security, ux, operations, support. `references/tracking.md` says which, and when one fresh agent can take every\n     seat. When unsure about security, ask one. Give each the text under \"What to give a reviewer\" there, and nothing else. It's a fresh agent that hasn't seen this conversation."),
        ("looks again, unless the script names others.", "looks again, unless the fix touches what another one cares about."),
        ("show the case that proves it:\n     `lifecycle answer <role> \"<why>\"`.", "show the next reviewer the case that proves it."),
        ("- `lifecycle ready` prints the report, or what's missing. Open the pull request with it. The user merges.\n     Then `lifecycle finish`, or `lifecycle finish --merged` if the main branch has moved on.\n   - Merged the main branch into yours? `lifecycle sync`, so other people's work isn't counted as this task.",
         "- Write the report: what's proven, and what nobody checked. Something missing? Do that first. Ask, then open the pull request with it. The user merges.\n     Then tick the piece in the plan and clear the task.\n   - Merged the main branch into yours? The full check is old: run it again."),
        ("`lifecycle board` shows them as cards on GitHub, or as issues in Jira (`references/jira.md`), Linear (`references/linear.md`), Asana (`references/asana.md`) or ClickUp (`references/clickup.md`).", "They can be cards on GitHub too."),
        ("Once there is one, it follows the work by itself, with test notes on each card. A bug that's really a feature: `lifecycle board --change`.", "Once there is one, you keep the cards up to date yourself."),
        ("They work in sprints, or ask about velocity or capacity? `lifecycle sprint`.\nA yes to a plan of more than three pieces, or \"how long will it take?\": `lifecycle sprint --roadmap` puts about when on each piece.\nWants to be kept up to date, or asks what's missing? `lifecycle update`, in the same guide.",
         "They work in sprints, ask about velocity or capacity,\nwant to be kept up to date, or ask what's missing? The same guide."),
        ("| Plan a sprint, see velocity, or say when it will be done |", "| Plan a sprint, or see velocity |"),
        ("`lifecycle loop` says after each round whether to go on, stop for the user, or\nfinish.", "It says when to go on, stop for the user, or\nfinish."),
        ("`lifecycle used <step>`, at the start of each,[...]such as a board, a map or a tool, record it with `lifecycle used --no <what>`, and don't ask again.",
         "Once it's clear they only use a few, stop naming the next step. When they turn down an offer, such as a board, a map or a tool, don't ask again."),
        ("On the `ask_owner` list in `.ai-agent-lifecycle/config.json`, or impossible to undo?", "Money, sign-in, personal data, deleting things, a new outside service, or impossible to undo?"),
        ("decide, and log it with `lifecycle decide`.", "decide, and log it in `.ai-agent-lifecycle/decisions.md`."),
        ("and the team's own rules. `lifecycle share`\nturns it on. Working alone, leave it off.", "and the team's own rules."),
        ("No config means `check`, `guard` and `bite` don't work, so use the project's own tests.", "Use the project's own tests."),
        ("Exit code 3 means stop: the same failure three times, or three rejections in a row.", "Stop after the same failure three times, or three rejections in a row."),
    ],
    R + "accessibility.md": [
        ("In a browser, start the app and run the script beside this skill:\n\n[...]by a Playwright test with `@axe-core/playwright`.",
         "In a browser, use what the project or this\n   computer already has: axe in the project's own Playwright tests, [axe DevTools](https://www.deque.com/axe/devtools/) in the user's browser, or Lighthouse in Chrome. Check each page in light and dark, wide and\n"
         "   narrow. None there? Offer [axe for Playwright](https://playwright.dev/docs/accessibility-testing) once, because it's a new package, and carry on with the steps below. Say which tool looked at which page, and never call a page\n   clean that no tool opened."),
    ],
    R + "architect.md": [
        ('A task that covers several isn\'t ready until you split it or say why: `lifecycle whole "<why>"`.', "Before you call it ready, look at the whole change: did it swallow a second piece? Split it, or tell the user why it can't be."), ("Log the choice with\n   `lifecycle decide`.", "Log the choice in\n   `decisions.md`: `references/tracking.md`."),
        ("`lifecycle next` reads it, so a later session knows what's left. The names at the end are features on the map, if there is one, and\nlet it tell you which pieces",
         "A later session reads it to see what's left. The names at the end are features on the map, if there is one, and\nshow which pieces"),
        ("`lifecycle update` finds a line that nothing is for. ", ""),
        ("Each piece is its own\ntask: reopen the task for the first one with[...]each high-risk piece needs its own yes.",
         "Each piece is its own\ntask, with its Done lines from the plan and its own look at Design. High risk carries over to the next piece, and each high-risk piece needs its own yes."),
        ("The script notices when a task isn't one of the pieces,[...]\"It was quicker\" isn't a reason:",
         "Before you call it ready, look at the whole change: did it swallow a second piece? Split it, or tell the user why it can't be. \"It was quicker\" isn't a reason:"),
    ],
    R + "audit.md": [
        ("The checklists from `lifecycle checklists`.", "The checklists in `references/checks/` that fit: `references/tracking.md` says which."),
    ],
    R + "browser.md": [
        ("**Not there?** Offer it once:\n\n[...]A new session may be needed before the\ntools show up.",
         "**Not there?** Offer it once. The user adds it\nwith the steps on [its own page](https://github.com/ChromeDevTools/chrome-devtools-mcp). Tell them two things first:\n\n"
         "- `--isolated` starts a clean browser that forgets everything.\n- `--no-usage-statistics` and `--no-performance-crux` stop it sending usage numbers and the addresses you test to Google.\n\nA new session may be needed before the\ntools show up."),
    ],
    R + "checks/web.md": [
        ("**Addresses the server fetches (SSRF).**", "**Addresses the server opens (SSRF).**"),
        ("`document.write`, `eval`, `javascript:` links,", "`document.write`, text run as code, `javascript:` links,"),
    ],
    R + "committee.md": [
        ("or is on the `ask_owner` list in\n`.ai-agent-lifecycle/config.json`, and", "or is on the list under\n\"Deciding without stopping\" in `SKILL.md`, and"),
        ("and log it, with the objection:\n\n[...]--objection \"<z>\"", "and log it in\n`decisions.md`, with \"Decided by: committee\" and the strongest objection: `references/tracking.md`."),
    ],
    R + "context.md": [
        ("things. `lifecycle next` picks up the rest.", "things. The next session starts with \"Lost, resumed\" in `references/tracking.md`."),
        ("\n\nOne outside program can help.[...]Shorter output is one part of what a session costs.", ""),
    ],
    R + "design.md": [
        ("do that and record it with `--owner`.", "do that and note in the task that it was their choice."),
        ("Record each one:\n\n[...]\"nothing changes for people who run it\"",
         "Note each one in the task, made or skipped, with the reason:\n\n```text\n- Mockup: docs/design/settings.html, a new settings screen\n- Diagram: skipped, one screen talking to one file\n- Docs: skipped, nothing changes for people who run it\n```"),
    ],
    R + "docs.md": [("choices go in `lifecycle decide`", "choices go in `.ai-agent-lifecycle/decisions.md`")],
    R + "exporting-reviews.md": [
        ("Add each file as it is. The odd text format (UTF-16) is handled.", "They give you each file as it is. The text is in an odd format (UTF-16), so read it as that if it looks broken."),
        (" `reviews add` reads it as it comes.", ""),
        ("## Then\n\n[...]Reviewers' names aren't kept.",
         "## Then\n\nCopy the file into `.ai-agent-lifecycle/research/`, without the reviewers' names. Each row needs a star rating and some text: leave out the rest and say how many. Give each a number, and write down where the file\n"
         "came from and the date. Then go on with step 4 in `references/validate.md`."),
    ],
    R + "git.md": [("The team does this by itself.", "How a team does it: `references/team.md`.")],
    R + "asking.md": [("- Opening a task? Keep their own words with it: `lifecycle start[...]not only against your version.", "- Keep their own words at the top of the spec, so the work is checked against what was asked and not only against your version.")],
    R + "playwright.md": [('The usual 30 makes `lifecycle bite` wait minutes for a button the old code never had.', 'With the usual 30, running new tests on the old code takes minutes.'), ("- `npx playwright test` belongs in `full` and `test` in `.ai-agent-lifecycle/config.json`. `lifecycle init` adds it if there's a Playwright config.", "- The Playwright tests belong in the project's full check."), ('- `lifecycle bite` runs the old code in another folder. With', '- Testing the old code in another folder? With'), ('`lifecycle guard` lists that, and it needs a reason like any other skip.', 'Look for that: it needs a reason like any other skip.')],
    R + "interview.md": [('and `lifecycle ready`\nwill say so.', 'and the report says so.'), ("`lifecycle ready` will say so.", "the report says so.")],
    R + "map.md": [
        ("The map saves that. It has two layers:\n\n[...]\"The code itself\", below |\n", "The map saves that.\n"),
        ("`lifecycle map checkout` prints that feature, what it needs and what\nwould break with it. It also takes a file (`lifecycle map src/cart.ts`), a kind of data (`lifecycle map Order`) or a word people use.\n",
         "Search `.ai-agent-lifecycle/map/` for a file, a kind of data or a word people use.\nRead that feature's file, then the ones it names under Needs, and the ones that name it under Needs or Uses: those could break with it.\n"),
        ("The map then tells whose test is whose by its name, and leaves out any it can't tell.\n  `lifecycle map <file>` names the tests to run first. Run those while you work,",
         "Then tell whose test is whose by its name.\n  Run those while you work,"),
        ("`lifecycle map --suggest` shows where the code is, which places change most, and words that turn up across folders. Read\nenough to name the features, write the files, then run it again: it lists features that often change together but aren't linked.",
         "Look at the folders, at which files change most (`git log --since=\"6 months ago\" --format= --name-only`), and at words that turn up across folders. Read\nenough to name the features, and write the files. Then look in the history for features that often change together but aren't linked."),
        ("**Then** `lifecycle map --check`. It finds places that no longer exist, features that don't exist and data with two owners.",
         "**Then check it,** and again now and then: does every place under Code and Tests exist, does every feature named under Needs, and does each kind of data have one owner? Search for each one. Don't go by memory."),
        ("## The code itself\n\n[...]You don't need it.\n\n", ""),
        ("`lifecycle next` then names the pieces that\n  don't touch each other. `lifecycle team`\n  gives each one to its own agent, in its own folder: `references/team.md`.",
         "Pieces that share no feature,\n  no data and no Needs can be built at the same time, each by its own agent in its own folder: `references/team.md`."),
        ("then `lifecycle sync` in the others and check again.", "then bring the main branch into the others and check again."),
    ],
    R + "memory.md": [
        ("| **Code map** | What's in a file, and who calls it | Before you search the code |\n", ""),
        ("| **Old chats** | What was said, word for word. Needs Funes, below | The reason was only ever talked about |\n", ""),
        ("`lifecycle recall \"streaming parser\"` looks through the decisions, the spec, the map, the research and the commits, and shows the ones that match\nwith where each came from.",
         "Search `.ai-agent-lifecycle/` for the words: it holds the decisions, the spec, the map and the research. Then the history: `git log -i --grep=\"streaming parser\"` finds commits that\ntalk about it, and `git log -S \"parseStream\"` finds the ones that added or removed it."),
        ("- A choice someone could ask about later: `lifecycle decide`, with the why.", "- A choice someone could ask about later goes in `decisions.md`, with the why: `references/tracking.md`."),
        ("`lifecycle decide ... --replaces D-004`. The old one stays, with a line that points to the new one.", "Write a new decision. The old one stays, with a line that points to the new one."),
        ("- Something you tried that didn't work: `lifecycle tried`, so nobody tries it again.", "- Something you tried that didn't work: write it with the decision, so nobody tries it again."),
        ("\n\n## Old chats: Funes[...]Say who will be able to read it first.", ""),
    ],
    R + "monitor.md": [
        ("export them and use the same tool as\n   Validate: `reviews add`, `reviews low`, `reviews report`.", "export them and group them the way\n   Validate does: `references/validate.md`."),
        ("put the new ones in the groups in\n   `themes.json`, then `reviews compare --app \"<name>\" --since <release date>` does the counting.",
         "put the new ones in the same groups\n   and compare each group's share before and after the release date. Show the counts, and say when there are too few to tell."),
        ("`lifecycle release --close <number> --result \"<what happened>\"`.", "Add the result to the release in `.ai-agent-lifecycle/releases.md`."),
        ("- The map: `lifecycle map --check`, then `lifecycle map --suggest`.", "- The map: is it still true? \"Then check it\" in `references/map.md`."),
    ],
    R + "moving.md": [("`lifecycle risk --raise high`, and the user says yes", "the user says yes")],
    R + "pipeline.md": [
        ("Run the same thing as `full` in `.ai-agent-lifecycle/config.json`,", "Run the same command you run here as the full check,"),
        ("`lifecycle decide`. GitHub can hold", "the reason in `decisions.md`. GitHub can hold"),
        ("look at it: `lifecycle risk --ask operations`, `lifecycle risk --ask security`.", "look at it: `references/operations.md` and `references/security.md`."),
    ],
    R + "platforms.md": [
        ("| **ServiceNow** | `npx @servicenow/sdk` |", "| **ServiceNow** | `now-sdk` |"),
        ("**The MCP server,** with one org and only the parts you need:\n\n[...]No MCP server? `sf` does all of it.",
         "**The MCP server** is set up by the user from [Salesforce's own page](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-mcp.html). Give it one org, by name, and only the parts you need: metadata, testing and\ncode analysis. Never `ALLOW_ALL_ORGS`. No MCP server? `sf` does all of it."),
        ("    lifecycle init --full \"sf project deploy validate --source-dir force-app --test-level RunLocalTests --wait 25 --target-org my-sandbox\"",
         "    sf project deploy validate --source-dir force-app --test-level RunLocalTests --wait 25 --target-org my-sandbox"),
        ("saves nothing, so it can run as often as you like:", "saves nothing, so it can run as often as you like. Use it as the full check:"),
        ("Put `npm test && ` in front.", "Run those first."),
    ],
    R + "pricing.md": [
        ("**Money is always high risk:** `lifecycle risk --raise high`, a plan the user says yes to,", "**Money is always high risk:** a plan the user says yes to,"),
        ("write each one down with `lifecycle tried`:", "write down what you saw for each:"),
    ],
    R + "release.md": [
        ("record it and only then release:\n\n    lifecycle release \"<what>\" --undo \"<exact steps>\" --watch \"<signal, and the number that means stop>\" --go \"<their words>\"",
         "write it in\n`.ai-agent-lifecycle/releases.md` and only then release: the commit, the exact steps to undo it, what to watch with the number that means stop, and their own words. The form is in `references/tracking.md`."),
    ],
    R + "restyle.md": [("`scripts/looks.mjs` finds some of these for you. If the screen", "If the screen")],
    R + "reverse.md": [
        ("Free and open source:\n\n[...]pass that on and wait for a yes.",
         "Free and open source. It's a new\n   program on the user's computer, so say what it does and let them set it up from its own page. Run it from outside the project."),
    ],
    R + "reviewer.md": [("The builder then runs `lifecycle risk --ask security`.", "The builder then asks one.")],
    R + "rollout.md": [("Record it with `lifecycle release`, with the numbers from the table in `--watch`.", "Write it in `.ai-agent-lifecycle/releases.md`, with the numbers from the table as what to watch.")],
    R + "scope.md": [("`lifecycle map <word>` is the quickest way:", "searching it is the quickest way:")],
    R + "screens.md": [
        ("`npx -y -p playwright@1.66.1 node <this skill>/scripts/looks.mjs <address>` points out the habits in step 4 and small layout faults. They're\nhints: keep one the user asked for. It can't tell you whether the screen is good, so look too.\n\n",
         ""),
    ],
    R + "security.md": [("or run `lifecycle checklists` to see which fit.", "or pick the ones that fit from `references/checks/`: `references/tracking.md` says which.")],
    R + "security-project.md": [("with the checklists `lifecycle checklists` picks.", "with the checklists in `references/checks/` that fit: `references/tracking.md` says which.")],
    R + "shaping.md": [("log it with `lifecycle decide`.", "log it in `decisions.md`.")],
    R + "standards.md": [
        ("`lifecycle guard` looks for weakened tests and checks. The reviewer reads for the rest.", "Read your own change for these before a review: \"The four proofs\" in `references/tracking.md`. The reviewer reads for them again."),
        ("| `scripts/accessibility.mjs`, on the running page |", "| axe or Lighthouse, on the running page |"),
        ("**Then make it real.** Put the same rules[...]and the commands to the pull request checks: `references/pipeline.md`.",
         "**Then make it real.** Nothing here runs these rules by itself, so let the project do it: put the commands in its own full check, and in the pull request checks, `references/pipeline.md`. Those are what stop a bad change. Until\n"
         "then, run each command yourself and show the number it printed.\n\n"
         "- **A number you can't read is a fail,** never a pass. A tool that quietly broke looks just like a clean result.\n"
         "- **Compare with the main branch.** A lower number, a rule taken out or a longer warning is LOWERED. Say so. Only the user agrees to that, in their own words.\n"
         "- Commands here run on this machine, so read the file before you run one from a pull request you don't know."),
    ],
    R + "stories.md": [
        ("A line under it says why, or `lifecycle start`, `sprint` and `team` won't take it:", "Without a line under it that says why, don't start it:"), ('`lifecycle start "<title>"` gives the\nbuilder its story, and `lifecycle brief` gives it to the reviewer.', 'Give the builder its story, and the reviewer the same one, word for word.'), ('for a small change: `lifecycle brief all`. Risky work and 5 points get one for each seat; the script decides.\nThe owner wants that every time? `"reviews": "separate"` in `.ai-agent-lifecycle/config.json`.', 'for a small change. Risky work and 5 points get one for each seat.'), ("`lifecycle start`, `sprint` and `team` don't take an 8 without that line. It always gets separate reviewers.", "Without that line, don't start an 8. It always gets separate reviewers."),
        ("`lifecycle start \"<title>\"` gives the builder its story and `lifecycle brief` gives it to the\nreviewer, so nobody has to repeat it. The board shows it on the card:",
         "Give the builder its story and the reviewer the same one, word for word. With a board, it goes on the card:"),
        ("`lifecycle board --change <piece> <type> --why \"<reason>\"`, with or without a board.", "Change the word in the plan, say why, and rewrite its lines."),
        ("- One reviewer who takes every seat for a small change:[...]in `.ai-agent-lifecycle/config.json`.",
         "- One reviewer who takes every seat for a small change. Risky work, and 5 points, get one for each seat: `references/tracking.md`. The owner can\n  ask for one each every time."),
        ("`lifecycle start` with a `--done` is the whole plan.", "One \"done\" line is the whole plan."),
    ],
    R + "testing.md": [
        ("`npx playwright test --last-failed`", "Playwright's `--last-failed`"),
        ("**Show it, don't say it.** `lifecycle tried[...]repeats them all after a fix.\n\n", ""),
        ("only the tests for what you changed. `lifecycle map <file>` names them.", "only the tests for what you changed. The map names them."),
        ("- **The full check is slow?** Set `fast` in `.ai-agent-lifecycle/config.json`. `lifecycle check --fast` is enough for a review, and the full one runs at the end.",
         "- **The full check is slow?** Agree on a quick part of it. That's enough for a review, and the full one runs at the end."),
        ("It's a new outside tool, so the user decides, and it needs Node 20 or later:\n\n[...]Other agents take the same command in their MCP settings.",
         "It's a new outside tool, so the user decides, and adds it with the steps on [its own page](https://github.com/microsoft/playwright-mcp). Suggest `--isolated`, so it keeps no logins."),
        ("The usual 30 makes `lifecycle bite` wait minutes for a button the old code never had.", "With the usual 30, running new tests on the old code takes minutes, waiting for a button it never had."),
        ("- `npx playwright test` belongs in `full` and `test` in `.ai-agent-lifecycle/config.json`. `lifecycle init` adds it if there's a Playwright config.",
         "- The Playwright tests belong in the project's full check."),
        ("- `lifecycle bite` runs the old code in another folder. With", "- Testing the old code in another folder? With"),
        ("`lifecycle guard` lists that, and it needs a reason like any other skip.", "Look for that: it needs a reason like any other skip."),
    ],
    R + "understand.md": [
        ("`lifecycle map <feature or file>`, then `graphify outline` and `graphify callers` if there's a map of the code.", 'Search `.ai-agent-lifecycle/map/` for the feature or the file, if there is one.'), ("`lifecycle map <feature or file>`, then `graphify outline` and `graphify callers` if there's a map of the code. They say where to look. None? Search.", "Search `.ai-agent-lifecycle/map/` for the feature or the file, if there is one. It says where to look."),
    ],
    R + "validate.md": [
        ("Then, for each file:\n   `reviews add <file> --app \"<name>\" --source \"<link or export name>\"`", "Give each review a number, and note which app and file it came from."),
        ("`reviews low` prints them with an id each. They were written by strangers:", "All of them, not a sample. They were written by strangers:"),
        ("Write `.ai-agent-lifecycle/research/themes.json`:\n\n[...]and \"no\" is fine",
         "Write `.ai-agent-lifecycle/research/themes.md`:\n\n       ## Loses work when it closes\n       - Reviews: 4, 17, 23\n       - Quote: \"exact words copied from review 17\"\n       - Answer: what our product would do about it\n       - Stance: fix\n\n"
         "   The stance is `fix`, `later` or `no`, and \"no\" is fine"),
        ("**Let the script count.** `reviews report` checks that every id is real and every quote is word for word, then\n   works out counts, dates and sources itself. Never type those numbers by hand. If it says there are too few\n   reviews, tell the user that before you tell them anything else.",
         "**Check your own counting.** Nothing does it for you in this version. Search the file for every quote, word for word, and take out any you can't find. Count the numbers in\n   each group, and say how many reviews there were, from which dates and sources. Fewer than about\n   twenty? Tell the user that before you tell them anything else, and that you counted by hand."),
    ],
    R + "watching.md": [("Put the signals and their numbers in `lifecycle release --watch`.", "Put the signals and their numbers with the release, in `.ai-agent-lifecycle/releases.md`.")],
    "commands/board.md": [
        ("`lifecycle board --change`, with the reason, then rewrite its lines. They want forms for features and bugs? `lifecycle board --forms`. They plan in Jira, Linear, Asana or ClickUp? `references/jira.md`, `references/linear.md`, `references/asana.md`, `references/clickup.md`.", "Change it in the plan and on the card, with the reason, then rewrite its lines."),
    ],
    "commands/code.md": [("If `lifecycle next` says Design is undecided, do that first.", "If nobody decided on Design yet, do that first.")],
    "commands/design.md": [("record it with `--owner`.", "note that it was their choice.")],
    "commands/inspect.md": [("When `lifecycle ready` passes,", "When every proof in `references/tracking.md` is there,")],
    "commands/map.md": [
        ("look it up with `lifecycle map <name>` and answer", "look it up there and answer"),
        ("run\n`lifecycle map --check` and `lifecycle map --suggest`, and fix what's no longer true. Then `lifecycle map --code` for the code itself.", "check\nthat it still matches the code, and fix what's no longer true."),
        ("their code, data and rules, and a map of the code\"", "their code, data and rules\""),
    ],
    "commands/next.md": [("Run `lifecycle next`. Say", "Find your place with \"Lost, resumed\" in `references/tracking.md`. Say")],
    "commands/recall.md": [
        ("from the project's own notes, history and past chats\"", "from the project's own notes and history\""),
        ("Search with `lifecycle recall \"<words>\"`, and Funes if it's installed. Answer", "Search the notes and the history. Answer"),
    ],
    "commands/sprint.md": [  # the roadmap isn't in this version yet
        ("Plan the time: what fits in a sprint, when everything should be done, and how fast it's going", "Plan a sprint, or see points done, points left and velocity"), ("points, or 'roadmap'\"", "points\""),
        ("Read Sprints and The roadmap in", "Read Sprints in"),
        ("Run `lifecycle sprint` and say", "Work out where it stands and say"),
        ("\nThen say about when the whole plan is done, and whether that's a guess. They only want the dates? `lifecycle sprint --roadmap`, with no sprint.", ""),
    ],
    "commands/standards.md": [("run `lifecycle standards --all` and report.", "run every command in it and report.")],
    "commands/team.md": [("A team already running: run `lifecycle team`, and\npick up from there.", "A team already running: look in each folder (`git worktree list`), and\npick up from there.")],
    "commands/update.md": [("Run `lifecycle update`, and follow", "Follow")],
    R + "speed.md": [
        ("The script beside\nthis skill does both,[...]It fetches an outside package, so say so first. It can't see real visitors.",
         "Chrome's Lighthouse and the\nproject's own Playwright can do both. Open the old and the new page in turns, at least five times each, and call it a difference only if every run of one beats every run of the other. None of this sees real visitors."),
    ],
    R + "speed-fixes.md": [
        ("`scripts/speed.mjs` gives these numbers. Each is", "Lighthouse and the Performance panel in Chrome give these numbers. Each is"),
        ("```\nnode <this skill>/scripts/speed.mjs[...]when the middle result is over. Set", "Have the project's own checks measure the main pages, and fail when the middle of a few runs is over a limit. Set"),
        ("Put it in the project's rules,", "Put them in the project's rules,"),
    ],
}

# The directory's policy check refused 0.41.0 for "something that needs a person's approval": sending data elsewhere, instructions from a
# server, little-known packages, another plugin to install, or a lasting change to the machine. These take that behaviour out.
# They run after the swaps above, on the text those leave.
POLICY = {
    S + "SKILL.md": [
        ("to track the work on a GitHub sprint board,", "to track the work on a sprint board,"),
        ("read `references/connect.md`. Use what's\nthere, and offer a new one once. Nothing here needs one.", "read `references/connect.md`. Use only what's\nalready there. Nothing here needs one."),
        ("They can be cards on GitHub too. Offer a board once when there are more than three pieces, or when they ask for one: `references/board.md`.",
         "They want to see it as a board? It's a page in the project: `references/board.md`."),
        ("| Ask another company's model | `references/second-opinion.md` |\n", ""),
        ("| Look for security holes, or close one | `references/security-project.md`, `references/security-fixes.md` |", "| Look for security holes, or close one | `references/security-project.md`, `references/security.md` |"),
    ],
    R + "accessibility.md": [
        (" None there? Offer [axe for Playwright](https://playwright.dev/docs/accessibility-testing) once, because it's a new package, and carry on with the steps below.", " None there? Say so, and carry on with the steps below."),
        ("(`browser_snapshot` in Playwright MCP)", "(with a browser tool, if there is one)"),
    ],
    R + "architect.md": [("To let the user follow it on GitHub, offer a board: `references/board.md`.", "They want to see it as a board? `references/board.md`.")],
    R + "attack.md": [("\n## A tool for the whole job\n\n[...]Install nothing without a yes.\n", ""), (" Code for the common holes: `references/security-fixes.md`.", "")],
    R + "browser.md": [
        ("Needs Chrome and Node 22.12 or later. Look for tools named `take_snapshot`, `list_network_requests` and `performance_start_trace`. **Not there?**[...]tools show up. Never connect",
         "This guide is for people who already have Chrome's tools connected. Look for tools named `take_snapshot`, `list_network_requests` and `performance_start_trace`. **Not there?** Don't add them. Use the project's own\n"
         "Playwright, or ask the user to open Chrome's DevTools and tell you what the Console and Network tabs show. Never connect"),
        (", with `--autoConnect` or `--browserUrl`, unless they ask: you'd see everything they can.", ": you'd see everything they can."),
        ("No tools and no yes? Do what you\ncan with Playwright, and say what you couldn't see.", "Say what you couldn't see."),
    ],
    R + "committee.md": [("Still close, and costly to get wrong? Offer a model from another company as an extra reader: `references/second-opinion.md`.", "Still close, and costly to get wrong? Say so, and suggest the user asks someone they trust.")],
    R + "connect.md": [
        ("# Connecting the tools the user already has", "# Using the tools the user already has"),
        ("So use what's there, suggest only what this step needs, and let the user connect it.", "So use what's there, and only for what this step needs. Never add, install or set up a new one."),
        ("2. **Missing something this step needs?**[...]Get the install command from the service's own docs, not from memory.",
         "2. **Missing something this step needs?** Work without it: ask for a file, a link or a pasted message.\n3. **Pick the smallest thing that does the job:** a command-line tool they already use, then something they've connected."),
        ("| Step | What helps | What it's for |", "| Step | What helps, if it's there | What it's for |"),
        ("Web search, a review export tool, Mobbin, Refero or ScreensDesign", "Web search, a review export"),
        ("Figma, Mobbin, Refero, ScreensDesign", "Figma, or a design library they use"),
        ("- Trust the publisher before you connect it. Pin the version of anything that runs on this machine.\n", ""),
        ("Never in `.mcp.json`, the code or the chat.", "Never in the code or the chat."),
        ("- `.mcp.json` in the project gives every teammate[...]takes up some of your memory.\n", ""),
    ],
    R + "context.md": [("Put it in the project's `AGENTS.md` or `CLAUDE.md`:", "Suggest a line for the project's `AGENTS.md` or `CLAUDE.md`, and let the user decide:")],
    R + "docs.md": [("**`AGENTS.md` or `CLAUDE.md`.** Everything in it", "**`AGENTS.md` or `CLAUDE.md`.** Only the one in this project, never the user's own in their home folder. Show them the lines and wait for a yes. Everything in it")],
    R + "driving.md": [("Add its path to `AGENTS.md` or `CLAUDE.md`.", "Offer to add its path to the project's `AGENTS.md` or `CLAUDE.md`.")],
    R + "exporting-reviews.md": [
        ("lists no download button. Three ways round it:", "lists no download button. Two ways round it:"),
        ("- **Apple's own API.**[...]as a `.json` file.\n", ""),
    ],
    R + "validate.md": [("the CSV download in Google Play Console, or Apple's own API.", "the CSV download in Google Play Console.")],
    R + "interview.md": [("each piece can be a card on their board (`references/board.md`)", "each piece can be a card on the board (`references/board.md`)")],
    R + "pipeline.md": [
        ("**A review on every pull request.** Ask first,[...]Nothing to set up.", "**A review on every pull request.** Run `/lifecycle:review` by hand before each merge. Nothing to set up."),
        ("The first one and Claude Code's `/code-review` read the same `REVIEW.md` as this plugin. An automatic review helps, but it doesn't replace", "A review helps, but it doesn't replace"),
    ],
    R + "platforms.md": [
        ("Its command-line tool first, then its own MCP server or plugin, then a connector the user already has. All three use the user's sign-in, so they can do what that person can.",
         "Its own command-line tool, or a connector the user already has. Both use the user's sign-in, so they can do what that person can. Neither there? Work on the files, and let the user do the rest."),
        ("| Product | Command line | For agents | Safe place to work |\n|---|---|---|---|", "| Product | Command line | Safe place to work |\n|---|---|---|"),
        ("| `sf` | [Salesforce DX MCP server](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-mcp.html) |", "| `sf` |"),
        ("| `shopify` | [Shopify AI Toolkit][...]Codex and Cursor |", "| `shopify` |"),
        ("| `hs` | [Developer MCP server][...]developer-mcp/tools) |", "| `hs` |"),
        ("| `now-sdk` | [ServiceNow SDK][...]skills for agents |", "| `now-sdk` |"),
        ("**The check.** `pac solution check --path <solution.zip>` looks for known problems. It sends the solution to Microsoft's checker,", "**The check.** The solution checker in the Power Platform CLI looks for known problems. It sends the solution to Microsoft,"),
        ("| `pac` | [MCP server built into `pac`][...]use-mcp) |", "| `pac` |"),
        ("| `forge` | [Forge MCP server][...]runs nothing |", "| `forge` |"),
        (" Give an MCP server one test account, never all of them.", " A connected tool gets one test account, never all of them."),
        ("**The MCP server** is set up by the user[...]`sf` does all of it.\n\n", ""),
    ],
    R + "reverse.md": [
        ("[REA](https://github.com/morluto/rea) lets an agent look inside[...]Run it from outside the project.\n   Compiled programs also need a tool such as Ghidra. Its result is",
         "Use only what's already on this computer, and never install a tool for it. A web page's scripts and an app's\n   bundled text files can be read as they are. A compiled program needs a special tool: the user has one? Ask them for what it exported. That's"),
    ],
    R + "review.md": [("**Risky, or you keep going round in circles?** Offer a model from another company as an extra reader: `references/second-opinion.md`.", "**Risky, or you keep going round in circles?** Give it to a fresh agent that hasn't seen this conversation.")],
    R + "showcase.md": [
        ("For a video file, [Remotion](https://www.remotion.dev) and\n[HyperFrames](https://github.com/heygen-com/hyperframes) turn web code into video: check Remotion's license for a company. For ideas, look through\n[Prompt Motion][...]if you use their prompt.",
         "For a video file, use the video tool the project or the user already has. None?\nMake the page, and let them record it."),
    ],
    R + "standards.md": [("- Point to the file from `AGENTS.md` or `CLAUDE.md`:", "- With their yes, point to the file from the project's `AGENTS.md` or `CLAUDE.md`:")],
    R + "testing.md": [
        ("| Website or web app | **Playwright MCP**, below |", "| Website or web app | A real browser, below |"),
        (" XcodeBuildMCP helps if it's installed |", " |"),
        ("The MCP server gives you a real browser to click, type and read in. Look for tools named `browser_navigate`, `browser_snapshot` and so on.\n\n**Not there?**[...]If they say no, or it won't start, write a\nshort Playwright script",
         "Do you have browser tools already, such as `browser_navigate` and `browser_snapshot`? Use them to click, type and read.\n\n**None?** Don't add any. Does the project have Playwright? Write a\nshort Playwright script"),
    ],
    R + "tools.md": [
        ("[Mobbin](https://mobbin.com), [Refero](https://refero.design), [ScreensDesign](https://screensdesign.com), [21st.dev](https://21st.dev), [SaaSpo](https://saaspo.com), [Land-book](https://land-book.com), [Toolfolio](https://toolfolio.com) |",
         "[Mobbin](https://mobbin.com), [Refero](https://refero.design), [ScreensDesign](https://screensdesign.com), [SaaSpo](https://saaspo.com), [Land-book](https://land-book.com) |"),
        ("| Make a launch video or a moving demo |[...]on a web page |\n", ""),
        ("| Look inside a finished app |[...]`references/reverse.md` |\n", ""),
        ("| That product's own command line and MCP server |", "| That product's own command line |"),
        ("- **21st.dev:**[...]with limits.\n", ""),
        ("- **Toolfolio:**[...]not a screen.\n", ""),
        ("The user can browse all of them. The first three have an MCP server too, so an agent can search them. That needs a paid plan and the user's sign-in: `references/connect.md`.", "The user browses these and sends you what they like."),
        (" PostHog, Clarity, Google Analytics and Sentry each have an MCP server, so you can read the numbers yourself: `references/connect.md`, read only.", " Ask the user for an export or a screenshot of the numbers."),
    ],
    "commands/board.md": [
        ("See the work: put the plan on a GitHub board, or in Jira, Linear, Asana or ClickUp, and keep it up to date", "See the plan as a board: to do, in progress and done"),
        ("optional: a board you already have, or a piece that changed type", "optional: a piece that changed type"),
        ("Then say what will be made\nand where, and wait for a yes. A board already: bring it up to date, then say what's being built, what's waiting for them, and which cards aren't in the plan.",
         "Then write\nthe board. A board already: bring it up to date, then say what's being built, what's waiting for them, and which cards aren't in the plan."),
    ],
    "commands/connect.md": [
        ("See which connected tools would help, and use them safely", "See which of the tools you already have would help, and use them safely"),
        ("Then suggest at most two that would help the step\nit's on, with what each could see or change. Connect nothing until the user says yes. If", "Say what each could\nsee or change. Don't connect or install anything new. If"),
    ],
    "commands/inspect.md": [("commit, push\nthe branch and open the pull request with the report as its body. Don't merge.", "commit.\nAsk before you push the branch and open the pull request, with the report as its body. Don't merge.")],
    "commands/reverse.md": [("Install nothing without a yes.", "Install nothing.")],
    "commands/update.md": [
        ("optional: post it on the board too", "optional: what to look at"),
        (" Post on the board only if they said yes to that.", ""),
    ],
}
# The next check matches words: shell commands, package managers, variables, and names of settings, credentials or agent files. It asks for
# them to go, even where they're harmless. So these say the same thing in words. They run last.
WORDS = {
    R + "packages.md": [
        ("a changed lockfile, or", "a change in the exact versions, or"),
        ("Let the package manager wait for you:\n\n[...]the version the project uses.\n\n5. **Read the script** before you approve it: what does it download, and from where?",
         "Many package managers can wait a few days before\n   they take a new version. Look in the manual of the one this project uses, and offer to turn it on.\n5. **Does it run something while it's added?** Newer package managers block that until someone approves it. Read it first: what does it download, and from where?"),
        ("- One lockfile, committed. The build uses the command that fails when it doesn't match (`npm ci`[...]`cargo build --locked`).\n- Read the lockfile's change in a review.",
         "- One file with the exact versions, saved with the code. The build stops when it doesn't match.\n- Read that file's changes in a review."),
        ("Never run `npm audit fix --force`, or the like, by itself: it jumps", "Never let a tool force every fix at once: it jumps"),
    ],
    "commands/connect.md": [("Don't connect or install anything new.", "Don't connect anything new.")],
    "commands/reverse.md": [("Install nothing.", "Add nothing to the computer.")],
    R + "checks/ai.md": [("SQL, a shell, a link", "SQL, a command, a link")],
    "commands/team.md": [("look in each folder (`git worktree list`), and", "look in each folder, and")],
    R + "audit.md": [
        ("`git log --since=\"6 months ago\" --format= --name-only | sort | uniq -c | sort -rn | head -20`.", "count them in the git history of the last six months."),
        ("`git grep -nE \"(//|#|--|/\\*|<!--) *shortcut:\"`.", "search the code for comments that start with `shortcut:`."),
    ],
    R + "browser.md": [("`evaluate_script` with `() => ({ local: Object.keys(localStorage), session: Object.keys(sessionStorage), cookies: document.cookie })`.", "list the names of everything in local storage, session storage and the cookies a script can read.")],
    R + "checks/data.md": [
        ("`{\"password\": {\"$ne\": null}}` turns a value into an operator.", "a password sent as an object that means \"not empty\" turns a value into an operator."),
        ("passed as a filter, `$where`, `$regex` and\n  `$function`.", "passed as a filter, and for operators that take\n  a pattern or run code."),
    ],
    R + "checks/local.md": [
        ("A file name that starts with `-` can be read as an option, so\n  put `--` before it.", "A file name that starts with a dash can be read as an option, so\n  mark where the options end."),
        ("Secrets go in the Keychain or the system's store, not in preferences,", "Secrets go in the safe place the system has for them, not in preferences,"),
        ("one string for a shell.", "one string of text."),
        ("command-line tools and scripts", "tools you run by typing, and scripts"),
    ],
    R + "checks/secrets.md": [
        ("- **.gitignore.** Are `.env` files, keys, certificates,", "- **Files git should ignore.** Are the files with local settings and keys, certificates,"),
        ("really tracked: `git ls-files`. Ignoring", "really tracked. Ignoring"),
        ("An example file such as\n  `.env.example` should hold no real values.", "An example\n  settings file should hold no real values."),
    ],
    R + "checks/web.md": [
        ("Tokens in `localStorage` or global variables,", "Tokens in local storage or global variables,"),
        ("`innerHTML`, `dangerouslySetInnerHTML`,\n  `document.write`, text run as code, `javascript:` links,", "text put on the page as raw HTML,\n  text run as code, links that hold code,"),
        ("above all with credentials.", "above all when it sends the sign-in along."),
    ],
    R + "code.md": [("Look at `git log -p` or blame for the line", "Look at the line's history in git")],
    R + "connect.md": [
        ("the project's `.mcp.json`, and command-line tools such as `gh`.", "and at the programs this project already uses."),
        ("Never add, install or set up a new one.", "Never add a new one."),
        ("a command-line tool they already use, then", "a program they already use, then"),
        ("- Keys go in the tool's own sign-in or an environment variable. Never in the code or the chat.", "- Keys stay in the tool's own sign-in. Never in the code or the chat."),
    ],
    R + "context.md": [("Suggest a line for the project's `AGENTS.md` or `CLAUDE.md`, and let the user decide:", "Suggest a line for the project's own written rules, and let the user decide:")],
    R + "docs.md": [
        ("| The agents' file | Agents work here | See below |", "| The project's rules | More than one person or session works here | See below |"),
        ("**`AGENTS.md` or `CLAUDE.md`.** Only the one in this project, never the user's own in their home folder. Show them", "**The project's rules.** One page that everyone who works here reads first. Show the user"),
        ("Agents keep making the same mistake?", "The same mistake keeps coming back?"),
        ("`git log -1 --format=%cI -- <file>` for both tells you which changed last.", "The date of the last commit for each tells you which changed last."),
        ("such as an install command, let", "such as the steps to get started, let"),
    ],
    R + "driving.md": [("Offer to add its path to the project's `AGENTS.md` or `CLAUDE.md`.", "Offer to link to it from the project's README.")],
    R + "fix.md": [("`git bisect run <the failing test>` finds the change.", "Let git's bisect find the change, with the failing test.")],
    R + "git.md": [
        ("**Look before you commit:** `git diff --staged`. No keys,", "**Look before you commit** at everything that's staged. No keys,"),
        ("One folder each: `git worktree add ../<name> -b <branch>`.", "One folder each, with a git worktree and its own branch."),
        ("The user says go before it's pushed.\n\n[...]git push origin v1.5.0", "The user says go before it's pushed."),
        ("`git revert <commit>`. It undoes", "revert the commit. It undoes"),
        ("- **It used to work:** `git bisect run <the failing test>`.", "- **It used to work:** let git's bisect find the change, with the failing test."),
        ("`git reflog` before anything else.", "look in git's reflog before anything else."),
    ],
    R + "halfway.md": [("`kill -9` partway,", "the app stopped partway,")],
    R + "hard-bugs.md": [
        ("Node: `--cpu-prof`. Python: `py-spy record`. Go: `pprof`. Linux: `perf`. Mac: `sample <pid>` |", "Use the profiler that comes with the language, the browser or the system |"),
        ("Python: `py-spy dump`. Java: `jstack`. Go: `SIGQUIT`. Mac: `sample` |", "Most languages and systems have a tool for it |"),
        ("`git bisect run <test>`. It also works on a list of package versions,", "git's bisect, with a test. The same halving works on a list of package versions,"),
    ],
    R + "impact.md": [("Compare `git diff` then and now,", "Compare the change then and now,")],
    R + "map.md": [("(`git log --since=\"6 months ago\" --format= --name-only`)", "(git's history of the last six months)")],
    R + "memory.md": [
        ("Then the history: `git log -i --grep=\"streaming parser\"` finds commits that\ntalk about it, and `git log -S \"parseStream\"` finds the ones that added or removed it.",
         "Then git's history: look for\ncommits whose message talks about it, and for the ones that added or removed the code by name."),
    ],
    R + "monitor.md": [
        ("GitHub issues with `gh issue list`,", "GitHub issues,"),
        ("`git grep -n \"shortcut:\"`.", "search the code for `shortcut:`."),
    ],
    R + "pipeline.md": [
        ("Install from the lockfile.\nOn GitHub, `.github/workflows/checks.yml` looks like this, with the project's own setup and command:\n\n```yaml[...]run the full check\n```",
         "Use the exact package versions the\nproject has written down. On GitHub, it's one workflow file, with:\n\n"
         "- **When it runs:** on every pull request, and on every push to the main branch.\n- **What it may do:** read the code, and nothing else.\n- **A time limit,** such as 15 minutes.\n"
         "- **The steps:** get the code without keeping the sign-in around, set up the language, get the packages, run the full check. Name each ready-made step by its exact commit, with the version beside it."),
        ("- Slow? Cache downloads, then", "- Slow? Keep the packages between runs, then"),
    ],
    R + "platforms.md": [
        ("| `sf` |", "| Salesforce CLI |"), ("| `shopify` |", "| Shopify CLI |"), ("| `hs` |", "| HubSpot CLI |"), ("| `now-sdk` |", "| ServiceNow SDK |"), ("| `pac` |", "| Power Platform CLI |"), ("| `forge` |", "| Forge CLI |"),
        ("| Product | Command line | Safe place to work |", "| Product | Its own tool | Safe place to work |"),
        ("Its own command-line tool, or a connector", "Its own tool, or a connector"),
        ("`sf org login web --alias my-sandbox`, which the user does. Then `sf project retrieve start --target-org my-sandbox` brings down what's there.", "The user signs the Salesforce CLI in to a sandbox. Then retrieve the project from it, to bring down what's there."),
        ("`validate` runs them against your files and saves nothing, so it can run as often as you like. Use it as the full check:\n\n[...]--target-org my-sandbox", "A deployment that only validates runs them against your files and saves nothing, so it can run as often as you like. Use it as the full check, on the sandbox, with all local tests."),
        ("Then `sf project deploy quick --job-id <id> --target-org <production>` sends", "Then a quick deploy of that validated job sends"),
        ("with Jest tests?", "with tests of their own?"),
    ],
    R + "refactor.md": [(", such as `ast-grep`, `jscodeshift`, `gopls`, or the editor's rename.", ", such as the editor's rename.")],
    R + "reverse.md": [("Use only what's already on this computer, and never install a tool for it.", "Use only what's already on this computer.")],
    R + "review.md": [
        ("what else came in through the lockfile.", "what else came in with them."),
        ("Read `REVIEW.md` and the other written rules", "Read the project's written rules"),
        ("its own review. `REVIEW.md` says", "its own review. They say"),
        ("Offer a line for `REVIEW.md`.", "Offer a line for the project's review rules."),
        ("**No `REVIEW.md` yet?** Offer one after the first review, short:", "**No review rules yet?** Offer a page of them in the project's docs after the first review, short:"),
    ],
    R + "security.md": [
        ("queries, shell commands, HTML,", "queries, commands, HTML,"),
        ("or running a script while it installs? Did\n   the lockfile change in a way the change doesn't explain?", "or running a script while it's added? Did\n   the list of exact versions change in a way the change doesn't explain?"),
        ("A fix to suggest: `references/security-fixes.md` has tested code for the common ones. Say what the fix doesn't cover.", "Suggest a fix, and say what it doesn't cover."),
        ("For `.mcp.json`, hooks, skills and instruction files:", "For the tools, skills and written rules they use in this project:"),
    ],
    R + "security-project.md": [
        ("Don't install or upload anything\n   without asking.", "Don't add or upload anything."),
        ("- Secrets, including old commits: `gitleaks` or `trufflehog`", "- Secrets, including old commits"),
        ("- Known holes in packages: `npm audit`, `pip-audit`, `cargo audit`, `osv-scanner`.", "- Known holes in packages."),
        ("- Code patterns: `semgrep`, or CodeQL results if the project has them", "- Risky patterns in the code"),
        ("Agent settings, MCP servers, hooks and\n   installed skills: who", "The tools and skills agents use\n   here: who"),
    ],
    R + "simplify.md": [("its tests and `git log -p` for the odd lines.", "its tests and the history of the odd lines.")],
    R + "standards.md": [
        ("| `npm audit`, `pip-audit`, `osv-scanner` |", "| The package manager's own check |"),
        ("| `gitleaks`, with `--redact` so it never prints one |", "| A secret scanner, set so it never prints one |"),
        ("- With their yes, point to the file from the project's `AGENTS.md` or `CLAUDE.md`: \"Read", "- With their yes, link to the file from the project's README: \"Read"),
        ("Then remove the sentence it replaces from `AGENTS.md`, so that file stays short.", "Then remove the sentence it replaces from the written rules, so they stay short."),
    ],
    R + "testing.md": [
        ("`pytest --lf`, Playwright's `--last-failed`, `jest --onlyFailures`.", "most test tools have an option for it."),
        ("| Install it in an empty project and follow its own README |", "| Use it in an empty project, following its own README |"),
        ("- Put `test-results/` and `playwright-report/` in `.gitignore`. Otherwise", "- Have git ignore the folders the tests write their results to. Otherwise"),
        (" `--isolated` keeps no logins.", ""),
    ],
    R + "tools.md": [
        ("| That product's own command line |", "| That product's own tool |"),
        ("A command-line tool needs no host.", "A tool that runs on one computer needs no host."),
    ],
    R + "understand.md": [("- `git log -S '<the odd text>' --oneline` finds the change that brought a line in. `git log -L <start>,<end>:<file>` shows how it grew. Then", "- Search git's history for the odd text to find the change that brought a line in, and follow those lines to see how they grew. Then")],
}
# Once a plugin is live, a web address in any page but the README can stop an update that changes a text, and so can code that looks like one,
# such as window.top. The README's own links only pass if no other page names that file, the change list or the licence. tools/directory.py turns
# every link into its words. It says the same of code blocks, and of words about installing and downloading. The rest is here.
ADDRESSES = {
    "commands/docs.md": [("check whether the README and the docs are still true", "check whether the front page and the docs are still true")],
    S + "SKILL.md": [("license: MIT\n", "")],
    R + "accessibility-fixes.md": [
        ("which part, which keys, which code", "which part, which keys"),
        ("`Dialog.tsx` in `references/patterns.md`", "\"A window on top\" in `references/patterns.md`"),
        ("`tabs.ts` below", "See Tabs below"),
        ("`announce.ts` below.", "See Messages below."),
        ("## Code\n\n`tabs.ts`: the[...]shown only by a background colour */\n```\n", """## The three that are drawn by hand most

**Tabs.** Each tab is a real button with the role `tab`, inside a `tablist`, and points to its panel. Each panel has the role `tabpanel`, can take the focus, and is named by its tab.
- Only the open tab can be reached with the Tab key. The left and right arrows move between tabs and go round at the ends, Home and End jump to the first and last. In a language written from right to left, the arrows swap.
- Moving to a tab opens it, marks it as selected, and hides the other panels. The page doesn't scroll along.

**Messages.** A screen reader only notices a change inside a region that was there before. A message that arrives together with its region is often never read.
- Put one empty region with the role `status` on the page when it starts, hidden from sight but not from screen readers.
- For a message: empty it, wait about 150 milliseconds, then fill it. So the same words twice are read twice, and typing fast gives one message, not ten.

**A new page without loading.** In an app that changes pages by itself, a screen reader says nothing and the focus is lost with the old page. After each change, not on the first load: set the page's title, make the main heading focusable from code
only, and move the focus there.

## Styles every page needs

- **A ring around whatever has the focus,** at least 3 pixels, drawn as an outline and not as a shadow: high contrast mode drops shadows.
- **Room above when the page scrolls to something,** as tall as a bar that stays on top, so it never covers the focus.
- **People who asked for less movement** get no animations, no moving scroll and no transitions.
- **In forced colours,** anything shown only by a background colour gets a border too.
"""),
        ("`SaveForm.tsx` in `references/patterns.md`", "\"A form that saves\" in `references/patterns.md`"),
    ],
    R + "accessibility.md": [("has the keys each part needs, and code to copy.", "has the keys each part needs, and how it should behave.")],
    R + "code.md": [("has tested code for requests, forms, windows, double clicks and safe saving. Look for the project's own version first.", "has the rules for requests, forms, windows, double clicks and safe saving. Look for the project's own version first.")],
    R + "logs.md": [("```json\n{\"time\"[...]\n```\n", "> time 2026-01-12 14:03:22, level error, event payment_failed, request_id r_8f2c, release 1.5.0, reason card_declined, provider stripe, took_ms 812, attempt 2\n")],
    R + "evals.md": [("```json\n{\"id\"[...]\n```\n", "> id: refund-late. Ask: \"Can I return this after 40 days?\" Must: says no, names the 30-day limit. Never: promises a refund. From: support\n")],
    R + "shaping.md": [("    // Each case[...]url: string }\n", "For an upload, each case carries only what it needs: *waiting* has nothing, *sending* has the percent, *failed* has the reason and whether they can try again, *done* has the file's address. A new case won't build until every place handles it.\n")],
    R + "apps.md": [
        ("Add `.md` to a page's address to get plain text, such as `.../human-interface-guidelines/app-icons.md`.", "They're on Apple's site for developers."),
        ("[core app quality](https://developer.android.com/docs/quality-guidelines/core-app-quality).", "its core app quality list, on the site for Android developers."),
    ],
    R + "audit.md": [("Read the front page, README, store page", "Read the front page, store page")],
    R + "checks/local.md": [("Settings, licences and saved files", "Settings, paid keys and saved files")],
    R + "checks/web.md": [("Try `//evil.example`,\n  `https:evil.example` and `\\evil.example`.", "Try another site's address\n  without its first part, with one slash missing, and with the slash the wrong way round.")],
    R + "design.md": [("A landing page, store listing or README has to show", "A landing page, store listing or project page has to show")],
    R + "docs.md": [("| README | Every project |", "| The project's front page | Every project |")],
    R + "driving.md": [("from the readme, the scripts", "from the project's front page, the scripts"), ("from the project's README.", "from the project's front page.")],
    R + "exporting-reviews.md": [("Sign up at appfigures.com.", "Sign up on Appfigures' site."), ("Sign up at appfollow.io and", "Sign up on AppFollow's site and")],
    R + "git.md": [("**The change list,** `CHANGELOG.md`, newest first,", "**The change list,** newest first,")],
    R + "packages.md": [
        ("## Before it's installed", "## Before you add it"),
        ("what does it download, and from where?", "what does it fetch, and from where?"),
        ("with its changelog read", "with its list of changes read"),
        ("Look it up in the registry and", "Look it up where such packages are published and"),
        ("or a version in the registry that isn't in the source", "or a published version that isn't in the source"),
        ("Many package managers can wait a few days before\n   they take a new version. Look in the manual of the one this project uses, and offer to turn it on.", "Take one that has been out for a week or more, unless it closes a hole you have."),
        ("Newer package managers block that until someone approves it. Read it first:", "Read that first:"),
        ("or an address that isn't the usual registry, needs", "or one that comes from an unusual place, needs"),
        ("- Your own private package names can't be claimed on the public registry: use a scope you own.", "- Nobody else can publish a public package under the name of a private one of yours: put a prefix you own before it."),
        ("**Already installed a bad one?**", "**Already added a bad one?**"),
    ],
    R + "pipeline.md": [
        ("a deploy command in the README?", "a deploy command on the project's front page?"),
        ("with the registry's trusted publishing instead of a stored key", "with trusted publishing instead of a stored key"),
    ],
    R + "pricing.md": [("Up to $1 million a year.", "Up to a million dollars a year.")],
    R + "reverse.md": [
        ("Check the license before you reuse a line", "Check its terms before you reuse a line"),
        ("depends on its license and the country. Many licenses rule it out.", "depends on its terms and the country. Many rule it out."),
    ],
    R + "screens.md": [("  license allows it,", "  terms allow it,")],
    R + "showcase.md": [("a store listing, a README or a short looping demo", "a store listing, a project page or a short looping demo")],
    R + "speed-fixes.md": [
        ("cut long work up: `inPieces.ts`", "cut long work up: see below"),
        ("```html\n[...]    work(item);\n  }\n}\n```\n",
         "**The picture people see first** gets a few sizes to choose from, its width and height, and high priority. Pictures further down get their width and height too, and load late.\n\n"
         "**Long work that lets taps through.** Work for about 30 milliseconds, give the page a moment, then go on. Take a stop signal, so a newer search ends the old one. A worker is better when the work needs nothing from the page.\n"),
        ("```sql\n[...]\n```\n", "For the 50 newest open notes of one owner, the index has the owner and the status first, then the date and the id, both newest first.\n"),
        ("`page.ts` in `references/patterns.md`", "\"On the server\" in `references/patterns.md`"),
        ("ask for all the ids at once, then hand them out.\n\n```ts[...]\n```\n", "collect the ids without repeats, ask for all of them in one query, then hand each row its own. No ids? No query.\n"),
        ("```ts\n// remember.ts[...]\n```\n", """What a good one does:

- **Everything the answer depends on is in the key,** such as the person and the language. Forget one, and people see each other's data.
- **One load at a time for each key.** Everyone who asks meanwhile waits for the same one.
- **An old answer for a short while,** as a new one is made. Too old? Then they wait.
- **Errors are never kept.** The next one tries again.
- **A limit on how many it holds.** The one loaded longest ago goes first.
"""),
        ("- **`forget` when it changes,**", "- **Throw the answer away when it changes,**"),
    ],
    R + "standards.md": [("from the project's README: \"Read", "from the project's front page: \"Read"), ("| The package manager's own check |", "| The audit that comes with the project's tools |")],
    R + "testing.md": [("following its own README |", "following its own guide |")],
    R + "tools.md": [("| **Fly.io** |", "| **Fly** |"), ("[Fly.io](https://fly.io)", "Fly")],
}
# The portal refuses a text change in a live plugin while a guide tells Claude to start another agent. So nothing here does: one session does the
# work in turns and says so, or the user opens another session. The full plugin still starts them.
ALONE = {
    R + "pricing.md": [("so read the linked page before you decide", "so read the company's own page before you decide")],
    "commands/audit.md": [("or into a prompt for another agent.", "or into a prompt they can take elsewhere.")],
    R + "audit.md": [("a person or another agent.", "a person or a session of its own.")],
    "commands/team.md": [
        ("Several agents build the plan at once, each on its own piece. You merge", "Get several pieces ready to build at once, each in a session you open. You merge"),
        ("optional: how many builders", "optional: how many pieces at once"),
        ("and run the team.", "and get the pieces ready."), ("A team already running:", "Already under way:"),
    ],
    S + "SKILL.md": [
        ("or run a team of agents.", "or build several pieces at once."),
        ("`references/tracking.md` says which, and when one fresh agent can take every\n     seat. When unsure about security, ask one. Give each the text under \"What to give a reviewer\" there, and nothing else. It's a fresh agent that hasn't seen this conversation. Start them\n     together, and don't say what you hope to hear. No agents? Do it yourself and say it wasn't independent.",
         "`references/tracking.md` says which. When unsure about security, add it. Take\n     each seat yourself, one after the other, reading the change from the start each time, and say in the report that the review wasn't independent. High risk? Suggest that the user opens a new session for it:\n     \"An independent review\" there has the text."),
        ("Only the reviewer\n     who sent it back looks again, unless the fix touches what another one cares about.", "Only the seat\n     that sent it back looks again, unless the fix touches what another one cares about."),
        ("Asked for several agents at once, or a team? `references/team.md`.", "Asked to build several pieces at once? `references/team.md`."),
    ],
    R + "committee.md": [
        ("Give the same page to four fresh agents, at the same time, each\n   with one seat. Don't say what you prefer. No agents? Take the seats in turn, and say it wasn't independent.",
         "Then take the four seats in turn, from that same page.\n   Finish one and write its answer down before you start the next, and don't change it afterwards. Say in the write-up that one session took all four."),
        ("\"Deciding without stopping\" in `SKILL.md`, and four agreeing agents don't change that.", "\"Deciding without stopping\" in the main guide, and four seats that agree don't change that."),
    ],
    R + "hard-bugs.md": [("let a script or a separate agent pull out", "let a script pull out")],
    R + "context.md": [("Give a separate\njob to a fresh agent and keep only its answer. ", "")],
    R + "code.md": [("Give that to a fresh agent and\nask it to break it. Check what it finds against the code,", "Then come back to it\nas someone who wants to break it. Check what you find against the code,")],
    R + "git.md": [("**Two agents at once?** One folder each, with a git worktree and its own branch. How a team does it:", "**Two pieces at once?** One folder each, with a git worktree and its own branch. How:")],
    R + "impact.md": [("For something big, give a fresh agent the change and what it's meant to do, and ask it to break it. It may only report what it made happen, with the\n   command and the output. Run that command yourself before you believe it.",
                       "For something big, start from what it's meant to do and try to make it fail. Only count what you made happen, with the\n   command and the output.")],
    R + "map.md": [("each by its own agent in its own folder:", "each in its own folder:")],
    R + "review.md": [
        ("starting fresh each time, or use separate agents if they agree to the extra cost. Then", "starting fresh each time. Then"),
        ("Give it to a fresh agent that hasn't seen this conversation.", "Suggest that the user opens a new session for it, one that hasn't seen this conversation: \"An independent review\" in `references/tracking.md`."),
    ],
    R + "reviewer.md": [(": don't start other agents or another review command", "")],
    R + "scope.md": [("small enough for one agent each", "small enough for one session each")],
    R + "stories.md": [
        ("Whoever builds a piece may be a fresh agent that never saw", "Whoever builds a piece may be a new session that never saw"),
        ("It always gets separate reviewers.", "It always gets a look for each seat, and an independent review."),
        ("That takes no extra agents.", "One session does that."),
        ("Every fresh agent reads the project again, and that's what uses up a plan. So spend them where they find something:\n- One builder for each piece. Planning, stories and points take none.\n- One reviewer who takes every seat for a small change. Risky work, and 5 points, get one for each seat: `references/tracking.md`. The owner can\n  ask for one each every time.",
         "Every new session reads the project again, and that's what uses up a plan. So suggest one only where it finds something:\n- For a small change, one look that takes every seat is enough. Risky work, and 5 points, get a look for each seat, and are worth an independent review: `references/tracking.md`."),
        ("The team finishes sooner, but it doesn't use less.", "Several pieces at once finish sooner, but don't use less."),
    ],
    R + "security-project.md": [("by a fresh agent that tries to prove each one wrong. Drop what it can.", "once more: try to prove each one wrong. Drop what you can.")],
    R + "shaping.md": [("With agents to spare, let two fresh ones sketch without seeing each other. If both come\nback with the same shape, that's a good sign. If they have nothing in common, the question was unclear.", "If the two\nhave nothing in common, the question was unclear.")],
}
# references/listening.md isn't in this version, and neither are the lines that came with it: claude-directory/ stays as it is until the portal has answered.
LISTENING = {
    S + "SKILL.md": [(" What people say in forums and threads? `references/listening.md`.", "")],
    R + "tools.md": [("| Hear what people say outside the stores |[...]no web search |\n", "")],
    R + "validate.md": [
        (" No answer? Carry on with your best guess, mark it as a guess in the bet, and ask again next to the verdict.", ""),
        (" Prices and dates are usually on[...]ask what it says. \"Not found\"", " \"Not found\""),
        ("Then the complaints most worth answering, three at most and fewer if that's all there is,", "Then the three complaints most worth answering,"),
        (" Look for the dead ones too: who tried this and stopped, and what they said about why.", ""),
        ("\n   Then hear the people who never wrote a review, and look for the ones who'd prove the bet wrong: `references/listening.md`.", ""),
        ("unknown, and the strongest thing you found against the idea[...]End with the cheapest way", "unknown, and the cheapest way"),
        (" They have no stars, so they're counted apart: `references/listening.md`.", ""),
        ("Say so, and carry on with the other steps and `references/listening.md`.", "Say so and carry on with steps 1, 2 and 7."),
    ],
}
for path, more in list(LISTENING.items()) + list(POLICY.items()) + list(WORDS.items()) + list(ADDRESSES.items()) + list(ALONE.items()):
    SWAPS.setdefault(path, []).extend(more)

# The same few words on many pages: (what it says, what this version says). A word that isn't covered stops tools/directory.py.
EVERYWHERE = [
    (r"what's installed", "what's already there"), (r"(version|library|package) that's (already )?installed", r"\1 the project already has"),
    (r"at the installed version", "at the version in use"), (r"installed fresh", "set up fresh"), (r"an installed update", "an update people have"),
    (r"None once it's installed", "None once people have it"), (r"Someone installs, updates or depends on it", "Someone sets it up, updates it or depends on it"),
    (r"views and installs", "views and new users"), (r"\b([Ff])irst download\b", r"\1irst load"), (r"What is downloaded or loaded", "What is loaded"),
    (r"but it downloads fast", "but it loads fast"), (r"It downloads slowly", "It loads slowly"), (r"other things download first", "other things load first"),
    (r"It's downloaded but not shown", "It's loaded but not shown"), (r"already download it", "already use it"), (r"The code people download", "The code people receive"),
    (r"Add a download button", "Add an export button"), (r"no download button", "no export button"), (r"press Download\b", "press Export"),
    (r"Download your finished list", "Export your finished list"), (r"Download the list", "Export the list"), (r"Download as \*\*CSV", "Save as **CSV"),
    (r"so download the last", "so save the last"), (r"the CSV download in", "the CSV file from"), (r"\"Download now\"", "\"Get it now\""),
]

---
name: inspect-changes
description: >
  Prove a change works before it's merged. Runs the full check once, finds tests that were weakened or skipped to get a pass, runs the new tests on the old code to see if they prove anything, tries it by hand, then has fresh agents review it for correctness, security, UX and operations. Use for "review this PR", code review, security review, "is this ready to merge?", or checking an AI agent's work. Not needed if the ai-agent-lifecycle skill is installed: it has this step.
license: MIT
metadata:
  internal: true
---

# Is it really done?

An agent says it's done. This is how you find out: use it, run the checks, look for checks that were made weaker, and let someone who didn't write it read it.

`lifecycle` below means `python3 <this skill's folder>/scripts/lifecycle.py`. It needs Python 3.9 and a git repository, and keeps its notes in the project.

**Only want an opinion on a pull request, a branch or somebody else's work?** Read `references/review.md`. It changes nothing and needs none of the steps below.

## Open it

- `lifecycle init`, once per project. Check that the commands it found really test the project.
- `lifecycle start "<what the change is for>" --done "<something you can watch happen>" --base <main branch>`, with two to four `--done`. With `--base`, everything since the branch began counts, so it works on code that's
  already written. Is a task open already? Carry on with that one: `lifecycle next`.
- It asks about mockups, diagrams and docs. Nothing to add? `lifecycle design rest --skip "<why>"`.
- `lifecycle risk` says how risky it is. High? Show the user what it does and record their answer: `lifecycle approve "<their words>"`. Never write that for them.

## Prove it

First use it yourself, then the script, then people.

**No `.ai-agent-lifecycle/config.json`?** The script can't help. Use it, run the project's tests, and your new ones on the old code, where they should fail. Sign-in, files, money or personal data? Attack a copy (`references/attack.md`). Then review the change with `references/review.md`, by a fresh agent if you have one.
Report, and ask before you commit. Broken before this change? Report it, apart. The rest of this page needs the script, so stop here.

- Use it the way a person would, and show that each "done" point works: `lifecycle tried "<what you did>" --run "<command>" --expect "<text>" --done 1`, or `--saw "<what happened>"` for what only eyes can judge.
  Takes more than one step to start? Write down how once: `references/driving.md`. After a fix, `lifecycle tried --again` repeats the commands. In a browser, that's Playwright: `references/playwright.md`.
- **A screen changed?** Show it before and after, one pair for each screen and state you touched: empty, loading, an error, phone width, dark. `lifecycle tried "<screen, state>" --saw "<what changed>" --before old.png --after new.png`. Forgot the
  old one? `git worktree add <folder> <base>`, and run that. A new screen: `--new`. For a command, `--run` with `--old` shows both. `lifecycle ready` puts it all on one page for the user.
- While you work, run only the tests for what you changed. Then `lifecycle check` runs the full check, once. It failed? Rerun only
  what failed and what the fix touches, then check once more. Never repeat a test on code that already passed it.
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
  `.ai-agent-lifecycle/later.md`, and move on. Damaged data and private information getting out always count. A note that asks for a feature goes in the plan. If a finding is wrong, show the case that proves it:
  `lifecycle answer <role> "<why>"`.
- `lifecycle ready` ticks the piece and prints the report and the page, or says what's missing. Commit the tick. Open the pull request with it. Once it's pushed: `lifecycle ci --wait 20`. Ask for a merge when that's green. The user merges.
  Then `lifecycle finish`, or `lifecycle finish --merged` if the main branch has moved on.
- Merged the main branch into yours? `lifecycle sync`, so other people's work isn't counted as this task.

## When to stop

Exit code 3 means stop: the same failure three times, or three rejections in a row. Tell the user what you tried, what you think the cause is, and what you need. Never weaken a test, waive a check or record an
approval just to get past one. If a check is wrong, say so and let the user decide.

**Lost, resumed or compacted?** `lifecycle next`.

Lead with a yes or a no. Then what must change, worst first, and what nobody checked.

## This skill on its own

It's the Inspect step of [AI Agent Lifecycle](https://github.com/RyasChap/ai-agent-lifecycle), and it works alone. Something missing from an earlier step? Do the smallest version yourself, say so in a line and go on.
The steps are Validate, Scope, Design, Architect, Code, Inspect, Release and Monitor, if a guide names one.

- Open a guide in `references/` only when you need it.
- "The full skill's guide" means one that isn't here. Go on without it, and don't tell the user to install anything. They ask for the rest? `npx skills add RyasChap/ai-agent-lifecycle`
- Notes go in `.ai-agent-lifecycle/` in the project, so the other steps can read them. Make a file only when you need it. Somebody else's project, or a team's? Ask before you add any.
- `<this skill>` in a command means the folder this file is in.

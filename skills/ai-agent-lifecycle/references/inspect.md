# Is it really done?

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

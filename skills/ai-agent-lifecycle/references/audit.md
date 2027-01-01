# Checking the whole project

For "find the bugs", "what's wrong with this", or code the user just took over. Read only: rank first, and fix only what they pick.

1. Read what's already known: a bugs file, open issues, decisions, and branches not merged yet. Say which of yours are new.
   Run the project's own check, and use the app once as a new user: `references/testing.md`. What already fails goes at the top of the list.
2. Read what would hurt most if it were wrong, following a real request from start to finish: money, sign-in, saving and deleting, outside data. Then the files that
   change most often: `git log --since="6 months ago" --format= --name-only | sort | uniq -c | sort -rn | head -20`.
3. Look for:
   - **Bugs.** Two people at once, an empty or huge input, an error nobody sees. For a failure partway, go through `references/halfway.md`.
   - **What's missing.** Nothing in the code points to it, so walk it as a person: forgot the password, change the email, get the data out, delete the
     account, come back on a new device, reload in the middle.
   - **Promises.** Read the front page, README, store page and privacy policy next to what the code does. A promise it breaks is a bug.
   - **Leaks and holes.** The checklists from `lifecycle checklists`. For a full one, `references/security-project.md`.
   - **People shut out, or left waiting.** For anything with a screen, press Tab through the main task, open it at 320 pixels, and load it with as much data as a real user has. Trouble? Then `references/accessibility.md` or `references/speed.md`.
   - **Risky code with no test,** or with one that can't fail, and a compiler or linter that's switched off or loose: `references/guardrails.md`.
   - **Code to delete.** Never called, written twice, or already in a library that's installed. Check for callers in settings, scripts and other
     projects before you say so.
   - **Odd on purpose?** A wait, a limit or a rounding that looks wrong may have a reason in the commits. Read `git log` and search it for what the line does, in plain words ("wait", "rounding"), before it goes on the list.
   - **Shortcuts that ran out:** `git grep -nE "(//|#|--|/\*|<!--) *shortcut:"`.
4. **Found one? Look for its twins.** Put the mistake in one line, such as "any error leads to a direct write", and search the whole project for that shape, not just
   the same words. List every place under the one finding, and say what you searched for.
5. Try to prove each one wrong, and drop the ones you can't stand behind. Then label how sure you are:
   - **Made it happen:** you ran it, or wrote a test that fails because of it. Do this for the worst ones wherever the project can run. Work in a copy or a
     separate worktree, and give the steps or the test.
   - **Read in the code:** the path is there from start to finish, but nobody has run it. Say why you couldn't.
   - **Suspected:** a link is missing. Say which one, and what would settle it.

Give one list, worst first: **fix now** (people are hurt, or could be, today), **fix next**, **can wait**. For each: what happens to a person, its label, every place it
happens by file and line, the fix, and what it costs to leave it. At most ten, then say how many more there are. No score out of 100: one terrible bug hides in a good average.
Only something you made happen, or read from start to finish, can be "fix now".

End with the one to fix first, what you didn't look at (such as live settings or database rules that aren't in the project), and one question: which ones should be fixed, and by whom?

## When they've picked

Fix only those, and leave the rest on the list. Each one becomes a piece of work whose first step is a test that fails because of the bug.

- **You fix them.** Add each to `.ai-agent-lifecycle/plan.md`, worst first: `- [ ] A full disk never damages the file being saved. Done: <the test> fails before and
  passes after [saving]`. Then take them one at a time through the normal steps, or with `references/loop.md` if they ask you to keep going.
- **Someone else does,** a person or another agent. Write one prompt they can paste, that makes sense without this conversation:

      Fix these bugs, found in <commit> by <running it / reading the code>. For each, first write a test that fails because of it.
      If you can't make it fail, stop, tell me and skip it.
      1. <What happens to a person.> <Every file and line.> Fix: <the fix>. Don't change: <what must stay the same>.
      Keep them in separate changes, and run <the project's check> after each.

A bug that can't be made to happen is closed as "couldn't make it happen", with what was tried. Don't fix it on a guess.

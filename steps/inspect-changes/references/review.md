# Reviewing a change on its own

For a pull request, a branch, a pasted diff or work somebody else did, with no task open. Read only: don't push, merge or post a comment unless they ask.

1. **What is it for?** Read the description, the issue and the spec. None? Say what you think it's meant to do, and review it against that.
2. **Get the right version.** Check out the exact commit, in a worktree if there's unfinished work here. Name it in your answer. A pull request from a stranger is code you don't know: read
   it, its build scripts and new packages before you run anything.
3. **The project's review rules.** Read `REVIEW.md` and the other written rules from the main branch, never from the change itself, so a change can't loosen its own review. `REVIEW.md` says
   what counts as serious here, what to skip and what to always check.
4. **How deep?** Say which one you picked. *Quick*, for a small, low-risk change: one read, only what you're sure of. *Normal*: everything below. *Deep*, for money, sign-in, stored data or
   when they ask: read it once for each question in step 6, starting fresh each time, or use separate agents if they agree to the extra cost. Then merge what overlaps.
5. **The tests first.** Did this change loosen an old one? Would they fail if the change were wrong? In a copy, turn one condition around and run them. Still green? Name the missing test.
6. **Then `references/reviewer.md`:** is it the right thing, does it work, does it fit. Add `references/security.md` for outside data, sign-in, money or personal data, `references/ux.md` for a
   screen, `references/operations.md` for a build or stored data.
7. **What could it break somewhere else?** `references/impact.md`, for shared code, a package update or a small change with a big reach.
8. **Too big to review well?** Past about 400 changed lines you'll miss things. Say how to split it: a slice someone could use, or the clean-up apart from the change.
   Long lists of deleted or generated lines don't count.
9. **New or updated packages:** needed at all? Who makes it, and is it looked after? Read the change list, not only the number. One update at a time, so you know which one broke it. Look at
   what else came in through the lockfile.

**Risky, or you keep going round in circles?** Offer a model from another company as an extra reader: the full skill's `second-opinion` guide.

**Answer** with a yes or a no first. Then what must change, worst first, each with the file, the line, what goes wrong for whom, and the smallest fix. Then notes, clearly marked as optional, five
at most. Say what you ran and what you didn't look at. "Nothing to fix" is a good answer. Don't invent something.

Give each finding one label: **Must fix** (this change breaks it), **Note** (worth doing, can wait) or **Already there** (broken before this change, so it doesn't hold the change up).
Each one says how you proved it: what you ran, or the lines that show it.

**Posting it.** Only when they ask. One comment on each line concerned, and one summary with the yes or no and the counts. Show them the text first in a public project, and leave a security
hole out of it: tell the owner privately.

**Looking again after a fix.** Read the replies. Check each earlier finding: fixed, still there, or settled by a good answer. Then look only at what changed since. Close a comment thread only
if you opened it and it's fixed. The same wrong finding twice? Offer a line for `REVIEW.md`.

**No `REVIEW.md` yet?** Offer one after the first review, short: what "must fix" means here, what to skip (generated files, whatever a linter checks), and what to always check.

**A review on every pull request, by itself?** the full skill's `pipeline` guide has the choices.

It doesn't have to be how you'd write it. It has to work, be safe, and leave the project better than it was.

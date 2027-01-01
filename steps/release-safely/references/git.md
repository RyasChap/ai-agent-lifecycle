# Git and version numbers

The project's own habits win: read its last twenty commits, its open branches and its contributing guide first. Nothing there? Use these.

- **Main always works.** Every change gets its own branch and lives a day or two. Not finished? Merge it switched off, or split it.
- **One commit, one reason,** with its tests green. Tidying up goes in its own commit, apart from the change.
- **One pull request, one story.** About 100 changed lines is easy to review. Past 400, split it.
- **Look before you commit:** `git diff --staged`. No keys, no leftovers, no files you didn't mean to touch.
- **Before you suggest a merge,** read the whole diff, changed tests included. Green and no conflicts doesn't mean right.
- **Ask first** before you push to main, push over shared history, delete a branch that isn't merged, or throw away changes you didn't make.
- **Two agents at once?** One folder each: `git worktree add ../<name> -b <branch>`. The team does this by itself.

## One change, from start to finish

**The branch:** the kind of work, the card, and what it's about.

    feature/42-export-list
    bug/57-double-payment
    chore/61-update-packages

**The commit:** what it does in under 60 characters, then why. The code already shows how.

    Add a download button for the finished list

    People were copying tasks into a spreadsheet by hand. Tasks that start
    with = are written as text, so a spreadsheet never runs them.

    Refs #42

**The pull request:**

    Add a download button for the finished list

    Why: people were copying tasks into a spreadsheet by hand. Closes #42.
    What changed: a new route, a link under the list, four tests.
    How to try it: finish two tasks, press Download, open the file.
    Checked: the full check, the new tests fail on the old code, opened in Numbers.
    Not checked: Excel on Windows.
    Saw it, left it: the date format differs between two screens. Now #63.

"Saw it, left it" keeps other problems out of this change without losing them. Never say something was checked when it wasn't.

**The version.** It's a promise to whoever uses it:

| What changed for them | Number | 1.4.2 becomes |
|---|---|---|
| Something they use stops working, or needs a change from them | The first | 2.0.0 |
| Something new, and nothing old breaks | The second | 1.5.0 |
| Only fixes | The third | 1.4.3 |

Not sure whether it breaks something? Then it does. Before 1.0.0, a break moves the second number. A website with no version people see can use the date instead. No tags yet? Say which commit you take for the last version, and why.

**The change list,** `CHANGELOG.md`, newest first, in words the people who use it would say:

    ## 1.5.0, 2026-03-14

    ### New
    - Download your finished list as a spreadsheet file (#42)

    ### Fixed
    - Pressing Pay twice no longer charges you twice (#57)

**The release:** the number in one place, the change list, and a tag on the exact commit that passed. The user says go before it's pushed.

    git tag -a v1.5.0 -m "Download your list, and a fix for double payments"
    git push origin v1.5.0

Never move a tag or use a number again. Something wrong with 1.5.0? Put out 1.5.1.

## When it goes wrong

- **A bad change is on main:** `git revert <commit>`. It undoes it in the open, and nobody's copy breaks.
- **A conflict:** find out what both sides wanted before you pick one. Run the full check after, because two good changes can break each other.
- **It used to work:** `git bisect run <the failing test>`.
- **Lost something:** `git reflog` before anything else. Most of it is still there.
- **A key was committed:** replace the key first. Taking it out of the history comes second, because others may already have it.

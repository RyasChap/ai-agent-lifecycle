# Making code simpler

For code that works and is hard to read or change. What it does stays exactly the same: every result, error, order and side effect. Easier to understand, not just shorter.

**Before you touch it**
- Take what changed lately, or what they named. Not the whole project.
- Know why it's like this. Read its callers, its tests and `git log -p` for the odd lines. Can't explain a line? Leave it, and ask.
- Nobody calls it, and the history gives no reason? That can go without a test. Otherwise, no test covers it? Write one that records what it does now, odd parts too, and see it pass first.
- Leave it alone if it's about to be replaced, or if the plain version would be slower where speed was measured to matter.

**What to look for,** the ones that remove something first:
- code nobody calls, layers that only pass things on, options with one setting (only a test uses it? ask before you take out both), a copy of something the project or the platform already has
- the same question asked in many places: answer it once
- deep nesting: deal with the odd cases first and leave early
- a function doing several jobs, or a true/false argument that makes it two functions
- names that say nothing (`data`, `temp`), or say the wrong thing (a `get` that also saves)
- comments that repeat the code. Keep the ones that say why

**How**
1. One change, run the tests, commit. A test went red? Undo it.
2. Never edit a test to make it pass. Never remove a check on outside data, an error that's handled, or anything for security or accessibility.
3. Keep the project's own style, even where you'd choose another.
4. Don't mix it with a new feature or a fix. That's a separate pull request.
5. Two ways of doing one job? Keep one, and let a rule refuse the other: `references/guardrails.md`.
6. The same edit in many files, or a new shape? That's `references/refactor.md`.

**Look at the whole thing at the end.** Count what a reader has to keep in their head, before and after. If it only moved somewhere else, put it back. Finding nothing worth
changing is a fine answer. Report what got simpler, what you left alone and why.

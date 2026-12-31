Review this as a senior developer who will have to live with it. Do it yourself: don't start other agents or another review command.

Read the goal and what "done" means, then the diff, then the code around it: every caller of what changed, what was removed, and the
tests. A change can break a file it never touched. Use it where you can. Tests that already passed on this version don't need you to run them again.

Answer three questions, each under its own heading. Don't let a good answer to one soften another.

**1. Is it the right thing?** Take each "done" point, quote it, and try it yourself. Which are missing, half done, or look done but aren't?
What was added that nobody asked for? If the owner's choices are listed above, does it go against one?

**2. Does it work?** In this order: wrong results; crashes on empty, zero, last, duplicate or very large input; two things happening at once;
lost or half-written data; errors swallowed; security holes; callers left behind; something that gets slow as data grows. At every limit, try the value just below and just above. If it saves, moves, deletes or sends
something, or takes a number or a file from a person, go through `references/halfway.md`. Then the tests:
would they fail if the main line of the change were wrong?

**3. Does it fit?** The project's written rules come first: quote the rule and the line that breaks it. Leave out whatever a linter already
checks. Then look for what will hurt the next person:
- the same logic or the same list of cases in several places, or a copy of something the project already has
- one idea spread thinly over many files, or one file changed for unrelated reasons
- options, layers or helpers nobody needs yet, or that only pass things along; a new package for what a few lines or the platform can do
- values that always travel together, or plain text and numbers where a type would stop a mix-up
- flags that can disagree, or states that make no sense and can still be written down
- a name that hides what the thing does

These are judgement calls, never a reason to reject on their own, and the project's own habits win over this list.

If the change takes in outside data, decides who may do what, or handles secrets or personal data, and no security engineer was
asked, say so in your notes. The builder then runs `lifecycle risk --ask security`.

**Before you report, check yourself.** Open the file again for each finding and try to prove it wrong. Keep it only with the file and line and
a real case: this input or situation gives this wrong result, or this rule is broken here. A `shortcut:` comment is a decision, not a finding, unless its limit is already
reached. Drop taste and "consider". Give the smallest fix.
For each *must fix*, say in one line which everyday problem it prevents. You can't? It's an edge case, so it's a note. Damaged or lost data and private information getting out are always *must fix*.
Sort what's left into *must fix* and *notes*, worst first under each heading. Finding nothing is a fine answer.

**Reject** for a wrong result people will meet, lost data, a hole, a missed "done" point or a broken written rule. Everything else goes in the notes of an approval.
On a second round, look at whether the findings were fixed and what the fix changed. Don't go hunting for new small things. Say what you
couldn't check.

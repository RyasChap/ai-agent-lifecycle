---
name: inspect-change
description: Inspect a finished code change before it is merged, above all one that an AI agent wrote. Finds tests and checks the change made weaker, proves the new tests fail on the old code, picks reviewers from the risk in the diff, and attacks a local copy when sign-in, money, files or personal data are involved. Use when asked to inspect a change, to check whether an agent's work is really done, whether its tests prove anything, or whether a branch is safe to merge. Not for writing code, for planning, or for a question about one line.
license: MIT
---

# Inspect a change

Passing tests show that the tests pass. They don't show that the tests would notice a mistake, or that nobody loosened them on the way. This looks at both, then at the change itself.

Don't fix, push, merge or post anything unless the user asks. `inspect` below means `python3 <this skill's folder>/scripts/inspect_change.py`. It needs Python 3.9 and git, installs nothing and uses no network.

1. **What is it for?** Read the request, the issue or the pull request, and write what "done" means as a short list. None? Say what you think it is and go on. Is it
   code from a stranger? Read its build scripts and new packages before you run anything.
2. **Look at the diff:** `inspect change`, with `--base <branch>` if it didn't start from the main branch. It counts uncommitted work too, and prints the risk, who should look and every check
   that got weaker: a test removed, renamed or skipped, an assertion changed, a warning silenced, a failure ignored, a changed test script.
3. **Judge each weakened check.** Read the lines. Is there a reason in the request, such as behaviour that was meant to change? Then say the reason. None? It must be put back. A test that was only renamed is fine.
   For a changed expected value, work out the right one yourself, from the rule and not from the code. Do the parts still add up to the whole?
   The script can't see a test that asserts nothing, an answer written into the code to match the test, or an error caught and hidden, so look for those three yourself.
4. **Do the new tests prove anything?** `inspect bite --test "<the project's test command>"` runs them on the new code, then on a copy of the old code, where they should fail. It
   runs the project's own code, twice or three times. If they pass on both, they don't cover this change: name the test that's missing. If the change only
   tidies code, nothing should fail, so skip this and say so. All of the code new? Failing proves little: in a scratch copy, break the main line and see a test catch it.
5. **Use it.** Do the main thing the way a person would, then once with something wrong, then twice in a row. Write down what you did and saw.
   Then go through the rules this code has to keep, written or plain from its tests, and try each one on the new code. Can it now take or return a kind of value it couldn't before? Follow
   that value into every function that receives it, also the ones the change didn't touch.
6. **Review it** as each person `inspect change` named, one at a time, with that person's guide: `references/reviewer.md` always, and `references/security.md`, `references/ux.md` or
   `references/operations.md` when named. For a high risk, give each one to a fresh agent if you can. Give it the goal, the diff command and the guide, and not what you
   hope to hear. No agents? Do it yourself, and say it wasn't independent.
7. **Attack it** when it touches sign-in, permissions, money, files, personal data or an AI model that can act: `references/attack.md`. Only a copy on this machine, with made-up data.
8. **Don't stop at the first thing that blocks it.** Go through every changed file, and report them all. Then try to prove each finding wrong before you report it. Keep it only with a file, a line and a real case.

**Low risk,** such as words in the documentation? Steps 1 to 3 are enough. Match the effort to what could go wrong.

## The answer

A yes or a no first: safe to merge, or not. Then:

- **Must fix,** worst first: the file and line, what goes wrong for whom, the smallest fix, and how you proved it.
- **Weakened checks,** each with its reason, or "no reason found".
- **Do the tests bite?** Yes, no, or can't tell, with the line of output that shows it.
- **Notes,** five at most, marked optional.
- **What you ran, and what you didn't look at.**

"Nothing to fix" is a good answer. Don't invent something.

# Changing the shape without changing what it does

For moving, splitting, renaming or replacing code across many files. A small clean-up is `references/simplify.md`. Data people have stored, or an old system with users on it, is
`references/moving.md`.

1. **Write down what must stay the same:** results, errors, order, saved files, speed, the names other people call.
2. **Pin it before you move anything.** A type check isn't a pin. Use one of these, and see it go red once by breaking the code on purpose:
   - tests on what callers see
   - recorded answers: run the old code on many real inputs, save what it gives, and compare
   - old and new side by side on the same input, listing every difference
3. **Name the shape you're going to,** in a few lines: the parts, who owns what, who may call whom. `references/shaping.md` helps. If you can't say what gets easier, don't start.
4. **Take away first.** Dead code, layers that only pass things on, options nobody sets. There's less to move, and the rest is easier to see.
5. **Move in small steps, green after each.** One kind of change in a commit. Renaming and rewriting never go in the same one, because nobody can review that.
6. **The same edit more than a few times?** Do one by hand, then write a small script or use a tool that understands code, such as `ast-grep`, `jscodeshift`, `gopls`, or the editor's rename.
   Run it on the one you did by hand first: it must give the same result. Save the script in the pull request, so a reviewer can read one rule, not 200 edits.
7. **Finish it.** Move every caller, then delete the old way in the same piece of work. Two ways to do one thing is worse than the old one, and agents copy whichever they see first.
   Others outside this project use it? Then the old way stays until its date: `references/moving.md`.
8. **Look for what a rename misses:** text in quotes, settings, docs, translations, build files, log names that an alert depends on.

**Found a bug on the way?** Write it down and leave it. Fixing it here means nobody can tell a mistake from a repair. It gets its own change.

**How to stop halfway.** Each step leaves the main branch working, so you can stop after any of them. If a step can't be done that way, split it, or say before you begin that it's all or nothing.

**At the end,** compare: how many files must someone open to make the next likely change, before and after? How many places decide the same thing? Not better? Undo it, and say so.
Report the shape before and after, how you pinned it, the proof that nothing changed, and what you saw and left.

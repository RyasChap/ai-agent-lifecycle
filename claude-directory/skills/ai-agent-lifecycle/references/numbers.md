# Can you trust this number?

For anything you measured and want to act on: faster, smaller, cheaper, fewer errors, better answers. `references/speed.md` says what to try. This says whether it worked.

**Before you run it,** write the sentence you hope to say: "Export is 30% faster for a list of 60,000." Then write what result would change your mind. Every question below is a test of that sentence.

1. **Did the work happen?** Count it: rows written, requests answered, pictures drawn. A result nobody reads may never have been worked out, and an error page is very fast.
2. **Did anything fail?** Print the number of errors beside the time, and check that the answers are right, not just there.
3. **What holds it back?** Name the thing that stops it being twice as fast: one busy core, the disk, waiting for a service. Take that from a profile, not from reading. The tool that
   sends the load can be the slow one.
4. **Is it a fair fight?** The same data, versions, settings and build that people get, with caches equally warm. One side tuned and the other on its defaults compares settings, not ideas.
5. **Is it possible?** Do the sum. A part that takes 10% of the time can't make the whole more than about 11% faster. If it says otherwise, you measured something else.
6. **Does it happen again?** At least five runs of each, taking turns: old, new, old, new. Give the middle one and the spread. A gap smaller than the spread is no difference.
7. **Would anyone notice?** Put the small result next to the whole thing a person waits for.

**Say it like this:** "Export of 60,000 rows: 4.1 s before, 2.9 s after. Middle of 7 runs each, 2.8 to 3.1 after. No errors, same file. Now held back by writing to disk." If you
can't answer 1, 2 or 3, say "not clear yet".

## Getting one number down, step by step

When one fix isn't enough and someone wants a target.

1. **Agree on** the number, the target, what must not get worse, and when to stop: "under 2 seconds, or 10 tries".
2. **Make one command** that prints it, with its errors. Run it on an easy case and a hard one. If it can't tell those apart, it won't notice your change either. Then leave it alone:
   changing the ruler halfway makes every earlier number useless.
3. **One idea at a time.** Write why it should help, try it, measure, run the tests. Clearly better and still green: commit. Anything else: undo all of it.
4. **Keep a list** of every try, the failed ones too: idea, before, after, kept or not. Read it before the next one.
5. **Try them in this order,** since the first ones cost least: don't do the work at all, do it once and keep the answer, do it less often, do it later, do it while nobody waits, do several
   at once, and only then do the same work faster.
6. **Stuck after three or four?** Profile again. The slow part has probably moved.

Never lower the target quietly to reach it. A win that breaks something is undone, however large.

# What could this change break?

For a small change you don't trust, shared code, a package update, or anything many parts lean on. A list of callers isn't the answer: any search gives you that. The answer is
the break that a search doesn't show.

1. **Say what really changes.** Not what the title says. What does it now do differently on an empty value, an error, a second call, or an old saved file?
   Taking something out, or changing an odd number, wait or order? Read why it's there first: `git log -S '<it>'` and the commits around it. That is often the whole answer.
2. **Find the one fact that makes it safe.** Most changes are fine because of a single thing, such as "nobody saves this value" or "this only runs after sign-in". Write it as one sentence.
   Can't? Then you don't know yet that it's safe.
3. **Prove that fact.** See how far down this list you can cheaply get, and say where you stopped:

   | How sure | What you have |
   |---|---|
   | 1 | You believe it |
   | 2 | You can point at the line, in this code or the package's own source, at the installed version |
   | 3 | You walked through the bad case step by step, and it can't get there |
   | 4 | You ran a small script or test against the real code, and it would have failed if you were wrong |
   | 5 | You saw it in the running product |

   For money, sign-in, stored data and anything that can't be undone, stop at 4 or 5, never before.
4. **Look where a search stops:**
   - saved files, database columns, caches and messages in a queue that the old version wrote
   - names built from text, settings, templates and translations
   - another language or program that reads the same bytes
   - an app people haven't updated, talking to the new server
   - order and timing: start-up, shutdown, two at once, a retry
   - switches that are off here and on for somebody
   - whoever uses your output without telling you: a report, a script, a webhook
5. **Try to break it once more.** For something big, give a fresh agent the change and what it's meant to do, and ask it to break it. It may only report what it made happen, with the
   command and the output. Run that command yourself before you believe it.

**Answer with:** what it does, the fact it rests on and how sure you are that it's safe (1 to 5), the real risks with `file:line` and how likely, what you checked and cleared, and the cheapest test that would catch
the worst one. Couldn't prove it? Write "not proven" in the first line.

Was the change moved onto a newer main branch, or edited after the check? The answer was for the old version. Compare `git diff` then and now, and check again what differs.

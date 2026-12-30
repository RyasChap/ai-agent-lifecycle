# Moving off something old

Replacing a library, a service, a database, a screen or a whole system, changing how data is stored, or taking a feature away. The danger is the time in between, when old and
new both exist, and the data, which going back doesn't bring back.

## Should you?

- What does staying cost: security holes, time lost, money, work it blocks? What does moving cost, and who pays? "It's old" isn't a reason. If staying is
  cheaper, say so and stop.
- **Find everyone who depends on it.** Search the code, then look at what's really used: logs, counts, settings, timed jobs, other projects, saved files, links and
  old app versions still out there. If nobody counts it, start counting before you decide.
- **Write down what it really does,** the odd parts too. Record real input and output now and keep them as tests. Source code lost, or nobody left who knows it? `references/reverse.md`. The new one has to match, or differ on purpose.

## The safe order

1. **Put a door in front.** All callers go through one place, still using the old one. Ship that alone.
2. **Build the new one behind it,** one slice someone could use, not everything at once.
3. **Compare on real work.** Run both, use the old answer, and log where they differ. Never run something twice that charges, sends or deletes.
4. **Switch a few,** then more, with a switch that turns back in seconds. Say what number means stop.
5. **Wait** long enough to see the rare things, such as the end of the month.
6. **Remove the old one:** code, tests, settings, keys, jobs, docs, the bill, and the door if it no longer helps. A move that stops at 90% leaves two systems to look after,
   so put this step in the plan with a date.

Don't add features to the old one meanwhile, or improve things along the way. Move first, improve after.

## Changing stored data

Never rename or change a field in one go. While a release rolls out, old and new code run side by side, and one of them would look for something that isn't there.

1. **Add** the new field, empty allowed. Release.
2. **Write both,** in the same transaction. Release.
3. **Copy the old rows** in small batches that can stop and carry on. Doing it twice changes nothing, and it doesn't overwrite newer values.
4. **Compare:** counts, empty ones, and a sample by hand. Rows that don't fit go on a list. They're never dropped or guessed silently.
5. **Read the new one,** still writing both. You can go back until here.
6. **Stop writing the old one,** and in a later release, delete it. If the old field must have a value, relax that first.

- Take a backup and restore it somewhere before step 6. A "down" script brings back the column, not what was in it.
- Try it on a copy as big as the real thing. How long does it take, and does it lock anyone out? Many databases can add an index without blocking.
- **On people's own devices** you can't run it for them or see it fail. Someone may skip five versions, so every step has to work from every old one. Keep the old file until the
  new one has been opened and checked. An app older than the file says so, and never opens it as empty.
- Moving accounts? Bring passwords over as they're stored, if the new place accepts that. Otherwise everyone needs a reset, and has to hear it first.

## Taking something away

- Tell people what goes, when, why, and what to use instead, in the place where they use it. Do the move for them wherever you can.
- Let them get their data out first.
- Before the last day, switch it off for an hour or a day, with a clear message. That finds the ones who didn't hear.
- Ending something people pay for or rely on is the user's decision, with their words recorded.

## Who can stop it

High risk whenever stored data changes: `lifecycle risk --raise high`, and the user says yes to the plan before you start. Deleting the old data is its own yes, later.

You're finished when nothing calls the old one, by count and not by belief, and it's gone.

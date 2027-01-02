# Do the Inspect commands help?

On January 2, 2027, all 11 Inspect commands were run on two made-up apps with mistakes planted in them, next to the same AI without the plugin. Security was worse with our old guide. This page says what was found, and what changed in 0.53.0.

## How

- **Two apps,** about 65 planted mistakes in each: one in Node, one in Python. Each also has ten things that look wrong and aren't.
- **The first app was for learning.** The guides were changed after seeing its results. **The second stayed sealed** until the changed guides were frozen, so its numbers are the ones to trust.
- **Three ways:** no plugin, 0.52.0, and the new guides. Each run was a fresh agent with its own copy. Another agent marked the reports without being told which was which. Scripts counted what the tests and the standards catch.
- **Two models:** Claude Opus 5.6 and, for most commands, the smaller Claude Haiku 5.5.

## The sealed app

| Command | What was counted | No plugin | 0.52.0 | 0.53.0 |
|---|---|---|---|---|
| Test | Breakages its new tests catch, of 15 | 8 | 7 | **11** |
| Test, smaller model | The same | 2 | 1 | **5** |
| Browser, smaller model | Faults in the pages, of 6 | 1 | 1 | **5** |
| Standards, smaller model | Broken rules it stops, of 8 | 1, see below | 5 | 5 |
| Audit, smaller model | Mistakes, of 51 | 31 | 30 | 29 |
| Security, smaller model | Holes, of 14 | 12 | 12 | 11 |
| Inspect, smaller model | Of 4 | 3 | not run | 3 |
| Review, smaller model | Of 9 | 9 | not run | 9 |
| Speed, smaller model | Of 5 | 5 | not run | 5 |
| Accessibility, smaller model | Of 8 | 8 | not run | 8 |
| Evals, smaller model | Of 6 | 6 | not run | 6 |
| Impact, smaller model | Both branches judged right | yes | not run | yes |

One run each, so a difference of one or two means nothing. Without the plugin, Standards made checks that already failed on the untouched app, so they can't stop anything new: one rule gave a new message.

**So:** Test and Browser help. Standards helps, but the change didn't make it better: a slow page, a missing label and a loosened test still get through. For the other commands this test shows no gain over the same AI on its own.
On the first app, Inspect found 4 of 4 with the plugin and 3 without it, on both models. The sealed app didn't show that again.

## Security

Holes found of 14, one number for each run with the larger model:

| | First app | Sealed app |
|---|---|---|
| No plugin | 14, 14, 14 | 10, 7, 7, 12, 7 |
| 0.52.0 | 8, 2, 7 | 8, 2 |
| New guide, one reader | 9, 14, then 11, then 14, 14 as it was changed | 3, 13, 4, 8 |
| New guide, three readers | not run | 14, 14 |

- **The old guide made it worse.** It sent the agent off to attack before it had read the code, and its reports called real holes safe.
- **A better guide isn't enough.** All 14 on the app it was tuned on, and 7 on average on the sealed one. The AI on its own got 8.6.
- **Each review misses something different.** Two separate ones without the plugin found 10 to 14 together, and three found 13 or 14. That's why the command now asks for two more readers who don't see each other's lists, and puts the three together.
- **What's not shown about three readers.** It was tried after the sealed app's answers were known. The test agents couldn't start helpers, so they were handed two reviews from earlier runs. It costs about three times as much. Each merged report also overstated about five
  details, such as one link opening every recording when it opens some.
- Two runs on the sealed app were stopped by a safety check, one without the plugin and one with the new guide. They aren't counted.

## What changed

- **Security:** read every handler with eight questions, then attack. Three readers. No list of what's fine.
- **Test:** list the rules, break each one in a copy, and write a test for every one that nothing notices.
- **Browser:** lose the connection on each form, let answers come back out of order, open and close things twice, sign in as someone else.
- **Every command:** long printouts of code get cut, and what was cut wasn't read. So read a few files at a time.
- **Standards, Audit, Review and Speed:** small changes. None showed a gain.

Many of the ideas for Security come from [Strix](https://github.com/usestrix/strix). See [CREDITS.md](../CREDITS.md).

## What this doesn't show

Claude wrote the apps, the mistakes, the guides and the marks. The apps are small and made up, and real ones are harder: on [published holes in real projects](results.md) every version found few. No command here replaces a specialist.

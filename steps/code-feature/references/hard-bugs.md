# When the bug won't give in

`references/fix.md` is the normal way. Come here when it only happens live, when it's a leak, a freeze or a crash without a message, or when two fixes have failed.

## Two fixes failed? The idea behind them is wrong

Write down the one sentence that both fixes took for granted, such as "the server sends it twice". Then find something you'd see if that sentence were false, and look. Check **who** it
happens to, not only how often: one version, one country, large accounts, right after midnight? The pattern usually points at the cause.

## Get evidence from the program itself

Reading the code and thinking is slow and often wrong. Take one of these from the running program, on a test copy first.

| It | Take | Look for |
|---|---|---|
| **Uses the processor for nothing** | A profile of 10 to 30 seconds. Node: `--cpu-prof`. Python: `py-spy record`. Go: `pprof`. Linux: `perf`. Mac: `sample <pid>` | The widest bar, then who calls it. Often a timer, or drawing with no change |
| **Hangs** | A picture of every thread, twice, a few seconds apart. Python: `py-spy dump`. Java: `jstack`. Go: `SIGQUIT`. Mac: `sample` | Threads at the same place both times, each waiting for something the other holds |
| **Grows until it dies** | Two memory pictures, with the same action done ten times between them | What there are ten more of, and the chain that still holds on to them: a listener, a cache, a timer |
| **Dies without a word** | The system's own log and crash report, the exit code, and the memory limit. `137` usually means it was killed for memory | The last line before, and what else happened that second |
| **Is slow now and then** | One trace of a slow case beside one of a fast case | The first place where they differ |
| **Gives a wrong answer live only** | The exact input, with personal details taken out, run on the same version here | What differs: data, settings, version, clock, language |

Don't paste a big profile into the chat. Save it, let a script or a separate agent pull out the ten lines that matter, and keep the file. A memory picture holds real passwords and
personal details: treat it like the database, and delete it afterwards.

## Cut the problem in half, again and again

- **In time:** `git bisect run <test>`. It also works on a list of package versions, or on settings.
- **In space:** put a check in the middle of the path. Right there already, or still wrong? Take that half.
- **In data:** half the rows, half the file, until the smallest one that still fails.

Keep a list: the idea, what you tried, what you saw, ruled out or not. It stops you going in circles, and lets someone else take over.

## Prove the cause

You have it when you can turn the bug on **and** off by changing only that. Then ask whether the bad value was allowed to exist. If it was, handle it where the code broke. If it wasn't,
find what made it. A check at the crash only hides it, and so does a retry, a longer wait or an empty `catch`.

**Can't get it to happen?** Ship what would show it next time, not a guess: one log line with the value that decides between your two best ideas, and an alert on it. Say that it isn't
fixed.

## So it's quicker next time

Ask which single line in the log would have shown this in a minute. Add it, if it's cheap enough to stay on. The same kind of mistake twice in this project?
The full skill's `standards` guide, "The same mistake twice".

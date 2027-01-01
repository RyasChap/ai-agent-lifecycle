# Making something faster or smaller

Only when someone feels it, a budget says so, or a measurement got worse. Write down who waits, for what, and how long would be fine.

Know what's slow already? `references/speed-fixes.md` goes from the number to the fix: pages, taps, queries, caches and servers.

## The rules

1. **Measure before touching anything.** Use the build people actually run, not a debug build, with as much data as a real user has.
   One slow request, and no page? Time that request alone, from outside, on a copy with the same amount of data.
2. **Find where the time goes** with a profiler or a trace. In a browser: `references/browser.md`. Fix the biggest cost first. Suspicion isn't a measurement.
3. **One change at a time,** or you won't know which one helped.
4. **Compare fairly.** Same machine, same input, one warm-up, then at least five runs each, alternating old and new. Report the middle result and the spread. An
   empty cache against a full one measures the cache.
5. **A wait that looks pointless** may guard something. Read its commit before you take it out. **Check the output is the same.** Faster and wrong is a bug. Watch memory too.
6. **Keep it only if it's clearly better:** the gain is bigger than the spread, and worth the extra code. "No difference" means revert it.
7. **Write down what didn't help,** with its numbers, in the pull request, so nobody tries it again.
8. **Before you report a number or act on one,** go through `references/numbers.md`. It also has a way to work towards a target, one try at a time.
9. **Stop it coming back.** Put a limit in the project's checks, such as the size of the first download, with room for normal noise.

## Where to look first

| What people feel | Look at |
|---|---|
| The first page or screen is slow | What is downloaded or loaded before it shows, and what waits for what |
| A click or a key lags | Work on the main thread longer than 50 ms, and what is redrawn |
| Scrolling or moving stutters | Work done on every frame, and long lists drawn in full |
| It's slow with a lot of data | Queries, loops inside loops, and loading everything at once |
| One request is slow | Its queries, then the services it calls one after another |
| Every request is slow at once | Something they share: connections, a lock, memory, one busy machine |
| It gets slower the longer it runs | Memory that is never let go: listeners, timers, caches with no limit |
| It's slow now and then | A cold start, a cache that just ran out, a timed job, another service |
| The battery drains or the fan spins | Work that goes on when nothing changes or nobody is looking |

## Websites

Good is: the main thing shows within 2.5 seconds, a tap gets a response within 200 ms, and the layout shifts by less than 0.1. That's for three out of four
real visits, so a fast laptop proves nothing. Slow the processor down 4 times and use a phone's network speed. The script beside
this skill does both, opens the page seven times and names what people waited for. Give it the old and the new address, and it takes turns and says whether the difference is real:

    npx -y -p playwright@1.66.1 node <this skill>/scripts/speed.mjs http://localhost:3000 http://localhost:3001 --tap "#save"

It fetches an outside package, so say so first. It can't see real visitors.

- **First download.** List the biggest parts of the bundle. Load what the first screen doesn't need, such as an editor, charts or a rarely used window, when it's
  opened. Check that it left the first download, and that opening it still feels quick.
- **Pictures.** The size they're shown at, in a modern format, with width and height set. Load the main one first, and the ones further down only when needed.
- **Fonts.** Few files, only the letters used. Text shows before the font arrives.
- **Waiting in line.** Requests that don't need each other start together. A script that isn't needed for the first screen doesn't block it.
- **Taps.** Show the response first, and do the heavy part after, in pieces or in a worker.
- **Redrawing.** Remember results only where the profile shows a cost. Doing it everywhere has a cost of its own.

## Databases and servers

- **A query for each row.** Count the queries one page makes. If it grows with the rows, fetch them together.
- **Read the plan** (`EXPLAIN ANALYZE` or the like) before and after adding an index. It has to match the search: exact matches first, then the range or sort. If the
  plan didn't change, take the index out: each one slows every write. If the plan's guess of the number of rows is far off, refresh the statistics first.
- **Never load a whole table.** Every list has a limit.
- **Out of connections?** Find what holds them, such as a long transaction or one never handed back, before you raise the number. Count all the copies of the app:
  together they have to stay under what the database allows.
- **A cache** is for what is slow to make and read far more often than it changes. Say how old it may get, what clears it and how big it can grow. Everything that changes the
  answer is part of its key: whose it is, their rights, the language. Leave one out and one person sees another's data. When a popular entry runs out, one request
  remakes it while the others wait. Never cache a balance, a permission or the last item in stock.

## Phone and desktop apps

- Test on the oldest device you support, with a full library, not an empty one.
- Nothing slow on the main thread: files, network, decoding pictures, big queries.
- Show something useful first, then load the rest. Don't open everything at launch.
- Read and process big files in pieces. Shrink a picture to the size it's shown at.
- Stop timers, animations and location when the screen isn't showing.
- Tools: Instruments for Apple, Android Studio's profiler and Macrobenchmark, or the platform's own.

Put the before and after in the pull request, including anything that got worse.

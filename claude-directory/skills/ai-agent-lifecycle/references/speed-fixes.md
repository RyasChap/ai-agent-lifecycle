# Slow: from the number to the fix

You measured, and you know what's slow: `references/speed.md` first. Find your line, make that one change, measure again.

## A page

Lighthouse and the Performance panel in Chrome give these numbers. Each is made of parts, and only the biggest part is worth your time.

| It's slow here | Because | Do this |
|---|---|---|
| First answer from the server, over 800 ms | Queries, a cold start, a redirect, far away | The server half of this page. Keep pages that are the same for everyone near people, in a CDN |
| The main thing shows late, but it loads fast | The browser finds out about it late: it's in a stylesheet, or a script adds it | Put it in the page itself as an `<img>` with `fetchpriority="high"`. Never `loading="lazy"` on that one |
| It loads slowly | It's too big, or other things load first | The size it's shown at, AVIF or WebP. Load less before it |
| It's loaded but not shown | A script or stylesheet blocks it, or a font hides the text | `defer`, less script, `font-display: swap` |
| Layout jumps | No size on pictures and frames, late banners, a new font with other widths | `width` and `height` on each. Keep room for what comes late. `size-adjust` on the stand-in font |
| A tap: long before your code starts | The page is still busy with something else | Load less script at the start, and cut long work up: see below |
| A tap: long inside your code | Too much before the first change on screen | Show the change, then do the rest after the next frame |
| A tap: long to draw | Too many elements, or reading sizes between writes | Only the rows on screen. Read all sizes first, then write. `content-visibility: auto` on long parts further down |
| Slow only when going back | The page isn't kept ready | No `unload` listener, and no `Cache-Control: no-store` on pages without private data |

**The picture people see first** gets a few sizes to choose from, its width and height, and high priority. Pictures further down get their width and height too, and load late.

**Long work that lets taps through.** Work for about 30 milliseconds, give the page a moment, then go on. Take a stop signal, so a newer search ends the old one. A worker is better when the work needs nothing from the page.

**What real people get.** Your machine finds the cause, and only visitors say if it's fixed. Send LCP, INP and CLS from their browsers with the small web-vitals library to the analytics the project has.
Look at the slowest quarter of visits, per page, phones apart from computers. For a public site with enough visitors, Google shows its own numbers in Search Console.

## A query

Run the plan with real data: `EXPLAIN (ANALYZE, BUFFERS)` in Postgres. It really runs the query, so put a change inside `BEGIN` and `ROLLBACK`.

| The plan shows | It means | Do this |
|---|---|---|
| `Seq Scan` on a big table that returns few rows | No index fits the search | One index in the shape of the query: exact matches first, then the sort or range |
| `Rows Removed by Filter` is large | The index finds too many, and the rest are thrown away | Add that column to the index, or make a partial one: `WHERE status = 'failed'` |
| A `Sort` above the scan, with a `LIMIT` | Everything is sorted to show 20 | Put the sort columns last in the index, in the same order |
| `rows=` far from the actual rows | Old statistics | `ANALYZE` the table. Look again before you add anything |
| The same line with `loops=5000` | A join that goes back for each row | Look at the estimate first, then an index on the joined column |
| There's an index, but it isn't used | `lower(email)`, `LIKE '%word'`, another type, or nearly every row matches | Index the expression, use text search, fix the type. Nearly every row? The scan is right |

For the 50 newest open notes of one owner, the index has the owner and the status first, then the date and the id, both newest first.

On a live table use `CONCURRENTLY`, or nobody can write while it's built. If that fails, it leaves a broken index behind: remove it, then try again. Page 500 is slow whatever the index: "On the server" in `references/patterns.md`.

**One query for each row,** the most common one: collect the ids without repeats, ask for all of them in one query, then hand each row its own. No ids? No query.

## A cache

First: is the query itself fast now? A cache on a bad query hides it until the first quiet Monday morning. Then write down how old an answer may be, in seconds. Can't say? Don't cache it.

What a good one does:

- **Everything the answer depends on is in the key,** such as the person and the language. Forget one, and people see each other's data.
- **One load at a time for each key.** Everyone who asks meanwhile waits for the same one.
- **An old answer for a short while,** as a new one is made. Too old? Then they wait.
- **Errors are never kept.** The next one tries again.
- **A limit on how many it holds.** The one loaded longest ago goes first.

- **Throw the answer away when it changes,** after the change is saved, not before. A load that began earlier can't come back: it no longer has a place.
- **It's per copy of the app.** Must all copies agree? Use Redis or the like, and expect a trip over the network each time.
- **Answers a CDN keeps:** `public` only if everyone gets the same one. For anything about a person, `private`, or `no-store` if it's sensitive. Files with a fingerprint in the name: `public, max-age=31536000, immutable`.
- **"Not there" is an answer too.** Keep it for a much shorter time, or someone asking for things that don't exist reaches the database every time.
- **Count hits.** Under about half, it probably costs more than it gives.

## A server

- **Every request slow, processor calm:** they wait in line for something. Look for a transaction held open during an outside call, or a connection never handed back.
- **One core at 100%:** a profile names the function: `references/hard-bugs.md`. Often it's parsing something huge, a pattern that goes back over the same text, or a loop in a loop.
- **An outside service is slow:** a time limit on every call, and start the ones that don't need each other together. Does anyone need the answer now? If not, a queue.
- **Fine alone, slow when busy:** send more and more requests to a copy until it bends. Write down that number next to today's busiest hour.

## Keep it fast

Have the project's own checks measure the main pages, and fail when the middle of a few runs is over a limit. Set the limits a little above what the page does today, not at a number from a blog. Put them in the project's rules, `references/standards.md`, so nobody raises one quietly.

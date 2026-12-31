# Slow: from the number to the fix

You measured, and you know what's slow: `references/speed.md` first. Find your line, make that one change, measure again.

## A page

`scripts/speed.mjs` gives these numbers. Each is made of parts, and only the biggest part is worth your time.

| It's slow here | Because | Do this |
|---|---|---|
| First answer from the server, over 800 ms | Queries, a cold start, a redirect, far away | The server half of this page. Keep pages that are the same for everyone near people, in a CDN |
| The main thing shows late, but it downloads fast | The browser finds out about it late: it's in a stylesheet, or a script adds it | Put it in the page itself as an `<img>` with `fetchpriority="high"`. Never `loading="lazy"` on that one |
| It downloads slowly | It's too big, or other things download first | The size it's shown at, AVIF or WebP. Load less before it |
| It's downloaded but not shown | A script or stylesheet blocks it, or a font hides the text | `defer`, less script, `font-display: swap` |
| Layout jumps | No size on pictures and frames, late banners, a new font with other widths | `width` and `height` on each. Keep room for what comes late. `size-adjust` on the stand-in font |
| A tap: long before your code starts | The page is still busy with something else | Load less script at the start, and cut long work up: `inPieces.ts` |
| A tap: long inside your code | Too much before the first change on screen | Show the change, then do the rest after the next frame |
| A tap: long to draw | Too many elements, or reading sizes between writes | Only the rows on screen. Read all sizes first, then write. `content-visibility: auto` on long parts further down |
| Slow only when going back | The page isn't kept ready | No `unload` listener, and no `Cache-Control: no-store` on pages without private data |

```html
<img src="/hero-800.webp" srcset="/hero-400.webp 400w, /hero-800.webp 800w, /hero-1600.webp 1600w" sizes="(max-width: 700px) 100vw, 700px"
     width="800" height="450" fetchpriority="high" alt="The finished table">
<img src="/later.webp" width="800" height="450" loading="lazy" alt="Its oak legs">
```

`inPieces.ts`: long work that lets taps through. A worker is better when the work needs nothing from the page.

```ts
// inPieces.ts
const breathe = (): Promise<void> => (globalThis as any).scheduler?.yield?.() ?? new Promise((next) => setTimeout(next, 0));

/** Stops for a moment every `ms`. Pass a signal, so a newer search ends the old one. */
export async function inPieces<T>(items: Iterable<T>, work: (item: T) => void, { ms = 30, signal }: { ms?: number; signal?: AbortSignal } = {}): Promise<void> {
  let since = performance.now();
  for (const item of items) {
    if (performance.now() - since >= ms) {
      await breathe();
      since = performance.now();
    }
    signal?.throwIfAborted();
    work(item);
  }
}
```

**What real people get.** Your machine finds the cause, and only visitors say if it's fixed. Send LCP, INP and CLS from their browsers with the small [web-vitals](https://github.com/GoogleChrome/web-vitals) library to the analytics the project has.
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

```sql
-- For: WHERE owner = 7 AND status = 'open' ORDER BY made DESC, id DESC LIMIT 50
CREATE INDEX CONCURRENTLY notes_open ON notes (owner, status, made DESC, id DESC);
```

On a live table use `CONCURRENTLY`, or nobody can write while it's built. If that fails, it leaves a broken index behind: remove it, then try again. Page 500 is slow whatever the index: `page.ts` in `references/patterns.md`.

**One query for each row,** the most common one: ask for all the ids at once, then hand them out.

```ts
// together.ts
export async function together<T, R extends { id: string }>(rows: T[], idOf: (row: T) => string, load: (ids: string[]) => Promise<R[]>): Promise<(T & { found: R | undefined })[]> {
  const ids = [...new Set(rows.map(idOf))];
  const byId = new Map((ids.length ? await load(ids) : []).map((r) => [r.id, r])); // WHERE id = ANY($1)
  return rows.map((row) => ({ ...row, found: byId.get(idOf(row)) }));
}
```

## A cache

First: is the query itself fast now? A cache on a bad query hides it until the first quiet Monday morning. Then write down how old an answer may be, in seconds. Can't say? Don't cache it.

```ts
// remember.ts
type Kept = { value?: unknown; until: number; busy?: Promise<unknown> };

/**
 * One load at a time for each key. An old answer is given while a new one is made. Errors are never kept.
 * Everything the answer depends on goes in the key: remember.get(['prices', userId, language], ...)
 */
export class Remember {
  #kept = new Map<string, Kept>();
  private seconds; private old; private most; private now;
  /** Fresh for `seconds`, then given out for `old` seconds more while a new one is made. Keeps `most` answers. */
  constructor(seconds: number, old = seconds, most = 1000, now = Date.now) {
    this.seconds = seconds; this.old = old; this.most = most; this.now = now;
  }

  async get<T>(key: unknown[], load: () => Promise<T>): Promise<T> {
    const name = JSON.stringify(key);
    const k = this.#kept.get(name);
    const late = k && 'value' in k ? this.now() - k.until : Infinity;
    if (late < 0) return k!.value as T;
    const busy = (k?.busy ?? this.#load(name, load)) as Promise<T>;
    if (late >= this.old * 1000) return busy;
    busy.catch(() => {}); // the old answer still counts, and the next one tries again
    return k!.value as T;
  }

  forget(key: unknown[]): void {
    this.#kept.delete(JSON.stringify(key));
  }

  #load(name: string, load: () => Promise<unknown>): Promise<unknown> {
    const k: Kept = this.#kept.get(name) ?? { until: 0 };
    this.#kept.delete(name); // back to the end of the line, so the one loaded longest ago goes first
    this.#kept.set(name, k);
    if (this.#kept.size > this.most) this.#kept.delete(this.#kept.keys().next().value!);
    k.busy = load().then(
      (value) => { Object.assign(k, { value, until: this.now() + this.seconds * 1000, busy: undefined }); return value; },
      (e: unknown) => { k.busy = undefined; throw e; },
    );
    return k.busy;
  }
}
```

- **`forget` when it changes,** after the change is saved, not before. A load that began earlier can't come back: it no longer has a place.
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

```
node <this skill>/scripts/speed.mjs http://localhost:3000 --max-main 2500 --max-jump 0.1 --max-script 200
```

It ends with an error when the middle result is over. Set the limits a little above what the page does today, not at a number from a blog. Put it in the project's rules, the full skill's `standards` guide, so nobody raises one quietly.

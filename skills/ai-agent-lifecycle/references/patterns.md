# Ready to copy: JavaScript, TypeScript and React

Small answers to what goes wrong most in web code. **Look in the project first:** it may have its own version, or a library that does this. Then copy only the
block you need, rename things to fit, and bring its test case. Written for current Node, React 18 or later and strict TypeScript.

| Problem | Block |
|---|---|
| A request hangs, or a page of HTML is read as data | `request.ts` |
| Data from outside has the wrong shape | `parse.ts` |
| Old results replace new ones while someone types | `useLatest.ts` |
| Two clicks pay twice | `SaveForm.tsx`, and `once.ts` on the server |
| A window traps or loses the keyboard | `Dialog.tsx` |
| Two tabs or devices erase each other's work | `save-version.ts` |
| Someone else's record, a link that runs code, a secret in an error | `server-safety.ts` |
| Page 2 repeats or skips rows | `page.ts` |
| Addresses, uploads, webhooks, guessing, an AI that acts | `references/security-fixes.md` |
| A slow page, too many queries, a cache | `references/speed-fixes.md` |
| Tabs, announcements, focus on a new page | `references/accessibility-fixes.md` |

## Asking a server for something

`request.ts`: gives up after a while, tells the kinds of failure apart, and tries again only when that's safe.

```ts
// request.ts
export class RequestError extends Error {
  constructor(message: string, readonly kind: 'offline' | 'slow' | 'refused' | 'broken', readonly status = 0) {
    super(message);
  }
}

export async function request(url: string, init: RequestInit & { seconds?: number; tries?: number } = {}): Promise<unknown> {
  const { seconds = 10, tries = 3, signal, ...rest } = init;
  const safe = ['GET', 'HEAD'].includes((rest.method ?? 'GET').toUpperCase()); // sending twice could pay twice
  for (let n = 1; ; n++) {
    const limit = AbortSignal.timeout(seconds * 1000);
    try {
      const r = await fetch(url, { ...rest, signal: signal ? AbortSignal.any([signal, limit]) : limit });
      if (r.ok) {
        if (r.status === 204) return null;
        if (!r.headers.get('content-type')?.includes('json')) throw new RequestError('The answer was not data', 'broken', r.status);
        return await r.json();
      }
      throw new RequestError(`The server answered ${r.status}`, r.status >= 500 || r.status === 429 ? 'broken' : 'refused', r.status);
    } catch (e) {
      if (signal?.aborted) throw e; // the caller changed their mind
      const error = e instanceof RequestError ? e
        : limit.aborted ? new RequestError('No answer in time', 'slow')
        : e instanceof SyntaxError ? new RequestError('The answer could not be read', 'broken')
        : new RequestError('Could not reach the server', 'offline');
      if (!safe || error.kind === 'refused' || n >= tries) throw error;
      await new Promise((done) => setTimeout(done, 2 ** n * 100 + Math.random() * 100));
    }
  }
}
```

`parse.ts`: a type is a promise that nobody checks at run time. Check once, at the door. Does the project have Zod or Valibot? Use that.

```ts
// parse.ts
export type Task = { id: string; title: string; done: boolean };

export function parseTask(x: unknown): Task {
  const t = x as Partial<Record<keyof Task, unknown>> | null;
  if (typeof t !== 'object' || t === null || typeof t.id !== 'string' || typeof t.title !== 'string' || typeof t.done !== 'boolean')
    throw new Error('That is not a task');
  return { id: t.id, title: t.title, done: t.done }; // only the fields we know, so nothing extra slips in
}
```

## React

`useLatest.ts`: loading, failed and finished, and an old answer never replaces a newer one. TanStack Query or SWR in the project? They do this already.

```ts
// useLatest.ts
import { useEffect, useState } from 'react';

type State<T> = { status: 'loading' } | { status: 'failed'; error: unknown } | { status: 'done'; data: T };

/** `key` says what is being loaded. `load` should pass the signal on to fetch. */
export function useLatest<T>(key: string, load: (signal: AbortSignal) => Promise<T>): State<T> {
  const [state, setState] = useState<{ key: string; value: State<T> }>({ key, value: { status: 'loading' } });
  useEffect(() => {
    const stop = new AbortController();
    load(stop.signal).then(
      (data) => { if (!stop.signal.aborted) setState({ key, value: { status: 'done', data } }); },
      (error: unknown) => { if (!stop.signal.aborted) setState({ key, value: { status: 'failed', error } }); },
    );
    return () => stop.abort();
    // `load` is new on every render, so only the key decides when to load again
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);
  return state.key === key ? state.value : { status: 'loading' };
}
```

`SaveForm.tsx`: one save at a time, what they typed stays, and a screen reader hears what went wrong.

```tsx
// SaveForm.tsx
import { useId, useRef, useState, type FormEvent } from 'react';

export function SaveForm({ save }: { save: (title: string, key: string) => Promise<void> }) {
  const id = useId();
  const input = useRef<HTMLInputElement>(null);
  const busy = useRef(false); // state is too late to stop a fast second click
  const attempt = useRef({ title: '', key: '' });
  const [saving, setSaving] = useState(false);
  const [problem, setProblem] = useState('');
  const [saved, setSaved] = useState(false);

  async function submit(e: FormEvent) {
    e.preventDefault();
    if (busy.current) return;
    const title = input.current?.value.trim() ?? '';
    setSaved(false);
    if (!title) {
      setProblem('Give it a name');
      input.current?.focus();
      return;
    }
    // The same key when they try the same thing again, so the server can tell it's not a second one
    if (attempt.current.title !== title) attempt.current = { title, key: crypto.randomUUID() };
    busy.current = true;
    setSaving(true);
    setProblem('');
    try {
      await save(title, attempt.current.key);
      attempt.current = { title: '', key: '' };
      setSaved(true);
    } catch {
      setProblem("It wasn't saved. What you typed is still here, so you can try again.");
    } finally {
      busy.current = false;
      setSaving(false);
    }
  }

  return (
    <form onSubmit={submit} noValidate>
      <label htmlFor={id}>Name</label>
      <input id={id} ref={input} aria-invalid={problem !== ''} aria-describedby={`${id}-problem`} />
      <p id={`${id}-problem`} role="alert">{problem}</p>
      <button aria-disabled={saving}>{saving ? 'Saving…' : 'Save'}</button>
      <p role="status">{saved ? 'Saved' : ''}</p>
    </form>
  );
}
```

`Dialog.tsx`: the browser's own window keeps the keyboard inside, closes with Escape and gives the focus back. A drawn one has to do all of that by hand.

```tsx
// Dialog.tsx
import { useEffect, useId, useRef, type ReactNode } from 'react';

export function Dialog({ open, title, onClose, children }: { open: boolean; title: string; onClose: () => void; children: ReactNode }) {
  const box = useRef<HTMLDialogElement>(null);
  const id = useId();
  useEffect(() => {
    const d = box.current;
    if (open && !d?.open) d?.showModal();
    if (!open && d?.open) d.close();
  }, [open]);
  return (
    <dialog ref={box} aria-labelledby={id} onClose={onClose}>
      <h2 id={id}>{title}</h2>
      {children}
      <button type="button" onClick={() => box.current?.close()}>Close</button>
    </dialog>
  );
}
```

**Slow React?** Measure first: `references/speed.md`. Then, in this order: load a heavy part only when it's opened (`lazy(() => import('./Editor'))` inside `<Suspense>`), move
state down to the part that uses it, show only the rows on screen in a long list, and `memo` last. The React compiler does the last one by itself.

## On the server

`once.ts`: the same request twice does the work once. The key comes from the form above. Several servers? Keep this in the database, with a unique key and a date to clean it up.

```ts
// once.ts
const seen = new Map<string, Promise<unknown>>();

export function once<T>(who: string, key: string, work: () => Promise<T>): Promise<T> {
  const id = JSON.stringify([who, key]); // one person's key never finds another's answer
  const before = seen.get(id) as Promise<T> | undefined;
  if (before) return before;
  const now = work();
  seen.set(id, now);
  now.catch(() => seen.delete(id)); // it failed, so they may try again
  return now;
}
```

`save-version.ts`: each save says which version it started from. If somebody else saved first, it's turned down, and nobody's work disappears.

```ts
// save-version.ts
type Query = (sql: string, values: unknown[]) => Promise<{ rowCount: number | null }>;

export async function saveNote(query: Query, owner: string, id: string, text: string, version: number): Promise<'saved' | 'changed elsewhere'> {
  const r = await query(
    'UPDATE notes SET text = $1, version = version + 1 WHERE id = $2 AND owner = $3 AND version = $4',
    [text, id, owner, version],
  );
  return r.rowCount === 1 ? 'saved' : 'changed elsewhere'; // answer 409, then show both versions
}
```

`server-safety.ts`: three small doors that are often left open.

```ts
// server-safety.ts
/** Not yours and not there get the same answer, so nobody can find out which ids exist. */
export function mine<T extends { owner: string }>(row: T | undefined, user: string): T {
  if (!row || row.owner !== user) throw new PublicError(404, 'Not found');
  return row;
}

/** A link somebody typed. `javascript:` and `data:` would run as code. */
export function safeLink(typed: string): string | null {
  try {
    const url = new URL(typed);
    return ['http:', 'https:', 'mailto:'].includes(url.protocol) ? url.href : null;
  } catch {
    return null;
  }
}

/** Only these words ever reach the person. Everything else is logged and becomes a plain message. */
export class PublicError extends Error {
  constructor(readonly status: number, message: string) {
    super(message);
  }
}

export function answerFor(e: unknown, log: (id: string, e: unknown) => void): { status: number; body: { error: string; id?: string } } {
  if (e instanceof PublicError) return { status: e.status, body: { error: e.message } };
  const id = crypto.randomUUID();
  log(id, e);
  return { status: 500, body: { error: 'Something went wrong on our side', id } };
}
```

`page.ts`: the next page starts after the last row people saw, so new rows don't shift it. The id settles rows with the same date.

```ts
// page.ts
export function pageQuery(owner: string, after: { made: string; id: string } | null, size = 50): { sql: string; values: unknown[] } {
  const limit = Math.min(Math.max(1, Math.trunc(size) || 50), 100);
  return after
    ? { sql: 'SELECT * FROM notes WHERE owner = $1 AND (made, id) < ($2, $3) ORDER BY made DESC, id DESC LIMIT $4', values: [owner, after.made, after.id, limit] }
    : { sql: 'SELECT * FROM notes WHERE owner = $1 ORDER BY made DESC, id DESC LIMIT $2', values: [owner, limit] };
}
```

Values always travel beside the query, never inside its text. Passwords, sign-in and payments have no block here on purpose: use the service or library the project already has.

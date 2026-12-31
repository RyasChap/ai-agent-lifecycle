# What goes wrong most in web code

Small rules for JavaScript, TypeScript and React. This version has no code to copy: write it to fit the project, and give each rule its own test. **Look in the project first.** It may
have its own answer, or a library that does this.

| Problem | Read |
|---|---|
| A request hangs, or a page is read as data | Asking a server for something |
| Data from outside has the wrong shape | Asking a server for something |
| Old results replace new ones while someone types | In React |
| Two clicks pay twice | In React, and On the server |
| A window traps or loses the keyboard | In React |
| Two tabs or devices erase each other's work | On the server |
| Someone else's record, a link that runs code, a secret in an error | On the server |
| Page 2 repeats or skips rows | On the server |
| A slow page, too many queries, a cache | `references/speed-fixes.md` |
| Tabs, announcements, focus on a new page | `references/accessibility-fixes.md` |

## Asking a server for something

- **A time limit on every request,** ten seconds to start with. The caller can stop it earlier, and that isn't an error to show.
- **Tell four failures apart:** offline, too slow, refused, and broken. Each needs other words on the screen. An answer that says "too many requests" counts as broken, so it can be tried again.
- **Check that the answer is data** before you read it. An error page from a server in between isn't.
- **Try again only what's safe:** reading, never sending, because sending twice can pay twice. Three tries at most, waiting longer each time, with a little chance in the wait so everybody doesn't come back at once. Never after a refusal.
- **Check the shape once, at the door.** A type is a promise that nobody checks while the app runs. Take the unknown value, check each field, and hand on only the fields you know. Zod or Valibot in the project? Use that.

*Test:* no answer at all, a page instead of data, a refusal, a broken server that works the second time, a field with the wrong type.

## In React

**Loading something that can change while it loads.** Keep three states: loading, failed and done. Give each load a stop signal, and pass it on to the request. When the thing being asked for changes, stop the old load, and drop its
answer if it still comes. Remember what the kept answer belongs to, so an old one is never shown for a new question. TanStack Query or SWR in the project? They do this already.

**A form that saves.**
- One save at a time. Remember "busy" in a ref, because state changes too late to stop a fast second click.
- Make one random key for each attempt, and send it along. The same key when they try the same thing again, a new one when they changed something. That's how the server knows a second click from a second order.
- It failed? What they typed stays, and the message says that they can try again. It's tied to the field, and in a place that a screen reader reads out.
- While it saves, the button says so but keeps the focus.

**A window on top.** The browser's own dialog element keeps the keyboard inside, closes with Escape and gives the focus back. Open it as a modal window, only when it isn't open yet. Name it by its heading. A drawn one has to do all of that by hand.

**Slow?** Measure first: `references/speed.md`. Then, in this order: load a heavy part only when it's opened, move state down to the part that uses it, show only the rows on screen in a long list, and remember results last. The React
compiler does the last one by itself.

*Test:* two fast clicks give one save, a slow first answer doesn't replace a fast second one, Escape closes the window and the focus is back on the button.

## On the server

- **The same request twice does the work once.** Keep the key from the form together with who sent it, so one person's key never finds another's answer. A second request with that key gets the first one's result. It failed? Forget the key, so
  they may try again. With several servers, keep it in the database, with a unique key and a date to clean it up.
- **Nobody's work disappears.** Each record has a version number. A save says which version it started from, and changes the row only if that's still the one. No row changed? Somebody else saved first: say so, and show both versions.
- **Not yours and not there get the same answer,** so nobody can find out which records exist. Check the owner in every query, not only on the page.
- **A link somebody typed** may only be a web or mail address. Read it with the platform's own address reader and turn everything else down, because some kinds of address run as code.
- **Errors for people and errors for you.** Only messages you wrote for people reach them. Everything else is logged under a random number, and the person sees "Something went wrong on our side" with that number.
- **The next page starts after the last row people saw,** by date and then by id, so new rows don't shift it and rows with the same date keep their place. At most 100 rows a page, whatever they ask for.

Values always travel beside the query, never inside its text. For passwords, sign-in and payments, use the service or library the project already has.

*Test:* the same key twice, two saves from the same version, somebody else's record, two rows with the same date across a page border.

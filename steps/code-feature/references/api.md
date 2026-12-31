# When other code depends on yours

For a web API, a library, a command, a file format, an event, or a border between two parts of a big app. Easy to add to, hard to take back: someone will depend on
anything they can see, even the order of a list or the words of an error.

## Before you write it

1. **Write the contract first,** with two or three real calls the way someone would make them. Show it to whoever will use it. Does it read well without your
   explanation?
2. **Keep it small.** Leave out what nobody asked for. Don't show how it works inside, such as table names, internal ids or another service's errors.
3. **Follow what the project already does** for names, dates, ids and errors, even if you'd choose differently.

## The contract

- **Names** say what the thing is, and the same thing has the same name everywhere. Units are in the name or the docs: `timeout_ms`, prices in cents with a
  currency, times in UTC with the zone.
- **What comes in** is checked once, at the edge, and turned into something the rest can trust. An unknown or wrong value gets a clear no, not a guess. Answers from other services are
  outside data too.
- **What goes out** is chosen field by field. Never send a whole database row: tomorrow's private column goes with it.
- **Missing, empty and null** mean different things. Say which one you send. In a partial update, "not sent" leaves it alone and "null" clears it.
- **Errors** all have one shape: a code that programs can check and never changes, words for a person, and which field. Say whether trying again can help. Never a stack trace.
  Over HTTP the status matches: 400 or 422 bad input, 401 not signed in, 403 not allowed, 404 not there, 409 clashes with something, 429 slow down, 500 our fault.
- **Lists** have a limit from day one, a biggest limit, and a fixed order with a tie-breaker. If items come and go, continue from the last one seen, since page numbers skip and repeat.
- **Slow work** answers right away with an id and a way to ask how it's going.
- **Two people changing the same thing:** send a version along, and refuse the older one, or the last save silently wins.
- **Limits:** how big, how often, and what they get when they go over.
- **Who may do it** is checked for each record, not only at the door: the full skill's `checks/web` guide.

## Safe to try again

A dropped connection leaves the caller not knowing if it worked, so they send it again. For anything that charges, sends or creates:

- The caller makes one key for what they *mean* to do, and sends the same key each time they retry it.
- Save the key first, with a unique rule in the database, then do the work. "Look for it, then save it" lets two through at once.
- The same key gives back the first answer. The same key with different content is an error. Still running? Say so, don't start again.
- After a timeout to a payment or email service, the result is *unknown*, not failed. Ask that service before you repeat it.
- Keep keys longer than anything could retry, including a queue somebody replays next week.
- Queues and webhooks deliver twice and out of order. The one who receives them handles that.

## Changing it later

- **Safe:** a new optional field, a new call, a wider limit. Tell callers to ignore fields they don't know.
- **Breaks people:** removing or renaming, changing a type or a unit, making something required, a stricter check, a new value in a list they switch on, a different default or
  order.
- Need one of those? Add the new way beside the old one, move people over, then remove it: `references/moving.md`. A new version of the whole thing is the last resort,
  because you'll look after both.
- For a library, the version number tells the truth about it.

## Prove it

- A test for the contract from the outside: the shape, each error, the limit, no permission, and the same request twice at the same moment.
- Yesterday's caller against today's code. Keep one real old request and answer as a test.
- The docs come from the code or are checked against it, and the examples run.
- Call it once following only the docs.

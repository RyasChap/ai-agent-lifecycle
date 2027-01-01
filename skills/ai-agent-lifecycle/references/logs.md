# Logs that answer questions

Good logs let you find out what happened to one person at 14:03 without adding anything and waiting for it to happen again.

**Write one event for each thing that finished,** with a fixed name and separate fields. A sentence with values baked in can't be counted.

```json
{"time":"2026-01-12T14:03:22.481Z","level":"error","event":"payment_failed","request_id":"r_8f2c","release":"1.5.0","reason":"card_declined","provider":"stripe","took_ms":812,"attempt":2}
```

| Field | Why |
|---|---|
| `event` | A name that never changes. Alerts and charts depend on it |
| `request_id` | Made at the front door, passed to every service and job, and shown on the error screen so support can look it up |
| `release` | "Did this begin with the last version?" in one search |
| `reason` | From a short fixed list. The full message goes beside it only if it can't hold what people typed, a file's name or an address |
| `took_ms`, `attempt` | Slow or tried twice is news, even when it worked |

**Levels**
- `error`: something a person wanted didn't happen, and someone should look. A wrong password isn't one.
- `warn`: it worked, but only on a second try or a fallback.
- `info`: the main things that finished: signed up, paid, exported.
- `debug`: off when live, and can be switched on without a release.

**Log an error once,** where it's handled, with its cause and the full trace. Not at every layer on the way up: one problem then looks like six. Nothing swallowed in silence.

**Never write down** passwords, keys, sign-in tokens, cookies, card numbers, or what people typed. Choose the fields to log, one by one. Don't log a whole request or object and take bits
out: a new field gets through. A test that sends a made-up secret through and searches the logs for it catches the rest. An inner id for a person is usually enough, and it's still personal data,
so it needs an end date.

**What to log at all.** The start and end of each request and job, every call to an outside service with its time and answer, sign-ins and changes of permission, and each fork you'd ask
about later. Lots of traffic? Keep every error, and one in ten of the rest.

**Clean what strangers send.** A line break in a name can fake a second log line. JSON takes care of that. Joining text doesn't.

**Keep them somewhere else** than on the machine that might die: 14 to 30 days to search is plenty for most. Note who can read them.

**Try it.** Cause one failure in a test copy, take the id from the screen, and find the whole story with a single search. If you can't, that's the next thing to fix.

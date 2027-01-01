# Knowing when it breaks

**People run it on their own machines?** Only 3 and 8 apply, and "They're for something you run" in the full skill's `alerts` guide.

Set this up before the first release, and for anything whose failure would hurt someone. The goal: you hear about it before a user has to tell you.

1. **Start with the questions.** What would you ask at 3 a.m.? "Can people sign in?" "Are payments going through?" Write two to four. If a log or a number
   answers none of them, leave it out.
2. **Pick the smallest tool.** What the host already gives you, then an error tracker, then more: "Which error tracker?" in `references/tools.md`. A new service, or tracking people, is the user's choice.
   An app that promises no tracking keeps that promise: offer a "Send a report" button instead.
3. **Write logs a machine can search.** One event a line, with a fixed name and fields: `payment_failed`, the reason, the request's id. Pass that id along, so one
   person's request can be followed all the way. Never log passwords, keys, card numbers or what people wrote.
   Say what started it too: a person, a timer, a retry. Passwords hide in whole requests, so choose the fields you log. The fields, the levels and an example: `references/logs.md`.
4. **Measure what people feel:** how often it fails, how slow the slow ones are, how long things wait in line. A busy server isn't a problem by itself.
   Look at the slowest one in twenty and one in a hundred, since an average hides them. Count by kind, such as the page or the error code, never by person or full address: that gets slow and expensive.
   Several services? Trace one request through all of them. OpenTelemetry works with most tools.
5. **Alert only when someone should act now.** Each alert gets a number, how long it has to last, where it goes, and three lines on what it means, what to
   check first and how to undo the last release. If the answer would be "ignore it", delete it. Three to start
   with, and the card for each: the full skill's `alerts` guide.
6. **Check it from outside too.** Something has to open the main page or do the main task every few minutes, from another place.
7. **Mark every release,** in the logs, the errors and the charts. "Did it start with 1.5.0?" should take one look. It's also what lets you compare new with old in a staged
   rollout: `references/rollout.md`.
8. **Break it on purpose.** In a test copy, cause one failure of each kind. Did the log show it, did the alert arrive, did the steps help? Until then, say that
   the alerts are untested.

Put the signals and their numbers with the release, in `.ai-agent-lifecycle/releases.md`. When one fires: the full skill's `outage` guide.

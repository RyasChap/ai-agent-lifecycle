# Alerts people don't learn to ignore

An alert means someone should stop what they're doing. Everything else goes on a page you look at in the morning.

## Start with three

They're for something you run. People run it themselves? You can't watch their machine, and shouldn't. Give them one clear line in the log for each failure, a check they can switch on for "it's down", and a link to report
a problem.

| Alert | Start with | Why |
|---|---|---|
| **It's down** | A check that reads real data fails twice in a row, from outside. The main page can load while the data is broken | You hear about it even when the server can't speak |
| **It fails** | More than 2% of requests fail for 5 minutes, with at least 20 failures | A share by itself wakes you up for one failure at night |
| **The main thing stopped** | No finished orders, sign-ups or exports for a time when there are always some | No error will tell you |

**A few people at home?** One is enough: the server checks itself and pings an outside service, which speaks up when the pings stop. Nothing at home is opened.

Then add these if they apply: slow (the slowest one in twenty takes twice as long as usual for 10 minutes), a job that should run every night and didn't, a queue that keeps growing, a disk or a
quota at 80%, a certificate or a domain that runs out in 14 days, spending above the usual.

These numbers are a place to begin. Read a normal week first, then set each line where normal days don't cross it.

**Two speeds.** *Now*: people are hurt, so a phone rings. *Today*: a message in a channel. Is it neither? Then it isn't an alert.

## Every alert has a card

Next to the rule, or where the project keeps its docs:

    ## Payments are failing
    Fires when: over 2% of payments fail for 5 minutes, at least 20 failures
    Means: people can't buy
    Look first: errors by `reason` in the last 15 minutes, then the payment provider's status page
    Stop it: undo the last release with <exact command>, or turn off `new_checkout`
    Goes to: <who>, by phone. If nobody answers in 15 minutes: <who>
    Last tried: <date it was set off on purpose>

## Keep them honest

- **Set each one off on purpose** in a test copy, and see it arrive on a real phone. Check that the watcher itself still runs.
- **New errors matter more than many errors.** Have the error tracker speak up for one it has never seen, or one that came back after it was fixed, tied to the release.
- **One problem, one message.** Group them, and stay quiet about the ten things that break because the first one did.
- **Clean up each month.** Fired and nobody did anything? Change the line or delete it. Something broke and no alert came? Add the one that would have.
- **Working alone?** Two alerts by phone at most, and undoing the release has to be possible from a phone.

Setting them up costs money or sends messages to people, so show the list and get a yes. When one fires: `references/outage.md`.

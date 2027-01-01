# Going live a few people at a time

If something is wrong, 5% of people see it for an hour, not everyone for a night. Use it for anything that touches money, sign-in, stored data or a busy page. A tiny site with a few visitors
a day can't learn much from 5% of them: release, look for yourself, and keep the way back ready.

**Fewer than about 100 people, or they install it themselves?** Percentages tell you nothing. Count people: you, then two you can phone, then a few more, then the rest. Go on when each one says the main task works and
nothing is missing. One lost or leaked thing stops it. They copy their data first. No numbers yet? Write "none", and don't fill the table with guesses.

**A fix for an open security hole doesn't wait.** Try it yourself, then send it to everyone at once.

## Four ways

| Way | Good for | Taking it back |
|---|---|---|
| **A switch** around one feature | Most changes. Code goes out switched off, then on for you, then for some | Seconds, with no release |
| **Two versions side by side,** and a share of visitors goes to the new one | A big update, or the whole site | Seconds, if the host does it |
| **Store rollout** for a phone app | Every update of an app with users | You can only stop it. Those who have it keep it |
| **A test group first** | A first version, or a small number of users | Ask them to go back |

A switch hides a feature. It isn't a lock: the server still checks who may use it.

## What the hosts can do

Checked December 2026. Read the current docs before you rely on it.
- **Vercel:** Rolling Releases, on Pro and Enterprise. Turn on Skew Protection too, so an open page keeps talking to its own version. Instant Rollback takes it back.
- **App Store:** a phased release goes 1, 2, 5, 10, 20, 50 and 100% over seven days, for people with automatic updates. You can pause for 30 days in total. Anyone can still get it by hand.
- **Google Play:** you raise the share yourself, and nothing happens until you do. Halting keeps new people from getting it. It works for updates, not for the very first release.
- **Your own server:** the load balancer's weights, or a switch with a percentage.

## The plan

Fill this in before you start, and show it to the user. Their yes covers these steps and these numbers.

| Step | Who | At least | Go on if | Take it back if |
|---|---|---|---|---|
| 0 | You and the team | One real run through the main task | It works, and its events arrive | It doesn't |
| 1 | 5% | An hour, and enough visits to count | Errors and speed as in the old version | Errors double, or anything on the stop list |
| 2 | 25% | A day | The same, and the main task is finished as often | The same |
| 3 | 50% | A day, with a busy hour in it | The same | The same |
| 4 | Everyone | Watch for a week | The switch and the old code are gone by <date> | |

**Stop list,** at any step and without discussion: wrong or lost data, someone sees another person's things, payments wrong, sign-in broken.

- **Compare new with old at the same hour,** not today with yesterday. So every log line, error and event has to carry the release or the state of the switch.
- **Enough to count.** No errors in 40 visits says nothing about something that hits one in 200. Wait for the number, not only the clock.
- **The same person stays on the same side,** on every page and device where they're signed in.
- **Data goes both ways.** What the new version saves, the old one has to be able to read, or taking it back loses people's work. Change stored data in steps: `references/moving.md`.
- **Taking it back is a decision made now.** The person watching doesn't have to ask. Try it once before step 1, and note how long it took.
- **Not on a Friday evening,** or right before nobody will be looking.

Write it in `.ai-agent-lifecycle/releases.md`, with the numbers from the table as what to watch. Afterwards, delete the switch. An old switch is a second program that nobody tests.

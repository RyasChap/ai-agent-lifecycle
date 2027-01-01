# Sprints and dates

## Sprints

Only if they want them. It needs `lifecycle init` once, which adds a small folder: say so. A sprint is a set number of days and what fits in it. With agents, two or three days can be plenty.

    lifecycle sprint --start --days 7 --capacity 20

- **Capacity** is how many points to take on. The first time, ask. After that, leave it out, and the script takes what the last three sprints really finished. The user can always say less.
- It fills the sprint from the top of the plan, with what the last one didn't finish first. Pieces with no points, or 8 and up, stay out. Show the user what's in and what isn't, before work starts.
- `lifecycle sprint` shows how it's going: points merged, points left, what got in without being planned, how much went to bugs, and **velocity**, the points finished each day.
- **Only merged counts.**
- At the end, say in three lines what was finished, what wasn't and why, and one thing to change. Then ask what goes in the next one.

Velocity is for planning this project. It doesn't compare people, agents or projects, and it isn't a target. Before three finished sprints it's a guess, so say so.

## The roadmap

About when each piece is done, and the whole project. It works with or without sprints, and with or without a board.

    lifecycle sprint --roadmap --days 7 --capacity 20

- **When:** the user says yes to a plan with more than three pieces that have points, or asks how long it will take. Nobody asked, and nothing has finished? Suggest a pace, say it's yours, and ask for theirs once.
  They don't want one: `lifecycle used --no roadmap`.
- **Where the dates come from:** the points, in the order of the plan, at one pace. Until a sprint has finished, that's what they said fits. After that it's what the last three really merged.
- **Lead with the end, as the script gives it:** "about March 4, and March 29 at half that pace". Say whether it's a guess. Before three finished sprints it always is. Never give one date alone, and never call it a promise.
- **Say what isn't counted:** pieces with no points, an 8 that still has to be split, and time spent waiting for an answer.
- **It moved?** Say from what to what, and why: more points, or a slower pace. Don't lower the points to win a date back. Ask what to leave out.
- **On the board,** each card gets a Start date and a Target date, and there's a Roadmap view with only the cards that have dates. Give the user the link the script prints, because the board opens on another view. Until three sprints have finished, its name says the dates are a guess. Work that's merged shows the day it was merged.
  A date the user drags to another day stays theirs, and the script points out the difference. If they clear it, it follows the plan again. Dates move only when you run one of these, not while someone builds.
- **A board they had before** gets dates only after a yes: add `--go "<their words>"`.
- **No bars in the Roadmap view?** On that page: Date fields, then Start date and Target date.

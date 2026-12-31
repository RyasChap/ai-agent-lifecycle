# Writing the work down

A plan is a hand-over. Whoever builds a piece may be a fresh agent that never saw this conversation, so everything it needs is in the story, and nothing else is.
Write all of them yourself, in one sitting, wearing one hat and then the other. That takes no extra agents.

**First as the product manager,** from the spec. What someone wants and why, never how:
- **Story:** "As a <who, in the moment they need it>, I want <what>, so that <why it matters to them>." Work nobody sees, such as moving data, gets a plain sentence
  with the reason. Don't dress it up as a user.
- **Done:** two to four lines, each something a person can watch happen, and at least one about when it goes wrong. These become the tests.

**Then as the engineer,** after reading the code. How, and what to look out for:
- **Build:** the files, what to reuse, the choice already made and why, and what to leave alone. Enough that nobody has to work it out again. Not the code itself.
- **Risk:** the one or two things most likely to go wrong. Leave it out if there's nothing real to say.
- **Points:** how big it is, compared with the other pieces.

Ask three things about each piece: **how much** is there to do, **how much is unknown**, and **how bad** is it if it goes wrong? The hardest answer sets the points. Then hold it next to a
piece you've already built here: bigger, smaller or the same?

| Points | Means | What happens |
|---|---|---|
| 1 | A few lines in a place you know | One builder, and one reviewer who looks at everything |
| 2 | A small feature, like one you've built here | The same |
| 3 | A few parts, or something new to this project | The same |
| 5 | Many parts, or a lot you don't know yet | A reviewer for each kind of check |
| 8 or more | Too big to build or review well | Split it before anyone starts |

Points say how big and how uncertain, not how many hours. Between two numbers? Take the higher one. Never change the points after the work is done, or the next sprint is planned on a wish.

**Splitting an 8.** Each part still does something a person can see, and can be merged without the others. Try these in order:
1. **By step:** add a task, then change it, then share it.
2. **By case:** the usual way first, then each way it goes wrong.
3. **By kind:** one file type, one payment method or one platform first.
4. **By what's unknown:** a 2-point chore that only answers the question, then size the rest again.

Never split it into "the database", "the server" and "the screen": none of those works alone. Every part gets its own Story, Done and points, and the parts may add up to more than 8.

**It truly can't be split?** Rare, such as a change of data that has to happen all at once. Add a line under it that says why, and the user sees it when they say yes to the plan:

      Whole: every old record has to move in one go, or the totals are wrong

`lifecycle start`, `sprint` and `team` don't take an 8 without that line. It always gets separate reviewers.

In `.ai-agent-lifecycle/plan.md`, indented under its line:

    - [ ] Download the list as a file (S4) (2 points) [export]
      Story: As someone with a finished list, I want it as a file, so that I can use it in a spreadsheet.
      Done: the file opens in a spreadsheet with every task and its date
      Done: if the app has stopped, the page says so and what to do
      Build: a new route in src/export.js that uses store.all(). The link goes under the list in public/index.html.
      Risk: a task that starts with = runs as a formula in the spreadsheet

**A bug** is a piece too, and so is work nobody sees. Say which with `(bug)` or `(chore)`. No word means a feature. A bug starts with what was seen:

    - [ ] Pressing Pay twice charges twice (bug) (2 points) [checkout]
      Happens: two payments and two emails for one order
      Steps: put one thing in the basket and go to Pay
      Steps: double-click Pay on a slow connection
      Expected: one payment
      Where: 1.4.2, every browser
      Sure: made it happen, 5 times out of 5
      Done: a double click sends one payment
      Done: if the payment fails, the button works again
      Build: src/pay.js. Send the same key with both clicks, and keep it unique on the server.

Can't make it happen? Write "read it in the code" or "someone reported it" after Sure, and let the first Done be a test that shows it.

**Then hand it over once.** Read them as the builder would: could you start without asking anything? Then as the user: is each one something they asked for? Show
the user the list with its points, and get one yes for the whole plan. `lifecycle start "<title>"` gives the builder its story and `lifecycle brief` gives it to the
reviewer, so nobody has to repeat it. The board shows it on the card: the full skill's `board` guide.

**Learned something while building?** Change the story, not just the code. It's another type than you thought? `lifecycle board --change <piece> <type> --why "<reason>"`, with or without a board. A new need is a new story, and the user decides if it goes in.

## Staying lean

Every fresh agent reads the project again, and that's what uses up a plan. So spend them where they find something:
- One builder for each piece. Planning, stories and points take none.
- One reviewer who takes every seat for a small change: `lifecycle brief all`. Risky work, and 5 points, get one for each seat. The script decides which. The owner can
  ask for one each every time, with `"reviews": "separate"` in `.ai-agent-lifecycle/config.json`.
- A small fix needs no story, board or team. `lifecycle start` with a `--done` is the whole plan.
- The team finishes sooner, but it doesn't use less. Not in a hurry? The full skill's `loop` guide, one piece at a time.

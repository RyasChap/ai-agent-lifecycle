# Writing the work down

Whoever builds a piece may be a fresh agent that never saw this conversation, so everything it needs is in the story, and nothing else is. Write them all yourself, in one sitting.

**First as the product manager,** from the spec. What and why, never how:
- **Story:** "As a <who, in the moment they need it>, I want <what>, so that <why it matters to them>." Work nobody sees gets a plain sentence with the reason.
- **Done:** two to four lines a person can watch happen, at least one about when it goes wrong. These become the tests.

**Then as the engineer,** after reading the code:
- **Build:** the files, what to reuse, the choice made and why, what to leave alone. Not the code itself.
- **Risk:** the one or two things most likely to go wrong, if there are any.
- **Points:** how much is there to do, how much is unknown, how bad if it goes wrong? The hardest answer sets them. Then compare with a piece already built here.

| Points | Means | What happens |
|---|---|---|
| 1, 2, 3 | A few lines; a small feature; a few parts or something new here | One builder, and one reviewer who looks at everything |
| 5 | Many parts, or a lot you don't know yet | A reviewer for each kind of check |
| 8 or more | Too big to build or review well | Split it before anyone starts |

Points aren't hours. Between two? Take the higher. Never change them after the work is done.

**Splitting an 8.** Each part still does something a person can see, and can be merged alone, with its own Story, Done and points. Try in order: by step (add, then change, then share), by case (the usual way, then each way it goes wrong),
by kind (one file type or platform first), by what's unknown (a 2-point chore that answers the question). Never "the database", "the server" and "the screen": none of those works alone.
It truly can't be split? A line under it says why, or `lifecycle start`, `sprint` and `team` won't take it:

      Whole: every old record has to move in one go, or the totals are wrong

In `.ai-agent-lifecycle/plan.md`, indented under its line:

    - [ ] Download the list as a file (S4) (2 points) [export]
      Story: As someone with a finished list, I want it as a file, so that I can use it in a spreadsheet.
      Done: the file opens in a spreadsheet with every task and its date
      Done: if the app has stopped, the page says so and what to do
      Build: a new route in src/export.js that uses store.all(). The link goes under the list in public/index.html.
      Risk: a task that starts with = runs as a formula in the spreadsheet

**A bug** is a piece too, and so is work nobody sees: `(bug)` or `(chore)`. A bug starts with what was seen:

    - [ ] Pressing Pay twice charges twice (bug) (2 points) [checkout]
      Happens: two payments and two emails for one order
      Steps: put one thing in the basket and go to Pay
      Steps: double-click Pay on a slow connection
      Expected: one payment
      Where: 1.4.2, every browser
      Sure: made it happen, 5 times out of 5
      Done: a double click sends one payment
      Build: src/pay.js. Send the same key with both clicks, and keep it unique on the server.

Can't make it happen? Write "read it in the code" or "someone reported it" after Sure, and let the first Done be a test that shows it.

**Hand it over once.** Read them as the builder: could you start without asking? Then as the user: did they ask for each one? Show the list with its points, and get one yes for the whole plan. `lifecycle start "<title>"` gives the
builder its story, and `lifecycle brief` gives it to the reviewer. Cards on a board: the full skill's `board` guide.

**Learned something while building?** Change the story, not just the code. Another type after all? `lifecycle board --change <piece> <type> --why "<reason>"`, with or without a board. A new need is a new story, and the user decides.

**Staying lean.** Every fresh agent reads the project again. One builder for each piece, and one reviewer who takes every seat for a small change: `lifecycle brief all`. Risky work and 5 points get one for each seat; the script decides.
The owner wants that every time? `"reviews": "separate"` in `.ai-agent-lifecycle/config.json`. A small fix needs no story, board or team.

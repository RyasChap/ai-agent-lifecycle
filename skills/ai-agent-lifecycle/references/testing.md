# Testing it

**Tests that stay** catch a later change that breaks this. **Using it yourself** catches what nobody thought to test. You need both.

## Tests that stay

- A rule or a calculation: a small, fast test of that piece.
- Two parts that have to agree, such as code and a database: test them together, with the real thing if you can.
- A path people can't live without, such as signing in or paying: one test from start to finish.
- Test what someone would notice, not how it's built inside. Include the empty, the wrong and the not-allowed case.
- **Found a bug they haven't asked you to fix?** Keep its test, marked as a known failure (`todo`, `xfail`), so the run stays green and the bug stays on record. Name each one in your answer.
- **Read the tests that are there too.** One that works out its answer the way the code does, checks something that's always true or loops over an empty list stays green whatever happens. Break the line it's
  about, in a copy. Still green? It counts as no test.
- **See it fail first,** for the right reason. It works already? Break the line in a copy and see the test catch it.
- **Take the right answer from somewhere else:** the spec, a worked example, a number you did by hand.
- **A stand-in must behave like the real thing.** Copy its answers from a recorded reply or the docs, errors included.
- **One test, then its code, then the next.** One idea each, and the name says what should happen: "a second click doesn't pay twice".
- Use the real part if it's quick and steady, then a small working copy, and a pretend one only at the edge, such as a payment service, the clock or the network.
- Each test makes its own data and cleans up.

**A test that sometimes fails** is a bug in the test or in the product. Run it alone and many times, then look for time, order,
shared data, the network, or two things at once. Never rerun until green, add a sleep, or skip it quietly.

## Test once, not twice

- **While you build:** only the tests for what you changed. `lifecycle map <file>` names them.
- **When it's done:** the full check, once, on the finished version. Write the docs first, because any later change needs a new check.
- **It failed?** Fix the cause. Rerun only what failed, what never ran and what the fix touches: `pytest --lf`, `npx playwright test --last-failed`, `jest --onlyFailures`. Then the full check
  one last time.
- **Whoever tests or reviews it** uses it on real things. They don't rerun tests that passed on the same code.
- **The full check is slow?** Set `fast` in `.ai-agent-lifecycle/config.json`. `lifecycle check --fast` is enough for a review, and the full one runs at the end.
- Several pieces ready together share one.

**Is this test worth it?** Say in one line which everyday problem it prevents: "people paste a phone number with spaces". Can't? One line in
`.ai-agent-lifecycle/later.md` and move on. Two things always count, however rare: damaged or lost data, and private information getting out.

Never remove, skip or loosen a test to go faster, and run the whole check before every release.

## Use it like a person would

| What it is | How you use it | Tests that stay |
|---|---|---|
| Website or web app | **Playwright**: `references/playwright.md` | Playwright Test |
| Electron app | Playwright's Electron support | The same |
| iPhone, iPad or Mac app | The simulator or the app itself. XcodeBuildMCP helps if it's installed | XCTest, with UI tests for the main path |
| Android app | An emulator | Compose or Espresso tests |
| Command-line tool | Run the real command in an empty temporary folder. Check what it prints, its exit code and the files it leaves | The same, as a script |
| API or service | Start it with a test database and send real requests, including bad ones | The same, in the project's test tool |
| Library | Install it in an empty project and follow its own README | Tests of what it promises |

**Show it, don't say it.** `lifecycle tried "<what>" --run "<command>" --expect "<text>"` lets the script run it and keep the answer, and `lifecycle tried --again` repeats them all after a fix.

**Takes more than one step to start?** Write it down once, or follow what's there: `references/driving.md`.

**Why does it happen in the browser?** Requests, leaks, slow parts: `references/browser.md`.

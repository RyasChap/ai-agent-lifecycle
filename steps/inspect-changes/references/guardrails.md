# Let the code stop the mistake

An agent learns a project from the few files it opens, and copies the nearest example. So the code itself is the memory every agent reads, whether or not it reads anything you wrote. A bad
pattern left in one file turns up in ten. And the cheapest reviewer is a machine: a compiler or a linter reads everything, every time, for no tokens, and says the line.

**The order, cheapest first.** Don't use a dearer one for something a cheaper one can catch.

| | Catches | Costs |
|---|---|---|
| 1. Shape | Mistakes that can't be written down any more: the full skill's `shaping` guide | Nothing |
| 2. Types and the compiler | Wrong values, a forgotten case, callers left behind | Seconds |
| 3. Lint rules | A way of doing it that this project has given up, a border between parts | Seconds |
| 4. Tests | Wrong behaviour | Minutes |
| 5. A reviewer | Judgement: is it the right thing? | Tokens, every time |
| 6. A sentence in `AGENTS.md` | Only what someone remembers to follow | Tokens, in every session |

## Work with the compiler, not around it

- **Changing what something takes or gives back?** Change the type first, then run the type check. It lists every place that has to follow. That's surer than a search, and you open only those
  files. Names in quotes, settings and templates it can't see: search for those.
- **After each edit, run the quick check** (types and lint, in seconds). Fix the first error and run it again: the rest often go with it.
- **Never buy silence.** `any`, a cast, `!`, `try!`, an ignore comment or a looser setting hides the one thing the machine knew. Outside data gets a check at the door, and then a real type.
  Each one needs a reason the user will see.
- **Let it find the forgotten case.** List the cases in one type, and make a `switch` that misses one fail to build:

      default: { const missed: never = status; throw new Error(`unknown status: ${missed}`) }

## Turn it on

Look at what's set up already, and use the project's own tools. A new one is the user's choice. Show what it would find today first.

| Project | Strict means |
|---|---|
| TypeScript | `"strict": true` and `"noUncheckedIndexedAccess": true`. With `typescript-eslint`: `no-floating-promises`, `switch-exhaustiveness-check`, `no-explicit-any` |
| Python | Hints on every function others call, `mypy` with `strict = true` or `pyright`, and `ruff check` |
| Swift | Swift 6 language mode, and warnings count as errors |
| Go | `go vet`, and `golangci-lint` with `errcheck` and `exhaustive` |
| Rust | `cargo clippy -- -D warnings` |
| Kotlin, Java | Warnings count as errors, `when` over sealed types, `detekt` or Error Prone |
| No types at all | One function that makes and checks each kind of thing, and a linter |

**A thousand old errors?** Don't fix them all, and don't give up. Be strict in the new folders first, or hold the number: a line in `standards.json` with today's count as `max`, so it can only
go down (`references/standards.md`). ESLint does the same with `--suppress-all`, which writes the old ones in a file.

**Put it in the quick check.** Types and lint go in `fast` in this project's settings for `lifecycle`, if it has them, and first in `full`, so a wrong type never waits for the tests. Keep `fast` under ten seconds, or
it stops being used.

## A rule of your own

The same mistake came back, or a reviewer sent it back for something a machine could see? Write the rule now, while you have the example.

**The message is the lesson.** An agent reads it at the exact moment it goes wrong, and nobody pays for it until then. Say what to use instead and where, never only what's forbidden:

```js
// eslint.config.js
rules: {
  'no-restricted-syntax': ['error', {
    selector: "CallExpression[callee.name='fetch']",
    message: 'Use request() from src/lib/request.ts. It adds the timeout and the sign-in, and turns a failure into a result.',
  }],
  'no-restricted-imports': ['error', { patterns: [{
    group: ['**/server/**'],
    message: 'Screens can not import server code: it holds keys. Call the route in src/api/ instead.',
  }]}],
}
```

Elsewhere: `ruff` has `banned-api` with a message, `swiftlint` has `custom_rules`, Go has `depguard` and `forbidigo`, and Rust has `disallowed-methods` in `clippy.toml`. None of these? A test that searches
the source and fails with the same kind of message.

1. **See it catch the old mistake.** Put it back, run the rule, see red, take it out.
2. **Fix or hold the old cases,** and take the bad example out of the code. An agent copies what it sees, not what the rule says.
3. **Take the sentence out** of `AGENTS.md` that the rule replaces. It costs tokens in every session, and now it does nothing.
4. **It shouts at good code?** Narrow it or drop it. People learn to silence a rule that's often wrong.

Don't write a rule for something that happened once, or for taste.

## Keep the examples good

- **One way to do each job.** When there are two, agents mix them. Finish the move and delete the old one: the full skill's `refactor` guide.
- **Before you copy a file's pattern,** check it's the one to copy: is it the newest, and do most places do it that way? Two patterns and no rule? Look in the history for the newer one, or ask.
- **Dead code, old flags and "temporary" files** are read and believed. Remove them.
- **Names are how agents search.** `createRefund` is found in one go. `handle` and `process` cost ten files.
- **Small files with one job** are cheaper to open, and to get right.

Report which mistakes are now impossible, which are refused by a machine, and which still need a person to notice.

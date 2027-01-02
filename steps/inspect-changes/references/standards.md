# What "good enough to ship" means here

The bar, written down, with numbers a machine can check. One file, `STANDARDS.md` in the project's main folder, or the one it already has.

**Look first.** The language, the tests, the linter, the checks that already run and today's numbers. Don't ask for anything you can read.

**They named one mistake that keeps coming back?** That's one rule, not this whole page: `references/guardrails.md`, then add it to the standards if there are any. No questions.

**Ask at most four questions,** one at a time, each with your pick, so "not sure" still works:
1. Besides the basics, what matters most here: tests on new code, security, speed, accessibility, or clear borders between parts?
2. When a check fails, stop or warn? Pick: stop for the basics, warn on new ones for two weeks.
3. A number in mind, or hold today's? Pick: hold today's.
4. How long may a check take before they'd stop running it? Pick: 90 seconds for each piece of work, longer on the pull request.

**The basics, always on:** no secrets in the code, no test skipped or weakened without a reason, no checker silenced, no unfinished stub, no error swallowed.
`lifecycle guard` looks for weakened tests and checks. The reviewer reads for the rest.

**Good first numbers**, when they have none:

| What | Start with | Checked by |
|---|---|---|
| Tests on lines you changed | 80% | The test tool's coverage and the diff |
| Tests on the whole project | Today's number, never lower | The same |
| Known holes in packages | None that are high or critical | `npm audit`, `pip-audit`, `osv-scanner` |
| Secrets | None | `gitleaks`, with `--redact` so it never prints one |
| Accessibility | Nothing critical or serious | `scripts/accessibility.mjs`, on the running page |
| First page | The main thing within 2.5 seconds, layout shift under 0.1 | Lighthouse |
| Size of the first download | Today's, plus 5% | The build |

**Write each line with four things:** the rule, the number and why, the exact command, and when it runs. Fast checks run
on every edit, the tests on every piece, the slow ones on the pull request. At least one should come from outside, such as axe or a list of known holes.

**Then make it real.** Put the same rules in `.ai-agent-lifecycle/standards.json`, and `lifecycle standards` runs them:

```json
[
  {"name": "Tests on the whole project", "run": "npm test -- --coverage", "find": "All files[^|]*\\|\\s*([\\d.]+)", "min": 72},
  {"name": "No known holes", "run": "npm audit --audit-level=high", "when": "pr"},
  {"name": "Everyone can use it", "run": "node <this skill>/scripts/accessibility.mjs http://localhost:3000", "find": "problems: (\\d+)", "max": 0, "warn_until": "2026-04-01"}
]
```

- `find` picks the number out of what the command prints, and `min` or `max` is the rule. Leave all three out, and the command passes or fails by itself. `"when": "pr"` waits for `lifecycle standards --all`.
  `warn_until` only warns up to that day, then it stops you.
- **A number it can't read is a fail,** never a pass.
- **It compares with the main branch.** A lower number, a rule taken out or a longer warning is shown as LOWERED and fails. Only the user agrees to that: `--agreed "<their words>"`.
- Commands here run on this machine, so read the file before you run one from a pull request you don't know.
- Add `lifecycle standards` to `full` in `.ai-agent-lifecycle/config.json`, so `lifecycle check` runs it. No such file? Put the checks in the project's own test command. Add the commands to the pull request checks: the full skill's `pipeline` guide.
- **See each one fail once.** In a copy, break the rules one at a time and run the command: skip a test, make an exact check always true, put in a made-up key, swallow an error, silence a checker, leave something unused, take a
  label away, hold up the first page. Any that stays green isn't checked: add it, or list it as not checked. Never write that the bar holds something you haven't seen it stop.
- An exception has a reason, an owner and a date when it ends.
- Point to the file from `AGENTS.md` or `CLAUDE.md`.

## The same mistake twice

Look at the last months of fixes, reverts and review comments, and group them. For each kind that happened twice,
take the highest one of these that works:

make it impossible (one owner, one way, the old example deleted), make the machine refuse it (a type, a linter rule), test it, or write it down, only when it takes judgement. How: `references/guardrails.md`.

See the new check catch the real old mistake before you trust it.

New tools are the user's choice. Lowering the bar is their decision, in a change of its own.

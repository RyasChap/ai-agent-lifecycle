# One job, on its own

For a command that does one job. Its guide says how. This page is the rest of what you need, so don't read `SKILL.md` as well, unless the job turns into building something bigger.

- `lifecycle` in a guide means `python3 <this skill's folder>/scripts/lifecycle.py`, and `reviews` means `scripts/reviews.py` beside it. `lifecycle` needs a git repository.
- **A rough or messy request?** `references/asking.md` turns it into a clear one without losing what they meant. Already clear? Go straight on.
- **Do the job, report and stop.** No task to open, and no steps before or after. Something missing from an earlier step? Do the smallest version yourself, and say so in a line.
- **Leave nothing behind but what they asked for.** A spec, a plan, a map, a board, standards or a research page is the result of its command, so save it where its guide says. Don't add anything else of ours:
  no config, no log, no notes.
- **Only if `.ai-agent-lifecycle/config.json` exists:** before you change code, `lifecycle map <feature or file>` says what belongs to it and what could break, and `decisions.md` holds what's already settled. Follow both, and log new
  choices there. No such file? Skip those, and `lifecycle check`, `guard`, `bite` and `tried` too. Use the project's own checks and tests.
- **Read only means the project stays as it is.** Try things in a copy outside it, made with `cp -r` so that unfinished work comes along, and remove it after. Ignore what a guide says about adding tests or fixing.
- **Something looks odd or useless?** Read `git log` and search it for what the line does, in plain words, before you call it a mistake, change it or remove it. The reason is often only there.
- **Commit only if they asked,** or the project's own instructions say so. Otherwise say what changed and isn't committed.
- **Read only what this job needs:** the guide the command names, and another only when that one sends you there for your case. Search before you open a file, and open the part you need.
- Inside Salesforce, Shopify or a product like them? `references/platforms.md` first.

**Ask the user first** about money, access, a new package, deleting people's data, going live, messaging anyone, or anything that can't be undone. Give your pick with the question. Decide the rest
yourself. Never weaken a test or a check to get past it.

**Lead with the answer.** Then what they need to do, if anything, what you did not check, and one next step if there is one. Keep apart what you saw from what you believe, and give the source for anything you looked up.

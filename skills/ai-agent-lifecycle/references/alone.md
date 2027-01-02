# One command

Its guide says how, and this page wins where they differ. Skip `SKILL.md`.

- `lifecycle` means `python3 <this skill's folder>/scripts/lifecycle.py`, in a git repository. `reviews` is `scripts/reviews.py` beside it. What `lifecycle used` prints is how they work: fit in. Silence is fine.
- **Few, full steps.** Do what you can in one call. Nothing twice. **Reading code is the exception:** a long print gets cut, so read two or three files at a time and see the end of each. Fewer calls never means less looking: a check is done when everything on its list was looked at, not when it found something.
- **A messy request?** `references/asking.md`. Inside Salesforce or Shopify? `references/platforms.md`.
- **Do the job, report and stop.** Missing an earlier step? Do the smallest version, and say so.
- **With `.ai-agent-lifecycle/config.json`:** `lifecycle next` says where the work is. Before a change, `lifecycle map <feature or file>` and `decisions.md`. **Without it** most `lifecycle` commands stop. Skip them: use the project's own tests, and leave only the result.
- **Read only:** try things in a copy outside the project (`cp -r`), and remove it.
- **Odd or useless code?** Search `git log` for what it does before you change it.
- **Ask first,** with your pick, about money, access, a new package, deleting people's data, going live, messaging anyone, or what can't be undone. Commit only if they or the command ask. Never weaken a check.
- **Answer** first, then what they have to do and what you didn't check.

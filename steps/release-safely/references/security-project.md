# Security review of a whole project

For everything, not one change: before a first release, when taking over someone else's
code, or when the user asks. Report first, and fix only what the user picks, each as its own task from Scope.

Never write that something is safe. It's *open*, *held against* what you sent, or *never tried*.

1. **Run a copy,** with the user's yes, on this machine with made-up data. Switch on every feature, also those that are off at first, and make one thing of each kind for each person. `references/attack.md` has the rules.
2. **List every address,** from the app's own list of routes (its API description, `rails routes`, `manage.py show_urls`, the router's table), not from memory. Admin pages, exports, previews, bulk actions and files too.
3. **Two people in every role, and nobody.** One who may, and one with the same role who may not touch *this* record. Ready-made roles often reach everything: make narrow ones.
4. **Knock on all of them.** Write them in a file and let the script try each as each person:

       python3 <this skill>/scripts/doors.py doors.json

   `--help` shows the file. `things` opens every address that reads, as everyone. Then write doors for what copies, moves, changes, publishes and deletes. *Not shown* proves nothing: fix the request.
   Do this before you read any code, until nothing that matters is left under *never tried*.
5. **Then what a grid can't see,** with `references/attack.md`: steps out of order, two at once, text that turns into something else, links the server fetches, files. Send each one.
6. **Read the code only to go further:** what each open door leads to, and the same mistake elsewhere: `references/security.md`.
7. **The machinery.** Secrets and old commits (`gitleaks`), packages (`references/packages.md`), and any scanner that's already here. Build, deploy and agent settings: `references/operations.md`. Install or upload nothing without asking. Personal data: `references/checks/personal.md`.
8. **Have the serious findings checked** by a fresh agent that tries to prove each one wrong. No agents? Try it yourself, and say so.

**Report,** holes first: what's open, with the exact request, what came back and the line. Then the script's own lists of what held and what was never tried or shown. **Write nothing else as held,** and never a whole area because one address in it was. Settings to tighten come last. Found a live secret? Tell the user
first: replace it, then remove it. Never print it. Don't put open holes in a public issue or a public repository.

This isn't a certified penetration test or legal advice, and it misses holes. Health, money or many people's data? A human specialist should look too.

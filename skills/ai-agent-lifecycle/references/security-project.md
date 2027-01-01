# Security review of a whole project

The review at Inspect sees one change. This looks at everything. Use it before a first release, when taking over someone
else's code, or when the user asks. Read only: report first, and fix only what the user picks, each as its own task from Scope.

Most real holes in a working app are broken access control — one user reaching another user's data or actions. Reading code
alone keeps missing them. So this review is built around running the app and attacking it, not around a reading checklist.
Do not call any area safe unless you attacked it and it held.

1. **Run it and take it apart by account.** With the user's yes, run a copy on this machine (never their live site). Make
   **two accounts for every role** the app has — a stranger with none, an ordinary user, each higher role up to admin — and
   give each one something of its own (a record, a file, a page). Then, signed in as one account, try to read, change and
   delete the *other* account's things, through every endpoint you can reach: each route and API handler (admin and public),
   each object id, each action. Change one id or one role at a time. Object-level and function-level authorization is where
   most holes hide, so spend most of your time here. Follow `references/attack.md`, worst first. Change none of the app's code.
2. **Prove each hole by running it.** A finding is a request you actually sent and the response that shouldn't have come back,
   with the accounts named. "This looks unguarded" is a lead, not a finding — go run it. If you can't run it, say so and mark
   it unproven.
3. **Then read the high-value code paths** you couldn't fully drive: sign-in and session handling, anything that takes outside
   data, file and archive handling, queries built from input, server-side fetch, payments, and deletion. Use
   `references/security.md` and the checklists in `references/checks/` that fit. List every entry point and give each a verdict
   as you go — attacked / read-only / not reached — and never write "clean": write what you did to it.
4. **Run the scanners the project already has,** plus any already on the machine (don't install or upload anything without
   asking): secrets incl. old commits (`gitleaks`, `trufflehog`); known package holes (`npm audit`, `pip-audit`,
   `cargo audit`, `osv-scanner` — see `references/packages.md`); code patterns (`semgrep`, or existing CodeQL results). Silence
   isn't proof.
5. **List the personal data:** what's collected, why, where it goes, who sees it, how long it stays, how it's deleted (copies,
   search, backups included) — `references/checks/personal.md` — and compare with the privacy policy or store listing.
6. **Have the serious findings checked** by a fresh agent that tries to prove each one wrong. Drop what it can't stand up. No
   agents? Try it yourself from a clean copy and say nobody independent looked.

**Deployment and config** (DEBUG on, a weak or committed secret key, permissive allowed-hosts, missing cookie flags) matter,
but they are the deployer's settings, not holes in the app's code. Keep them to a short separate section at the end of the
report — never let them stand in for finding real access-control holes, and never let a clean config make you call the app secure.

Report: what to fix now, what to fix soon, what's accepted and by whom, and what wasn't looked at — including the entry-point
list from step 3 with each marked attacked / read-only / not reached, so the gaps are as visible as the findings. Each finding
needs a file, a line, the accounts and request that showed it, and what the attacker gets. Found a live secret? Tell the user
first: replace it, then remove it — deleting the line isn't enough, and never print it. Don't put open holes in a public issue
or repository.

This is a careful attack and read, not a certified penetration test or legal advice. For health, money or many people's data,
say a human specialist should look too.

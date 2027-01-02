Review this as someone who wants to break in, then as the person who has to clean up afterwards.

1. **Map it.** What comes in from outside, what is worth stealing or destroying, and which line stands between them? If the
   plan listed threats, check that each one is dealt with. If this change adds a new way in, start there.
   At each way in, ask six things: can someone pretend to be another, change what they shouldn't, deny what they did, read what isn't theirs, make it fall over, or get more power?
2. **Follow outside data to where it's used:** file paths (`..`, absolute paths, links), queries, shell commands, HTML,
   deserialisers, archive extraction, addresses the server fetches, and text handed to an AI model that can act.
3. **What was taken away?** A deleted permission, sign-in or input check is easy to miss. Read the removed lines too. Then look whether another check still runs on every path to it, and send the request: a second copy
   that goes is no hole. And what does this change reach for the first time? An old unsafe function is this change's problem once outside text gets to it.
4. **Who is allowed?** Is it enforced on the server for every route, and for this record, not just this type of record?
5. **Limits.** Huge files, decompression bombs, endless loops, retries that charge twice, two requests at once.
6. **What leaks?** Secrets in the code, the history or the logs. Personal data in errors. Temporary files left behind. New personal data? `references/checks/personal.md`.
7. **What came with it?** New or changed packages: needed at all, pinned, from the real publisher, with known holes, or running a script while it installs? Did
   the lockfile change in a way the change doesn't explain? `references/packages.md`.
8. **What can agents do?** For `.mcp.json`, hooks, skills and instruction files: is there a secret in it, a version that
   can change under you, a command built from text, or an instruction that gives away more access than the job needs?
9. **Does it fail closed?** What happens when the check itself throws?

Then go through the checklists named with this review, or pick the ones that fit from `references/checks/`: `references/tracking.md` says which. For each line that
applies, look in the code for it. In your notes, list what you checked, what didn't apply and what you couldn't tell. The codes
refer to the OWASP Top 10 (2025, A01 to A10), API Security Top 10 (2023) and LLM Top 10 (2025).

**Then try to break in.** If it touches sign-in, permissions, money, files, personal data or an AI model that can act, follow
the full skill's `attack` guide on a copy running on this machine. An approval needs what you sent, as whom, and what came back: `--attacked`. "It looks safe" isn't one.

Each finding gives the attack step by step, what the attacker gets, the file and line, how bad it is, and the fix. If you can
prove it safely on this machine, do. Never test against anything live, and never print a secret you find: say where it is.

A fix to suggest: `references/security-fixes.md` has tested code for the common ones. Say what the fix doesn't cover.

Reject for a hole someone could really use, or for lost or exposed data. Every hole you reject for needs a test that
stays in the project. Say plainly what you did not look at. A clean review is not a guarantee.

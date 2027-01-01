# Security review of a whole project

The review at Inspect sees one change. This looks at everything. Use it before a first release, when taking over someone else's
code, or when the user asks. Read only: report first, and fix only what the user picks, each as its own task from Scope.

1. **Draw the map.** Ways in, what's valuable, who may do what, what it talks to. One page. Compare with
   `.ai-agent-lifecycle/threats.md` if there is one, and say what it misses.
2. **Run the scanners the project already has,** and any of these already on the machine. Don't install or upload anything
   without asking. Check what they find. Silence isn't proof.
   - Secrets, including old commits: `gitleaks` or `trufflehog`
   - Known holes in packages: `npm audit`, `pip-audit`, `cargo audit`, `osv-scanner`. What to do with the list: `references/packages.md`
   - Code patterns: `semgrep`, or CodeQL results if the project has them
3. **List every way in, then read them worst first.** Write down each entry point — every route and API handler, webhook,
   scheduled job, CLI command, file/import and upload path, and server-side fetch — and give each one a verdict as you go
   (reviewed / partial / not reached). Read worst first: sign-in and permissions, anything that takes outside data, files and
   archives, queries built from input, payments, and deletion. Work through `references/security.md` for each, with the
   checklists in `references/checks/` that fit each one. Do not call an area clean without saying what you actually exercised there; an
   entry point you never opened is "not reached", not clean. If time runs short, shrink what you claim, not the list: name the
   entry points you never reached. On a big codebase, split the read by area and give each area its own focused pass (a
   separate agent is fine) so breadth doesn't eat depth.
4. **Check the machinery.** Build and deploy workflows with `references/operations.md`. Agent settings, MCP servers, hooks and
   installed skills: who wrote them, what may they run, and can they change without anyone noticing?
5. **List the personal data.** What's collected, why, where it goes, who sees it, how long it stays and how it's deleted, copies, search and backups included: `references/checks/personal.md`. Compare that with what the privacy
   policy or store listing says.
6. **Attack it with real accounts.** With the user's yes, run a copy on this machine and follow `references/attack.md`, worst
   first. Change none of the project's code. Make one account for every role the app has (a stranger with none, an ordinary
   user, and each higher role up to admin), each owning something of its own, and actually try the cross-account and
   cross-role moves — object-level and function-level authorization is where most real holes hide, and reading alone keeps
   missing them. A route you only read is "not reached" for the purpose of authorization, not clean.
7. **Have the serious findings checked** by a fresh agent that tries to prove each one wrong. Drop what it can. No agents? Try it yourself from a clean copy, and say nobody independent looked.

Report: what to fix now, what to fix soon, what is accepted and by whom, and what wasn't looked at — including the
entry-point list from step 3 with each marked reviewed, partial or not reached, so the gaps are as visible as the findings. Each finding needs a file, a
line and a way it could really happen. Found a live secret? Tell the user first: replace it, then remove it. Deleting the line
isn't enough. Never print it. Don't put open holes in a public issue or a public repository.

This is a careful read and an honest try at breaking in, not a certified penetration test or legal advice. For health, money or many people's data, say a human
specialist should look too.

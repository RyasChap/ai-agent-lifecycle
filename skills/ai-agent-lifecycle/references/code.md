# Writing the code

**In code you don't know**
- Run its tests before changing anything. Failing already? Tell the user now.
- Follow one real request or click from start to finish, and find out why it's like that: `references/understand.md`.
- Then search for every caller of what you'll change. Shared code, or a small change you don't trust? `references/impact.md`.
- Odd code often has a reason. Look at `git log -p` or blame for the line before removing it.

**Using a library, a framework or an outside service?** Don't trust your memory. Find the version that's installed, read its official docs for the part you
need, and follow those. For a service: `references/connect.md`.

Can't find it in the docs? Say it's unchecked.

**Fixing a bug?** `references/fix.md`.

**Save as you go.** One finished step, tests green, one commit that says why. Branches live a day or two, with unfinished work behind a switch that is off: `references/git.md`.

**Not sure about a big choice halfway?** Something hard to undo, or that no test can settle: write down only what it has to do and what you made, not why you think it's right. Give that to a fresh agent and
ask it to break it. Check what it finds against the code, and fix what's real. After three rounds, ask the user.

**A new part, or the third `if` for a special case?** Get the data right before the logic: `references/shaping.md`.

**Let the compiler do the reading.** Change the type first, and the type check lists every caller that has to follow. Run types and lint after each edit, and never silence them. The same mistake
twice? Make it a rule: `references/guardrails.md`.

**Write less.** Before new code, stop at the first of these that fully does the job: leave it out, because nobody asked for it; use
something the project already has; the standard library or the platform; a package that's already installed; a few lines. Then:
- Less code, never a smaller job. Finish every caller, test and setting the change touches.
- Never trim checks on outside data, error handling that protects data, security, or accessibility. Code you move keeps its checks.
- Took a shortcut on purpose? Say so beside it: `shortcut: <where it stops working>, <when to fix it>`.
- Know the load. One person's script or many users at once? Say which you assumed.

**Does it save, move, delete or send something, or take a number or a file from a person?** Go through `references/halfway.md`.

**Is there a feature map?** Set the feature to `live` when it works, and add the paths of its new code and tests to its file.

**Which tests, and trying it for real:** `references/testing.md`.

**While you're there.** Clean up only what this change needs, and keep it separate from a change in behaviour. List the rest as "saw it, left it". Simpler code is a job of its own: `references/simplify.md`. Moving it: `references/refactor.md`.

**JavaScript, TypeScript or React?** `references/patterns.md` has tested code for requests, forms, windows, double clicks and safe saving. Look for the project's own version first.

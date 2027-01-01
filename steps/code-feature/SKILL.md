---
name: code-feature
description: >
  Build one small working piece with a test that would have caught the problem: understand the code first, reach every caller, and write less. Use to add a feature, fix a bug, change code you don't know, refactor safely, simplify, make it faster, or write tests that prove something. Not needed if the ai-agent-lifecycle skill is installed: it has this step.
license: MIT
metadata:
  internal: true
---

# Writing the code

One piece at a time. No plan? Say in a line what "done" looks like, something a person can watch happen, and build that. A screen: `references/screens.md`. An API others will call: `references/api.md`. AI inside the product: `references/evals.md`. A new package: `references/packages.md`.

**In code you don't know**
- Run it and its tests before changing anything. If they already fail, tell the user now.
- Follow one real request or click from start to finish, and find out why it's like that: `references/understand.md`.
- Then search for every caller of what you'll change. Shared code, or a small change you don't trust? `references/impact.md`.
- Odd code often has a reason. Look at `git log -p` or blame for the line before removing it.

**Using a library, a framework or an outside service?** Don't trust your memory. Find the version that's installed, read its official docs for the part you
need, and follow those. If the docs and the project disagree, tell the user. For a service: `references/connect.md`.

Can't find it in the docs? Say it's unchecked.

**Fixing a bug?** `references/fix.md`. In short: make it happen, find where it first goes wrong, write the test that fails, fix the cause, look for its twins.

**Save as you go.** One finished step, tests green, one commit that says why. Then a wrong turn costs you minutes. The main branch always works: keep branches to a day or two, and hide unfinished
work behind a switch that is off. Names, messages, pull requests and versions, with an example: `references/git.md`.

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
- Know the load. One person's script and a site with many users at once need different code. Say which you assumed.

**Does it save, move, delete or send something, or take a number or a file from a person?** Go through `references/halfway.md`.

**Is there a feature map?** Set the feature to `live` when it works, and add the paths of its new code and tests to its file.

**Which tests, and trying it for real:** `references/testing.md`.

**While you're there.** Clean up only what this change needs, and keep it separate from a change in behaviour. List the rest as "saw it, left it". Making things simpler is a job of its own:
`references/simplify.md`. Moving or replacing code across many files: `references/refactor.md`.

**JavaScript, TypeScript or React?** `references/patterns.md` has tested code for requests, forms, windows, double clicks and safe saving. Look for the project's own version first.

## This skill on its own

It's the Code step of [AI Agent Lifecycle](https://github.com/RyasChap/ai-agent-lifecycle), and it works alone. Something missing from an earlier step? Do the smallest version yourself, say so in a line and go on.
The steps are Validate, Scope, Design, Architect, Code, Inspect, Release and Monitor, if a guide names one.

- Open a guide in `references/` only when you need it.
- "The full skill's guide" means one that isn't here. Go on without it, and don't tell the user to install anything. They ask for the rest? `npx skills add RyasChap/ai-agent-lifecycle`
- Notes go in `.ai-agent-lifecycle/` in the project, so the other steps can read them. Make a file only when you need it. Somebody else's project, or a team's? Ask before you add any.
- `<this skill>` in a command means the folder this file is in.

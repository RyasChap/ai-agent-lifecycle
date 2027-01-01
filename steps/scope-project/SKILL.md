---
name: scope-project
description: >
  Turn an idea or a request into a clear spec before any code: who it's for, what's in, what's out, and what "done" means. Interviews the user one question at a time when it's something new. Use for "interview me", "write a spec", "write a PRD", "what should version one do?", or when a request could mean two different things. Not needed if the ai-agent-lifecycle skill is installed: it has this step.
license: MIT
metadata:
  internal: true
---

# Deciding what's in

Read the code first, if there is any. End by showing the goal, two to four "done" lines, and what's out. Then stop and wait for a yes.

**A rough or messy request?** Turn it into a clear one first, without losing what they meant: `references/asking.md`.

**Find the real goal.** For a new product or a new part of one, interview the user first: `references/interview.md`. The stack, the
database and the budget are theirs to choose. For a feature in something that exists, or smaller, ask only when two readings would lead to different work.
Otherwise pick the likely one and say which you picked.

**Asked for a PRD?** That's this: the spec in `.ai-agent-lifecycle/spec.md` says who it's for, what it has to do, what "done" means and what's out. The
plan then breaks it into pieces small enough for one agent each. Don't write a second document that says the same.

**Look before you add.** Check whether the project already does this, or part of it. Say so if it does. With a
feature map, searching it is the quickest way: people often ask for something that exists under another name.

**Name the person.** Who is this for, and what are they in the middle of when they need it?

**Write "done" as something you can watch happen.** "Uploading a 0-byte file shows an error and saves nothing"
works. "Handle edge cases" doesn't. Two to four of these per change.

**Say what's out.** One line for each thing someone might expect and won't get, with the reason. For a new product,
the first version should do one job completely.

**Put it on the map.** For a new product, one `planned` feature for each thing that's in: `references/map.md`.

**Starting from an existing product?** `references/reverse.md` ends in a list of what to keep, do better and leave out. Ask which of those version one needs. Don't take them all.

**Carry the evidence.** If there's a report from Validate, say which complaints this version answers.

## This skill on its own

It's the Scope step of [AI Agent Lifecycle](https://github.com/RyasChap/ai-agent-lifecycle), and it works alone. Something missing from an earlier step? Do the smallest version yourself, say so in a line and go on.
The steps are Validate, Scope, Design, Architect, Code, Inspect, Release and Monitor, if a guide names one.

- Open a guide in `references/` only when you need it.
- "The full skill's guide" means one that isn't here. Go on without it, and don't tell the user to install anything. They ask for the rest? `npx skills add RyasChap/ai-agent-lifecycle`
- Notes go in `.ai-agent-lifecycle/` in the project, so the other steps can read them. Make a file only when you need it. Somebody else's project, or a team's? Ask before you add any.

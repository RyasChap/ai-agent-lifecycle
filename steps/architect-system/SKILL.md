---
name: architect-system
description: >
  Plan how something gets built before writing it: the parts, where the data lives, what can fail, what an attacker would try, and small pieces in the right order, riskiest first. Use for system design, choosing a stack or a database, designing an API, a migration plan, threat modeling, or splitting a big feature into small pull requests. Not needed if the ai-agent-lifecycle skill is installed: it has this step.
license: MIT
metadata:
  internal: true
---

# Planning how it's built

Don't write product code yet. If it touches money, sign-in, people's data, deletion or outside code, show the user the plan and wait for their yes. A close choice that's hard to undo? Ask the committee: `references/committee.md`.

A small change: three sentences on what changes, what could break and how you'll know. **High risk** is money, sign-in, permissions, people's data or a change to what's stored: it waits for a yes. The rest is for a new product, a new part, or anything that stores data or talks to something outside.

1. **Read what's there,** including `.ai-agent-lifecycle/spec.md`, the user's own choices. No spec, and this picks a stack, a database, a host or
   anything they'll pay for? Ask them first: `references/interview.md`. Follow the project's own patterns, or say why not.
2. **Name the parts** and give each one job. Draw them only if the Design step called for a diagram.
   With a feature map, write down what each feature needs, which data it alone owns, and where its code goes: `references/map.md`.
3. **Follow the data.** What is stored, where, in what shape, who can see it, how it's changed later, how it's
   deleted, and what a crash halfway through leaves behind. Turning that into types and owners, and comparing two designs: `references/shaping.md`.
4. **Ask what fails.** For each outside service, slow disk or lost connection: what does the person see?
   - **Put a number on it** where it matters: how fast, how many at once, how much data in a year, what it costs a month.
     A guess marked as a guess is fine.
   - **Who depends on this already?** Other apps, saved files, old versions still in use. Add before you remove, and say when the
     old way ends: `references/moving.md`. Designing something others will call: `references/api.md`.
   - **What will people ask, and who answers?** `references/support.md`.
   - **How will you know it's broken?** Name the one or two logs or alerts that would tell you before a user does: `references/watching.md`.
   - **How will it go live?** `references/rollout.md`.
   - **Does it talk to an outside service?** `references/connect.md`.
5. **Think like an attacker, before there's code.** For anything with accounts, outside data, money, personal data or agents
   that can act, answer in a line each and save it as `.ai-agent-lifecycle/threats.md`:
   - What is worth stealing, changing or breaking?
   - Where does something from outside come in, and who could pretend to be someone else?
   - What stops them at each of those places, and what happens if that fails?
   - What personal data is kept, why, for how long, and how does someone get it deleted?
   The security reviewer checks this list.
6. **Pick the boring option.** No host or database yet? Start from `references/tools.md`. For each real choice, compare two or three, including "do without".  Log the choice in
   `decisions.md`: `references/tracking.md`. Does it go against a line in the spec? Say so, get a yes, and change the spec first. Hard to undo and close? The committee.
7. **Test the scary part first.** If something might be impossible, prove it with a throwaway experiment before
   planning around it.
8. **Order the work.** Split it into pieces that each do something a person could try, riskiest first. "All the database tables" isn't one. If its name needs "and", it's two.

For more than one piece, save `.ai-agent-lifecycle/plan.md` with a checkbox each, and write the story under it as `references/stories.md` says: what the
user wants first, then how to build it, with points.

        - [ ] Reject empty uploads with a message (S1) (1 point) [uploads]

`(S1)` is the line in the spec it's for, and the names at the end are features on the map. Check it against the spec: every line under "In" has
a piece, and no piece is something they didn't ask for. Offer a board: the full skill's `board` guide. Tick a piece only once it's proven, in the same pull request that builds it. The script does that, if you have it. Each piece is its own
task, with its Done lines from the plan and its own look at Design. High risk carries over to the next piece, and each high-risk piece needs its own yes.
Finish one before you start another. Before you call it ready, look at the whole change: did it swallow a second piece? Split it, or tell the user why it can't be. "It was quicker" isn't a reason.

## This skill on its own

It's the Architect step of [AI Agent Lifecycle](https://github.com/RyasChap/ai-agent-lifecycle), and it works alone. Something missing from an earlier step? Do the smallest version yourself, say so in a line and go on.
The steps are Validate, Scope, Design, Architect, Code, Inspect, Release and Monitor, if a guide names one.

- Open a guide in `references/` only when you need it.
- "The full skill's guide" means one that isn't here. Go on without it, and don't tell the user to install anything. They ask for the rest? `npx skills add RyasChap/ai-agent-lifecycle`
- Notes go in `.ai-agent-lifecycle/` in the project, so the other steps can read them. Make a file only when you need it. Somebody else's project, or a team's? Ask before you add any.

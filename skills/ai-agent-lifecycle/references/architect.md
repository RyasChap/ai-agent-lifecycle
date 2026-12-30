# Planning how it's built

For a small change, three sentences will do: what changes, what could break, how you'll know. Use the rest for a
new product, a new part, or anything that stores data or talks to something outside.

1. **Read what's there,** including `.ai-agent-lifecycle/spec.md`, the user's own choices. No spec, and this picks a stack, a database, a host or
   anything they'll pay for? Ask them first: `references/interview.md`. Follow the project's own patterns unless there's a reason not to. Say the reason.
2. **Name the parts** and give each one job. Draw them only if the Design step called for a diagram.
   With a feature map, write down what each feature needs, which data it alone owns, and where its code goes: `references/map.md`.
3. **Follow the data.** What is stored, where, in what shape, who can see it, how it's changed later, how it's
   deleted, and what a crash halfway through leaves behind. Turning that into types and owners, and comparing two designs: `references/shaping.md`.
4. **Ask what fails.** For each outside service, slow disk or lost connection: what does the person see?
   - **Put a number on it** where it matters: how fast, how many at once, how much data in a year, what it costs a month.
     A guess marked as a guess is fine. No number means nobody can say it's too slow.
   - **Who depends on this already?** Other apps, saved files, old versions still in use. Add before you remove, and say when the
     old way ends: `references/moving.md`. Designing something others will call: `references/api.md`.
   - **What will people ask, and who answers?** Write it in the feature's Help line on the map, and plan the words on the screen that make asking
     unnecessary: `references/support.md`.
   - **How will you know it's broken?** Name the one or two logs or alerts that would tell you before a user does: `references/watching.md`.
   - **How will it go live?** If it needs a switch or has to work beside the old version, that's part of the design: `references/rollout.md`.
   - **Does it talk to an outside service?** `references/connect.md`.
5. **Think like an attacker, before there's code.** For anything with accounts, outside data, money, personal data or agents
   that can act, answer in a line each and save it as `.ai-agent-lifecycle/threats.md`:
   - What is worth stealing, changing or breaking?
   - Where does something from outside come in, and who could pretend to be someone else?
   - What stops them at each of those places, and what happens if that fails?
   - What personal data is kept, why, for how long, and how does someone get it deleted?
   The security reviewer checks this list at Inspect. Update it when the design changes.
6. **Pick the boring option.** No host or database yet? Start from `references/tools.md`. For each real choice, compare two or three, including "do without". Prefer what the
   project already has. Check current documentation for anything that may have changed. Log the choice with
   `lifecycle decide`. Does it go against a line in the spec? Say so, get a yes, and change the spec first. If it's hard to undo and close, call the committee.
7. **Test the scary part first.** If something might be impossible, prove it with a throwaway experiment before
   planning around it.
8. **Order the work.** Split it into pieces that each do something a person could try, riskiest first. "Sign up with
   an email" is a piece. "All the database tables" is not. If its name needs "and", it's two. In a brand-new product, two
   small pieces that only make sense together can be one, so they're reviewed once.

For more than one piece, save `.ai-agent-lifecycle/plan.md` with a checkbox each, and write the story under it as `references/stories.md` says: what the
user wants first, then how to build it, with points.

    - [ ] Reject empty uploads with a message (S1) (1 point) [uploads]
      Story: As someone who picked the wrong file, I want to hear it right away, so that I don't wait for nothing.
      Done: a 0-byte file shows an error, and nothing is saved
      Build: check the size in upload() before it opens the connection. Reuse showError().

`lifecycle next` reads it, so a later session knows what's left. The names at the end are features on the map, if there is one, and
let it tell you which pieces can be built at the same time. `(S1)` is the line in the spec it's for. Check it against the spec: every line under "In" has
a piece, and no piece is something they didn't ask for. `lifecycle update` finds a line that nothing is for. To let the user follow it on GitHub, offer a board: `references/board.md`. Tick a piece when it's merged. Each piece is its own
task: reopen the task for the first one with `lifecycle start --force "<piece>"`, which takes its Done lines from the plan, then
`lifecycle design` again. High risk carries over to the next piece, and each high-risk piece needs its own yes.
Finish one before you start another. The script notices when a task isn't one of the pieces, ticks several, or adds code that belongs to another one, and it
isn't ready until you split it or say why with `lifecycle whole "<why>"`. "It was quicker" isn't a reason: nobody can review or undo seven pieces at once.

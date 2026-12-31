---
name: design-screens
description: >
  Decide what to draw or write down before building, then make it: a mockup to open in the browser, a diagram, docs, or none. Also restyles a screen, removes the AI-made look and makes product pictures. Use for "mock this up", "design this screen", "make it bolder", "it looks AI-generated", UI and UX design, or a landing page. Not needed if the ai-agent-lifecycle skill is installed: it has this step.
license: MIT
---

# What to draw or write down

Make something only if a person will use it to decide, build or run this change. A picture nobody needed is one
more thing to go out of date. For each kind, answer the question. If the answer is no, skip it and say why.

| Kind | Make it when | Skip it when |
|---|---|---|
| Mockup | Someone will see a new screen, or a layout or flow they know will change | There is no screen: a command-line tool, library, service or script. Or a small fix inside a layout that stays the same |
| Product picture or demo | A landing page, store listing or README has to show what this does | A real screenshot already explains it |
| Diagram | Three or more parts talk to each other, data changes state, or the order of events matters and is hard to follow in words | One file or one straight path. A sentence explains it |
| Docs | Someone outside this change has to do something differently: a new command, setting, API, setup step or data format | Nothing changes for the people who use or run it |

A Python console app: no mockup. It may need docs, because its commands are what people see. An app with a new
settings screen: a mockup, and a diagram only if saving those settings involves several parts. A bug fix: usually none.

**The user's word wins.** If they ask for one or say to leave one out, do that and don't change it back later.

**Mockup.** Read `references/screens.md` first. For a new kind of screen, look at how three to five good products do it: "Looking at other products" in
`references/tools.md`. One self-contained HTML file, or the project's own design tool. Use the project's real colours, type and
parts. If it has none yet, offer two or three directions. Show the normal state, plus empty and error if they differ. Show it to the user and wait for a yes before
building a new screen: changing a picture is cheaper than changing an app. Never present it as the working app.

**Product picture or demo.** Read `references/showcase.md`.

**"Bolder", "calmer", "it feels off".** Read `references/restyle.md`: one change to a screen that exists, not a new design.

**Diagram.** Mermaid inside a Markdown file, so it shows on GitHub and can be edited as text. One idea per diagram,
about nine boxes at most, or split it. Names match the code. Drop boxes that always travel together and lines the layout already shows. Make
one part stand out, not five. Read the code first and draw what is there.

**Docs.** More on this in `references/docs.md`. Change the page people already read before you add a new one. Say what it does, how to use it and one
example you ran. Write it after the code works, so it describes what was built.

Keep files where the project keeps such things, or in `docs/design/`. Tell the user about each one, made or skipped, with the reason:

```text
- Mockup: docs/design/settings.html, a new settings screen
- Diagram: skipped, one screen talking to one file
- Docs: skipped, nothing changes for people who run it
```

If the change ends up different from the drawing, update the drawing.

## This skill on its own

It's the Design step of [AI Agent Lifecycle](https://github.com/RyasChap/ai-agent-lifecycle), and it works alone. Something missing from an earlier step? Do the smallest version yourself, say so in a line and go on.
The steps are Validate, Scope, Design, Architect, Code, Inspect, Release and Monitor, if a guide names one.

- Open a guide in `references/` only when you need it.
- "The full skill's guide" means one that isn't here. Go on without it, and don't tell the user to install anything. They ask for the rest? `npx skills add RyasChap/ai-agent-lifecycle --skill ai-agent-lifecycle`
- Notes go in `.ai-agent-lifecycle/` in the project, so the other steps can read them. Make a file only when you need it. Somebody else's project, or a team's? Ask before you add any.
- `<this skill>` in a command means the folder this file is in.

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

**The user's word wins.** If they ask for one or say to leave one out, do that and record it with `--owner`.

**Mockup.** Read the full skill's `screens` guide first. For a new kind of screen, look at how three to five good products do it: "Looking at other products" in
the full skill's `tools` guide. One self-contained HTML file, or the project's own design tool. Use the project's real colours, type and
parts. If it has none yet, offer two or three directions. Show the normal state, plus empty and error if they differ. Show it to the user and wait for a yes before
building a new screen: changing a picture is cheaper than changing an app. Never present it as the working app.

**Product picture or demo.** Read the full skill's `showcase` guide.

**"Bolder", "calmer", "it feels off".** Read the full skill's `restyle` guide: one change to a screen that exists, not a new design.

**Diagram.** Mermaid inside a Markdown file, so it shows on GitHub and can be edited as text. One idea per diagram,
about nine boxes at most, or split it. Names match the code. Drop boxes that always travel together and lines the layout already shows. Make
one part stand out, not five. Read the code first and draw what is there.

**Docs.** More on this in the full skill's `docs` guide. Change the page people already read before you add a new one. Say what it does, how to use it and one
example you ran. Write it after the code works, so it describes what was built.

Keep files where the project keeps such things, or in `docs/design/`. Record each one:

    lifecycle design mockup --make docs/design/settings.html --why "new settings screen"
    lifecycle design diagram --skip "one screen talking to one file"
    lifecycle design rest --skip "nothing changes for people who run it"

If the change ends up different from the drawing, update the drawing.

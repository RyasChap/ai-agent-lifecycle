# How to run and check this project

Every session loses time finding out how to start the app, sign in and see whether it works. Write it down once, in `.ai-agent-lifecycle/driving.md`, and prove that it's right. Worth it for
anything with a screen, a server or a command that takes more than one step to start.

**Find it out yourself** from the readme, the scripts and the checks that already run. Ask only for what you can't see, such as a test account.

    # Running <project>
    ## Start
    <the exact command, from an empty copy, with the test data it needs>
    Ready when: <a line in the log, or a page that shows real content>
    ## Is it the right one?
    <one check that changes nothing: the version, the address, signed in as whom>
    ## Do the main things
    | Feature | Steps, by the names people see | It worked when |
    ## Look at
    <where the logs, screenshots and saved data are>
    ## Stop and clean up
    <only what this started, by its process id>
    ## Watch out for
    <what goes wrong, and what isn't covered>

- **"Ready" means usable.** A port that answers can still have an empty database behind it.
- **Do it the way a person does.** Click the button. Don't call the function behind it, or set the value by hand.
- **Look at both ends:** what the screen says, and what was really saved, sent or written.
- **A dry run isn't always dry.** Watch what it touches before you trust the name.
- **Can two run side by side?** Say how, with other ports and folders, or say that they can't. The team needs to know.
- **Never the live product,** and no keys or passwords in the file. Say where they come from.

**Prove it before you save it.** From an empty copy, follow it word for word: start, check, do one feature, stop. Fix each step that wasn't quite true. Nobody has run it? Then it's a draft, so
say that at the top.

Add its path to `AGENTS.md` or `CLAUDE.md`. When a step turns out to be wrong, fix the file in the same change.

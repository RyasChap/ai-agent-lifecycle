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

- **A command beats a pair of eyes.** Give each main thing a command that does it and prints something that's only there when it worked. Nothing like that yet? Write a small script, and keep it in the
  project: every later check is then free, and never depends on an agent's word.
- **"Ready" means usable.** A port that answers can still have an empty database behind it.
- **Do it the way a person does.** Click the button. Don't call the function behind it, or set the value by hand.
- **Look at both ends:** what the screen says, and what was really saved, sent or written.
- **A dry run isn't always dry.** Watch what it touches before you trust the name.
- **Can two run side by side?** Say how, with other ports and folders, or say that they can't. The team needs to know.
- **Never the live product,** and no keys or passwords in the file. Say where they come from.

**Prove it before you save it.** From an empty copy, follow it word for word: start, check, do one feature, stop. Fix each step that wasn't quite true. Nobody has run it? Then it's a draft, so
say that at the top.

Add its path to `AGENTS.md` or `CLAUDE.md`.

## Use it to prove a change

Once this file is there, a change that isn't small can't be ready until every "done" point has been shown working on that exact version:

    lifecycle tried "add two to the list" --run "node tools/drive.mjs add 2" --expect "2 items" --done 1
    lifecycle tried "the empty list looks right" --saw "a picture and an Add button" --proof shots/empty.png --done 2

- `--run` is the strong one: the script runs it and keeps what came out. `--saw` is somebody's word, so add `--proof`. The script keeps it outside the project, where cleaning up can't take it along.
- **After a fix:** `lifecycle tried --again` runs every command again on the new version, and names what has to be looked at again. Reviewers get the list, so they don't repeat it.
- **Show the action and what it led to,** and then look from a second side: reload, open the list, read the saved row. "Saved" on the screen isn't proof that it was.
- **Go in by every door** the feature has: the button, the shortcut, the command. One that works says nothing about the others.
- **Something failed?** First ask whether you looked at it wrong: the old build, the wrong port, data left over from before. Then the product. Never make the steps easier to get them to pass.
- **Can't reach something?** Say what you tried and what's missing. Don't call it checked because another way in worked.

The steps for one feature can sit with that feature, as a `Try:` line on the map. Then `lifecycle map <feature>` and every reviewer shows them: `references/map.md`.

## Keep it true

Wrong steps are worse than none, because agents believe them. A step turns out wrong? Fix it in the same change. Every few weeks, or when they ask, go through all of it:
1. Read the code behind each feature, and compare. Look at what changed lately for a screen or a command that isn't here.
2. Start it once, and do every feature in that one run.
3. Sort what you found. The steps are out of date: fix them. **The product is broken: tell the user,** and leave the steps alone.

Say how it ended: all true, corrected, or blocked and by what.

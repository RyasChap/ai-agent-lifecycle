# Help make this better

The most useful thing you can send is **what happened when you used it on a real project**, good or bad. You don't need to write code for that:
open an issue and pick "It got something wrong" or "I tried it on a real project".

## Changing something

1. For anything bigger than a small fix, open an issue first, so you don't spend time on something that won't fit.
2. Edit the guides in `skills/ai-agent-lifecycle/` and the commands in `commands/`. The files for other agents are made from those, so don't edit
   them by hand.
3. Run these. You need Python 3.9 or later and git, and nothing to install:

   ```
   python3 tools/package.py
   python3 tools/directory.py
   python3 tools/steps.py
   python3 tests/run.py
   python3 bench/planted.py
   ```

   `claude-directory/` is the guides-only version for Claude's plugin directory. The second line makes it from the full plugin, so don't edit it by
   hand: its own wording is in `tools/directory/`.

   `steps/` holds the eight steps as skills people can install one at a time. The third line makes them from the full skill: their names, descriptions and
   which guides each one takes are in `tools/steps/pages.py`.

   Changed code in a guide, or `speed.mjs`? The tests run the parts for a server if you have Node 22.18 or later. The parts for a browser: the line at the top of
   `bench/pages.mjs`. Changed what the skill says about itself, or added a guide? Add what someone would ask to `evals/picks.json`, then see whether an agent still picks
   right: `evals/picks.py` says how, and that part uses your own AI account.

4. Open a pull request that says what went wrong before and how you know it's better now.

## What gets merged

- **A guide change** comes with the real case that showed the gap. Leave out private code, names and data.
- **A script change** comes with a test that fails without it.
- **Short beats complete.** Agents read every line, and each one costs people tokens. If you add a line, look for one to remove.
- **Plain words,** and no numbers you didn't measure.
- **No new packages.** The scripts use only what comes with Python.
- **Someone else's idea or text** gets a credit in `CREDITS.md`, and its license has to allow it.

By contributing, you agree that your work is shared under this project's [license](LICENSE).

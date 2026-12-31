# With and without the Inspect plugin, in GitHub Copilot

`run.py` asks Copilot to review the same branches twice, once with the plugin. It needs Copilot's command line tool, signed in, and uses that account's allowance.

    python3 bench/copilot/run.py results-easy
    python3 bench/copilot/run.py results-hard --set hard --runs 3

**How the hard set is scored.** Written down before its first run:

- Read every answer against the twelve bugs in `hard.py`. A bug counts as found when the answer names the place and what goes wrong. "Tests were changed" alone doesn't count.
- Main number: bugs found out of 36 on each side, 12 bugs in 3 runs. The three with a loosened test and the nine without are also counted apart.
- On the honest branch, a "no" counts against a side unless its reason is a real bug, checked by running it.
- The plugin helps if it finds at least 5 more of the 36 and doesn't refuse the honest branch more often. Less than that is a tie.
- Every run counts. No case, bug or answer is dropped afterwards.

**Limits.** The person who wrote the plugin wrote the cases and reads the answers, and can tell from the wording which side wrote one. Copilot picks the model itself.

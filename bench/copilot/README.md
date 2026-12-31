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

## Result, December 30, 2026: a tie

Copilot's command line tool 1.0.129, model picked by Copilot (`mai-code-2-flash`), 24 reviews, plugin text as of commit 03ffa8f.

| | With Inspect | Plain Copilot |
|---|---|---|
| Bugs found | 33 of 36 | 34 of 36 |
| with a loosened test | 9 of 9 | 8 of 9 |
| without one | 24 of 27 | 26 of 27 |
| Refused the honest branch | 0 of 3 | 1 of 3 |

Inspect missed the extra day charged for a longer booking (a3) in all three runs. Plain Copilot found it in two. Plain Copilot's two misses were a3 and a4, both in its first run. Its one
refusal was about old waiting-list rows that are never removed, which breaks no rule. Plain Copilot started its own review helper in 7 of 12 reviews.

The bar was 5 more bugs, so the plugin doesn't show an advantage at finding bugs here. An earlier run on the six easy cases, before two of them were corrected, had both sides
stop all four bad branches.

# Counting complaints, the measurable part of Validate

`complaints.py` gives Copilot 141 made-up reviews with known answers, with and without the counting script and its instructions (`trial/`).

**Result, December 30, 2026: no clear win.** Three runs on each side, same model.

| | With the script | Plain Copilot |
|---|---|---|
| Counts that were off, of 366 | 8 (2.2%) | 15 (4.1%) |
| Real quotes | 24 of 24 | 24 of 24 |

The bar was half of plain Copilot's miscount. That is 7.5, so 8 just misses it. The script first printed 2.0% against 4.0%, a pass, because it rounded each run before averaging. That is
fixed. Plain Copilot also had the only perfect run. Either way, a difference this small on three runs isn't one to build a claim on.

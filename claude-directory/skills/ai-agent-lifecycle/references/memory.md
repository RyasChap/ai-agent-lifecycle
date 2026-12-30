# Memory: what was decided, and why

The map says what's there: `references/map.md`. This is about the why, and about not trying the same thing twice.

| Kind | Holds | Read it when |
|---|---|---|
| **Decisions** | What was chosen, why, who chose, and how to undo it | You're about to choose something, or change something that looks odd |
| **Feature map** | What each feature does, needs and must never break | Before any change |
| **History** | Commits, pull requests and what went wrong before | The notes don't say why |

## Ask before you guess

Search `.ai-agent-lifecycle/` for the words: it holds the decisions, the spec, the map and the research. Then the history: `git log -i --grep="streaming parser"` finds commits that
talk about it, and `git log -S "parseStream"` finds the ones that added or removed it.

- **Do it when there's a reason:** someone says "didn't we already...", a choice has been made before, a line of code looks wrong but deliberate, or a
  fix feels familiar. Not on every turn. Memory nobody asked for fills the chat with guesses.
- **Say where it came from:** "D-012, March 3" or "commit 4f2a1c", with the reason in its own words. If you're filling a gap, say so.
- **Newer wins, but read both.** A decision marked "Replaced by" tells you what was tried and why it was dropped. That's often the answer.
- **A note says what was true that day.** Before you act on it, check the code. If they disagree, tell the user.
- **Nothing found isn't proof.** Try the words the project uses, then say you couldn't find it. Never say it was never discussed.

## Write down what the next session can't work out

- A choice someone could ask about later goes in `decisions.md`, with the why: `references/tracking.md`. Include what you turned down.
- Changed your mind? Write a new decision. The old one stays, with a line that points to the new one. Never rewrite or delete it.
- Something you tried that didn't work: write it with the decision, so nobody tries it again.
- Leave out what the code already says, and anything secret. These files go into git.

# Memory: what was decided, and why

The map says what's there: `references/map.md`. This is about the why, and about not trying the same thing twice.

| Kind | Holds | Read it when |
|---|---|---|
| **Decisions** | What was chosen, why, who chose, and how to undo it | You're about to choose something, or change something that looks odd |
| **Feature map** | What each feature does, needs and must never break | Before any change |
| **Code map** | What's in a file, and who calls it | Before you search the code |
| **History** | Commits, pull requests and what went wrong before | The notes don't say why |
| **Old chats** | What was said, word for word. Needs Funes: `references/old-chats.md` | The reason was only ever talked about |

## Ask before you guess

`lifecycle recall "streaming parser"` looks through the decisions, the spec, the map, the research and the commits, and shows the ones that match
with where each came from.

- **Do it when there's a reason:** someone says "didn't we already...", a choice has been made before, a line of code looks wrong but deliberate, or a
  fix feels familiar. Not on every turn.
- **Say where it came from:** "D-012, March 3" or "commit 4f2a1c", with the reason in its own words. If you're filling a gap, say so.
- **Newer wins, but read both.** A decision marked "Replaced by" tells you what was tried and why it was dropped. That's often the answer.
- **A note says what was true that day.** Before you act on it, check the code. If they disagree, tell the user.
- **Nothing found isn't proof.** Try the words the project uses, then say you couldn't find it. Never say it was never discussed.

## Write down what the next session can't work out

- A choice someone could ask about later: `lifecycle decide`, with the why. Include what you turned down.
- Changed your mind? `lifecycle decide ... --replaces D-004`. The old one stays, with a line that points to the new one. Never rewrite or delete it.
- Something you tried that didn't work: `lifecycle tried`, so nobody tries it again.
- Leave out what the code already says, and anything secret. These files go into git.

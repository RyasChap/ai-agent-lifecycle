# The team

Several builders at once, each on its own piece of the plan, in its own folder. You are the lead: you hand out work, get it reviewed and line it up.
You don't write the pieces yourself. The user says yes to the plan at the start, and merges at the end.

**Use it when** the plan has at least two pieces that don't touch each other. One piece, or pieces that build on each other? `references/loop.md` is
cheaper and just as fast.

**Before you start**
- A spec they said yes to, a feature map, and a plan where each piece has a story, points and its features: `references/stories.md`. A feature that doesn't exist yet goes on the map as `planned`, with
  the files it will have.
- **Do two pieces touch each other?** Compare their features on the map: the same code, the same data under Owns or Uses, or one that Needs the other. Any of those? Then one waits. This is only as true as the map, so
  check it against the code.
- Shared groundwork first. If two pieces need the same new table, screen or helper, that's its own piece, built and merged before the team starts.
- Everything committed on the main branch. A builder only gets what's committed.
- Tell the user what will be built at the same time, and that each builder and reviewer uses their plan or credits like a session of its own. Wait for a yes. Two or three builders is a good start.

**Give each piece a branch and a folder next to the project:** `git worktree add -b team/<piece> ../<project>-team/<piece> main`. Write its `task.md` there, as `references/tracking.md` shows.

**Start one fresh agent per folder,** all at the same time. Give each one this:

```text
You build one piece: <title>. Work only in <folder>. Read SKILL.md in <skill folder>, then references/code.md and references/tracking.md, then .ai-agent-lifecycle/task.md in your folder.
Install what the project needs first: a new folder has no installed packages and no .env file. Let the system pick a free port, and use your own test data.
Other agents are building <the other titles> right now. If you have to change a file outside your features, keep it to the few lines you need and say so.
Build it, test it, do the four proofs in tracking.md and commit. Stop when it's ready for review, when you need the user, or when the same thing failed three times. Don't start
other agents, merge, push, tick the plan, approve anything or answer for the user. Report what you built, what you couldn't check, and any file you
changed outside your features.
```

**When one reports back,** look for yourself in its folder. Don't trust the report over what git and the check say.

| What you find | You |
|---|---|
| Unfinished, and its agent has ended | Start a new one in the same folder. The notes are there |
| Built and committed | Give it to a fresh reviewer: "What to give a reviewer" in `references/tracking.md`. Never the one that built it, and not you. Findings go back to the builder |
| It needs the user | Ask, and let the others carry on. Save up questions, and ask them together |
| Reviewed, and next in line | Bring in the main branch and run the full check again. A check from before the last merge doesn't count any more |
| All of that done | Show the user the report and how to try it. They merge |

**One merge at a time.** Two pieces that both work can still break each other. After a merge, pull the main branch, then bring the next one up to date and check it again.
Did two builders change the same file? Merge the smaller one first.
- **A conflict** is normal when both add a line to the same list, such as routes, a menu or `decisions.md`: keep both. When both changed the same line, send it back to its builder.
- **The second review is short:** only where the two pieces meet.

**Several ready at once?** Let them share one check. Never hold back a finished piece to wait for another.
1. Make one branch from main in a folder of its own: `git worktree add -b team/together ../<project>-team/together main`. Merge each ready branch into it.
2. Run the project's full check there, once. Each piece has passed its own reviews, so a fresh agent looks only at where they meet.
3. It passes? The user merges `team/together` instead of the separate branches. It fails? Find the piece that causes it, take that one out, and send it back to its builder.

**After a merge,** check that nothing in that folder is uncommitted, remove it with `git worktree remove`, tick the piece in the plan and give the free place to the next one.

**Keep the user posted** after each merge: "Updates" in `references/board.md`. It catches what everyone thought someone else was building.

**Slow down when** checked pieces are waiting for the user. More builders only make that queue longer. Finish what's open before you start more.
Past five, give the checking its own agents too, about one reviewer for every three builders, and show the user finished pieces in small groups. They still merge one at a time.

**No way to start other agents?** The user can open a session in each folder and paste the prompt.

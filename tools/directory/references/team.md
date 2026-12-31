# Several pieces at once

Several sessions at once, each on its own piece of the plan, in its own folder. The user opens them. You get the pieces ready, say what to paste where, and line the results up.
The user says yes to the plan at the start, and merges at the end.

**Use it when** the plan has at least two pieces that don't touch each other. One piece, or pieces that build on each other? `references/loop.md` is
cheaper and just as fast.

**Before you start**
- A spec they said yes to, a feature map, and a plan where each piece has a story, points and its features: `references/stories.md`. A feature that doesn't exist yet goes on the map as `planned`, with
  the files it will have.
- **Do two pieces touch each other?** Compare their features on the map: the same code, the same data under Owns or Uses, or one that Needs the other. Any of those? Then one waits. This is only as true as the map, so
  check it against the code.
- Shared groundwork first. If two pieces need the same new table, screen or helper, that's its own piece, built and merged before the rest starts.
- Everything committed on the main branch. A new folder only gets what's committed.
- Tell the user what can be built at the same time, and that each session uses their plan or credits. Wait for a yes. Two or three is a good start.

**Give each piece a branch and a folder next to the project:** Use a git worktree that starts from the main branch. Write its `task.md` there, as `references/tracking.md` shows.

**Then hand it to the user:** which folder to open for each piece, and this text to start with, filled in:

> Build one piece: <title>. Work only in this folder, with AI Agent Lifecycle. Start with the open task in .ai-agent-lifecycle/task.md.
> A new folder has only what's in git, so get the project running first. Let the system pick a free port, and use your own test data.
> Also being built right now: <the other titles>. If you have to change a file outside your features, keep it to the few lines you need and say so.
> Build it, test it, do the four proofs and commit. Stop when it's ready for review, when you need me, or when the same thing failed three times. Don't
> merge, push, tick the plan or approve anything. Report what you built, what you couldn't check, and any file you changed outside your features.

**When the user says one is finished,** look for yourself in its folder. Don't trust a report over what git and the check say.

| What you find | You |
|---|---|
| Unfinished, and its session has ended | Say so. The user can open a new one in the same folder. The notes are there |
| Built and committed | Review it: you didn't build it. "Who looks at it" in `references/tracking.md`. Give the user the findings to paste back |
| It has a question | Help the user answer it. The others carry on |
| Reviewed, and next in line | Bring in the main branch and run the full check again. A check from before the last merge doesn't count any more |
| All of that done | Show the user the report and how to try it. They merge |

**One merge at a time.** Two pieces that both work can still break each other. After a merge, pull the main branch, then bring the next one up to date and check it again.
Did two pieces change the same file? Merge the smaller one first.
- **A conflict** is normal when both add a line to the same list, such as routes, a menu or `decisions.md`: keep both. When both changed the same line, read both stories before you choose.
- **The second review is short:** only where the two pieces meet.

**Several ready at once?** Let them share one check. Never hold back a finished piece to wait for another.
1. Make one branch from main in a folder of its own. Merge each ready branch into it.
2. Run the project's full check there, once. Each piece has been reviewed, so look only at where they meet.
3. It passes? The user merges `team/together` instead of the separate branches. It fails? Find the piece that causes it, and take that one out until it's fixed.

**After a merge,** check that nothing in that folder is uncommitted, remove the worktree, tick the piece in the plan and offer the next one.

**Keep the user posted** after each merge: "Updates" in `references/board.md`. It catches what everyone thought someone else was building.

**Slow down when** checked pieces are waiting for the user. More sessions only make that queue longer. Finish what's open before you start more.

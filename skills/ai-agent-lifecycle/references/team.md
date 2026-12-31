# The team

Several builders at once, each on its own piece of the plan, in its own folder. You are the lead: you hand out work, get it reviewed and line it up.
You don't write the pieces yourself. The user says yes to the plan at the start, and merges at the end. Several people, not several agents? `references/sharing.md`.

**Use it when** the plan has at least two pieces that don't touch each other. One piece, or pieces that build on each other? `references/loop.md` is
cheaper and just as fast.

**Before you start**
- A spec they said yes to, a feature map, and a plan where each piece has a story, points and its features: `references/stories.md`. A feature that doesn't exist yet goes on the map as `planned`, with
  the files it will have.

      - [ ] Export the list as a file (2 points) [export]
        Story: As someone with a finished list, I want it as a file, so that I can use it in a spreadsheet.
        Done: the file opens in a spreadsheet
        Build: a new route in src/export.js that uses store.all()

- Shared groundwork first. If two pieces need the same new table, screen or helper, that's its own piece, built and merged before the team starts.
- Everything committed on the main branch. A builder only gets what's committed.
- Tell the user what will be built at the same time, and that each builder and reviewer uses their plan or credits like a session of its own. Then:

      lifecycle team --start --go "<their words>"

  It picks up to three pieces, and gives each one a branch, a folder next to the project and an open task. It also says how many this computer could
  run. `--builders 10` for more, with no upper limit, when three things hold: the plan has that many pieces that don't touch each other, the computer or the
  cloud can carry them, and the user knows it uses their plan or credits that much faster.

**Start one fresh agent per folder,** all at the same time. Give each one this:

    You build one piece: <title>. Work only in <folder>. Read SKILL.md in <skill folder> and references/code.md, then run `lifecycle next` there.
    Install what the project needs first: a new folder has no installed packages and no .env file. Let the system pick a free port, and use your own test data.
    Other agents are building <the other titles> right now. If you have to change a file outside your features, keep it to the few lines you need and say so.
    Go round with `lifecycle loop --start`, then `lifecycle loop` after each round. Stop when it says STOP or DONE. Don't start
    other agents, merge, push, tick the plan, approve anything or answer for the user. Report what you built, what you couldn't check, and any file you
    changed outside your features.

**While they work,** run `lifecycle team` in the main folder whenever one reports back. Don't trust a report over what it says.

| It says | You |
|---|---|
| BUILDING | Leave it alone. If its agent has ended, start a new one in the same folder |
| NEEDS A REVIEW | Run the `lifecycle brief` it names, in its folder, and give that to a fresh agent. Never the one that built it, and not you. Findings go back to the builder |
| NEEDS THE USER | Ask, and let the others carry on. Save up questions, and ask them together |
| NEXT IN LINE | Do what it says, in its folder. A check from before the last merge doesn't count any more |
| READY TO MERGE | Show the user the report from `lifecycle ready` and how to try it. They merge |

**One merge at a time.** Two pieces that both work can still break each other. After a merge, pull the main branch, then bring the next one up to date and check it again.
If it says two builders changed the same file, merge the smaller one first.
- **A conflict** is normal when both add a line to the same list, such as routes, a menu or `decisions.md`: keep both. When both changed the same line, send it back to its builder.
- **The re-check is short.** `lifecycle sync` keeps what still counts, and `lifecycle brief reviewer` asks only about where the two pieces meet.

**Several ready at once?** Let them share one check. Never hold back a finished piece to wait for another.
1. Make one branch from main in a folder of its own: `git worktree add -b team/together ../<project>-team/together main`. Merge each ready branch into it.
2. Run the project's full check there, once. Each piece has passed its own reviews, so a fresh agent looks only at where they meet.
3. It passes? The user merges `team/together` instead of the separate branches. It fails? Find the piece that causes it, take that one out, and send it back to its builder.

**After a merge,** `lifecycle team --clean` clears that folder away, and `lifecycle team --start` fills the free place. `lifecycle board` moves the card to Done.

**Keep the user posted.** `lifecycle update` after each merge, or on a timer: `references/board.md`. It catches what everyone thought someone else was building.

**Slow down when** checked pieces are waiting for the user. More builders only make that queue longer. Finish what's open before you start more.
Past five, give the checking its own agents too, about one reviewer for every three builders, and show the user finished pieces in small groups. They still merge one at a time.

**No way to start other agents?** The user can open a session in each folder and paste the prompt. The script doesn't care who does the building.

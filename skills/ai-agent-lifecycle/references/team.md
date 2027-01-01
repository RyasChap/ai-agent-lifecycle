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
- **Read each piece once as its builder would.** Does it lean on a name, an address, a key or a rule that isn't written down? Get it now. A builder that stops to ask costs a whole session.
- Everything committed on the main branch. A builder only gets what's committed.
- Tell the user what will be built at the same time, and that each builder and reviewer uses their plan or credits like a session of its own. Then:

      lifecycle team --start --go "<their words>"

  It picks up to three pieces, and gives each one a branch, a folder next to the project and an open task. It also says how many this computer could
  run. `--builders 10` for more, with no upper limit, when three things hold: the plan has that many pieces that don't touch each other, the computer or the
  cloud can carry them, and the user knows it uses their plan or credits that much faster.

**Start one fresh agent per folder,** all at the same time. Give each one this:

    You build one piece: <title>. Work only in <folder>. Read SKILL.md in <skill folder> and references/code.md, then run `lifecycle next` there.
    Install what the project needs first: a new folder has no installed packages and no .env file. Commit your work here, but nothing the install made. Pick a free port, and use your own test data.
    Other agents are building <the other titles> right now. If you have to change a file outside your features, keep it to the few lines you need and say so.
    Go round with `lifecycle loop --start`, then `lifecycle loop` after each round. Stop when it says STOP or DONE. Can't go on, and the spec, the map and
    `lifecycle recall` don't say? `lifecycle blocked "<what stops you>" --tried "<what you did>"`, and stop: the lead answers. Don't guess, and don't wait. Don't start
    other agents, merge, push, tick the plan, approve anything or answer for the user. Report what you built, what you couldn't check, and any file you
    changed outside your features.

**While they work, let the script watch.** Run this in the main folder, in the background:

    lifecycle team --watch

It looks every half minute without you, and comes back when a piece needs you, or after 50 minutes. Until then, do nothing: no looking, no "how is it going?". Each of those makes you read your whole conversation
again, and makes the builder read theirs. Can't run things in the background? `--minutes 9`, and run it again. When one reports back, `lifecycle team` says where it really stands. Don't
trust a report over what it says.

| It says | You |
|---|---|
| BUILDING | Leave it alone. If its agent has ended, start a new one in the same folder |
| BLOCKED | Get it going: "Unblocking", below |
| QUIET | No file, commit or command for 20 minutes. Look once whether its agent is still going. Ended? Start a new one in the same folder. Still thinking? Leave it |
| NEEDS A REVIEW | Run the `lifecycle brief` it names, in its folder, and give that to a fresh agent. Never the one that built it, and not you. Findings go back to the builder |
| NEEDS THE USER | Ask, and let the others carry on. Save up questions, and ask them together |
| NEXT IN LINE | Do what it says, in its folder. A check from before the last merge doesn't count any more |
| READY TO MERGE | Show the user the report from `lifecycle ready` and how to try it. They merge |

## Unblocking

You're the manager. Most blocks need a fact, not a person, and the builder's own conversation is the dearest place to look for it. Take the first of these that fits:

1. **It's written down.** `lifecycle recall "<words>"`, the spec, the map. Pass on the answer and where it's from.
2. **Something is missing on the machine:** a package, a port, a setting, test data. Put it there. A password or a key? The user does that, outside the chat.
3. **Another piece is in the way.** Say who goes first, or take the shared part out as its own piece and merge it before both.
4. **The same failure three times.** The idea is wrong, not the typing. Read the error, the test and what it tried, name the cause, and give one different way in. Don't send "try again".
5. **It's a choice you may make:** decide, `lifecycle decide`, and pass it on. What's on the `ask_owner` list goes to the user, and the other builders carry on.

Then write it down in one or two lines:

    lifecycle team --answer "<piece>" "<what to do, and why>"

- **Blocked a few minutes ago?** Tell the same agent to run `lifecycle loop --start`. **Longer, or its conversation is long?** Start a new agent in that folder. It finds the code, the goal and your answer there, and it's
  cheaper than making the old one read everything again.
- **One answer for each block.** Stuck again on the same piece? The script says so. Ask the user, split it or set it aside.
- **Two builders stuck on the same thing?** Fix it on the main branch, once.

**Keep yourself short.** You're woken many times, and every time you read all of it. Don't open the code or long logs: a fresh agent does, and gives you three lines. Everything that matters is on disk, so when your own
conversation gets long, start a new one and run `lifecycle team`. On an API key, a cache that lasts an hour (`promptCacheTtl` in Claude Code) usually pays for a lead: it waits longer than 5 minutes. That's the user's
setting to change.

## Merging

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

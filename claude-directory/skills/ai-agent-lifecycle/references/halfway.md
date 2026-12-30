# When it goes wrong halfway

For code that saves, syncs, moves, deletes, sends, or takes a number or a file from a person. Go through what fits, both when you write it and when you
check it. For each one: what is the person left with, and what are they told?

**Saving and moving**
- **The disk is full.** The old file must survive. Write a new one beside it, then swap them in one step.
- **The fallback.** What runs when the safe way fails? A fallback that writes straight over the original can empty it first. Use one only for the
  failure it was made for, such as no permission in that folder, never for every error.
- **No permission,** a read-only place, a folder that's gone, or a drive that's pulled out.
- **It's closed, killed or loses power partway.** Nothing half-written under a real name, and leftovers cleared up at the next start.
- **The file changed** since it was opened, or two windows save the same one.
- **Undo.** If the backup couldn't be made, stop before changing the original. Put back what was really there when it was deleted, not this screen's
  older copy, and only once if it's pressed twice. Two deletes in a row need two undos.
- **Clearing the box after sending.** Clear only what was sent. They may have typed more since.
- **Drafts.** Can a restored one be cleared for good? What if two tabs each have one?

**Sending**
- **The connection drops** after the other side did the work but before it answered. Trying again must not charge, send or create twice.
- **Step two of three fails.** Is step one undone, or finished later?
- **It's slow.** There's a time limit, and a second press does nothing.

**The same thing open twice**
- **Two tabs or windows.** Change one, then the other. If each keeps its own copy and saves all of it, the second save wipes out the first.
- **Two devices, one account.** With both open, change something different on each. Merge item by item, or ask. "The newest copy wins" for a whole list
  loses what the other one added. The same goes for counts: two here and three there is five.
- **Someone else signs in on this device.** After signing out, what is left, and does the next account pick it up? Work done before signing in may move
  into an account. Another account's work never may.
- **The browser's storage is full or blocked.** If the save fails, say so. Keeping it only in memory looks saved until the page is reloaded.

**What people type and open**
- **Numbers:** empty, zero, negative, a tiny fraction, twenty digits. Turning a huge number into a whole one crashes in some languages and goes
  quietly wrong in others. A small typo shouldn't start a million of anything.
- **Files:** empty, cut off, huge, or the wrong kind under a right name. Part of it can't be read? Say so. Never leave out a page or a row silently.

- **Limits nobody mentions.** A box that cuts off a long paste, or a list that stops at 100. Say it, and keep what they gave you.
- **A quick second press** lands on whatever moved under the finger. After a delete, keep that spot still for a moment.

**Stopping and telling**
- **Stop works** during anything longer than a moment, and leaves things as they were.
- **The message names the real cause** and something the person can do. "Check your folder settings" is wrong when the disk is full.

**Try it, don't imagine it.** A small disk image or a size limit for a full disk, a read-only folder, a file cut in half, the app stopped partway, the network off. Never
fill the user's own disk or use their real files. Turn what you find into a test.

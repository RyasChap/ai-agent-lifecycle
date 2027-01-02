# Updates

`lifecycle update` says what's new since the last one, what's waiting for the user, what's stuck, and what was **promised or called done, but isn't
there**: a line of the spec with no piece, a card in Done that nobody merged, a ticked piece with no proof or no code behind it, a planned feature nobody planned the work for.
It needs numbers to do that: `S1:` in front of each line under In, and `(S1)` in the pieces for it.

- **Offer it when the work takes more than a sitting,** and ask how often. Every half hour suits a team or a loop. Once a day suits everything else.
- **Tell them** what's new, what isn't there, and what you need, in that order. Nothing new? One line. Never call something done that the script doesn't.
- **What isn't there comes first in the work too.** Add the missing piece to the plan, or ask whether to take the line out of the spec. That's their call.
- **The script knows what was built, not whether it's right.** When a line of the spec is finished, and once more at the end, open the real thing and do what the
  line says. Then say which lines you tried, what you saw, and which you couldn't try. Not what the spec says? It goes back in the plan.
- **On the board too,** so it reaches their phone: `lifecycle update --post`. Ask first, because anyone who can see the board can read it. Then once:
  `lifecycle update --post --go "<their words>"`. It posts only when something changed.

**On a timer, in Claude Code,** for as long as the session is open:

    /loop 30m /lifecycle:update

With the terminal closed, a Desktop scheduled task can do it on the user's computer. A cloud one starts from a fresh copy, so it only knows what's been pushed. Other
agents: run it after each piece. An update reads and reports. It never builds, merges or answers for the user.

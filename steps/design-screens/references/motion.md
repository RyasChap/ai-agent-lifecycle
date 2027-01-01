# Movement

Movement has a job, or it goes: it answers a tap, shows where something went, or marks the one moment that matters. Name the job first.

**How much?** In an app people use all day, almost none: quick answers to what they did. On a page that introduces something, one
well-made moment beats ten sections sliding in. Never make anyone wait for an animation to read or to act.

| What happens | How long |
|---|---|
| A button, switch or hover answers | 100 to 150 ms |
| A menu, message or small change | 150 to 250 ms |
| A panel, page or layout moves | 250 to 400 ms |
| The one big moment | up to 800 ms |

- **Start fast and settle.** `cubic-bezier(.2, .8, .2, 1)` for things arriving. Leaving takes about two thirds as long. Bounce only suits
  something playful, or something a finger threw.
- **Things move, they don't swap.** A card that opens grows from where it was. A new row pushes the others down. A total rolls to its new
  value. Something that appears from nowhere needs a reason.
- **It can be interrupted.** Close a menu halfway open and it turns round from there. Test by clicking fast.
- **Keep it smooth.** Move and fade with `transform` and `opacity`. Animating width, height, top or a big blur makes phones stutter. Use what the
  browser has before you add a library.
- **On hover, move something inside,** not the thing itself, or it slides out from under the pointer and flickers.
- **Repeating movement** stops when it's off screen or the tab is hidden. Several things pulsing together look broken, so spread them out.
  Anything that runs longer than five seconds beside text needs a way to pause.
- **Reduced motion:** keep the result and drop the travel. The page has to make sense with nothing moving at all.

**Check it** by filming it, or taking a screenshot every 50 to 100 ms, and looking at each one. Jumps, flashes, text that stretches and
things that overlap for a moment show up there and not in a single screenshot. Then watch it five times in a row. If you're tired of
it, so is everyone else. Making a video? `references/launch-video.md`.

# Changing a look someone already has

For "make it bolder", "calm it down", "it feels off". Read `references/screens.md` too, if you haven't.

**Change the one thing they asked about and keep the rest.** The words, the features, the brand and every other screen stay as they are.
Take a screenshot first, so you can both see what changed. "Start over" is a different request: go back to "Choose the look" in `references/screens.md`.

## Find out why first

Look at the screen before you touch it, and say in one sentence what causes the feeling. "The heading and the prices are nearly the same
size, so nothing leads." If you can't name a cause, you'd be guessing. If the words could mean two things, show both.

| They say | Usual cause | What to change | Don't |
|---|---|---|---|
| Bolder, it's boring | Everything has the same weight | Make one thing far bigger, heavier or closer. Quiet what's around it | Add glow, gradients or more things |
| Calmer, it's too much | Several things compete | Fewer colours, lighter weights, lines in place of boxes, one strong button | Fade the text until it's hard to read |
| Simpler | It answers questions nobody asked yet | Remove, then combine, then tuck away. Leave one main action | Hide something people need often |
| Easier to read | Small, pale or wide text, or sizes too alike | Body text of 16 or more, lines under 75 characters, sizes clearly apart | Make everything bigger |
| More colour | Grey by default | One colour from the subject, given a large area or a real job | Sprinkle an accent on every icon |
| Bring it to life | Nothing answers when you touch it | Movement that shows a result: `references/motion.md` | Fade in every section |
| Warmer, more personality | It could belong to any company | Real words, a detail from the subject, one small surprise in a quiet moment | Jokes in an error or at checkout |
| Tidier, it feels off | Near misses: edges, gaps and sizes almost equal | Line edges up, use the same few gaps, close the distance between related things | Restyle it |
| Work on a phone | The wide version was squeezed | Decide again what comes first, stack it, and put the main action within reach | Shrink the text |
| Finished | The awkward states were skipped | Empty, loading, long names, errors, focus, dark mode | Add decoration |

## "It looks AI-made"

Don't hide the habits, replace them. List what gives it away and where, say in a sentence what the product's own character is, and get a yes. Then go
in this order, because each step makes the next one smaller:

1. **Words.** Cut labels above headings, lines that repeat the heading, notes about how the design works, and slogans that fit any company.
2. **Space.** One set of gaps. Take away boxes that only decorate.
3. **Colour.** Mostly quiet, with one or two places that carry the brand. Out go the glow and the gradient nobody chose.
4. **Type and icons.** One clear step between sizes. No emoji as icons, and no icon in a tinted square beside every line.
5. **The picture.** The product itself, or a real photo or object from its world. Not a glossy blob.
6. **One detail only this product would have,** then movement last.

`scripts/looks.mjs` finds some of these for you. If the screen is already good, say so and offer two or three small changes.

## Letters and space, when that's the cause

- Two typefaces at most, and one is often enough. Neighbouring sizes differ by at least a fifth, or they look like a mistake.
- Large headings sit tighter, with line height near 1.05. Body text needs about 1.5. Numbers in a column use figures of equal width.
- The gap inside a group is clearly smaller than the gap between groups. The same gap everywhere says nothing belongs together.
- A box is for something that can be picked up, opened or compared. Otherwise use space or a line. Never a box in a box in a box.
- No heading ends with one word alone on its line.

## Finish

1. Put before and after side by side, narrow and wide. Is the change plain without being told? If not, you did half of it. Go further with
   the one move, not with a second one.
2. Check that everything they didn't mention is the same, and that contrast still passes.
3. Say what you changed and why in two lines. If they want it for good, update `docs/design/look.md`.

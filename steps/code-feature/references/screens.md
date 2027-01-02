# Anything on a screen

The user's own taste comes first: a look, font, colour or example they named beats everything here. If the project already has a
design system, a `DESIGN.md` or finished screens, match them and use their parts. A small fix changes only what was asked: skip to
**Build it**. Changing how
something finished feels, such as "bolder" or "calmer": the full skill's `restyle` guide.

**An app for iPhone, iPad, Mac or Android?** Read the full skill's `apps` guide too: Apple's Human Interface Guidelines and Google's rules, in short.

## Choose the look, once per product

1. **What is this screen for?** Ask of the screen, not the product.
   - *Get something done* (app, dashboard, settings): familiar layout and controls, calm, the task first. No sales banner.
   - *Decide* (landing page, pricing): what it is, who it's for and one clear next step before any scrolling. Show the real product.
   - *Understand* (docs, article): one comfortable column, clear headings, an easy way back.
2. **Start from the subject.** Who uses it, where, in what light, in what mood? What do its objects, places and materials look like?
   Take the colours, type and shapes from there. A night nurse's app and a bakery's shop shouldn't be cousins.
3. **Decide five things in writing:** four to six colours with a job each; one or two typefaces and their sizes; spacing and corners; how
   things are arranged; and the *one* thing people will remember. Everything else stays quiet.
4. **Test it for sameness.** Would you have picked this for any other product? Then change it. Looks that agents fall into:
   - cream paper, a serif headline and a terracotta accent; near-black with one neon accent; purple-to-blue gradients
   - equal rounded cards in threes, a soft shadow on everything, glass, glow, a coloured bar down one side of a box
   - tiny capital labels over headings, 01/02/03 on things that have no order, one word of a headline in colour or italics,
     monospace for a "technical" feel, emoji as icons
   Any of these is fine when the user asks for it or the subject calls for it. None is fine by default.
5. **Let the user choose.** For a new look, mock up the main screen in two or three directions that differ in more than colour. Say in a line
   what each is good at and which you'd pick. They may not know design words, so ask "calmer or bolder?", not "which type scale?"
6. **Write the choice down** in `docs/design/look.md`, or the project's `DESIGN.md`: the five things, and what to avoid. Later screens follow it.

## Build it

- Name colours, sizes and spaces once and reuse the names. Reuse a part before you make a new one. If the design is in Figma or a similar
  tool, use its real values, parts and images, not a guess from a picture.
- **One set of controls.** Buttons, fields, dropdowns, date and time pickers come from one place in the code and share a height, a corner, a text size and a focus ring. Not the browser's own, which differ on every device.
  No set yet? Pick a library before the first form: the full skill's `controls` guide.
- **Order.** One thing is clearly first. Related things sit close, others further apart. Lines of text stay under about 75 characters.
- **Words.** Real content, never lorem ipsum, invented numbers or made-up quotes. A button says what it does and keeps that name: "Publish",
  then "Published". An error says what happened and how to fix it. An empty screen says how to start.
- **Every state:** empty, loading, one item, too many, long words, error, no permission, offline.
- **Movement** shows what changed after someone acts, or marks one moment. Not every section sliding in. Respect reduced motion. More: the full skill's `motion` guide.
- **Everyone.** Works by keyboard, focus is visible, controls have names, touch targets are about 44 points, text contrast is 4.5:1 (3:1
  when large), and colour is never the only signal. The rest: `references/accessibility.md`.
- Fonts, icons and pictures are ones you're allowed to use. Note where they came from.

## Make it look shipped

What separates a screen people would pay for from a drawing of one:

- **Fill it like a normal day.** Eight real rows, not three. Prices, times and names that fit together. A chart has uneven, believable
  movement and labelled ends. If a number is a total, the parts add up to it.
- **Use real pictures.** A photo of food, a room or a product, never a coloured shape standing in for one. Use the owner's own, or ones whose
  license allows it, and keep the credit. For a place, use real map data such as OpenStreetMap, with its credit. A made-up map looks made up.
- **Controls stay their normal size.** On a phone most text is 13 to 17 points, buttons are 44 to 52 high and icons about 24. When something looks
  empty, it needs better content, not bigger buttons.
- **Room around every group.** Nothing touches or crowds. If a form looks squeezed, widen its column or take a field away before you make the
  text smaller.
- **One screen, one job, one main button.** The rest is quieter. Set the status bar, tab bar and safe areas the way the platform does.
- **Give each product its own hand.** Two apps by the same person shouldn't share a card, a corner and a shadow.
- **Backgrounds are sharp.** Draw a pattern or shader at the screen's real pixel size. Banding, blur by accident and stretched pictures look cheap.
- **Look at three finished products in the same field first,** and say what they do that yours doesn't. Learn the density, order and spacing.
  Never copy the design.

## Look at it

`npx -y -p playwright@1.66.1 node <this skill>/scripts/looks.mjs <address>` points out the habits in step 4, controls that don't match, and small layout faults. Give it every main screen at once. They're
hints: keep one the user asked for. It can't tell you whether the screen is good, so look too.

Run it and take screenshots at the sizes people use, narrow and wide, light and dark if supported. Then, in this order:

1. Glance for two seconds, or shrink it to a thumbnail. Is the first thing you notice the right one?
2. Do the main task. Where did you hesitate?
3. Find the weakest part and fix it. Take one decoration away. Look again, twice at most.
4. Compare with the mockup and with step 4 above. A passing test doesn't show overlap, clipping or sameness.

**Asked what you think of a screen?** Say what works, then up to five problems, worst first: what a person would run into, where, and the
change you'd make. Problems with the task come before taste. End with the one change to make first.

Before you change a screen that's already there, take its picture. Inspect shows the two side by side.

# Usable by everyone: which part, which keys

`references/accessibility.md` says what to check. This says how to build or repair the parts that go wrong most. Take the platform's own first. Draw your own only if it can't do the job, and then do all of the row.

## What each part owes people

| Part | Take this first | Drawn by hand? Then it needs |
|---|---|---|
| Something to press | `<button>`, or `<a href>` if it goes somewhere | Nothing makes a `<div>` worth it |
| Show and hide a part | `<details>` | A button with `aria-expanded`, and the part right after it |
| A window on top | `<dialog>` with `showModal()`: "A window on top" in `references/patterns.md` | Focus goes in, stays in and comes back. Escape closes it. The page behind is `inert` |
| A small box that opens | The `popover` attribute | Escape closes it, focus comes back, and it opens with a press, never only by pointing |
| A choice from a list | `<select>` | `listbox`: arrows, Home, End, and typing the first letters |
| Type to find a choice | `<input list>`, or a tested library | `combobox`: arrows move `aria-activedescendant` while focus stays in the field, Enter takes it, Escape closes. The number of results is announced |
| A menu of actions | A `popover` with buttons in it | `role="menu"` only for real app menus: arrows move, Tab leaves, Escape goes back. A list of links on a site isn't a `menu` |
| Tabs | Headings one after another, if there's room | See Tabs below |
| Tooltip | Put the words on the page | Shows on focus too, stays while the pointer is on it, Escape hides it. Never the only place for something they need |
| A message that comes up | A line on the page, near what caused it | See Messages below. It doesn't take the focus, and one with a button doesn't leave by itself |
| A table that sorts | `<table>` with `<th scope>`, a button in the heading | `aria-sort` on the sorted column only |
| Cards that move by dragging | "Move up" and "Move down" buttons as well | The new place is announced: "Milk, 2 of 5" |
| An endless list | A "Show more" button | Focus goes to the first new one, and people can still reach the footer |

One Tab stop for a whole group, and arrows inside it. Every button in a long toolbar being its own stop wears people out.

## The three that are drawn by hand most

**Tabs.** Each tab is a real button with the role `tab`, inside a `tablist`, and points to its panel. Each panel has the role `tabpanel`, can take the focus, and is named by its tab.
- Only the open tab can be reached with the Tab key. The left and right arrows move between tabs and go round at the ends, Home and End jump to the first and last. In a language written from right to left, the arrows swap.
- Moving to a tab opens it, marks it as selected, and hides the other panels. The page doesn't scroll along.

**Messages.** A screen reader only notices a change inside a region that was there before. A message that arrives together with its region is often never read.
- Put one empty region with the role `status` on the page when it starts, hidden from sight but not from screen readers.
- For a message: empty it, wait about 150 milliseconds, then fill it. So the same words twice are read twice, and typing fast gives one message, not ten.

**A new page without loading.** In an app that changes pages by itself, a screen reader says nothing and the focus is lost with the old page. After each change, not on the first load: set the page's title, make the main heading focusable from code
only, and move the focus there.

## Styles every page needs

- **A ring around whatever has the focus,** at least 3 pixels, drawn as an outline and not as a shadow: high contrast mode drops shadows.
- **Room above when the page scrolls to something,** as tall as a bar that stays on top, so it never covers the focus.
- **People who asked for less movement** get no animations, no moving scroll and no transitions.
- **In forced colours,** anything shown only by a background colour gets a border too.

## Forms

- `autocomplete` on everything about the person: `name`, `email`, `tel`, `street-address`, `one-time-code`, `current-password`, `new-password`. It saves typing for everyone, and it's a rule of its own.
- Say what's needed before the field, not after the mistake: "Date, such as 24 March". "Required" is a word, not only a star.
- A group of choices goes in a `<fieldset>` with its question as the `<legend>`. Without it, people hear "Yes" and don't know to what.
- Many mistakes? A short list on top that links to each field, and the focus goes there. One or two: "A form that saves" in `references/patterns.md`.
- A greyed-out Save button gives no reason, and Tab skips it. Leave it on and say what's missing.

## New in WCAG 2.2, and often missed

| Rule | In a sentence |
|---|---|
| 2.4.11 Focus not hidden | A bar or chat bubble never covers the whole of the place the keyboard is at |
| 2.5.7 Dragging | Everything dragged can be done with single presses too |
| 2.5.8 Size | 24 by 24 pixels, or that much room around it |
| 3.2.6 Help | If help is on several pages, it's in the same place on each |
| 3.3.7 No typing twice | What they already gave is filled in or can be picked, within the same task |
| 3.3.8 Signing in | No memory test or puzzle without another way, and pasting works |

## Phone and Mac apps

| Need | SwiftUI | Compose |
|---|---|---|
| A name for an icon | `.accessibilityLabel("Delete note")` | `contentDescription = "Delete note"` |
| Decoration | `Image(decorative:)` | `contentDescription = null` |
| A row read as one thing | `.accessibilityElement(children: .combine)` | `Modifier.semantics(mergeDescendants = true) {}` |
| A heading | `.accessibilityAddTraits(.isHeader)` | `Modifier.semantics { heading() }` |
| A swipe or long press | `.accessibilityAction(named: "Archive")` | `customActions` |
| Something changed | `AccessibilityNotification.Announcement("Saved").post()` | `liveRegion = LiveRegionMode.Polite` |
| Bigger text | Text styles such as `.body`, never a fixed size | Sizes in `sp` |
| Less movement | `@Environment(\.accessibilityReduceMotion)` | The system's animation scale, which Compose follows |

Try the largest text size in the system's settings: that's where rows get cut off.

## Which one first?

1. **Stops someone:** they can't finish the main task. A trap, a button without a name, a field nobody can label, no keyboard. Fix before release.
2. **Slows someone down a lot:** faint text, a lost focus, a silent error. Fix now if the part is used daily.
3. **Annoys:** a skipped heading level, a name read twice. Put it on the list.

The same fault in a shared part counts for every screen it's on, so fix it there and check two screens that use it. A tool's "serious" says how bad that kind of fault can be, not how bad this one is: decide by what the person can't do.

# Usable by everyone: which part, which keys, which code

`references/accessibility.md` says what to check. This says how to build or repair the parts that go wrong most. Take the platform's own first. Draw your own only if it can't do the job, and then do all of the row.

## What each part owes people

| Part | Take this first | Drawn by hand? Then it needs |
|---|---|---|
| Something to press | `<button>`, or `<a href>` if it goes somewhere | Nothing makes a `<div>` worth it |
| Show and hide a part | `<details>` | A button with `aria-expanded`, and the part right after it |
| A window on top | `<dialog>` with `showModal()`: `Dialog.tsx` in the full skill's `patterns` guide | Focus goes in, stays in and comes back. Escape closes it. The page behind is `inert` |
| A small box that opens | The `popover` attribute | Escape closes it, focus comes back, and it opens with a press, never only by pointing |
| A choice from a list | `<select>` | `listbox`: arrows, Home, End, and typing the first letters |
| Type to find a choice | `<input list>`, or a tested library | `combobox`: arrows move `aria-activedescendant` while focus stays in the field, Enter takes it, Escape closes. The number of results is announced |
| A menu of actions | A `popover` with buttons in it | `role="menu"` only for real app menus: arrows move, Tab leaves, Escape goes back. A list of links on a site isn't a `menu` |
| Tabs | Headings one after another, if there's room | `tabs.ts` below |
| Tooltip | Put the words on the page | Shows on focus too, stays while the pointer is on it, Escape hides it. Never the only place for something they need |
| A message that comes up | A line on the page, near what caused it | `announce.ts` below. It doesn't take the focus, and one with a button doesn't leave by itself |
| A table that sorts | `<table>` with `<th scope>`, a button in the heading | `aria-sort` on the sorted column only |
| Cards that move by dragging | "Move up" and "Move down" buttons as well | The new place is announced: "Milk, 2 of 5" |
| An endless list | A "Show more" button | Focus goes to the first new one, and people can still reach the footer |

One Tab stop for a whole group, and arrows inside it. Every button in a long toolbar being its own stop wears people out.

## Code

`tabs.ts`: the tabs are `<button role="tab" aria-controls="...">` inside `role="tablist"`, and each panel has `role="tabpanel"`, `tabindex="0"` and `aria-labelledby`.

```ts
// tabs.ts
export function tabs(list: HTMLElement): void {
  const all = [...list.querySelectorAll<HTMLElement>('[role=tab]')];
  const show = (tab: HTMLElement, focus = true) => {
    for (const t of all) {
      const on = t === tab;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1; // Tab reaches only the open one
      document.getElementById(t.getAttribute('aria-controls')!)!.hidden = !on;
    }
    if (focus) tab.focus();
  };
  list.addEventListener('click', (e) => {
    const tab = (e.target as Element).closest<HTMLElement>('[role=tab]');
    if (tab) show(tab);
  });
  list.addEventListener('keydown', (e) => {
    const at = all.indexOf(document.activeElement as HTMLElement);
    const next = getComputedStyle(list).direction === 'rtl' ? -1 : 1;
    const to = { ArrowRight: at + next, ArrowLeft: at - next, Home: 0, End: all.length - 1 }[e.key];
    if (at < 0 || to === undefined) return;
    e.preventDefault(); // or the page scrolls
    show(all.at(to % all.length)!);
  });
  show(all.find((t) => t.getAttribute('aria-selected') === 'true') ?? all[0]!, false);
}
```

`announce.ts`: a screen reader only notices a change inside a region that was there before. A message that arrives together with its region is often never read.

```ts
// announce.ts
let region: HTMLElement | undefined;
let wait: ReturnType<typeof setTimeout>;

/** Call it once without words when the page starts. Then: announce('3 results') */
export function announce(words = ''): void {
  if (!region?.isConnected) {
    region = document.createElement('div');
    region.setAttribute('role', 'status');
    region.style.cssText = 'position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap';
    document.body.append(region);
  }
  region.textContent = ''; // so the same words twice are read twice
  clearTimeout(wait);
  wait = setTimeout(() => { region!.textContent = words; }, 150); // and typing fast gives one message, not ten
}
```

`new-page.ts`: in an app that changes pages without loading, a screen reader says nothing and the focus is lost with the old page. Call this after each change, not on the first load.

```ts
// new-page.ts
export function arrived(title: string): void {
  document.title = title;
  const heading = document.querySelector<HTMLElement>('main h1');
  if (!heading) return;
  heading.tabIndex = -1; // can be focused by code, and isn't an extra stop for Tab
  heading.focus();
}
```

And styles that every page needs:

```css
:focus-visible { outline: 3px solid Highlight; outline-offset: 2px; }  /* outline, not box-shadow: high contrast mode drops shadows */
html { scroll-padding-block: 5rem; }                                   /* as tall as a bar that stays on top, so it never covers the focus */
@media (prefers-reduced-motion: reduce) { *, ::before, ::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; } }
@media (forced-colors: active) { .icon-only-state { border: 1px solid ButtonText; } }  /* anything shown only by a background colour */
```

## Forms

- `autocomplete` on everything about the person: `name`, `email`, `tel`, `street-address`, `one-time-code`, `current-password`, `new-password`. It saves typing for everyone, and it's a rule of its own.
- Say what's needed before the field, not after the mistake: "Date, such as 24 March". "Required" is a word, not only a star.
- A group of choices goes in a `<fieldset>` with its question as the `<legend>`. Without it, people hear "Yes" and don't know to what.
- Many mistakes? A short list on top that links to each field, and the focus goes there. One or two: `SaveForm.tsx` in the full skill's `patterns` guide.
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

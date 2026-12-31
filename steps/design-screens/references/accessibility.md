# Usable by everyone

For any screen people will really use. Someone who can't see it, can't use a mouse, can't hear it, gets lost easily or has one hand free should be able to finish the
main task. The usual target is WCAG 2.2, level AA. Many places also have laws about it: tell the user to check theirs, and don't promise that it complies.

## Build it in

- **Use the platform's own controls first.** A real button, link, field, list, switch or dialog already works with a keyboard and a screen reader. A drawn one has to
  copy all of that: focus, keys, name, role and state.
- **A name for everything you can press or fill in,** the same as the words on it. An icon alone needs one that says what it does: "Delete note", not "trash".
- **A label that stays.** Grey text inside a field disappears when someone types, so it isn't a label.
- **Headings and regions in order,** so people can jump around. One main heading, and no level skipped for looks.
- **Say what changed.** Something saved, failed, loaded or finished without a page change is announced, politely unless it's urgent. A countdown isn't announced every second.
- **Errors** say what's wrong and how to fix it, next to the field and tied to it. Focus goes to the first one. What they typed stays.
- **Never by colour, sound or position alone.** Add a word, a shape or an icon.
- **Pictures:** describe what they mean here. Decoration is marked as decoration. A chart has its numbers in words or a table. Video has captions.
- **Movement:** respect the reduced-motion setting. Anything that moves by itself for over five seconds can be paused. Nothing flashes more than three times a second.
- **Time:** if something runs out, say so first and let them have more.
- **Dragging and gestures** have a plain button that does the same.
- **Signing in** lets people paste and use a password manager, and doesn't rest on a puzzle.

Building tabs, a menu, a search with suggestions, messages or a form, or mending one? `references/accessibility-fixes.md` has the keys each part needs, and code to copy.

## Check it, in this order

1. **A tool, on every main screen,** with its windows, menus and errors open, in light and dark. In a browser, start the app and run the script beside this skill:

       npx -y -p playwright@1.66.1 -p @axe-core/playwright@4.14.1 node <this skill>/scripts/accessibility.mjs http://localhost:3000 http://localhost:3000/settings

   It opens every page in light and dark, wide and narrow, runs axe, and presses Tab to find places the keyboard reaches that nobody can see. If it can't check a page, it says so
   and never calls it clean. `--json` gives a report to keep. It fetches two outside packages, so say so first. Windows and menus have to be opened by a Playwright test with `@axe-core/playwright`. For Apple, Xcode's Accessibility Inspector and `performAccessibilityAudit()` in a UI test. For Android, Accessibility Scanner.
   It finds only part of the problems, so no errors doesn't mean it works.
2. **Only the keyboard.** Press Tab from the top and write down every stop, with whether it can be seen. Then do the main task from start to finish.
   - Is it always clear where you are, and is that spot never hidden behind a bar?
   - Does the order make sense, and can you always get out?
   - Does a window take the focus when it opens, keep it inside, close with Escape, and give it back to what opened it?
   - Is anything you can't see still reachable? A closed panel should be out of the way completely (`inert`, or not there at all). Tools often
     name only the first case, so count the stops yourself.
3. **Bigger.** 200% text, then 400% zoom or 320 pixels wide. Nothing cut off, on top of each other, or scrolling sideways.
4. **Contrast.** 4.5 to 1 for text, 3 to 1 for large text, icons, field borders and the focus ring. Check text over pictures at its worst spot. Don't round up.
5. **Size.** At least 24 by 24 pixels to press or enough space around it, and about 44 on a phone.
6. **A screen reader.** VoiceOver (Command F5 on a Mac), NVDA on Windows, TalkBack on Android. Close your eyes and do the main task. An agent can't listen: read the
   accessibility tree instead (`browser_snapshot` in Playwright MCP), say that's what you did, and ask the user to try the main task once.

7. **The person's own settings.** Windows' high contrast (Chrome's DevTools can show it: Rendering, forced colours), less movement, and larger text in the system. Does everything still show?

**What to listen for in step 6,** in this order: the title and headings alone tell what the page is. Each button and field says its name, what it is and its state ("Notify me, switch, on"). A mistake in the form is read out,
and what to do about it. A result that appears is announced once. After a window closes, you're back where you were.

## What agents get wrong

- Adding ARIA to fix the wrong element. Wrong ARIA is worse than none: `role="button"` doesn't make anything work with a keyboard.
- Putting `aria-hidden` on something that can still get focus, or hiding a panel only by moving or fading it.
- Taking the focus ring away because it looks untidy.
- Naming things twice, so it's read as "Close button button".
- Making the page pass the tool by hiding the element from it.

**Report** what someone can't do, who it stops, and where. Fix now: they can't finish the main task. How to sort the rest: "Which one first?" in `references/accessibility-fixes.md`. Turn the tool's check into a test, so it stays fixed.

# An app for iPhone, iPad, Mac or Android

Read this with `references/screens.md` when the screen belongs to an app, and before a store listing. Where the two guides
differ, the platform wins over a general rule, and the user's own choice wins over both.

The rules live with Apple and Google, and they change. This is the short version, checked in December 2026. **Open the page before you quote a rule,** and name it in your finding:
- Apple's [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines). Add `.md` to a page's address to get plain text, such as `.../human-interface-guidelines/app-icons.md`.
- Google's [Material Design](https://m3.material.io) and [core app quality](https://developer.android.com/docs/quality-guidelines/core-app-quality).

## The numbers

| | iPhone and iPad | Mac | Android |
|---|---|---|---|
| Something you press | 44 by 44 points | 28 by 28 | 48 by 48 dp |
| Body text | 17 points | 13 | Set in `sp`, so it follows the user's size |
| Smallest text | 11 points | 10 | |
| Contrast | 4.5:1, and 3:1 for large or bold text | The same | 4.5:1, and 3:1 for large text and graphics |

Work contrast out from the color values, not from a picture.

## Every platform

- **Use the system's own parts** for bars, lists, menus, sheets, switches and pickers. They bring dark mode, larger text, screen readers and the next redesign with them.
- **Text follows the user's size.** On a phone, try the largest setting: rows stack, and nothing is cut off.
- **Light and dark** both work, with system colors for text and backgrounds.
- **Layout follows the space, not the device.** Try the smallest, the largest, turned sideways, and split with another app.
- **Try before you sign in.** Don't ask for an account, a payment or a rating before people have seen what the app does.
- **Ask for a permission when its feature is first used.** Say why in plain words. If the answer is no, the rest still works.
- **Coming back** finds things as they were left.
- **Buttons say what happens:** "Delete photo", not "OK". Deleting offers Undo, or asks first with Cancel.

## What gives a copied app away

| On | A native app | The giveaway |
|---|---|---|
| **iPhone** | Tab bar for the main places, swipe from the edge to go back, sheets for a short side job | A menu behind three lines, a Back button at the bottom, a home-made rating window |
| **iPad** | A sidebar or columns that use the width, keyboard and pointer support | A stretched phone screen |
| **Mac** | Every command in the menu bar, standard shortcuts, right-click menus, windows that resize, Settings on ⌘, | Tall rows, one narrow column, a tab bar at the bottom, the word "tap" |
| **Android** | The system's Back gesture everywhere, shared content through the system's sheet, both orientations | A Back button drawn on the screen, iPhone-style switches and tabs |

Liquid Glass, Apple's see-through material, belongs on bars and controls that float over content. Leave it off cards, rows and backgrounds. The system's own bars have it already.

## Before you send it in

1. Go through every screen, empty and error states included, against the two parts above. Report the worst first: people can't read it, reach it or get out of it, then broken habits, then polish.
2. Say what you judged from code, what from pictures and what you couldn't see, such as movement or a screen reader.
3. **Keep two lists.** Most design problems don't get an app rejected. These do: placeholder text or unfinished screens, screenshots that don't show the app, a paywall that hides the price or period, a missing way to restore a
   purchase, no way to delete an account made in the app, a home-made rating window, a crash on iPad. Check them against the [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/).
4. Give the reviewer a working test login and a note on anything that isn't obvious. Google asks for the same.

The icon and the store pictures, with sizes: the full skill's `store` guide. Sending it in is the user's call: the full skill's `release` guide. The words of the listing, and being found: the full skill's `seo` guide.

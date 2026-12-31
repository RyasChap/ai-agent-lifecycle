# An app for iPhone, iPad, Mac or Android

Read this with `references/screens.md` when the screen belongs to an app, and before a store listing. People learn how their device works once, and expect every app to follow it. Where the two guides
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

A control may look smaller, as long as the area that responds is big enough. Work contrast out from the color values, not from a picture.

## Every platform

- **Use the system's own parts** for bars, lists, menus, sheets, switches and pickers. They bring dark mode, larger text, screen readers and the next redesign with them. A copy brings none.
- **Text follows the user's size.** On a phone, try the largest setting: rows stack, and nothing is cut off. macOS has no such setting.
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

## The icon

- One simple idea, readable when it's tiny. No screenshot, no copied button, no picture of an Apple device, and no words beyond a letter or two.
- **Apple:** a full square of 1024 by 1024 pixels with nothing rounded, because the system cuts the corners. Apple Watch takes 1088. Build it in layers with [Icon Composer](https://developer.apple.com/icon-composer/), leave shine and shadow to
  the system, and look at it in default, dark, clear and tinted.
- **Google Play:** 512 by 512 pixels, PNG, 1 MB at most. No badge or word about rank, price or a category.

## The pictures in the store

The listing is the first screen people see, so it follows the same rules as the app. A listing can't be better than what it shows: fix the screen first, then take the picture.

| | App Store | Google Play |
|---|---|---|
| Screenshots | 1 to 10 for each device | 2 to 8 for a phone, 4 or more for a tablet |
| Size | iPhone 1206 by 2622, iPad 2064 by 2752, Mac 2880 by 1800. Others are allowed | Each side 320 to 3,840 pixels on a phone |
| What they show | The app in use, in **more than half** of each device's set | The real app. Words cover a fifth of the picture at most |
| Also | Up to 3 previews, filmed in the app, that make sense without sound | A feature graphic, 1024 by 500 |
| Never | Prices, web addresses, other stores, awards nobody can check, Apple's own honors such as Editor's Choice | "Best", "#1", "Free", prices, reviews, "Download now", a store badge |

Sizes change with new devices, so check [Apple's list](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/) and
[Google's](https://support.google.com/googleplay/android-developer/answer/9866151) on the day.

- **Take them from the build you send in,** with made-up people and full, believable content. Read the words inside the app too: a "Free" badge or a real email address on the screen counts.
- **Strongest first.** Up to three can show in App Store search. One idea on each, and a short line that adds something to the picture.
- **Standard status bar,** no debug label, nothing cut off, the right language for each country.
- Show dark mode, larger text or the iPad layout only if the app has them.

## Before you send it in

1. Go through every screen, empty and error states included, against the two parts above. Report the worst first: people can't read it, reach it or get out of it, then broken habits, then polish.
2. Say what you judged from code, what from pictures and what you couldn't see, such as movement or a screen reader.
3. **Keep two lists.** Most design problems don't get an app rejected. These do: placeholder text or unfinished screens, screenshots that don't show the app, a paywall that hides the price or period, a missing way to restore a
   purchase, no way to delete an account made in the app, a home-made rating window, a crash on iPad. Check them against the [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/).
4. Give the reviewer a working test login and a note on anything that isn't obvious. Google asks for the same.

Sending it in is the user's call: the full skill's `release` guide. The words of the listing, and being found: the full skill's `seo` guide.

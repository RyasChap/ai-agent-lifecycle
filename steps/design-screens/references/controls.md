# One set of controls

Buttons, fields, dropdowns, date and time pickers, menus, dialogs, tooltips. Drawn one at a time they drift apart, and the browser's own dropdown and calendar look different on every device. So a product takes them from **one library**, before its first form.

1. **Has the project a set already?** Look for `components.json`, `components/ui`, a design system or a library in its packages. Use that, and stop here.
2. **Pick by what people will fill in,** not by the prettiest button. List the controls the spec needs. Dates, times and a searchable dropdown are where sets differ.
3. **Say which one and why,** with its license and price, and let the user say yes: it's a package, and hard to swap later. Look up the version and license that day.
4. **Give it this product's look.** Set its colours, type, corners and sizes from the look you chose, all in its theme. A library left as it came is the sameness that `references/screens.md` warns about.
5. **Draw the mockup with those parts,** or copy their sizes and states exactly, open dropdown and open calendar included. Then the app can match it.
6. **Make the computer keep it.** All of it in one folder, and a lint rule that refuses a bare `<button>`, `<input>`, `<select>` or `<textarea>` anywhere else: the full skill's `guardrails` guide. `looks.mjs` compares the finished screens.

| Built with | Start with | Good to know |
|---|---|---|
| React, own look | **shadcn/ui** | Copies the code into the project. Sits on Base UI, Radix or React Aria, one of them per project. Has a calendar and a searchable dropdown |
| React, many dates and times | **React Aria Components** | No look of its own. Date, time and calendar parts for many languages |
| React, a full kit that's ready | **Mantine**, **MUI** or **Ant Design** | Much included. They look like themselves until you set the theme |
| Vue | **Reka UI**, or **shadcn-vue** on top of it | Has date and time parts |
| Svelte | **Bits UI**, or **shadcn-svelte** on top of it | Has date and time parts |
| Angular | **Angular Material**, or **Spartan** for your own look | Material has date and time pickers |
| Plain HTML with Tailwind | **Preline** or **Flowbite** | Styled, with the script that makes them work. Read Preline's license first |
| iPhone, iPad, Mac, Android | The platform's own | SwiftUI, UIKit, AppKit or Material 3. People know them already: `references/apps.md` |

- **Only looks, no behaviour?** Some kits, such as daisyUI, style the browser's own controls. Fine for buttons and fields. Dropdowns and calendars still need a part from elsewhere.
- **Blocks and templates** from shops such as shadcn/studio, Aceternity or HeroUI are for whole sections, sometimes paid. They go on top of the set, never instead of it, and never two sets on one screen.
- **Missing a part?** Build it from the set's own pieces, in the same folder. Don't bring in a second library for one picker, unless the set itself is built on it, as shadcn's calendar is on React DayPicker.
- **Try it before you trust it:** the longest list, a phone, the keyboard alone, and dark mode.

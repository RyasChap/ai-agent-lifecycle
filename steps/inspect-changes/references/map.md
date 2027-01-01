# The map: this project's memory

A new session knows nothing about the project, so it searches and reads its way back in every time. The map saves that. It has two layers:

| | Says | Made by |
|---|---|---|
| **Feature map** | What the product does, what belongs together, and the rules | You, checked by the user. Every project has one |
| **Code map** | What's in a file, and who calls what | graphify, a free tool on this computer. Offer it once: "The code itself", below |

**Look here before you search.** Then open the code: a map says where to look, never what's true.

**Size it to the project.** A script or a single page is one file with its rules, two minutes' work. Don't split it to look thorough.

## The feature map

What this project does, feature by feature, in the project's own words: which code and tests belong to each, what data it owns, what it
needs, and the rules it must never break. It works for any platform or language, because it only knows about files, names and git.

**Look up the feature you're changing, not the whole map.** `lifecycle map checkout` prints that feature, what it needs and what
would break with it. It also takes a file (`lifecycle map src/cart.ts`), a kind of data (`lifecycle map Order`) or a word people use.
Then open the code: the map says where to look, never how it works.

## One file for each feature

`.ai-agent-lifecycle/map/checkout.md`. Separate files, so two branches rarely edit the same one.

    # Checkout
    Turns a cart into a paid order.

    - Status: live
    - Code: src/checkout/, api/orders.py
    - Tests: tests/checkout/
    - Needs: cart, payments
    - Owns: Order, Receipt
    - Uses: Customer
    - Also called: purchase, buy flow
    - Rule: an order is never charged twice, even if the button is pressed twice
    - Try: `npm run drive -- checkout` prints "paid". By hand: Cart, Pay, test card. Then the order is in the list
    - Help: a declined card says why, and the order stays in the cart. Refunds: help page, "Get a refund"

- **A feature is something a person would name**, not a folder or a layer. "Checkout", not "controllers". A small app has 5 to 10, a big one
  perhaps 30, a single page just one. If a name needs "and", it's two.
- **Status:** `planned` (no code yet), `building`, `live`, `retired`, or `shared` for what everything stands on, such as the look, the
  settings or the build. Keep `shared` small: a change there is never safe to make beside another.
- **Code and Tests** are files, folders or patterns, with commas between them. Prefer folders, so the map stays true as files come and go.
- **All the tests in one big folder?** Give it to every feature. The map then tells whose test is whose by its name, and leaves out any it can't tell.
  `lifecycle map <file>` names the tests to run first. Run those while you work, and the full check before you're done.
- **Owns** is the data only this feature writes. One owner each. Everyone else **Uses** it. That's how two features that never call each
  other still show up as linked.
- **Needs** are other features, by file name. Only write what it can't work without. If everything needs everything, the map says nothing.
- **Rule** is what must stay true and the code can't tell you. Two or three. Ask the user, or find it in a test, a bug or a decision. Never
  invent one. Write it so it can be true: "never lost, whatever happens" can't be kept, and every review will find a case. "Survives a reload and a
  closed tab" can.
- **Try** is how to use it and see that it works, by the names people see. Best with a command. How to start the project: `references/driving.md`.
- **Help** is what gets someone unstuck: what they'll ask most, and where the answer is. In the screen itself beats a help page. `Help: none needed, <why>` is
  fine. Write it while you build, not after launch.
- Leave out how it works, file lists and anything the code already says. Those go stale, and make an agent slower without helping it.

## Making it

**New product.** At Scope, one `planned` file for each thing in the first version, with its line, its words and its rules. At Architect, add
Needs, Owns and where the code will go.

**Existing project.** `lifecycle map --suggest` shows where the code is, which places change most, and words that turn up across folders. Read
enough to name the features, write the files, then run it again: it lists features that often change together but aren't linked. Look at why
before you add a link. Start with what you're about to change and the busiest places. It doesn't have to be complete. Show the user the
names and rules, and ask what's wrong: they know things the code doesn't.

**Then** `lifecycle map --check`. It finds places that no longer exist, features that don't exist and data with two owners.

## Keeping it true

A change that adds code no feature owns, or moves code away from its feature, isn't ready until the map says so. It's one line, and it doesn't
undo the checks you've run. If a change breaks a rule on purpose, that's the user's call. Never edit a rule just to get past a review.

## The code itself

`lifecycle map --code` maps the code with [graphify](https://github.com/Graphify-Labs/graphify), and `lifecycle start` refreshes it each time after that. The files stay on
this computer, out of git. If graphify isn't installed, it prints the one line that installs it. That's a new program on the user's machine, so
ask once, at setup: say what it does and that it's free. If they say no: `lifecycle used --no "code map"`, and plain search does the job.

- `graphify outline <file>` lists what's in a file, so you can open the part you need. `graphify callers <name>` lists who calls something, then compares
  with a text search if `rg` is installed. Use that one: `affected` and `query` leave callers out and don't say so.
- **It's a guess at where to look, never proof.** "Nothing uses this" needs a text search too, before you change or delete it.
- **It doesn't notice when it's old.** After switching branches or a big change, run `lifecycle map --code` again.
- Code stays on this computer. `/graphify` also sends documents and pictures to the AI model, and the hosted version is an online account. Ask first.
- `graphify claude install` adds hooks and tells agents not to search again. You don't need it.

## More, smaller pull requests

- End each piece in `plan.md` with its features: `- [ ] Refund part of an order [checkout, payments]`. `lifecycle next` then names the pieces that
  don't touch each other. `lifecycle team`
  gives each one to its own agent, in its own folder: the full skill's `team` guide.
- "Don't touch each other" is only as true as the map. Merge one at a time, then `lifecycle sync` in the others and check again.
- If a change touches features that have nothing to do with each other, split it. Small pull requests get reviewed sooner, and waiting for
  review is usually what holds work up. Don't open more than the user can review.

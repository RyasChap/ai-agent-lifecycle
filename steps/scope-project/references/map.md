# The map: this project's memory

A new session knows nothing about the project, so it searches and reads its way back in every time. The map saves that. It has two layers:

| | Says | Made by |
|---|---|---|
| **Feature map** | What the product does, what belongs together, and the rules | You, checked by the user. Every project has one |
| **Code map** | What's in a file, and who calls what | graphify, a free tool on this computer. Offer it once: the full skill's `code-map` guide |

**Look here before you search.** Then open the code: a map says where to look, never what's true.

## The feature map

**Look up the feature you're changing, not the whole map.** Search `.ai-agent-lifecycle/map/` for a file, a kind of data or a word people use.
Read that feature's file, then the ones it names under Needs, and the ones that name it under Needs or Uses: those could break with it.

## One file for each feature

`.ai-agent-lifecycle/map/checkout.md`.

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
- **Code and Tests** are files, folders or patterns, with commas between them. Prefer folders.
- **All the tests in one big folder?** Give it to every feature. Then tell whose test is whose by its name.
  Run those while you work, and the full check before you're done.
- **Owns** is the data only this feature writes. One owner each. Everyone else **Uses** it.
- **Needs** are other features, by file name. Only write what it can't work without.
- **Rule** is what must stay true and the code can't tell you. Two or three. Ask the user, or find it in a test, a bug or a decision. Never invent one. Write it so it can be true: "survives a reload", not "never lost, whatever happens".
- **Try** is how to use it and see that it works, by the names people see. Best with a command. How to start the project: the full skill's `driving` guide.
- **Help** is what gets someone unstuck: what they'll ask most, and where the answer is.  `Help: none needed, <why>` is
  fine.
- Leave out how it works, file lists and anything the code already says.

## Making it

**New product.** At Scope, one `planned` file for each thing in the first version, with its line, its words and its rules. At Architect, add
Needs, Owns and where the code will go.

**Existing project.** Look at the folders, at which files change most (`git log --since="6 months ago" --format= --name-only`), and at words that turn up across folders. Read
enough to name the features, and write the files. Then look in the history for features that often change together but aren't linked. Look at why
before you add a link. Start with what you're about to change and the busiest places.  Show the user the
names and rules, and ask what's wrong.

**Then check it,** and again now and then: does every place under Code and Tests exist, does every feature named under Needs, and does each kind of data have one owner? Search for each one. Don't go by memory.

## Keeping it true

A change that adds code no feature owns, or moves code away from its feature, isn't ready until the map says so. It's one line, and it doesn't
undo the checks you've run. Breaking a rule on purpose is the user's call. Never edit a rule just to get past a review.

## More, smaller pull requests

- End each piece in `plan.md` with its features: `- [ ] Refund part of an order [checkout, payments]`. Pieces that share no feature,
  no data and no Needs can be built at the same time, each by its own agent in its own folder: the full skill's `team` guide.

- If a change touches features that have nothing to do with each other, split it. Don't open more than the user can review.

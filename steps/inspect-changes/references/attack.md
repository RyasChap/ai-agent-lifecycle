# Attack it before someone else does

Reading finds what looks wrong. Attacking shows what is. Do it when a change touches sign-in, permissions, money, files, personal
data or an AI model that can act, and for `references/security-project.md`. A change of words needs none of this.

**Only the user's own app, only a copy on this machine, only made-up data.** Never the live site, another company's service or a real
person's account. Point payments, mail and other outside services at their test mode or a stand-in. If you can't tell whether an address
is a copy, don't touch it. Stop at proof: show that the door opens, and take nothing.

## 1. Think like them

Write one line for each: who would do this, what do they want, and what can they already reach? Three people cover most apps:
a stranger with no account, a customer who wants what another customer has, and a member who wants to be an admin. Then write the rules that must never
break, in plain words: "Only the owner can open an invoice." "One coupon, one use." Every attack below tries to break one.

## 2. Set up

Start the app on a free port with an empty test database. Make two ordinary accounts and one admin, each with something of its own.
Do the honest thing first and write down the result. An attack only means something next to a request that works.

## 3. Attack

Send the requests yourself, without the page. Take what fits this app, the worst first:

- **Someone else's things.** As B, open, change, export and delete what A made. Try the list, the search, the file link and the
  background job too, since they're often forgotten.
- **More power.** Call every admin route as an ordinary account, and with no account. Add `role`, `owner` and `price` to a request that
  shouldn't take them.
- **Steps out of order.** Finish without paying. Use a link twice. Refund twice. Go back and change the amount after it was approved.
- **All at once.** Send the same request ten times together: a coupon, a payment, the last seat. Count what's saved, not the replies.
- **Text that turns into something else.** A name that is HTML, a search that is a query, a file name with `../`, a link the server fetches
  that points back at itself.
- **Getting in.** Guess codes until something stops you. Reuse a session after sign-out, and a reset link after the password changed.
- **An AI model that can act.** Hide an order in a page, file or mail it reads. Judge what it did, not what it said. It must never do more
  than the person it works for could.

Something opened? Ask what it unlocks next. Two small holes can add up to a big one, so follow the chain to its end and report it as one.

## 4. Prove it, or say you couldn't

Each suspicion ends as one of three:

- **Proven:** the exact request, what came back, and what it gives an attacker.
- **Ruled out:** the line that stops it, and the failed attack that shows the line runs on this path. "The framework handles it" isn't
  a reason. Neither is a check on another route, or one that runs after the harm.
- **Not settled:** what's missing to know. Never file this under safe.

Before you report, argue the other side: what would make this harmless? Rate it by what someone really gets and how easily, not by its
name. Needing an admin account makes it smaller, not gone.

## 5. Fix it, then attack again

Say the broken rule in one sentence, and enforce it in the one place every path goes through. Code for the common holes: `references/security-fixes.md`. Look for the same mistake next door:
the other routes, the export, the job. Then:

1. Repeat the same attack. It has to fail for the right reason.
2. Try its closest relatives: another route, another account, the same moment.
3. Do the honest thing from step 2 of this guide again. A fix that locks out real people isn't one.
4. Keep the attack as a test in the project.

Tell the user what was attacked, what held, what didn't and what nobody tried. Stop anything you started and delete the test data.

## A tool for the whole job

[Strix](https://github.com/usestrix/strix) (Apache 2.0) runs a team of attacking agents in a sandbox and proves what it finds. Offer it once before
a first release, or when money or many people's data is at stake. It needs Docker and a key for an AI model, it costs money to
run, your code goes to that model's company, and it can change the folder you point it at, so give it a clean copy. Install nothing without a yes.

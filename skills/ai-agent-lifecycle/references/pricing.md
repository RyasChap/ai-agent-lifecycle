# Getting paid

Two questions: what to charge, and how to take the money without losing any. **Building it is always high risk:** `lifecycle risk --raise high`, a plan the user says yes to, and a security reviewer.

## What to charge for

1. **Look at what people pay now.** Rivals' prices, on the day you looked, and what they do instead, such as a spreadsheet or an hour a week. Low-star reviews say which prices feel unfair.
2. **Match how it's used.**

| They use it | A good fit |
|---|---|
| Once, or it runs on their own device | Pay once |
| Every week, and it costs you money every month | Subscription |
| Unevenly, and each use costs you, as AI does | Credits, or a plan with a limit |
| A team shares it | A price for each person, or each workspace |

3. **Do the sum for one customer.** Price, minus the fee, tax, hosting, AI and support. Nothing hosted yet? Use a host's public price for the smallest thing that runs it, and call it a guess. A fixed fee, such as 50¢, eats a small
   monthly price: compare it with charging once a year. Do it for someone who uses it ten times as much as most. If that one loses money, set a limit.
4. **Decide what's free** so that people see it work before they pay. A trial, a small free plan or a few free uses. Pick one.
5. **Keep it to three plans at most,** and one is fine. A higher price is easier to lower than a low one is to raise.

**Is it ready to be sold?** Open it as a stranger and as a second customer. Seeing somebody else's things comes before any price.

A price is a guess until someone pays. The cheapest test is a real price on a real page. A close call goes to the committee: `references/committee.md`. The user picks the number.

## Who takes the money

Checked December 2026. Fees and rules change, so read the linked page before you decide.

| Way | You pay about | Good to know |
|---|---|---|
| [Stripe](https://stripe.com/pricing) | 2.9% + 30¢ for a US card | You're the seller, so sales tax is your job |
| A merchant of record, such as [Paddle](https://www.paddle.com/pricing) or [Polar](https://polar.sh) | 5% + 50¢ | They're the seller: they handle sales tax, refunds and disputes |
| [Stripe Managed Payments](https://docs.stripe.com/payments/managed-payments) | 3.5% on top of Stripe's fee | The same idea inside Stripe, for digital products. Check your country |
| App Store | 30%, or 15% in the [Small Business Program](https://developer.apple.com/app-store/small-business-program/) | Up to $1 million a year. You have to enroll |
| Google Play | [Depends on the country](https://support.google.com/googleplay/android-developer/answer/112622) and what you sell | New, lower fees are arriving country by country |

- **Selling to several countries, alone?** A merchant of record usually costs less than your time.
- **Digital things inside a phone app** usually have to use the store's own payments. The exceptions depend on the country and are still in court, so look up today's rule and give the date.
- Taxes, refund law and company setup need a person who knows the user's country. Say so. Don't guess.

## Building it

Use the provider's own checkout page. Card numbers never touch your server.

1. **The server decides.** Price, plan and what's unlocked never come from the browser or the app.
2. **Unlock on the provider's message, not on the "thank you" page.** People close that page, and anyone can open it.
3. **Check that the message is real:** its signature, against the untouched body.
4. **Expect it twice, late and out of order.** Save each message's id, skip the ones you've handled, and ask the provider for the current state when unsure. Answer quickly, then do the slow work.
5. **Never charge twice.** Send the same idempotency key when you retry.
6. **Store money in the smallest unit,** such as cents, with its currency.
7. **Test keys and live keys stay apart,** and neither is in the code.

## Try these before it's live

In the provider's test mode, and write each one down with `lifecycle tried`:

- pays, and gets what they paid for
- card refused, then a second try that works
- closes the window right after paying
- double-clicks Pay
- the same message arrives twice
- cancels, and keeps access until the paid time ends
- a renewal fails: they're told, and get a few days to fix it
- a refund takes the access away
- a new phone: Restore Purchases works

Show the full price, how often it's charged and how to cancel, before they pay. Canceling is as easy as signing up. No fake countdowns, and no boxes ticked for them.

After launch, count the money that arrived against what you unlocked, every day for the first week. Set an alert for failed payments: `references/alerts.md`. Going live with real money always needs the user's yes.

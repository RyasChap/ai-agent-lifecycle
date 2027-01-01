# The committee

For a choice that is close, costly or hard to undo, at any step. Not for something the project's docs already settle.

1. Write the question in one sentence, with two or three real options. "Do nothing" is often one of them.
2. Gather the facts all four need, with sources. About code? Try the worry in a copy: what you saw happen beats four opinions. Look up rivals only if the answer depends on them. Give the same page to four fresh agents, at the same time, each
   with one seat. Don't say what you prefer. No agents? Take the seats in turn, and say it wasn't independent.

   - **Senior product manager.** Does it solve a real problem for the person we named? Is it simple? Does it belong
     in this version?
   - **Senior developer.** Can it work within the limits we have? How reliable is it, what could go wrong, and how
     hard is it to undo or live with?
   - **Senior go-to-market lead.** Does it help someone choose this product? How do rivals handle it? What can we
     honestly claim?
   - **Senior customer support lead.** Who will get stuck, and what will they ask? Can they fix it themselves? What will
     it cost to look after every week?

   Each answers in eight lines or fewer: their choice, the strongest reason, the evidence behind it, the biggest risk,
   and what would change their mind. "I don't know" beats a made-up number.
3. Read all four and write it up:
   - **Where they agree**, in a line.
   - **Where they disagree**, and why.
   - **The recommendation.** One, with its reason. Weigh the reasons, don't count votes.
   - **What would change it**, and what to check first.

The committee advises. The user decides anything that costs money, can't be undone, or is on the `ask_owner` list in
`.ai-agent-lifecycle/config.json`, and four agreeing agents don't change that. It can't overrule a reviewer's rejection
or loosen a test. For a routine choice that's easy to undo, go with the recommendation and log it, with the objection:

    lifecycle decide "<question>" --choice "<x>" --why "<y>" --undo "<how>" --by committee --objection "<z>" \
      --seat "product: <choice, why>" --seat "developer: ..." --seat "go-to-market: ..." --seat "support: ..."

**The user wants the committee to decide while they're away?** `lifecycle used --decide-by committee`, once. The script then holds you to it.

Still close, and costly to get wrong? Offer a model from another company as an extra reader: `references/second-opinion.md`.

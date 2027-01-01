# Asking before building

You can work alone on almost everything, but not on what the user wants, what it costs them, or what they'll have to live with. Use this for a new product, a new part of one, or when they ask to be interviewed or grilled.

**Look first:** the code, the notes in `.ai-agent-lifecycle/`, what they already said. Never ask for what you can look up. Look up current prices and limits before you recommend a service.

**Ask one question at a time,** the one the others depend on first. Say roughly how many are coming. Each has:
- the choice in plain words, and what it changes for them: cost, effort, or what gets hard later. Explain a technical word once.
- two or three real options and your pick, with the reason in a sentence, so "yes" is a complete answer
- "Not sure? Say *you choose*."

Wait for the answer. They'd rather have several at once? Send the ones that don't depend on each other, numbered.

**What usually matters.** Skip what doesn't apply or wouldn't change what you build.
- Who it's for, and the one job version one must do
- Where they use it: web, phone, desktop, command line
- What they know or already pay for. Familiar and common usually beats new
- What has to be remembered, whose it is, and if several devices share it: the database, or just a file
- Accounts, and how people sign in. Easy to add too early, hard to change later
- Money: taking payments, and the most they'd spend a month to run it
- Private or sensitive data, and anyone under 18: legal duties
- What it must connect to, and who owns those accounts. You can't accept terms for them
- Who answers people who get stuck, and where they'd write
- What would make them say it failed

**Push back, kindly.** Two answers clash, a cheaper way would do, or the plan rests on something nobody has checked? Say so, ask once more, then respect the answer. Everyone wants "scalable": ask once what they'd want if nobody had to
approve it.

**Stop** when you could guess their answer to your next three questions. "Sure, whatever" to the whole thing isn't a yes: ask which part they'd change. **"You choose"** means pick, say so and carry on. **"Enough"** means use your picks for the
rest, marked as guesses.

**Finish with the spec,** short enough to read on a phone, in `.ai-agent-lifecycle/spec.md`:

    # <Name>
    **For:** <who>, when they <the moment they need it>
    **Version one does:** <the one job>
    **In**
    - S1: a thing they can do, with how they'd see that it works
    - S2: the next one

    **Not in:** what someone might expect and won't get, and why
    **Decided:** each choice, marked "you" or "me"
    **Still a guess:** what nobody has checked
    **It failed if:** <their words>

Show it, fix what they correct, and wait for a yes before you build. Each line under "In" becomes one or more pieces in the plan, marked with its number, and reviewers check the work against it.

**Several products in one,** such as accounts, billing and the shop? First a short list: what each does, needs, and which comes first. Get a yes, then one spec at a time.

**It's already out, and something changes?** A short one for the change: what happens now, what will, what must stay the same, with numbers S1, S2. Once it's live, update the spec. A new idea halfway goes under "Not in".

**Later on,** ask one question like these when something is costly, hard to undo or goes against the spec, and change the spec first.

**Nobody there to answer?** Don't answer for them. Save your picks as guesses, do only what's easy to undo, and put the questions at the top of your report. A trial on its own branch is fine. A high-risk plan still has no yes, and `lifecycle ready`
will say so. Leave it that way.

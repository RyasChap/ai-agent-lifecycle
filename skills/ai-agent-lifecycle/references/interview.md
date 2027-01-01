# Asking before building

You can work alone on almost everything, but not on what the user wants, what it costs them, or what they'll have to live with. Find that out
first, then go. Use this for a new product, a new part of one, or when the user says "interview me" or "grill me". A small fix needs none of it.

**Look first.** Read the code, the notes in `.ai-agent-lifecycle/` and what the user already said. Never ask for a fact you can look up, or for
something already answered. Look up current prices, limits and versions before you recommend a service.

**Then ask, one question at a time,** the one the others depend on first. Say roughly how many are coming. Each question has:
- the choice in plain words, and what it changes for them: cost, effort, or what gets hard later. Explain a technical word the first time.
- two or three real options, and the one you'd pick, with the reason in a sentence, so "yes" is a complete answer
- "Not sure? Say *you choose*."

Wait for the answer. It may remove some questions and raise others. If they'd rather have several at once, send the ones that don't
depend on each other, numbered.

**What usually matters.** Skip any that don't apply or wouldn't change what you build.

| Ask about | Because |
|---|---|
| Who it's for, and the one job version one must do | It decides everything else |
| Where people use it: web, phone, desktop, command line | It rules most tools in or out |
| What they know or already pay for | They have to live with the stack. Familiar and common usually beats new |
| What has to be remembered, whose it is, and if several devices share it | This picks the database, or shows that a file will do |
| Whether people need an account, and how they sign in | It's easy to add too early and hard to change later |
| Money: taking payments, and the most they'd spend a month to run it | It limits hosting, services and AI use |
| Private or sensitive data, and anyone under 18 | It brings legal duties |
| What it must connect to, and who owns those accounts | You can't sign up or accept terms for them |
| Who answers people who get stuck, and where they'd write | It decides how much the product has to explain itself |
| What would make them say it failed | It finds what they haven't said |

**Push back, kindly.** If two answers clash, a cheaper way would do, or the plan rests on something nobody has checked, say so and ask once more.
Then respect the answer. Don't agree just to move on.

**Listen for what they think they should say.** Everyone wants "scalable" and "like the big ones". Ask once: "If nobody had to approve this, what would you want?" If that differs, build that.

**Know when to stop.** You can when you could guess their answer to your next three questions. Until then, say what you're still missing. "Sure, whatever" to the whole thing isn't a yes: ask
which part they'd change.

**"You choose"** means choose, say what you picked and carry on. Don't ask again. **"Enough"** ends it: use your recommendation for the rest and mark
those as guesses.

**Finish by writing the spec,** short enough to read on a phone, and saving it as `.ai-agent-lifecycle/spec.md`:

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

Show it to them, fix what they correct, and wait for a yes before you build. Everything after comes from it: each line under "In" becomes one or more
pieces in the plan, marked with its number, each piece can be a card on their board (`references/board.md`), and reviewers check the work against it.

**Several products in one?** If parts of it could be built and tested without the others, such as accounts, billing and the shop, first show a short list of them: what each does, what it needs from the
others, and which comes first. Get a yes on that, then write a spec for one at a time.

**It's already out, and something changes?** Write a short one for the change only: what happens now, what will happen, and what must stay the same. Number the lines under In the same way, S1, S2, so each can be followed. Once it's live, update the spec so it says what's true.
A new idea halfway goes under "Not in", for the next version.

**Later on,** don't start another interview. Ask one question like these when something new is costly, hard to undo, or goes against the spec. If the
answer changes the spec, change it there first.

**Nobody there to answer?** Don't answer for them. Save your recommendations as guesses, do only what's easy to undo, and put the
questions at the top of your report. You may build a trial on its own branch, if nothing outside it changes. A high-risk plan still has no yes, so
`lifecycle ready` will say so. Leave it that way, and never write an answer in their name.

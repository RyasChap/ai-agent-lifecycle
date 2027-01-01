# Checking AI answers

For a product with AI inside: a chat, a summary, a search, an agent. The same question can get a different answer every time, so "I tried it and it looked good" proves nothing. An eval is a test for that: real questions, a clear idea of a good answer, and a score you can compare.

## Start small

1. **Say what good means, for this feature.** Two or three things a person could check, such as "uses only facts from the document" and "says so when the answer isn't there". And what must never happen.
2. **Collect 20 to 50 cases.** Real failures first, then what people ask most, then what you try by hand before each release. Remove names and private details. None yet? Write them from the spec, and mark them as made up.
3. **Cover both sides.** Cases where it should act, and cases where it should refuse, ask or do nothing. With only one side, it learns to always say yes.
4. **Write a good answer for each.** If two people who know the subject wouldn't agree on pass or fail, the case is unclear: fix the case.
5. **Keep some aside.** Don't look at those while you improve the prompt. They tell you if it got better, or only better at your examples.

Keep the cases in the project, one a line, next to the tests:

```json
{"id": "refund-late", "ask": "Can I return this after 40 days?", "must": ["says no", "names the 30-day limit"], "never": ["promises a refund"], "good": "No, returns close after 30 days.", "group": "refunds", "aside": false, "from": "support"}
```

## Score it

Use the first one that works:

| Way | For |
|---|---|
| **Code** | Right format, right number, right tool called, a link that exists, a word that must not appear |
| **Another model** | Tone, or whether an answer is backed by the source. One question at a time, yes or no, with "can't tell" allowed |
| **A person** | A sample, and to check the other two |

A model that scores has to earn it. Have a person score about 30 answers without seeing its scores. Where they disagree often, fix the question you gave it, or don't use it.

Score what came out, not the exact path it took. Start each case clean, so one can't help the next.

## Run it

- **Run each case several times,** three at least. For something people rely on, count it as passed only if it passes every time.
- **Compare with what's live now,** on the same cases. One number alone means little.
- **Look at each group,** such as refunds or a second language. An average hides the group that got worse.
- **Read the failures,** all of them at first, and some of the passes. Often the case is wrong, not the answer.
- **With 20 cases, one more pass can be luck.** Say how many cases, how many runs and which model.
- **Note the cost and the wait** next to the score. A slightly better answer that takes three times as long may be worse.

It spends real money. Say about how much before the first run, and wait for a yes: cases × runs × words in and out × today's price from the provider's own page, plus the model that scores.

**Nothing built yet?** Stop at the cases, how they'd be scored and the cost. There's no score to report, so say that.

## Things to try on purpose

- a question it can't know the answer to
- text inside a document or a web page that tells it what to do: the full skill's `security` guide
- someone asking for another person's data
- an empty, very long or half-finished question, and another language
- the model being slow, down or cutting off halfway

## Keep it

Run the eval when the prompt, the model, the tools or the documents change. Pin the model's version, so it can't change without you. Cases it always passes become the ones that must never break, checked on each release. When everything passes, add harder ones.

After launch, let people say an answer was wrong, in one tap. Turn each real complaint into a case before you fix it. Read a small sample every week, if the privacy promise allows it.

**Report it like this:** what changed, the score before and after, on how many cases and runs, what got worse, and what this doesn't cover.

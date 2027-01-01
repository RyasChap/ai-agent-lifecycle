# How does this work, and why is it like that?

Before you change code you don't know, or when someone asks. Read only. No source code, only the finished product? `references/reverse.md`. Two different questions, with two different sources: the code says **how**, the history says **why**.

## How

1. **Start from the map, if there is one.** `lifecycle map <feature or file>`, then `graphify outline` and `graphify callers` if there's a map of the code. They say where to look. None? Search.
2. **Pick one real thing a person does,** such as pressing Pay. Follow it from the click to where it's stored and back. Write down each hop as `file:line` and what is handed over.
3. **Find the owners.** For each piece of data on the way: who writes it, who only reads it, and where a copy is kept. Two writers is the first place to look for bugs.
4. **Find when things run.** At start-up, on a timer, after a retry, when a window closes, in another process. A search for a name never shows this.
5. **Run it once and check.** In a copy, put in a log line or use a debugger at the hop you're least sure of. If it surprises you, your picture was wrong, not the program.

## Why

- `git log -S '<the odd text>' --oneline` finds the change that brought a line in. `git log -L <start>,<end>:<file>` shows how it grew. Then read that commit, its pull request and its issue.
- Nothing there? The reason may be in a later commit that didn't touch the line: `git log --grep '<word>'`, or read the last fifty titles.
- Quote what they wrote, with a link. Mark your own guess as a guess. "The record doesn't say" is an honest answer.
- A strange limit, wait or order often guards against something that happened. Look for the bug before you call it unneeded.

## Where should new code go?

Next to the data it changes. If two places fit, pick the one where fewer others have to know about it. Don't make a third place for a job two places already do: move it to one, then add.

## The answer

At most a page, for someone who starts work there tomorrow:
1. What it's for, in one sentence.
2. The path, hop by hop, with `file:line`.
3. Who owns which data.
4. What surprises people, and what must stay true.
5. What you ran, what you only read, and what you couldn't find out.

Learned a rule the code can't show? Offer to add it to the feature map, so the next session doesn't have to dig for it.

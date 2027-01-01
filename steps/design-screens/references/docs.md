# Writing it down, and keeping it true

Write for the person who wasn't here: a new teammate, a user, or the next agent. If nobody would do anything differently, don't write it.

| What | When | What's in it |
|---|---|---|
| README | Every project | What it is in one paragraph, how to run it from nothing, the commands, where to look next |
| A decision | It was hard to choose, or would be hard to undo | What you had to solve, what you chose, what you turned down and why, what it costs you |
| How to use it | People have to do something new | The steps, one example you ran, what to do when it fails |
| A change list | Someone installs, updates or depends on it | What changed for them, newest first. Not a copy of the commits |
| A comment | The code can't say why | The reason, or the trap. Never what the line does |
| The agents' file | Agents work here | See below |

**Decisions.** Use the place and format the project has. If it has none, `docs/decisions/001-<name>.md`. Never rewrite an old one: write a new one that replaces it, and link both ways. Small
choices go in `.ai-agent-lifecycle/decisions.md`.

**`AGENTS.md` or `CLAUDE.md`.** Everything in it is read every time, so keep it to a page: the commands that really work, the layout in a few lines, one short example of the style you want, what
to ask about first, and what never to do. Leave out what the code already shows. Agents keep making the same mistake? Let a type, a lint rule or a test refuse it: the full skill's `guardrails` guide. Only if none can, add one line. A line nobody needs any more? Remove it.

## Is it still true?

1. Follow it as a stranger would, in a fresh copy. Run every command and example. Click every link. This finds more than anything else.
2. Many docs? Start with the ones whose code changed last: `git log -1 --format=%cI -- <file>` for both. The same date proves nothing.
3. The doc promises what the code never did? Make the doc true, and tell the user it may be a missing feature. Fix what's wrong, delete what's no longer needed, and merge pages that say the same. Keep warnings and limits when you shorten.
4. Something you can't check? Say so in the report. Don't polish it into a promise.

To keep it true, change the doc in the same pull request as the code. For anything that can be run, such as an install command, let the checks run it.

# Long output, and handing over

Reading too much costs money and buries what matters.

**Without any tools:** search before you open a file, and read the part you need. Keep the end of a long log, not all of it. Give a separate
job to a fresh agent and keep only its answer. Write decisions in `.ai-agent-lifecycle/`, so nobody has to read them out of the code again.
Look things up on the map before you search: `references/map.md`.

**Every turn reads the whole conversation again.** The provider keeps it ready for a while, and then a reading costs a small part of the full price. So:
- **Don't look at something every few minutes.** Each look pays for everything said so far. Let a program wait, and wake you: `lifecycle team --watch`, `gh run watch`, a command in the background.
- **A long pause can cost more than it saves.** In Claude Code the conversation stays ready for an hour in the main chat on a Claude plan, and 5 minutes for the agents it starts, on an API key or
  on extra usage. After that the next turn pays full price and a bit more for all of it. Keep what has to wait short, or start fresh.
- **Don't change the model halfway,** and add or remove tools before you begin. Both can make the next turn read everything again at full price. `/usage` shows how much came from the store.
- **Ask a program first.** What a script, a compiler or a search can answer costs a line. What an agent reads stays in the conversation, and is paid for on every turn after it.

**Starting a new session, or handing over?** Write down what's done, what's next, what you tried that didn't work, and what's still a guess. Start fresh when the talk is long and you catch yourself forgetting
things. `lifecycle next` picks up the rest.

**Two sources disagree,** such as the spec and the code? Don't pick quietly. Say both, say which you'd follow, and ask if it matters.

**The same mistake every session?** Let a type, a lint rule or a test refuse it: `references/guardrails.md`. A line in `AGENTS.md` is read, and paid for, in every session, so it comes last.

One outside program can help. It's optional, and nothing here needs it. Use it if it's installed. If not, offer it once, when output is long
enough to matter, and say what it changes. The user decides.

## rtk: shorter command output

It sits between the agent and the terminal and trims what commands print. Exit codes stay the same.

    brew install rtk
    rtk init -g --agent claude      # changes the user's own Claude Code settings, for every project

- **Never judge from trimmed output.** It cuts long diffs hard, and leaves out why a test was skipped, warnings, and tests that were
  filtered out. For a review, or before you say something passed, put `RTK_DISABLED=1` in front of the command. `lifecycle check` isn't trimmed.
- Its note to the agent says to treat trimmed output as complete. For reviews, this guide wins.
- It keeps recent output in `~/.local/share/rtk`, which can include secrets a command printed. Its usage reports are off unless
  someone turns them on: leave that to the user.
- A different program has the same name. `rtk gain` works only in the right one.

Don't promise savings. Shorter output is one part of what a session costs.

# Long output, and handing over

Reading too much costs money and buries what matters.

**Without any tools:** search before you open a file, and read the part you need. Keep the end of a long log, not all of it. Give a separate
job to a fresh agent and keep only its answer. Write decisions in `.ai-agent-lifecycle/`, so nobody has to read them out of the code again.
Look things up on the map before you search: `references/map.md`.

**Starting a new session, or handing over?** Write down what's done, what's next, what you tried that didn't work, and what's still a guess. Start fresh when the talk is long and you catch yourself forgetting
things. The next session starts with "Lost, resumed" in `references/tracking.md`.

**Two sources disagree,** such as the spec and the code? Don't pick quietly. Say both, say which you'd follow, and ask if it matters.

**The same mistake every session?** Suggest a line for the project's `AGENTS.md` or `CLAUDE.md`, and let the user decide: `references/docs.md`.

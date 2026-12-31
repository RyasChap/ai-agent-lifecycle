# Inspect, from AI Agent Lifecycle

Your agent says it's done and the tests pass. This checks whether that means anything before you merge.

- **Finds checks that got weaker:** tests removed or skipped, assertions changed, warnings silenced, failures ignored.
- **Proves the new tests work** by running them on the old code, where they should fail.
- **Picks the reviewers from the diff:** a developer always, and security, design or operations when the change needs them.
- **Tries to break in,** on a local copy, when a change touches sign-in, money, files or personal data.

## Use it

```text
copilot plugin install ai-agent-lifecycle-inspect@awesome-copilot
```

Then, on your branch:

```text
Inspect this branch. Is it safe to merge?
```

You get a yes or a no, what must be fixed with file and line, and what wasn't checked. It doesn't fix, push or post anything unless you ask.

## What it runs

One Python script that needs Python 3.9 and git. It installs nothing, uses no network, and has no hooks or MCP servers.

- `inspect_change.py change` only reads the diff.
- `inspect_change.py bite --test "<command>"` runs the test command you or your agent give it, on your code and then on the old version in a temporary git worktree, which it removes afterwards.

It works from its own copy of git's index, kept for a moment inside `.git`, so what you've staged isn't touched.

## How well it works

On 18 shortcuts planted in small projects, green tests alone stopped 3. The script flagged 14, and none of 8 honest changes.
The author wrote both the tool and the cases. It misses a test that asserts nothing, an answer written into the code, a hidden error and an extra function nobody asked for, so the
skill tells the agent to look for those. Run it yourself: [`bench/shortcuts.py`](https://github.com/RyasChap/ai-agent-lifecycle/blob/main/bench/shortcuts.py).

This is one step of [AI Agent Lifecycle](https://github.com/RyasChap/ai-agent-lifecycle), and works without the rest. MIT license.

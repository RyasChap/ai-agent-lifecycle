# Packages: is this one safe to add?

For a new package, an update, a change in the exact versions, or a warning from an audit. **An audit only knows holes that somebody reported.** A package that turned bad this morning passes it, so the questions below come first.

## Before you add it

1. **Do you need it?** Twenty lines of your own, or something already here, can't be taken over by a stranger.
2. **Is it the right one?** Look it up where such packages are published and follow it to its source. An agent can make up a name that sounds right, and someone may have registered it. One letter off is the oldest trick.
3. **Who looks after it?** A new owner, a release after years of silence, or a published version that isn't in the source: stop and look at what changed.
4. **How old is this version?** Bad releases are often found within days. Take one that has been out for a week or more, unless it closes a hole you have.
5. **Does it run something while it's added?** Read that first: what does it fetch, and from where? Approve that one version, never all of them.

## In the project

- One file with the exact versions, saved with the code. The build stops when it doesn't match.
- Read that file's changes in a review. More packages than the change explains, or one that comes from an unusual place, needs an answer.
- Actions in the build are pinned to a full commit, not a tag that can move: `references/operations.md`.
- Nobody else can publish a public package under the name of a private one of yours: put a prefix you own before it.

## The audit found something

For each one, worst first:

1. **Does your code reach it?** Follow it: in the running app, in the build, or only in tests? Name the call. "It's only a development package" isn't a no: those run on your machine, next to your keys.
2. **Can an attacker's data get there?** A slow pattern in a tool that only reads your own files isn't an emergency.
3. **Reached and reachable from outside:** fix it now. Update, or if there's no fix, replace it, switch the feature off, or stop the bad input before it.
4. **Not reached:** put it in the normal updates.
5. **Leaving it?** Write down why, who said yes, and a date to look again.

Never let a tool force every fix at once: it jumps over major versions and can break or downgrade things. One update at a time, with its list of changes read and the tests run.

**Already added a bad one?** Assume every key on that machine is known. Take it off the network, replace the keys from another machine, then find out what it did.

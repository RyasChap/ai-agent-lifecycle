# Packages: is this one safe to add?

For a new package, an update, a changed lockfile, or a warning from an audit. **An audit only knows holes that somebody reported.** A package that turned bad this morning passes it, so the questions below come first.

## Before it's installed

1. **Do you need it?** Twenty lines of your own, or something already here, can't be taken over by a stranger.
2. **Is it the right one?** Look it up in the registry and follow it to its source. An agent can make up a name that sounds right, and someone may have registered it. One letter off is the oldest trick.
3. **Who looks after it?** A new owner, a release after years of silence, or a version in the registry that isn't in the source: stop and look at what changed.
4. **How old is this version?** Bad releases are often found within days. Let the package manager wait for you:

| | Wait before using a new version | Scripts that run while installing |
|---|---|---|
| npm 12 | `min-release-age=3` (days) in `.npmrc` | Blocked unless approved. See them with `npm install-scripts ls`, approve one with `npm install-scripts approve <name>`. `strict-allow-scripts=true` makes an unreviewed one fail |
| npm 11 and older | Newer 11 versions have the same setting | They run. Install with `npm ci --ignore-scripts` |
| pnpm 11 and later | `minimumReleaseAge` (minutes), on for one day by default | Blocked, and an unreviewed one fails. Approve in `allowBuilds` |
| pip | `--uploaded-prior-to <date>` in recent versions | `--only-binary :all:` never runs a package's own setup |

These change often. Check them against the manual of the version the project uses.

5. **Read the script** before you approve it: what does it download, and from where? Approve that one version, never all of them.

## In the project

- One lockfile, committed. The build uses the command that fails when it doesn't match (`npm ci`, `pnpm install --frozen-lockfile`, `yarn install --immutable`, `uv sync --locked`, `cargo build --locked`).
- Read the lockfile's change in a review. More packages than the change explains, or an address that isn't the usual registry, needs an answer.
- Actions in the build are pinned to a full commit, not a tag that can move: the full skill's `operations` guide.
- Your own private package names can't be claimed on the public registry: use a scope you own.

## The audit found something

For each one, worst first:

1. **Does your code reach it?** Follow it: in the running app, in the build, or only in tests? Name the call. "It's only a development package" isn't a no: those run on your machine, next to your keys.
2. **Can an attacker's data get there?** A slow pattern in a tool that only reads your own files isn't an emergency.
3. **Reached and reachable from outside:** fix it now. Update, or if there's no fix, replace it, switch the feature off, or stop the bad input before it.
4. **Not reached:** put it in the normal updates.
5. **Leaving it?** Write down why, who said yes, and a date to look again.

Never run `npm audit fix --force`, or the like, by itself: it jumps over major versions and can break or downgrade things. One update at a time, with its changelog read and the tests run.

**Already installed a bad one?** Assume every key on that machine is known. Take it off the network, replace the keys from another machine, then find out what it did.

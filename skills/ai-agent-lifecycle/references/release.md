# Going live

Merging, deploying, submitting to a store and announcing are the user's call, each time. Prepare everything, then ask.

**Before**
- **What's in it?** List what changed for people since the last version: the tag, the change list, or the date it went out. Open each one in the build and reach it the way a user would. Nothing in it, or something nobody can
  get to? Say so and stop here, but first look at the version that's out for a secret in the code and for private pages and files open while signed out.
- The whole check passed on the exact version you'll release. It already did, and nothing changed since? Then it's done. If anything changed, run all of it.
- GitHub's own checks are green on that version: `lifecycle ci`. Until then, don't ask the user to go live.
- Checks run by themselves on every pull request, and going live is one repeatable step. If not, offer `references/pipeline.md`.
- Test the build people will get, not the one on your machine: installed fresh, and updated from the last version.
- Settings, keys and permissions exist where it will run.
- Old and new can run side by side while it rolls out. Add new data fields before anything needs them, and remove
  old ones in a later release. Back up before touching stored data, and restore it once.
- No secret is in the code or its history. If the project is on GitHub, suggest turning on secret scanning with push
  protection, and CodeQL if it covers the language.
- First release, or people's data involved? Ask for the pages and files that should be private while signed out, in a copy. Then offer a security review of the whole project first:
  `references/security-project.md`.
- Going to a store? The app, the icon and the screenshots have been through `references/apps.md`.
- Write how to undo it, and try that somewhere safe.
- Support is ready: the likeliest questions have answers, the Help lines on the map are true, old help that's now wrong is fixed, and people have a way to
  write to someone.
- Someone finds out if it breaks: `references/watching.md`. `references/alerts.md`.
- Pick two or three things to watch and the number that means stop. Note what they read today.

**If people have to find out about it**
- Who it's for and the one thing it does for them, in a sentence they'd say themselves.
- The price, and what they get for it.
- Something that proves each claim: a number you measured, a screenshot, a demo.
- Where those people already are, and what the store page or front page has to show first.

**The way out depends on what it is**

| What | Release it | Undo it |
|---|---|---|
| Website or service | To a few people first, then more, or behind a switch | Turn the switch off, or put back the last version |
| App Store or Play Store app | A test group, then a gradual rollout | You can pause but not take back an installed update. Have a fix ready to submit, or a switch in the app |
| Library or package | A new version number that tells the truth about what breaks | Mark it as withdrawn and publish a fixed one. Never reuse a number |
| Something people install and run themselves | A tagged version, with steps to copy their data first | You can't do it for them. Send the steps back with the update, tried on a copy |
| Internal tool or script | Tell the people who run it | Keep the last version next to it |

**A few people first.** About 5%, then 25%, 50% and everyone. Go back at once if errors double, data is wrong or something leaks. The whole plan, and what each host can do:
`references/rollout.md`.

**A version number is a promise.** Breaks something for people who use it: the first number. New and safe: the second. A fix: the third. Not sure? Treat it as breaking. Tag it, and write what changed for them: `references/git.md`.

**Go.** Show the user the plan. Name the exact version and where it's going, so their yes is for that and nothing
else. If either changes, ask again. When they say yes, record it and only then release:

    lifecycle release "<what>" --undo "<exact steps>" --watch "<signal, and the number that means stop>" --go "<their words>"

**Right after.** Use the live thing yourself, as a new user would. Watch what you said you'd watch. If a number
crosses its line, undo first and work out why second. Then go to Monitor.

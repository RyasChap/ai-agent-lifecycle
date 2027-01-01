"""What each of the eight standalone skills is called, says about itself and carries. The rest of its text comes from the full skill."""

# name: guide = the page that becomes its SKILL.md, guides = the ones it takes along, scripts = the programs it takes along
STEPS = {
    "validate-idea": dict(
        guide="validate",
        about="Find out if an idea is worth building before any code: who the rivals are, what they cost, what their low-star reviews and people in forums complain about, and what nobody does well. Ends in go, change the idea or stop, "
              "with the evidence. Use for \"is this worth building?\", \"does this already exist?\", competitor analysis, market research, idea validation, or reading app reviews.",
        start="Still a rough idea? Shape it first: `references/idea.md`. They bring a product instead of an idea? Work out what it is first: `references/reverse.md`. A close call at the end? Ask the committee: `references/committee.md`.",
        guides="idea exporting-reviews listening reverse committee tools tracking", scripts="reviews.py"),
    "scope-project": dict(
        guide="scope",
        about="Turn an idea or a request into a clear spec before any code: who it's for, what's in, what's out, and what \"done\" means. Interviews the user one question at a time when it's something new. "
              "Use for \"interview me\", \"write a spec\", \"write a PRD\", \"what should version one do?\", or when a request could mean two different things.",
        start="Read the code first, if there is any. End by showing the goal, two to four \"done\" lines, and what's out. Then stop and wait for a yes.",
        guides="asking interview reverse map understand"),
    "design-screens": dict(
        guide="design",
        about="Decide what to draw or write down before building, then make it: a mockup to open in the browser, a diagram, docs, or none. Also restyles a screen, removes the AI-made look and makes "
              "product pictures. Use for \"mock this up\", \"design this screen\", \"make it bolder\", \"it looks AI-generated\", UI and UX design, or a landing page.",
        start="",
        guides="screens controls showcase launch-video motion restyle docs tools apps accessibility-fixes accessibility", scripts="looks.mjs accessibility.mjs"),
    "architect-system": dict(
        guide="architect",
        about="Plan how something gets built before writing it: the parts, where the data lives, what can fail, what an attacker would try, and small pieces in the right order, riskiest first. "
              "Use for system design, choosing a stack or a database, designing an API, a migration plan, threat modeling, or splitting a big feature into small pull requests.",
        start="Don't write product code yet. If it touches money, sign-in, people's data, deletion or outside code, show the user the plan and wait for their yes. A close choice that's hard to undo? Ask the committee: `references/committee.md`.",
        guides="interview api moving shaping stories support tools watching logs map connect rollout committee tracking halfway reviewer security ux operations "
               "security-fixes packages checks/personal checks/ai checks/data checks/local checks/secrets checks/web"),
    "code-feature": dict(
        guide="code",
        about="Build one small working piece with a test that would have caught the problem: understand the code first, reach every caller, and write less. Use to add a feature, fix a bug, change code you don't know, "
              "refactor safely, simplify, make it faster, or write tests that prove something.",
        start="One piece at a time. No plan? Say in a line what \"done\" looks like, something a person can watch happen, and build that. A screen: `references/screens.md`. An API others will call: `references/api.md`. AI inside the product: `references/evals.md`. A new package: `references/packages.md`.",
        guides="testing playwright guardrails fix hard-bugs git halfway impact patterns refactor shaping simplify understand browser screens security-fixes speed-fixes accessibility-fixes packages accessibility speed numbers api moving evals connect",
        scripts="looks.mjs accessibility.mjs speed.mjs"),
    "inspect-changes": dict(
        guide=None,  # its text is step 6 of the full skill
        about="Prove a change works before it's merged. Runs the full check once, finds tests that were weakened or skipped to get a pass, runs the new tests on the old code to see if they prove anything, tries it by hand, "
              "then has fresh agents review it for correctness, security, UX and operations. Use for \"review this PR\", code review, security review, \"is this ready to merge?\", or checking an AI agent's work.",
        start="",
        guides="review reviewer security ux operations support testing playwright guardrails browser driving halfway impact attack security-project accessibility fix hard-bugs map design stories standards "
               "security-fixes accessibility-fixes packages checks/personal checks/ai checks/data checks/local checks/secrets checks/web",
        scripts="lifecycle.py looks.mjs accessibility.mjs doors.py"),
    "release-safely": dict(
        guide="release",
        about="Get something live with a way back: checks before release, CI/CD, a rollout to a few people first, what to watch, the number that means stop, and an undo you've tried. Use for \"deploy this\", \"ship it\", "
              "\"set up CI/CD\", an App Store or Google Play launch, a version number and changelog, a staged rollout, or a launch checklist.",
        start="",
        guides="alerts apps store git pipeline rollout security-project security attack operations halfway reviewer ux support watching logs outage seo moving tracking security-fixes packages checks/personal checks/ai checks/data checks/local checks/secrets checks/web",
        scripts="doors.py"),
    "monitor-launch": dict(
        guide="monitor",
        about="Find out how a launch really went and what to do next: what broke, what people say in reviews and support messages, and what they really do. Use after a release, for \"did it work?\", "
              "\"what should I fix or build next?\", reading user feedback or app reviews, setting up error tracking, logs, alerts or analytics, or when something is broken for users right now.",
        start="Lead with whether the release did what it was for. Reading reviews? Steps 3 to 6 of `references/validate.md` show how. Found the cause of a bug, or need to? `references/fix.md`.",
        guides="validate exporting-reviews listening connect moving outage rollout tools watching alerts logs map fix", scripts="reviews.py"),
}

INSPECT = """# Is it really done?

An agent says it's done. This is how you find out: use it, run the checks, look for checks that were made weaker, and let someone who didn't write it read it.

`lifecycle` below means `python3 <this skill's folder>/scripts/lifecycle.py`. It needs Python 3.9 and a git repository, and keeps its notes in the project.

**Only want an opinion on a pull request, a branch or somebody else's work?** Read `references/review.md`. It changes nothing and needs none of the steps below.

## Open it

- `lifecycle init`, once per project. Check that the commands it found really test the project.
- `lifecycle start "<what the change is for>" --done "<something you can watch happen>" --base <main branch>`, with two to four `--done`. With `--base`, everything since the branch began counts, so it works on code that's
  already written. Is a task open already? Carry on with that one: `lifecycle next`.
- It asks about mockups, diagrams and docs. Nothing to add? `lifecycle design rest --skip "<why>"`.
- `lifecycle risk` says how risky it is. High? Show the user what it does and record their answer: `lifecycle approve "<their words>"`. Never write that for them.

## Prove it

"""

INSPECT_END = """
## When to stop

Exit code 3 means stop: the same failure three times, or three rejections in a row. Tell the user what you tried, what you think the cause is, and what you need. Never weaken a test, waive a check or record an
approval just to get past one. If a check is wrong, say so and let the user decide.

**Lost, resumed or compacted?** `lifecycle next`.

Lead with a yes or a no. Then what must change, worst first, and what nobody checked.
"""

ALONE = """
## This skill on its own

It's the %(step)s step of [AI Agent Lifecycle](https://github.com/RyasChap/ai-agent-lifecycle), and it works alone. Something missing from an earlier step? Do the smallest version yourself, say so in a line and go on.
The steps are Validate, Scope, Design, Architect, Code, Inspect, Release and Monitor, if a guide names one.

- Open a guide in `references/` only when you need it.
- "The full skill's guide" means one that isn't here. Go on without it, and don't tell the user to install anything. They ask for the rest? `npx skills add RyasChap/ai-agent-lifecycle`
- Notes go in `.ai-agent-lifecycle/` in the project, so the other steps can read them. Make a file only when you need it. Somebody else's project, or a team's? Ask before you add any.%(names)s
"""

# Wording that only fits the full plugin.
OWN = {
    "committee": [("**The user wants the committee to decide while they're away?** `lifecycle used --decide-by committee`, once. The script then holds you to it.",
                   "**The user wants the committee to decide while they're away?** Then it sits for every choice that isn't routine, and you write down what each seat said."),
                  ("is on the list under\n\"Deciding without stopping\" in `SKILL.md`, and", "touches\nmoney, sign-in, personal data or deleting things, and")],
    "ux": [("`looks.mjs` beside this skill compares them across every screen you give it.",
            "Compare the height, corners and text of every button, field and picker across the main screens.")],
    "release": [("GitHub's own checks are green on that version: `lifecycle ci`.", "GitHub's own checks are green on that version: `gh pr checks`.")],
    "design": [("Note each one in the task, made or skipped, with the reason:", "Tell the user about each one, made or skipped, with the reason:"), ("note in the task that it was their choice.", "don't change it back later.")],
    "pipeline": [("- **By hand:** `/lifecycle:review` before each merge.", "- **By hand:** ask for a review before each merge.")],
    "tracking": [("This version of AI Agent Lifecycle is only guides. No program runs, counts or stops anything, so", "No program keeps track of this for you, so"),
                 ("developer, same session, not independent: approve", "developer, fresh agent: approve"),
                 ("Take the seats yourself, one after the other. Small, and not high risk? One read of the change that covers every seat. High risk, or 5 points and up? A read of its own for each seat, from the start, and suggest an independent review.",
                  "Small, and not high risk? One fresh agent takes every seat, one after the other. High risk, or 5 points and up? One fresh agent each, started together. No agents? Take the seats yourself, and say it wasn't independent."),
                 ("So for high risk, suggest that the user opens a new session, one that hasn't seen this conversation, and pastes this. Fill it in,", "So give this to a fresh agent, or a new session, that hasn't seen this conversation. Fill it in,"),
                 ("They don't want to? Say in\nthe report", "Nobody independent looked? Say in\nthe report")],
}

# Tools worth recommending

Good first picks for someone who doesn't have one yet. **What the project already uses wins,** and so does the user's own choice. Recommend one for the job at hand, say why
in a line and what it costs them, and let them decide. Read the tool's current pricing and docs first: plans change. Checked December 2026.

| Job | Try first | Good to know |
|---|---|---|
| See how good products look | [Mobbin](https://mobbin.com), [Refero](https://refero.design), [ScreensDesign](https://screensdesign.com), [21st.dev](https://21st.dev), [SaaSpo](https://saaspo.com), [Land-book](https://land-book.com), [Toolfolio](https://toolfolio.com) | See "Looking at other products" below |
| Make a launch video or a moving demo | [Remotion](https://www.remotion.dev), [HyperFrames](https://github.com/heygen-com/hyperframes), [Motion Canvas](https://motioncanvas.io), [Rive](https://rive.app), [Prompt Motion](https://prompt-motion.com) for ideas | `references/showcase.md`. Plain HTML and CSS is often enough on a web page |
| Read rivals' reviews | Appfigures, AppFollow | the full skill's `exporting-reviews` guide |
| Hear what people say outside the stores | Hacker News, Stack Exchange and GitHub, which have free APIs | the full skill's `listening` guide. [Agent Reach](https://github.com/Panniantong/Agent-Reach) only for an agent with no web search |
| Run the tests on every change | [GitHub Actions](https://github.com/features/actions), [GitLab CI/CD](https://docs.gitlab.com/ci/), [CircleCI](https://circleci.com), [Buildkite](https://buildkite.com), [Bitrise](https://bitrise.io) | Use the one that comes with where the code lives. Bitrise is made for phone apps, and Buildkite can run on your own machines |
| Put a website or web app online | [Vercel](https://vercel.com), [Netlify](https://www.netlify.com), [Cloudflare](https://www.cloudflare.com), [Render](https://render.com), [Railway](https://railway.com), [Fly.io](https://fly.io) | See "Which host?" below |
| Database, sign-in and files | [Supabase](https://supabase.com), [Firebase](https://firebase.google.com), [Neon](https://neon.com), [Convex](https://www.convex.dev), [PlanetScale](https://planetscale.com), [MongoDB Atlas](https://www.mongodb.com/atlas) | See "Which database?" below |
| Hear about errors | Sentry, Rollbar, Better Stack, GlitchTip or [BugSnag](https://www.bugsnag.com) | See "Which error tracker?" below. The first four are free to start |
| Release to a few people first | What the host has, or a switch from PostHog | the full skill's `rollout` guide |
| See what people do | PostHog, Microsoft Clarity, Google Analytics, [Mixpanel](https://mixpanel.com), [Amplitude](https://amplitude.com) or [Plausible](https://plausible.io) | See "Which analytics?" below. The first three are free to start |
| Look inside a finished app | [REA](https://github.com/morluto/rea), with [Ghidra](https://github.com/NationalSecurityAgency/ghidra) for compiled programs | Only for a product they own or may open: the full skill's `reverse` guide |
| Build inside Salesforce, Shopify, HubSpot and the like | That product's own command line and MCP server | the full skill's `platforms` guide |

Something small needs less. One page with no accounts needs no database. A command-line tool needs no host.

## Looking at other products

Use these at Validate, to see how rivals handle the same moment, and at Design, before the first mockup.

- **Mobbin:** real screens and whole flows from phone and web products. The widest start. Search and flows need a paid plan.
- **Refero:** real websites and web products, and their styles. Good for a landing page, a dashboard or a site.
- **ScreensDesign:** recordings of iPhone apps, good for first-run screens and paywalls. Its revenue figures are estimates, so don't quote them as facts.

- **21st.dev:** app screens, websites and ready React parts. It has a command line and an MCP server, and a free plan with limits.
- **SaaSpo:** websites of software products, sorted by landing page, pricing page and first screen. Free to browse.
- **Land-book:** websites of every kind, down to single sections and headlines. Free with limits.
- **Toolfolio:** a directory of tools, MCP servers and skills. Go there to find a tool, not a screen.

The user can browse all of them. The first three have an MCP server too, so an agent can search them. That needs a paid plan and the user's sign-in: the full skill's `connect` guide.

1. Pick the one moment that matters, such as signing up, the empty first screen or paying. Look at three to five products doing it.
2. Write down what they share, what each does better, and what all of them get wrong. Link each one.
3. Borrow the idea, never the artwork, the words or the exact layout. Then follow `references/screens.md`, so it looks like this product and not an average of the others.

No account? Use the rivals' own websites and store screenshots.

## Which host?

| | Good for | Know before you pick |
|---|---|---|
| **Vercel** | Next.js and most web front ends. A preview for each pull request | The free plan is for personal use only, not for making money |
| **Netlify** | Small sites, with forms and previews | Each release uses up some of the free monthly credits |
| **Cloudflare** | Pages many people read, close to where they are | Server code runs in its own environment, so check that your packages work there |
| **Render** | A server, a database and a background job in one place | Free servers fall asleep when nobody visits |
| **Railway** | The same, with very little setup | A short trial, then paid |
| **Fly.io** | Servers near your users, from a container | More to set up |

Unsure? The one that fits what the project is built with, and that the user already has an account for.

## Which database?

| | Supabase | Firebase |
|---|---|---|
| Kind | PostgreSQL: tables that link to each other, and SQL | Firestore: documents, no joins |
| Fits | Orders, bookings, teams, reports, anything you'll ask new questions of | Chat, live updates, phone apps that must work offline |
| Leaving | It's standard Postgres, so the data moves easily | The data's shape has to be redone |
| **Set this first** | Row level security on every table. Tables made in a migration don't get it by themselves | Security rules. Never ship the open test rules |

**The others, when there's a reason:** Neon is Postgres on its own, with a copy of the database for each branch. Convex keeps every open screen up to date, with the logic in TypeScript. PlanetScale is for MySQL or Postgres that has to grow
very large, and is paid. MongoDB Atlas is for a project that already uses MongoDB.

Unsure? Supabase for most websites and web apps. Whichever you pick, sign in as a second user and try to read the first one's data before anyone else gets in:
the full skill's `checks/data` guide. Look up what the free plan does to a quiet project, and set a spending limit where there is one.

## Which error tracker?

Each one tells you what broke, for whom, in which release, with the trace. One is enough.

| | Good for | Free each month |
|---|---|---|
| [Sentry](https://sentry.io) | Most projects. The widest choice of languages, and links to the change that caused it | 5,000 errors, one person |
| [Rollbar](https://rollbar.com) | A team on the free plan, since it doesn't count people. Groups errors well | 5,000 errors, 30 days kept |
| [Better Stack](https://betterstack.com) | Errors, logs, checks from outside and alerts in one place | 100,000 errors, 3 GB of logs kept for 3 days, 10 checks. Its free plan is for personal projects |
| [GlitchTip](https://glitchtip.com) | Open source, and you can run it on your own server. It understands what Sentry's own code sends | 1,000 events hosted, or your own server |

BugSnag, from SmartBear, is strong on phone apps and shows how many sessions had no crash. Look up its current plans.

Unsure? Sentry. Already on PostHog? It collects errors too, so start there.

**Set these up the first day:** the release number on every error, the source maps or symbols so a trace shows real lines, personal details taken out before they're sent, and one alert for an
error it has never seen. Then cause one on purpose and see it arrive. Logs are a separate job: the full skill's `logs` guide.

## Which analytics?

Pick by the question, and start with one.

| You want to know | Pick | Free |
|---|---|---|
| **What people do in the product:** where they stop, who comes back, which feature nobody opens | [PostHog](https://posthog.com). Web and phone apps. Also has recordings, surveys and error reports | Each month: 1 million events, 5,000 recordings, 100,000 errors. No card |
| **Where people get stuck on a page** | [Microsoft Clarity](https://clarity.microsoft.com). Heatmaps, recordings, and clicks on things that don't work | All of it, with no traffic limit |
| **Where visitors come from,** and whether an ad or a search paid off | [Google Analytics](https://analytics.google.com). For phone apps, it comes with Firebase | The standard version |

Mixpanel and Amplitude answer the same questions as PostHog, for teams that live in reports. Plausible counts visits without cookies, and is paid after a trial.

Unsure? A product with accounts: PostHog. A website, shop or landing page: Clarity, plus Google Analytics if they advertise. Sentry goes with any of them,
because it says why something broke. PostHog, Clarity, Google Analytics and Sentry each have an MCP server, so you can read the numbers yourself: the full skill's `connect` guide, read only.

**Before you add one**
- **It's the user's decision.** Say what it records and where that goes. A product that promises no tracking keeps the promise: use a feedback link and
  store reviews instead.
- **Permission from visitors.** Many countries want a yes before tracking starts. Load it after that yes, and name the tool in the privacy policy.
- **Never record personal info:** no names, emails, typed text or secret links, in events or in page addresses. Hide what people type in recordings, then watch one to check.
- **Three to five events, not fifty.** Take them from the spec: the main task started, finished, and failed. One is the number this release is meant to move.
- **Prove it works.** Do the task yourself, see each event arrive once, then leave your own visits out.

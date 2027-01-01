# Building in Power Platform

Read `references/platforms.md` first.

**Start.** Ask how the work gets into git here: Dataverse Git integration, or someone exporting and unpacking the solution. That decides what you may edit.

| In the project | What you can do with it |
|---|---|
| Canvas app screens, `*.pa.yaml` | [Read and review them. Edits to unpacked files are ignored](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/power-apps-yaml). Give the user the exact formula, the control and the property, and they paste it in Power Apps Studio. Only with Git integration can they be edited outside it |
| Flows, tables, roles and settings in an unpacked solution | Small edits, packed and imported into the development environment. Never straight into production |
| Code components and plug-ins | Ordinary code, with ordinary tests |

**The check.** `pac solution check --path <solution.zip>` looks for known problems. It sends the solution to Microsoft's checker, so ask the first time. For the app itself, use [Playwright](https://learn.microsoft.com/en-us/power-platform/developer/playwright-samples/overview).
Test Engine was given up by Microsoft in April 2026. None of it here? Say that nobody has run the app, and list what to try.

**What goes wrong most**

| Mistake | Do this |
|---|---|
| A formula the data source can't work out itself, such as `Year()` on a column. [The app takes the first 500 rows and searches only those](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/delegation-overview) | Compare the plain column with a value. Set the data row limit to 1 while testing, and the mistake shows at once |
| An address, a site or a mailbox typed into an app or a flow | [An environment variable](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables), and connection references for sign-ins |
| Hiding a button is the only thing that keeps people out | Security roles in Dataverse. Try it as an ordinary user |
| A flow that fails and nobody hears | A branch that runs after a failure and tells someone, and a safe second run |
| Someone edits in production | Bring it back to development first, or the next release and that edit will fight |

**Going live.** [Unmanaged in development, managed everywhere else](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm). Show the user what's in it and get a yes. Name the environment in every command. **Deleting a managed solution deletes the data in its
tables,** so that's never the way back. Keep the last managed file, and back the environment up first.

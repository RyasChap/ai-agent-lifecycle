# Building inside another product

Salesforce, Shopify, HubSpot, ServiceNow, Power Platform, Jira, and anything else where the code runs on someone else's system. The eight steps stay the same. What changes is where the code lives,
how it's tested and how it goes live. Checked December 2026. These tools change often, so read the product's own page before you run its commands.

## Answer these six first

Write the answers in the spec. For a product that isn't in the table below, they're all you need to start.

1. **What does it already do?** A setting, a built-in feature or an app from its store beats code that someone has to look after.
2. **Which copy is safe to work in?** A sandbox, a test store, a developer account. No safe copy? Make one before anything else.
3. **What's the official way in?** Its command-line tool first, then its own MCP server or plugin, then a connector the user already has. All three use the user's sign-in, so they can do what that person can.
4. **How does the work get into git?** If people also click changes together on the live system, bring those down first. Otherwise your next release wipes them out.
5. **How is it tested, and where?** Some tests run only inside the product. Find a check that changes nothing there.
6. **What are the limits, and what's the way back?** Calls, time, records. Many of these products have no undo, so keep the last version ready to send again.

| Product | Command line | For agents | Safe place to work |
|---|---|---|---|
| **Salesforce** | `sf` | [Salesforce DX MCP server](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-mcp.html) | A sandbox or a scratch org |
| **Shopify** | `shopify` | [Shopify AI Toolkit](https://shopify.dev/docs/apps/build/ai-toolkit), a plugin for Claude Code, Codex and Cursor | A development store |
| **HubSpot** | `hs` | [Developer MCP server](https://developers.hubspot.com/docs/developer-tooling/local-development/developer-mcp/tools) | A developer test account |
| **ServiceNow** | `now-sdk` | [ServiceNow SDK](https://servicenow.github.io/sdk/getting-started), with its own skills for agents | A personal developer instance |
| **Power Platform** | `pac` | [MCP server built into `pac`](https://learn.microsoft.com/en-us/power-platform/developer/howto/use-mcp) | A development environment |
| **Jira and Confluence** | `forge` | [Forge MCP server](https://developer.atlassian.com/platform/forge/forge-mcp/). It answers questions and runs nothing | The development environment, then staging |

## Rules for all of them

- **Name the target every time.** Never lean on a default account: it may be the live one. Look at which one you're signed in to before the first command.
- **The live system is off limits** without a yes for that exact step, reading included when it holds customers' records. Give an MCP server one test account, never all of them.
- **Real customers' records don't leave.** Test with made-up ones, and don't paste rows into the chat.
- **Ask for the least access,** in the app's own permissions too. Every extra one is a question from the customer's security team.
- **Try it as an ordinary user.** You're probably signed in as an administrator, who sees everything. Most access bugs show only to the others.
- Clicked-together parts, such as flows, forms and automations, count as code. Bring them into git, review them and test them.
- **A telling sign of trouble:** a script that calls the live system in a loop. Work in batches, and stop at the first error.

## Salesforce

**Start.** `sf org login web --alias my-sandbox`, which the user does. Then `sf project retrieve start --target-org my-sandbox` brings down what's there. Is there a flow, a validation rule or a trigger on the same object already? Read it before you add another.

**The MCP server** is set up by the user from [Salesforce's own page](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-mcp.html). Give it one org, by name, and only the parts you need: metadata, testing and
code analysis. Never `ALLOW_ALL_ORGS`. No MCP server? `sf` does all of it.

**The check.** Apex tests run inside an org. `validate` runs them against your files and saves nothing, so it can run as often as you like. Use it as the full check:

```text
sf project deploy validate --source-dir force-app --test-level RunLocalTests --wait 25 --target-org my-sandbox
```

Lightning web components with Jest tests? Run those first.

**What goes wrong most**

| Mistake | Do this |
|---|---|
| A query or a save inside a loop | Collect first, then one query and one save. The limits are 100 queries and 150 saves for each transaction |
| It works for one record | Test with 200. Imports and other tools send them in groups |
| Everyone can see everything | `with sharing` on the class, and `WITH USER_MODE` on the query. Before API version 67, Apex ignores the user's own permissions unless you ask |
| Tests that only reach 75% | That's what Salesforce asks for, not proof. Assert the result, and add one test as a user who isn't allowed |
| Tests that lean on the org's data | Make the records inside the test |
| An Id or an address typed into the code | Look it up by name, or keep it in custom metadata |

**Going live.** Validate against production, show the user the result, and get a yes. Then `sf project deploy quick --job-id <id> --target-org <production>` sends exactly what was checked, within 10 days. It replaces what's there without merging. Deleting
fields or objects goes in its own release, after a backup, because their data goes too. To undo, send the last version from git the same way, so retrieve and commit it before you start.

## Then

Going live is `references/release.md`, and access is `references/security.md`. Put the target's name and how to run its tests in `references/driving.md`'s file, so the next session doesn't have to ask.

# Building in Salesforce

Read `references/platforms.md` first.

**Start.** `sf org login web --alias my-sandbox`, which the user does. Then `sf project retrieve start --target-org my-sandbox` brings down what's there. Is there a flow, a validation rule or a trigger on the same object already? Read it before you add another.

**The MCP server,** with one org and only the parts you need:

    npx -y @salesforce/mcp --orgs my-sandbox --toolsets metadata,testing,code-analysis --no-telemetry

Not `ALLOW_ALL_ORGS`. No MCP server? `sf` does all of it.

**The check.** Apex tests run inside an org. `validate` runs them against your files and saves nothing, so it can run as often as you like:

    lifecycle init --full "sf project deploy validate --source-dir force-app --test-level RunLocalTests --wait 25 --target-org my-sandbox"

Lightning web components with Jest tests? Put `npm test && ` in front.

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

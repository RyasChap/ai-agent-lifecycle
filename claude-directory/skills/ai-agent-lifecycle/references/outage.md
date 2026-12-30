# When it's broken for people right now

Make it stop first. Understand it second.

1. **Say what's happening** in a line: who is affected, since when, and what they see. Is it getting worse? If data is being lost or
   exposed, stopping that comes before keeping the product up.
2. **What changed last?** A release, a setting, a key that ran out, an outside service. `.ai-agent-lifecycle/releases.md` has the undo
   steps.
3. **Stop the harm the quickest safe way:** undo the release, or turn the feature off. A new fix written under pressure is the last
   choice. Show the user the exact step and get a yes: this is their product, live. Check first that undoing won't lose what people
   saved since.
4. **Keep the evidence.** Copy the logs and note the times before anything restarts.
5. **If someone got in:** replace the keys and end the sessions they could have used, and keep the logs. Tell the user early that they
   may have to notify people within a set time, and that a lawyer can say. Don't guess at the law.
6. **Tell people.** Draft two honest sentences: what's wrong, and when they'll hear more. The user sends it.
7. **Check it's really over** by using it as a customer would, and by the number that went wrong.

Then fix the cause as a normal task from Scope, with a test that would have caught it. Write down in `releases.md` what happened,
why it got through, and the one check that would have stopped it. No blame. Did an alert tell you, or a user? If it was a user, add the alert: `references/alerts.md`.

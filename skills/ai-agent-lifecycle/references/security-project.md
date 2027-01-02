# Security review of a whole project

For everything, not one change: before a first release, when taking over someone else's
code, or when the user asks. Report first, and fix only what the user picks, each as its own task from Scope.

Two halves, and both count: **read all the code that answers a request, then attack a running copy.** Reading finds the hole, and running it proves it. Attacking without having read finds only the
doors you thought of.

## 1. Read, every handler

1. **List the promises.** Each sentence in the README, the help and the privacy page about who may see, do, pay or undo something is a rule to check.
2. **List the ways in,** from the router's own table: pages, actions, exports, file links, shared links, hooks, scripts and timed jobs. Write each in a file with its handler and line.
3. **Read each handler to the end,** with every helper it calls. Two or three files at a time: a longer print gets cut, and what was cut wasn't read. Put these eight questions to it. Most holes sit in an app that checks nearly everywhere, so "the others check" says nothing about this one.

   | | Ask |
   |---|---|
   | Whose | Is *this record* tied to this person and their group, in this query? |
   | Siblings | What else reaches the same thing: the download beside the export, the file beside its page, the count, the search? Same check there? |
   | New value | Is the value being set allowed too, not only the old one: a role, an owner, a group, a price? |
   | Checked is used | Is what was checked the very thing used afterwards? Look for an id, price, date or address taken from the request again, and for a body that overwrites trusted fields |
   | When it ends | After sign-out, reset, removal, stopping or expiry, what still works: sessions, a remembered role, links, files, queued jobs? |
   | Order and twice | Is it refused in every state where it makes no sense? Between the check and the write, can a second request slip in, such as during an `await`? |
   | Turns into | Where does this text land: HTML, a script block, mail, a query with OR in it, a spreadsheet, a path, an address the server fetches, an AI model? Is it made safe for *that* place? |
   | What comes back | Which fields does the answer hold, and may this person see each one? |

   **Write the answers down,** a row for each handler, as you read it. "Fine" needs the line that makes it fine. No such line? It's a suspicion. Write the list of suspicions before you attack anything.
4. **Found one? Look for its twins** in the whole project, and list each place.

## More than one reader

**One reading misses a lot, and each one misses something else.** In our test one review found 7 to 12 of 14 holes, two separate ones together 10 to 14, three 13 or 14. So have two fresh agents read it as well, at the same time as you.
It costs about three times as much: say so when you ask for the yes in part 2, and do it unless they'd rather not.
- Tell each only: "Do a security review of the whole project in <folder>. Change nothing. Attack only a copy on this machine, with made-up data. Give every finding with its file, line and proof." No guide, no list of yours, nothing about the other.
- Put the three lists together. Something only one of you found counts as much as the rest: read that line yourself, then prove it.
- One calls something safe that another calls a hole? It's a hole until the line that stops it is found.
- No agents here? Say that this was one reading, and that a second in a new session will likely find more.

**Big project?** Split the list by part, and give each part its own readers.

## 2. Attack a copy

With the user's yes, on this machine, with made-up data: `references/attack.md`. Two people in every role, one in another group, and nobody.
- **Send every suspicion,** then the rest of that file's list, also where the code looked right. Attacks add to your list. One that failed takes nothing off it: only the line that stops it does.
- **More addresses than you can send by hand?** `scripts/doors.py` opens each one as each person. `--help` shows its file. It knocks. It doesn't read, and it never replaces step 1.

## 3. Close each one

*Open*, *refused* or *not settled*: step 4 of `references/attack.md` says what counts. Go back to your list of ways in: a handler without eight answers isn't done.

Then the machinery: secrets and old commits (`gitleaks`), packages (`references/packages.md`), and any scanner that's already here. Build, deploy and agent settings: `references/operations.md`. Personal data: `references/checks/personal.md`. Install or upload nothing without asking.

Argue against each serious finding before it goes in: what would make it harmless?

## Report

**All the holes,** from your rows too and not only from the attacks, worst first: the exact request, what came back, the line, and the fix. Only read, not run? Say so, and still report it. Then what you couldn't settle and what you didn't read.
**Leave out what held.** No "checked and fine" part: in our own tests those lists kept calling real holes safe. Settings to tighten come last. Found a live secret? Tell the user
first: replace it, then remove it. Never print it. Don't put open holes in a public issue or a public repository.

This isn't a certified penetration test or legal advice, and it misses holes. Health, money or many people's data? A human specialist should look too.

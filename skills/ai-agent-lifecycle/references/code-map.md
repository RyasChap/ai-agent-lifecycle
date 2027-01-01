# The code map

`lifecycle map --code` maps the code with [graphify](https://github.com/Graphify-Labs/graphify), and `lifecycle start` refreshes it each time after that. The files stay on
this computer, out of git. If graphify isn't installed, it prints the one line that installs it. That's a new program on the user's machine, so
ask once, at setup: say what it does and that it's free. If they say no: `lifecycle used --no "code map"`, and plain search does the job.

- `graphify outline <file>` lists what's in a file, so you can open the part you need. `graphify callers <name>` lists who calls something, then compares
  with a text search if `rg` is installed. Use that one: `affected` and `query` leave callers out and don't say so.
- **It's a guess at where to look, never proof.** "Nothing uses this" needs a text search too, before you change or delete it.
- **It doesn't notice when it's old.** After switching branches or a big change, run `lifecycle map --code` again.
- Code stays on this computer. `/graphify` also sends documents and pictures to the AI model, and the hosted version is an online account. Ask first.
- `graphify claude install` adds hooks and tells agents not to search again. You don't need it.

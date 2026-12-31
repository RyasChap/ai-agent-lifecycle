# Desktop and mobile apps, tools you run by typing, and scripts

- **Commands.** Arguments go in a list, never one string of text. A file name that starts with a dash can be read as an option, so
  mark where the options end. *(A05)*
- **Paths and links.** `..`, absolute paths, links swapped in between checking and opening, and names inside archives that climb out of
  the folder. *(A01)*
- **Files from strangers.** Every document, image and archive is hostile. Limits on size, depth and expansion. Parsing kept away from
  anything valuable where the platform allows it. No unsafe loading such as `pickle` or `yaml.load`. *(A08)*
- **Temporary files.** Made with the system's safe function, readable only by this person, and removed after a crash too. *(A01)*
- **What's stored.** Secrets go in the safe place the system has for them, not in preferences, plain files or logs. *(A04)*
- **Doors into the app.** Links with its own scheme, dropped files, the clipboard, local web servers, and messages from other
  apps. Who can send one, and what can it make the app do? *(A01, A06)*
- **Permissions.** Only those it needs. Sandbox and hardened settings are on, and each exception has a reason. *(A02)*
- **Libraries and updates.** Loaded only from trusted folders. Updates come over HTTPS and are checked for a valid signature. *(A03, A08)*
- **Embedded web pages.** Outside pages can't reach the app's own functions. *(A05)*
- **Data someone can edit.** Settings, paid keys and saved files can be changed by hand. Nothing important trusts them blindly. *(A08)*
- **Overwriting.** Saving is all or nothing, and never replaces a file without asking. *(A10)*

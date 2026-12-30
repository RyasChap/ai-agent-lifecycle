# Secrets, passwords and what gets committed (every project)

- **Files git should ignore.** Are the files with local settings and keys, certificates, local databases, backups and build output ignored? Then look at what's
  really tracked. Ignoring a file that's already committed does nothing. An example
  settings file should hold no real values. *(A02)*
- **Secrets in code or history.** Keys, passwords and tokens in source, tests, config, logs, or old commits. One that was ever
  committed has to be replaced, not only deleted. *(A04, A07)*
- **Secrets in what ships.** Anything in a browser bundle, an app or a public repository can be read by anyone. *(A02)*
- **Passwords.** Stored with Argon2id, scrypt or bcrypt, or PBKDF2 where rules require it, and a salt per user. Never plain,
  encrypted so they can be read back, or hashed with MD5, SHA-1 or bare SHA-256. Check the settings against the OWASP Password
  Storage Cheat Sheet. No default or shared passwords. *(A04, A07)*
- **Random values.** Tokens, reset codes and session ids come from the system's secure source, not `random` or `Math.random`.
  Secrets are compared in constant time. *(A04)*
- **Encryption.** A known library with current settings. No home-made scheme, fixed key, reused nonce or ECB. Is certificate
  checking on everywhere? *(A04)*
- **Logs and errors.** No password, token, card number or personal data in them. Failed sign-ins and refused access are logged
  without those. *(A09)*
- **Failing.** If a check throws or times out, is the answer "no"? *(A10)*

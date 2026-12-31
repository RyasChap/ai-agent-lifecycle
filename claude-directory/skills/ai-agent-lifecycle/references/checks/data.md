# Databases

- **SQL injection.** Values go in as parameters. Names of tables, columns and sort orders can't be parameters, so they come from a
  fixed list. Look at raw queries inside an ORM, `LIKE` patterns, and stored text used later in another query. *(A05)*
- **NoSQL injection.** In MongoDB and similar, a password sent as an object that means "not empty" turns a value into an operator. Is each value checked to
  be plain text or a number before it's used? Watch for whole request bodies passed as a filter, and for operators that take
  a pattern or run code. Being "not SQL" isn't protection. *(A05)*
- **Foreign keys.** Do the links between tables exist in the database, not only in the code? Are they switched on? SQLite ignores
  them until each connection runs `PRAGMA foreign_keys = ON`. What does deleting a parent do: refuse, clear or cascade, and is
  that on purpose? Can someone attach their record to another person's by sending that person's id? *(A01, A06, A08)*
- **Other rules in the database.** Unique, not null and range checks for anything that must never be wrong. Two requests at the same time
  can both pass a check made only in code. *(A06)*
- **All or nothing.** Steps that belong together are in one transaction. Money and stock can't be spent twice at once. *(A06, A10)*
- **Whose rows.** Every query is limited to the right person or company. Row-level rules are on for every table a client can reach
  directly, such as with Supabase or Firebase, and tested as another user. *(A01, API1)*
- **Access.** The app signs in with only the rights it needs. The database isn't open to the internet. *(A02)*
- **Copies.** Backups, exports and test data hold the same secrets. Are they protected, and does deletion reach them? *(A04)*

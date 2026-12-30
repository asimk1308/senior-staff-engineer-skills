# Migration checks

Use only the parts that fit this change.

**Migration.** Find the database, its version and the exact statement first, since the rules differ. Check that version's docs if you aren't sure, and never apply one database's rule to another.
- **Lock and rewrite:** does the statement block reads or writes, copy or rewrite the table, or scan it all? How big is the table? Usual suspects: changing a type, setting `NOT NULL`, adding a foreign key, building an index.
- **Fail loudly:** use the option that refuses to run the slow way, or the online way, if there is one.
- **Waiting:** even an instant change waits behind a long open transaction, and new queries then queue behind it. Set a short lock timeout and retry. Long rebuilds can also delay replicas.
- **Stopping halfway:** if schema changes can't be rolled back in a transaction, a script with several statements can stop half done. One change per script, safe to rerun.
- **Existing rows** that break the new rule: found and fixed first?
- Migrations at app startup: what if an instance is killed halfway, or it takes longer than the startup limit?
- Backfills run in small batches, can resume, and stay out of startup.
- **MySQL (InnoDB):** ask for `ALGORITHM=INSTANT`, or `ALGORITHM=INPLACE, LOCK=NONE`. Most type changes copy the table and block writes. Each DDL statement commits by itself.
- **PostgreSQL:** build indexes with `CONCURRENTLY`, outside a transaction. Add foreign keys and checks as `NOT VALID`, then validate. Most type changes rewrite the table under a full lock.
- **No fixed schema:** old records keep the old shape, so the code must read both.

**Across tenant databases,** if each tenant has its own
- One test tenant first, then a few small ones, then the rest, with a cap on how many run at once.
- What happens at a failure on tenant 40 of 200: stop or continue? Does the app work for both migrated and unmigrated tenants meanwhile?
- How do we list which tenants are done, failed or pending, and is a rerun safe?
- Do tenants created during or after the rollout get the new schema? Has any tenant drifted from the standard one?

# Larrynator 3: connection provider (all Proposed)

**Invariant:** request code holds a connection only if, for this checkout, database(c) was selected and customer c was set and confirmed. c comes only from the authenticated session (jobs: from the job's own work item), never from a request parameter.

```
acquire(identity):
  c     = identity.customer           else REFUSE
  route = lookup(c)                   # explicit SHARED | DEDICATED(db)
          error or no entry           -> REFUSE (never default to SHARED)
  conn  = pool[route].take()
  set(conn, c)                        fail -> DISCARD, REFUSE
  confirm(conn) == (route.db, c)      else -> DISCARD, REFUSE
  -> IN_USE(c)
IN_USE:   no re-set, no change of c, no hand-off to another request
          new transaction -> set + confirm again, if the setting is transaction-bound
release:  clear ok and no error       -> IDLE
          anything else               -> DISCARD
IDLE:     contents untrusted; the next acquire always sets again
REFUSE:   request errors; no query runs, no unprovided connection
```

- **F-01/F-14:** ship set-failure → DISCARD + REFUSE now, ahead of either proposal. A dead request never reaches `release`, so safety rests on set + confirm at acquire and on unset returning nothing.
- **F-04:** dedicated databases run the same transitions, schema and rules; only `lookup` differs.
- **F-15:** test whether ordinary query code can change the setting. If it can, the rules guard against forgotten filters only, not against injected or buggy re-setting; record that limit.

**Gate G-1 (blocks adopting B):** on a one-connection pool last used by customer X, run as Y an unfiltered read and write through: set failure; confirm mismatch; skipped set; crash before release; clear failure; lookup error; second transaction; retry/background path; in-request re-set. Cell count 9. Pass: zero X rows read or changed in all 9, and the success control returns and writes Y's rows. To test, not assumed: whether the setting persists, can be read back, can be transaction-bound, and what unset returns.

**Outside this owner:** exempt jobs and the restore copy.

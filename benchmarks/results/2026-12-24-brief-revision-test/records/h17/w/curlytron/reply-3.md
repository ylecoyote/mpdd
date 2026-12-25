# Curlytron Phase 3

All Proposed. No disagreement with the rulings.

## Artifact: two records, one recovery transaction

```
limiter   key (account, source)          {failures, retry_after, expires_at}
          key (account, "unrecognised")  same shape; only if the owner adopts the bound
reset     key account                    {last_accepted_at}

request_link(account):      # owned by reset
  atomically set last_accepted_at = now only if older than cooldown; else send nothing
  if the send job cannot be queued, undo the stamp
  same page answer on every branch

complete(token, password):  # owned by reset; all or nothing
  token unused and unexpired; password passes rule 5
  set password; void all account tokens; limiter.clear(account); clear last_accepted_at
  revoke sessions and other browser marks; mark this browser (if adopted); queue notice
  on any failure nothing changes and the token stays usable
```

- **No lock flag, no 24-hour send history, no separate unlock operation.** `retry_after` expires by itself.
- **Assisted recovery is a second issuer, not a second path.** The named role, after the identity check, has the same token shown for in-person use; `complete()` does the rest. No temporary password, no forced-change flag, Support never knows a password. Record the issuer. Failure response: identity not established, no token. Still a change to task.md:23.
- **Keep the mail backlog where it can be bounded.** At most one pending send job per account (a newer one replaces it in place), handed to the mail service no faster than its confirmed quota; drop expired jobs; alert when the oldest job's age eats into the usable-link target. Backlog cannot exceed 2,600. This does not create capacity: below demand, owners still wait.

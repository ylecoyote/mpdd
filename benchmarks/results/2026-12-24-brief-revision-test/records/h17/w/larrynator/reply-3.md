# Phase 3: larrynator (Proposed; nothing executed)

## Replacement wording

**Rule 2 (link).** If the address has an account, email a reset link. The token is unguessable (at least `TOKEN_BITS`), stored only as a hash and kept out of logs and referrers; the link host comes from configuration. Opening the link only shows the form. The link is spent only by a successful password change, tested and applied in one atomic step, and only if submitted less than `LINK_LIFE` after the request. A rejected password leaves it usable. A newer request does not void it.

**Rule 3 (sending).** Send at most one link per account per `COOLDOWN`, counted from the last mail accepted for sending. No daily stop. A suppressed request does not restart the cooldown. Every visitor gets the same message, in each language, saying delivery can take several minutes and a repeat request may not send another. A per-source limit and a site-wide alert with a named responder apply; neither stops all sending.

**Rule 4 (sign-in).** No account lock. After `FREE` consecutive failures for one key, the next attempt for that key is refused until the delay passes: 1, 2, 4, 8 minutes, then `DELAY_MAX`. Key: account+browser mark if the browser is recognised, otherwise account+source address. A refused attempt is answered at once, without checking the password, and does not count or extend the delay. Right, wrong, unknown and refused give the same text, with the same rules applied to unknown addresses. The check and the count are atomic. [Bound option] Unrecognised browsers also share `BUDGET` failures per account per rolling 24 hours; at the limit they are refused, recognised browsers are not. [No-bound option] `BUDGET` only raises an alert.

**Rule 6 (completion).** A completed reset sets the password, voids every link, ends all sessions, clears the account's delays, budget and cooldown, revokes all browser marks, marks the browser used, and emails the owner a notice. Assisted recovery (a change to the supplied Support restriction) checks identity without using the mailbox, issues a one-time credential that only permits setting a new password, has these same effects and is logged.

## Open values (owner sets; all provisional, Assumed)

| Name | Suggested | Unit / boundary |
| --- | --- | --- |
| `TOKEN_BITS` | 128 | random bits |
| `LINK_LIFE` | 15 | minutes from request; valid while now < request + life |
| `COOLDOWN` | 7 | minutes; send allowed when now >= last send + cooldown |
| `MAIL_DELAY_MAX` | 8 | minutes; last year's worst, to be confirmed under load |
| `FREE` | 5 | consecutive failures per key |
| `DELAY_MAX` | 15 | minutes |
| `FORGET` | 24 | hours without a failure, then the key's record is deleted |
| `BUDGET` | 300 | failures per account per rolling 24 h, unrecognised only |
| `MARK_LIFE` | 90 | days since last successful sign-in |

## State transitions

| State | Event | Result |
| --- | --- | --- |
| Link: none | request, known account, cooldown idle | Live; cooldown starts |
| Cooldown running | request | Nothing sent; timer unchanged |
| Link: Live | open | Live |
| Link: Live | submit rejected password | Live |
| Link: Live | valid submit before expiry | Spent; rule 6 effects |
| Link: Live | expiry reached | Expired |
| Link: Live | any completed reset or assisted recovery | Void |
| Link: Spent, Expired, Void | open or submit | Refused; offer a new request |
| Key: n < FREE | failure | n+1 |
| Key: n >= FREE | failure after delay | n+1; next delay |
| Key: delayed | any attempt | Refused, unchanged |
| Key | success | That key cleared; budget unchanged |
| Key | `FORGET` elapsed or completed reset | Cleared |
| Budget full (bound option) | unrecognised attempt | Refused until the window drops below `BUDGET` |
| Browser: unmarked | successful sign-in or completed reset | Marked for that account |
| Browser: marked | successful sign-in | `MARK_LIFE` renewed |
| Browser: marked | `MARK_LIFE` elapsed, or reset on another browser | Unmarked |

## New detail
- I disagree with B1's recommendation to the extent that I would ship the first build without a refusing budget unless the owner requires a numeric bound, because it adds a credential whose value depends on unknown browser retention.
- `BUDGET` must exceed one source's own maximum or one source alone can fill it: this schedule allows about 104 failures in the first day (5 free, 4 short delays, then one per 15 minutes), so the 100 used in phase 2 is too low. At 300, three persistent sources suffice, or 60 making five quick attempts each.
- Residual in the bound option: a reset completed on a phone marks the phone, not the work computer, which an outsider can shut out again by refilling the budget. The owner must finish the reset in the browser used for bookings; say so on the page.

## Gates (adoption, Proposed)
- Sweep from a stated number of sources: recognised browser signs in; unrecognised behaviour matches the chosen option.
- One clinic behind one address at measured morning peak: nobody blocked.
- All-account reset flood: delivery stays within `MAIL_DELAY_MAX`, against a confirmed mail quota.
- Every row of the state table has a test, including parallel submits and parallel failures.

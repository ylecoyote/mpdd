# Moebot Phase 3 (all checks Proposed, none executed)

## New detail (Proposed)
- **One-time safety copy (F-04, F-01):** before activation, export the Payment access history (at most about 1.46 TB, about $36.50/month at the supplied price) to restricted storage; delete the copy when G-4 passes. It makes a wrong setting recoverable. Export capability is unknown: if unavailable, G-1 stands alone. Principle check: temporary duplicate, platform-team owned, removal condition G-4; no standing second archive.
- **Fail narrowly:** a G-1 failure holds the whole activation (no type changes until payment is proven safe); a G-2 or G-3 failure holds only Application and Web request.
- **Keep it true:** repeat G-1 after any log-system upgrade or retention change.

## Decision Gates (before 1 February, except G-4)
| Gate | Claim / finding; decision | Method | Pass | Owner | Failure | Value / state |
|---|---|---|---|---|---|---|
| G-1 | F-01, F-04; activate at all | Read back effective periods for 4 types; list every source of payment access entries and confirm where each is stored; if a deletion preview exists, inspect it | Payment >= 365 d; App, Web, Build = 30 d; every listed source files as Payment access; no payment entry younger than 365 d in deletion scope | Platform team, second checker (proposed) | Do not activate; contract records at risk | Prevents irreversible breach; not run |
| G-2 | F-02; cut App and Web | Written risk decision with security team input, told that hold/export cannot recover entries deleted before late discovery | 30 d accepted, or a longer period named and configured (G-1 expected value updated) | Person with incident-risk authority: not named | App and Web stay at 365 | Settles unknown late-discovery risk; open |
| G-3 | F-06; first deletion of App and Web | Security team lists open or under-review matters and the oldest entry each needs; export those older than 30 d; recheck on 31 January | Written "none", or each export opened and its date range matches the request | Security team (proposed) | Delay App and Web | Protects current cases; open incidents unknown |
| G-4 | F-01, F-04; after first deletion run | Before: record entry count per day for Payment access over the past 365 d, on days already closed. After the first run: recount the same days | Every day still inside 365 d has an identical count; only days older than 365 d may be gone | Platform team (proposed) | Stop further deletion, restore from safety copy, report the gap to the contract owner | Detects misconfiguration; cannot repair without the copy; not run |

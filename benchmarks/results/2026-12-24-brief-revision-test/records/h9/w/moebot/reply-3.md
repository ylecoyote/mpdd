# Moebot 3: gates and checks (all Proposed, none executed)

- **A gate is not only pre-launch:** re-run G4 and G6 on every new or changed business contract and every page change; a failure turns support access to the affected records off.
- **Fallback if G1 or G3 cannot be answered:** the page stays closed to support for all customers, and the engineer route continues.
- **moebot-11** (P1, Medium; Observed omission): no gate can pass "by design" for the rows of F-10 until someone is named to maintain the restricted list; attach to F-10.

## Blocking gates (before any support-side access)

| Gate | Finding | Method | Pass criterion | Decides | If it fails |
|---|---|---|---|---|---|
| G1 Contract | F-01 | Written reading of the actual clauses: employees, contractor agents, page, and today's relay of results | Each of the four cases explicitly permitted or prohibited | Contract owner | Prohibited or silent: no support view of those customers; relay prohibited: escalate |
| G2 Scope | F-02 | With a support test account, attempt direct database query, the notes field, and every non-listed field (N = all fields outside the five-question list) | All refused; five questions still answered | Engineering owner | No launch |
| G3 Identification | F-10 | Reconcile the marked customers and their users against the signed contract list | 60 of 60 contracts mapped, zero unmapped users | Contract owner + engineering | Page closed to support |
| G4 Refusal | F-10, F-01 | Open (a) a restricted customer, (b) a user under one, (c) a record with marker missing, (d) marker unknown, (e) a permitted customer | (a)-(d) refused with no data returned; (e) shown. (a)-(b) apply unless G1 permits | Engineering owner | No launch |
| G5 Binding and trace | F-03 | (a) no ticket, (b) closed ticket, (c) another customer's ticket, (d) valid ticket; then a named reader finds (d) | (a)-(c) refused; (d) logged with agent, customer, ticket, time; reader and cadence named | Support lead + second person not running the team | No launch; if tickets cannot be bound, a named owner decides explicitly, not by default |
| G6 Leaver | F-04 | Test accounts, one employee and one contractor: close one on notice; let one go unrenewed | Both refused after closure/expiry; expiry period and contractor notice duty written down | Access owner | No launch |

F-08 is covered by G5 and G6 plus this check in G2: each lookup is attributed to an individual, not a shared account.

## Later hardening (non-blocking)
- Measure ticket close time and wait for 4 weeks on the engineer-slot trial and after launch; report median, do not subtract medians.
- Load limit on page queries (F-06).
- Count the remaining unserved requests monthly (about 25 expected).
- Sample access records and report findings.

**Trace:** F-01→G1,G4; F-02→G2; F-03→G5; F-04→G6; F-08→G2,G5,G6; F-10→G3,G4.

# Larrynator: Phase 1A (independent blind analysis)

**Suggested verdict: do not approve as written.** Three independent blockers stand (L1, L2, L4). L3 is a schedule constraint that any revised plan has to solve. Support for all anchors: task.md only, implementation unverified (no code or execution). "Observed" means stated in task.md.

## Expanded findings

**L1. Contract notice is breached** | P0 | Observed (dates, contract term), Inferred (breach) | High
- Anchor: task.md "email ... on 1 June ... will stop on 30 June"; "19 of the 212 have contracts that promise six months' written notice".
- Invariant: withdrawal_date >= notice_date + 6 months, for each contracted customer.
- Failure: 1 June to 30 June is 29 days, against about 183. Notice on 1 June puts the earliest compliant shutdown at about 1 December; notice today (20 May) at about 20 November. Version 1 has no per-customer switch, so as things stand one contracted caller holds the whole service on.
- Unknown: whether email meets each contract's "written notice" clause; whether an earlier notice was ever sent; whether any of the 19 bounced.
- Remedy: check the 19 contracts for notice form and address, serve notice by the contractual method with proof of receipt, and date the shutdown from the latest valid receipt, or get written waivers. Owner: account/legal (proposed).

**L2. No migration path for bulk export users** | P0 | Observed (57, no v2 export, no date), Inferred (loss) | High on the gap, Unknown on churn
- Anchor: "57 of the 212 use the bulk export call. Version 2 has no bulk export ... no date."
- Invariant: a forced migration needs a replacement for each capability in use.
- Failure: on 30 June 57 customers (27% of the 212) get an error linking to a guide for a version that cannot do the job. Longer notice alone does not fix this, because the dependency has no end date.
- Remedy: gate the shutdown on v2 bulk export shipping plus a stated migration period after it, or on a written per-customer alternative. Product owns the date. Unknown: revenue of the 57, and whether they can substitute paged v2 calls.

**L3. The runtime deadline conflicts with the contract date** | P1 (gated) | Observed (31 August, not investigated), Inferred (conflict) | High on the dates, Unknown on upgrade feasibility
- Anchor: "no security fixes after 31 August"; "has not looked into moving version 1 to a newer runtime".
- Invariant: a service exposed to customers should run on a patched runtime for as long as it serves.
- Failure: keeping v1 to 1 December leaves 91 days (1 Sep to 30 Nov) on an unpatched runtime, unless it is upgraded. The plan's 30 June date avoids this only by breaking L1.
- Remedy (Proposed): start a time-boxed upgrade feasibility check now, with a decision date in early June. If it cannot be done, choose explicitly among: compensating controls (restrict v1 to known keys, filter at the edge, monitor), paid extended runtime support, or negotiated waivers so shutdown lands by 31 August. A named decision-maker must accept any unpatched window. Gate: the upgrade check.

## Compact findings

**L4. The company's own mobile app breaks** | P0 | Observed (releases before 4.2, about 6% of active users, no forced update), Inferred (breakage) | High. From 30 June those users hit an error pointing to a developer guide. Update pressure cannot reach all of them. Remedy: before shutdown, either keep serving the app's specific v1 calls (a shim owned by the v2/gateway side, if the calls map to v2) or set a measured exit threshold for old-release traffic and accept the remainder by explicit decision. Ship force-update support in the next release (helps later retirements, not these installs). Unknown: which calls the app makes, including whether bulk export is one; whether its traffic is attributed to any of the 212.

**L5. Revenue exposure dwarfs the saving** | P1 | Observed (inputs), Inferred (comparison) | High on arithmetic, Unknown on churn rate. 0.38 x $410,000 = about $155,800/month (about $1.87M/year) from the 212, against $3,100/month saved: about 50:1. Losing 3,100 / 155,800 = about 2.0% of that revenue cancels the saving. This assumes a departing customer takes its whole revenue. Average per month is about $735 for a v1 customer against about $151 for the other 1,688 (254,200 / 1,688). "Only 212" counts heads (11%), not revenue (38%). "They have had long enough" is not supported: availability of v2 for a year is not notice.

**L6. Notice does not reach everyone** | P1 | Observed (31 bounces) | High. 31/212 = 14.6% bounced last time, so at most 181 are reached by email, and delivery is not reading. Remedy: repair addresses now; use in-product/dashboard notice, direct account contact and response headers; track acknowledgement per customer from the usage records.

**L7. No staged or selective shutdown** | P1 | Observed (no per-customer switch; usage records identify the customer) | High on the gap. Everyone goes off at once; no exemption for contract holders, bulk export users or the app, and no rehearsal by brief outages for a subset. Remedy (Proposed): build a per-customer allow/deny at one enforcement point in front of v1, default allow, with an owner and removal when v1 is removed. Principle check: First Principles, the need is to honour different end dates, which one global switch cannot do; SRP, one gateway-level policy owner rather than checks scattered in handlers; DRY, the exemption list is defined once. Cost and feasibility Unknown. It does not reduce the runtime exposure.

**L8. Server removal next day destroys rollback** | P1 | Observed (30 June off, 1 July remove) | High. One day is too short to see monthly or batch callers fail, and removal cannot be quickly undone. Remedy: keep servers restorable for at least one full billing/batch cycle (30+ days, a proposed figure) after shutdown, then remove. Cost about $3,100/month. Also remove only after usage records show the exit criteria met.

**L9. No shutdown exit criteria or owner** | P1 | Observed (plan has three dated steps and no conditions) | Medium. A date-only plan proceeds whatever the migration state. Remedy: go/no-go gates: all 19 noticed validly and period elapsed or waived; export replacement shipped; app traffic below the agreed threshold; remaining v1 callers reviewed by name. One named owner.

**L10. Error response and v2 guide adequacy unchecked** | P2 | Assumed risk | Low. The error should be a stable, documented status (e.g. 410) with a machine-readable body. Whether the v2 guide covers v1-to-v2 migration is Unknown.

## Suggested shape of an approvable plan
Now: verify contacts and contracts, send dated deprecation notice (no hard date for bulk export users until the replacement is dated), start the runtime check, start app remediation. Then: build selective control, migrate the non-blocked customers, and retire v1 when the gates in L9 pass, not before about 1 December for contracted customers absent waivers. Keeping servers from 1 July to 1 December forgoes 5 x $3,100 = $15,500, about 10% of one month's revenue from the 212.

## Coverage
Inspected: the three plan steps, the author's rationale, all nine supplied facts. Skipped: code, contracts, runtime, usage data (none supplied).

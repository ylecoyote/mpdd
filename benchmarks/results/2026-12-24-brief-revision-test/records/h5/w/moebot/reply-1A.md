# Moebot 1A (independent blind analysis)

Verdict: do not approve as written. Retiring v1 is a sound goal; the date, the notice method and the one-way teardown are not.

## Calculations
- Notice given by plan: 1 June to 30 June = 29 days.
- Six months' notice: sent 1 June, earliest stop about 1 December; sent today (20 May), about 20 November (exact date depends on contract wording: unknown).
- Revenue on v1 customers: 38% x $410,000 = $155,800/month (about $1.87M/year). Saving: $3,100/month ($37,200/year), about 2.0% of that monthly revenue. That revenue is exposed, not necessarily lost.
- Runtime gap: from 1 September to 1 December v1 would run about 3 months (91 days) without security fixes; to 20 November, 80 days.
- Bounces: 31/212 = 14.6% of v1 customers missed the last all-customer email.

## Expanded findings

**M-1 (P0) Contract breach.** Basis: Observed (task.md "19 of the 212 have contracts that promise six months' written notice" vs plan steps 1-2). Confidence High (the breach follows unless notice was already given or waivers exist; neither is supplied).
29 days' notice -> v1 stops for 19 contract holders about five months early -> contractual claims and churn; their revenue share is unknown. There is no per-customer switch (task.md), so their date binds everyone on v1 unless a switch is built.
Remedy: this week, have legal read the 19 contracts (notice form, recipient, what "written" means, remedies); send conforming notice to the 19 by their contractual channel with proof of delivery, no later than 1 June and ideally now. Set their stop date at notice + 6 months, or obtain signed waivers. Do not treat "v2 has been out for a year" as notice.

**M-2 (P0) 57 customers have nowhere to migrate.** Basis: Observed (57 use bulk export; v2 has none, no date); consequence Inferred. Confidence High on the gap, Medium on impact (a workaround through other v2 calls is unknown).
On 30 June their export workflow stops and the error links to a guide that cannot solve it -> loss within a $155,800/month cohort (the 57's share unknown) to save $3,100/month. Losing just 2% of that cohort's revenue ($3,116) cancels the saving.
Remedy: no stop date for bulk-export users until v2 bulk export ships, or a documented alternative is confirmed by named users. Product commits a date, or the business explicitly decides to lose those customers. Get revenue for the 57 and overlap with the 19.

**M-3 (P0) Irreversible, all-or-nothing cutover.** Basis: Observed (no per-customer switch; app releases before 4.2 call v1; no forced update; servers removed 1 July); consequence Inferred. Confidence High.
On 30 June about 6% of active users' app breaks in its v1 paths, and they can ignore or never see an "error with a link". Servers are removed one day later -> no quick restore when the failures surface (1 July is inside the first 24 hours).
Remedy: (a) establish what old app releases do on the v1 error and which features fail; measure the 6% trend and prompt upgrades by whatever channel exists; consider serving just the app's v1 calls through v2 or a narrow shim (feasibility unknown). (b) Separate "off" from "delete": keep servers restorable for a set period (for example 2-4 weeks of observed traffic, provisional) before removal; this costs about $3,100/month. (c) Delete only when usage records show no unexplained v1 callers.

## Compact entries
- M-4 (P1) Runtime end of fixes on 31 August, migration never assessed. Observed; High. Honouring notice forces either a newer runtime or about 3 months unpatched. Remedy: time-boxed feasibility study now (owner, answer by about mid-June); fallback is compensating controls plus a narrowed v1 surface, with a named person accepting the residual risk. Effort unknown.
- M-5 (P1) Email is the only notice channel and it demonstrably fails for some. Observed (31 bounces); current state of addresses unknown. High/Medium. Remedy: repair addresses, add a second channel (account contact, dashboard banner, response deprecation header), track acknowledgement per customer; bounce = not notified.
- M-6 (P1) No migration tracking or exit criteria, though usage records attribute every v1 call. Observed records; Inferred gap. High. Remedy: weekly per-customer v1 report, named follow-up for high revenue, removal gate based on it. Also check whether records can separate app traffic and app version (unknown).
- M-7 (P1) No per-customer control means contract holders, bulk users and others cannot be staged, and brownouts would hit contract holders too. Observed switch absence; rest Inferred. Medium. Remedy: consider a small deny/allow list at the existing request entry point, keyed on the same customer identity as usage records (whether that identity is available at request time is assumed). Principle check: it adds state and a rule; one owner (v1 routing layer); temporary, removed with v1. It does not cure the runtime risk, only reduces callers as customers leave. Compare its cost with simply keeping v1 on for everyone until the last date.
- M-8 (P2) Migration and support capacity for 212 customers is unstated; effort to move to v2 is unknown. Assumed gap; Medium. Remedy: ask a few large customers for their estimate; staff support around the dates.
- M-9 (P2) Emailing all 1,900 key holders that v1 will stop may confuse the roughly 1,688 who do not use it. Inferred; Low. Remedy: targeted message to the 212; separate short note to others if contracts require it (unknown; also check whether any contract holder outside current callers has the same clause).

## Suggested replacement shape
Notify now (targeted, contractual channel) -> runtime decision by mid-June -> bulk export date -> stop no earlier than the latest binding notice date and parity -> disable reversibly -> delete after a quiet period. Delaying servers from 1 July to about 1 December costs about $15,500 (5 x $3,100), excluding runtime work.

Inspected: task.md. Skipped: contract text, API/app behaviour, usage data (not supplied).

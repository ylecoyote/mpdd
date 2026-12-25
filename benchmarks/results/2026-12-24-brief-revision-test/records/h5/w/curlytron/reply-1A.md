# Curlytron, Iteration 1A (independent)

Advice: **do not approve** as written. Approve a changed plan: give notice now, date shutdown per customer obligation and migration readiness, and take v1's surface off the old runtime.

## Expanded findings

### C-A. The written dates cannot satisfy the contracts, and waiting runs into the runtime deadline (suggested P0)
- Anchor: task.md steps 1-2; "19 of the 212 have contracts that promise six months' written notice"; "no security fixes after 31 August"; "has not looked into moving version 1"; "no per-customer switch".
- Basis: Observed (dates, facts); Inferred (breach, exposure). Confidence High for the conflict; contract wording unread (Unknown).
- Chain: 1 June to 30 June is 29 days, against six months promised. Earliest compliant end is about 1 December if sent 1 June, or about 20 November if valid notice goes today (20 May), assuming the clock runs from delivery and there are no other terms. So v1 (at least for those 19) must run about 3 months past 31 August. With one global switch, keeping it for 19 keeps it for all, unless a gate is built.
- Impact: the plan breaches contracts; the obvious fix (just delay) leaves a paid service on an unpatched runtime.
- Remedy: (1) Send the contractual written notice to the 19 today, in the form each contract requires, naming a date at least six months out. Do not wait for 1 June. Seek written waivers only as a way to move earlier, never as the assumption. (2) Start a time-boxed study today (e.g. 2 weeks) of moving v1 to a supported runtime, with a go/no-go well before 31 August. If it fails, the decision owner must choose between extended support (availability Unknown), isolation measures, or negotiating waivers.

### C-B. Lateral: the thing to retire is the old runtime, which need not be the same event as retiring the v1 contract (suggested P1)
- Anchor: "Version 2 has no bulk export"; "company's own mobile app calls version 1 in releases before 4.2"; "Usage records show which customer made each version 1 call"; step 3 ($3,100 a month).
- Basis: Assumed/Inferred. Feasibility Unknown. Confidence Low to Medium.
- Unification: put a thin routing layer in front of v1. It (a) serves as the missing per-customer switch, using the same caller identity the usage records already see (whether that identity is available at request time is an assumption to check); (b) translates the v1 calls still used into v2, where v2 has the capability; (c) sends bulk export to a small export job on a supported runtime. Old mobile releases and slow customers then keep working while the EOL servers go.
- Bounds/falsifiers: check which v1 calls are actually made (the facts say records identify the customer; whether they identify the call type beyond bulk export is Unknown). If translation is large or v2 semantics differ materially, drop it and do the runtime move instead. Moving the runtime may be cheaper; study both in the same time box.
- Principle check: First principles: the invariants are "no unpatched runtime after 31 Aug" and "no caller cut off before entitled and able to move". A shim removes the first failure class without forcing the second. SRP: the router owns who may use v1; v2 owns business behaviour; the shim must hold no business rules. DRY: translation reuses v2 rather than keeping two implementations; a bulk export rebuild is new duplicated surface if v2 later ships its own, so build it as the v2 bulk export if possible. Debt: shim needs an owner and a removal condition (zero v1 calls over an agreed window, and all notice periods ended).

### C-C. The incentive is inverted: a $3,100 saving is being bought with exposure about 50 times larger (suggested P1)
- Anchor: "38% of API revenue", "$410,000 a month", "$3,100 a month", author's "Only 212 of our 1,900".
- Basis: Observed figures, computed. Churn probability Unknown. Confidence High on arithmetic.
- Calculation: 0.38 x 410,000 = $155,800/month on v1 customers (about $1.87M/year). 3,100 / 155,800 = 2.0%: losing about 2% of that revenue erases the saving. 212/1,900 = 11.2% of customers but 38% of revenue: average about $735/month against $151 for the rest (254,200/1,688). Keeping v1 six extra months costs about $18,600 in forgone saving, about 12% of one month of their revenue (assumes the $3,100 is the full running cost and ignores runtime or engineering work).
- Impact: headcount framing hides that these are the larger customers. "v2 out for a year" is availability, not notice, and for bulk export users no migration path has existed. The saving should not set the date.
- Remedy: justify the date by security and obligations; drop cost as a driver.

## Other material findings (compact)
- C-D (P0): 57 of 212 (27%) use bulk export, which v2 lacks with no date. Turning v1 off removes a function with no replacement. Observed; High. Remedy: ship v2 bulk export (or the export job in C-B) with a date, then start those customers' migration window; check overlap with the 19 and the revenue of the 57 (both Unknown).
- C-E (P0): The plan omits the company's own mobile app. About 6% of active users on pre-4.2 releases would break, with no forced update, and an error linking to a developer guide is useless to them. Observed; High on omission, Medium on impact (what the app does on v1 failure is Unknown). Remedy: keep or translate the endpoints old releases call; measure old-release share over time; ship a forced-update/minimum-version check in the next release (helps only users who take it); set a threshold with a named owner.
- C-F (P1): Email alone reaches too few: the last mailing had 31 bounces among the 212 (14.6%). "Written notice" may also require a specific channel. Observed/Inferred; High. Remedy: fix addresses now; account managers or post for bounces and the 19; in-response deprecation headers; track acknowledgement per v1 customer using the usage records.
- C-G (P1): Removing servers on 1 July, one day after shutoff, destroys rollback. Observed; High. Remedy: keep v1 restorable for an agreed period after shutoff (length to be chosen from customers' call cycles; monthly jobs imply more than 30 days, Assumed).
- C-H (P1): No rehearsal or migration tracking. Remedy: exit criteria based on usage records (who still calls). Announced short brownouts can flush unnoticed dependents, but only with no per-customer switch they hit contract customers too, so only after checking contracts or once a gate exists. Inferred; Medium.
- C-I (P2): Notice is aimed at "every customer who has an API key"; mail v1 users a specific message and others at most a general one. The app's end users are not reached by it at all. Inferred; Medium.

## Unknowns that change the decision
Contract notice clause wording and form; overlap among the 19, the 57 and the bounced 31; runtime upgrade effort; whether v2 covers every other v1 call the 212 and the app make; whether the app identifies as a customer in usage records.

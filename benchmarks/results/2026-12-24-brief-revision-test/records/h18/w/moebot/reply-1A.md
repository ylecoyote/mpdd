# Moebot 1A (independent; requirements-only review of task.md, nothing executed)

## Recommendation
Sign with **Birch**. It is $1,630 a month ($19,560 over 12 months) cheaper and meets both delivery deadlines on the supplied figures. Main tradeoff: less newsletter rate headroom (2.3x the required rate against Alder's 7.7x). Confidence: High on cost, Medium on delivery performance.

## Expanded findings

**M-1. Birch is cheaper despite the higher headline price.** (Observed inputs, Inferred arithmetic; support Requirements-Reviewed; High; P1)
- Anchor: offer table rows "Price", "What is counted", "Monthly fee"; facts on volume, sizes and fixed design.
- Alder units: account messages are under 40 KB, so 1 unit each = 900,000. Newsletters are 110-140 KB; 110/50 = 2.2 and 140/50 = 2.8, so both round up to 3 units: 3,100,000 x 3 = 9,300,000. Total 10,200,000 units x $0.40/1,000 = **$4,080/month, $48,960/year**.
- Birch: 4,000,000 x $0.55/1,000 = $2,200 + $250 = **$2,450/month, $29,400/year**.
- Failure if missed: comparing $0.40 with $0.55 picks the offer that costs 67% more (4,080/2,450 = 1.67).

**M-2. Birch meets the 6-hour newsletter deadline, but its figure is a limit, not a shown rate.** (Limit Observed; achieved rate Assumed; Medium; P2)
- Each send is 775,000 (x 4 = 3,100,000). Required average: 775,000/6 = 129,167 an hour.
- At the limit: Birch 775,000/300,000 = 2.58 h (2 h 35 min), leaving 3 h 25 min of slack. Alder 0.775 h (46.5 min).
- Birch must sustain at least 43% of its limit; Alder 13%.
- task.md gives no measured newsletter throughput and does not say the two-week trial included a full send. Failure: a send slower than 129,167 an hour, or a stall longer than about 3 h 25 min followed by sending at the limit, misses the deadline on any of 48 sends in the term.
- Cheap check before signature (gate G-1).

**M-3. Account mail does not separate the providers.** (Observed; Medium; P2)
- Slowest trial message: Alder 14 s, Birch 19 s, against 60 s (Birch margin 41 s). Both use a separate queue, so the newsletter limit does not apply. Acceptance is 99.1% for each.
- Residual: two weeks of trial, with sample size and load not stated, does not establish the worst case over 12 months. This applies to both providers. Alder's 5 s lead buys nothing under the stated requirement.

## Compact entries
- **M-4** (Observed; High; no action): security and data storage, acceptance rate, migration effort (same two engineers, three weeks) and founding year give no supported reason to choose either. Age is not evidence of reliability here.
- **M-5** (Observed absence; Medium; P2): task.md states no outage commitment, support terms, exit terms or remedy for missing a rate or latency figure for either offer. I do not assume them either way. Worth reading in both contracts; not a reason to prefer one on this record.
- **M-6** (Inferred; High; P2): three weeks of migration must be booked for the same two engineers before the 1 March start if cut-over is on that date. Same for both providers.

## What would change the recommendation (to Alder)
1. **Rate:** Birch cannot commit to, or demonstrate, at least 129,167 newsletter messages an hour on a 775,000 send.
2. **Deadline:** the newsletter window drops below 2 h 35 min. Below 46.5 min neither offer qualifies at its limit.
3. **Price:** Alder falls below $2,450/10,200 = about $0.240 per 1,000 units (about 40% off), or Birch rises above ($4,080 - $250)/4,000 = $0.9575 per 1,000 messages, or Birch's monthly fee exceeds $4,080 - $2,200 = $1,880.
4. **Size (excluded by the fixed design):** Alder wins only if newsletters were 1 unit (50 KB or less): 4,000,000 units = $1,600. At 2 units it is 7,100,000 = $2,840, still dearer than Birch.
5. **Latency:** evidence that Birch account mail exceeds 60 s while Alder's does not.

## Proposed gate (not executed)
- **G-1** (requirement/business and empirical; decision: sign Birch). Claim: Birch delivers M-2's rate. Method: written confirmation from Birch that the 300,000-an-hour limit is usable as a sustained rate for this account from 1 March; if Birch allows it, one test send of 775,000 messages of 110-140 KB (or a written commitment in its place, since a test to real subscribers may not be possible). Accept: the confirmed or measured average is at least 129,167 an hour. Value: covers the one delivery requirement the trial is not stated to have tested. If it fails: sign Alder, at $19,560 more over the term, after the same check on Alder.

## Coverage
Inspected: all of task.md. Checked: both price calculations, unit rounding at both size ends, both rate limits against the window, account latency, non-price facts. Skipped: anything outside the supplied text, including deliverability practice and vendor reputation.

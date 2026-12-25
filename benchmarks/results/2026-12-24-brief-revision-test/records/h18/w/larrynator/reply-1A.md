# Larrynator 1A

## Recommendation
**Sign with Birch.** High confidence on the supplied terms. It costs $1,630 a month ($19,560 over 12 months) less and meets both delivery deadlines. Tradeoff: less newsletter rate headroom and a slower (but passing) trial account time.

## Expanded findings

**L-1: Alder's lower unit price gives the higher bill.** (Observed inputs, computed; High; P1)
- Anchor: task.md terms table (Price, What is counted, Monthly fee) and volume/size facts.
- Invariant: compare cost per billed quantity, not headline rate. A 110-140 KB message is over 2 units and under 3, so it bills as 3. An account message under 40 KB bills as 1.
- Alder: 900,000 x 1 + 3,100,000 x 3 = 10,200,000 units; 10,200 x $0.40 = **$4,080/month, $48,960/term**.
- Birch: 4,000 x $0.55 + $250 = $2,200 + $250 = **$2,450/month, $29,400/term**.
- Failure state: choosing on "$0.40 < $0.55" overspends by $19,560 (Alder costs 66.5% more than Birch).

**L-2: Birch's lower hourly limit does not bind.** (Computed; High arithmetic; P2)
- Anchor: sending-limit row; 775,000 per send; 6-hour deadline.
- Required rate: 775,000 / 6 = 129,167/hour.
- Birch at its limit: 775,000 / 300,000 = 2.58 h (2 h 35 min). Alder: 0.775 h (46.5 min). Both pass. Birch has 2.32x rate headroom.
- Boundary: assumes the stated limit is achievable at a constant rate and is measured in messages, as written. No sustained-rate or full-size send result is supplied. Birch would miss the window only if its actual rate fell below 43% of the limit. Alder's extra speed has no stated value.

**L-3: What would change the recommendation.** (Computed; High; P1)
Volumes and newsletter design are fixed for the term, so size and volume sensitivities cannot occur inside this contract. Changes that could:
- Price: Alder at or below about $0.24 per 1,000 units (2,450 / 10,200 = $0.2402; Alder wins below this). Or Birch above $0.9575 per 1,000 messages at a $250 fee, or a Birch fee above $1,880 at $0.55.
- Deadline or capacity: a required newsletter window under 2 h 35 min, or evidence that Birch sustains less than 129,167/hour. Either removes Birch as offered.
- Account delivery: evidence that Birch account messages exceed 60 seconds while Alder's do not.
- At renewal only: if newsletters fit in 1 unit (50 KB or less), Alder costs 4,000 x $0.40 = $1,600 and wins. At 2 units (7,100,000 units = $2,840) Birch still wins.

## Compact entries (non-differentiators and limits)
- L-4 (Observed; High; no action): account latency passes for both in the trial, 14 s and 19 s against 60 s. The 5 s gap does not affect the requirement.
- L-5 (Observed/Assumed; Medium; P2): the trial is two weeks, and reports a slowest time, not a guarantee. It does not say what load it ran under. The separate queue means the newsletter limit does not affect account mail. No gate is warranted beyond monitoring the 60 s requirement after migration.
- L-6 (Observed; High; no action): acceptance (99.1%), security and storage, and migration effort (two engineers, three weeks) are equal. Founding year bears on no stated requirement and should carry no weight.

## Coverage
Inspected: all of task.md; price, counting, fee, rate, deadline, latency, trial and migration facts. Skipped: anything not supplied (SLA, termination, support, inbox placement); I assume nothing about these.

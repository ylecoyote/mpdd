# Curlytron 1A

**Recommendation: release the four-field form as tested.** Both conditions of the agreed rule are met (task.md:11). This rests on the supplied figures, on the order page still collecting phone and address as it did during the test (task.md:28), and on email confirmation staying the completion step (task.md:22).

## Arithmetic (task.md:21, 23-24)

| Per arm | Current | Short | Change |
|---|---|---|---|
| Completion | 9,018 / 20,040 = 45.0% | 10,778 / 19,960 = 54.0% | +9.0 points (rule: at least +5) |
| First orders per 1,000 visitors | 45.0% x 30.0% = 135.0 | 54.0% x 27.5% = 148.5 | +13.5, about +10% (rule: must not fall) |
| First-order value per 1,000 visitors ($42 mean, line 25) | $5,670 | about $6,237 | about +$567 |

My own normal-approximation 95% intervals: completion about +8.0 to +10.0 points; first orders about +6.7 to +20.3 per 1,000. Both lower bounds clear the rule. The 30-day window for a 29 March sign-up closed on 28 April, before the 4 May reading (lines 21, 24), so the order figures are mature.

## Findings

**C-A. Sales' figure is true but uses a denominator that the change itself moves.** Observed (lines 15, 24, 30), High confidence, P1.
Lines 23-24 -> the short form adds accounts faster than it dilutes the share that orders (54.0/45.0 = 1.20 against 27.5/30.0 = 0.92; product 1.10) -> first orders per visitor rise about 10%. An account with no orders costs nothing, so the lower share is not a harm. Use orders per visitor, as the agreed rule does, for this decision and any later form test.

**C-B. Phone and address already have an owner: the order page. Sign-up collected them a second time, or early.** Observed (lines 28-29), High confidence, P1 (decides Support's objection).
Order page requires phone and address when the account lacks them -> every account that orders has both -> Support, which calls only about orders, can reach everyone it calls. No remedy is needed, and no optional phone field should be added back. This also held during the split test, so any order lost to being asked later is already inside the 148.5. Principle check: the requirement is delivery and contact for an order; the order step owns it; removing the sign-up copy removes a duplicate collection point without new state.

**C-C. The address questions in usability did not turn into failure.** Observed for the counts (line 31), Inferred for the meaning; Medium confidence, P2.
4 of 12 asked where to enter the address -> all 12 still completed the short form without help, at a median 65 s against 150 s -> expectation gap, not a blocker. 12 people cannot size how common the question is; the split test covers the net effect on first orders. Optional later: one line saying delivery details are asked at the first order. That changes the tested form, so it should not hold this release.

## Compact entries

- **C-D.** Loss of "how did you hear of us": no report uses it (line 33). No cost on the supplied facts. Observed, High, P2.
- **C-E.** The evidence stops at first orders within 30 days at $42 mean. Repeat orders and later value are not supplied. The rule does not ask for them, so this is a limit, not a condition of release. Observed (absence), High, P2.

No P0 finding. I find no supplied fact that supports delaying release.

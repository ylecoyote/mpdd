# 1B: larrynator

## Critique of curlytron
1. **c1, "removes the class" (:10, :17): overstated.** The kept account-wide control still denies anyone on an unrecognised device when an outsider drives it, which covers new or wiped devices and, unless the cut-over seeds them, everyone on day one. "Cannot block a recognised device" contains the class for recognised devices only, so its ceiling and expiry still need an agreed maximum owner delay.
2. **c1, recognised-device allowance: revise to conditional, not baseline.** First Principles: expiry plus non-blocking-by-default delays already remove the permanent denial; device trust only narrows the temporary one. SRP/DRY: it adds a second trust state with its own issue, expiry and revocation rules (rule 6 at :12 ends sessions but would not revoke it unless stated), and clinic devices may be shared (unknown), so adopt it only if the G1 delay target cannot be met without it.
3. **c1, "no locked state then needs an unlock path" (:19, :23):** true for the lock, not for recovery. A forgotten password with undelivered mail still has no way in (F-03), so c2's assisted path is required independently of the throttle design.
4. **c2, Support recovery:** agreed, but its two variants differ. Sending a link to the registered address (my l2) does nothing for a mail or mailbox outage, so F-03 needs an in-person or otherwise independent identity check that does not rely on that mailbox, including for the owner notice.
5. **c3:** concede that a newer request should not cancel older links; completion should cancel all. My l3 wording "completed reset, or a newer request" reports the omission and does not recommend voiding on request.
6. **c4 against F-17 (:7, :10):** one sign-in response for unknown, wrong and locked leaves a locked owner uninformed. Both are met only if the generic failure text shown to everyone says to reset or contact Support.
7. **c6:** a notice on every lock is mail an outsider can trigger for all 2,600 accounts through the reset mail service (:19, :20), adding to F-14. Rate-limit or batch it.

Arithmetic checked: 13,000; 1,300 s; 7,800 (about 0.09/s); 10,400; 8.3% all hold under the stated assumptions.

## Registry check
Meaning kept, with two changes:
- F-04/F-05 split my l3 and dropped one part: whether the 15 minutes (:8) is tested when the link is opened or when the new password is submitted. Please add it to F-05 (Observed omission, P1 with F-05); a user choosing a password near the limit can otherwise be refused and spend another slot.
- F-14 cites my l2 residual. That residual arose from my proposed higher ceiling, which would raise the volume above the 7,800/day that the current cap permits. F-14's remedy and F-02's must be set together.

## New finding
- **l11. Per-source limits can shut out a whole clinic (:16, :17, :20).** Proposed in my l1/l2/l4 and by peers. If staff at one clinic share an outbound address (not stated), the start-of-day sign-ins arrive from one source, and a tight source limit, or an outsider or one misconfigured device behind that address, blocks colleagues. Basis: Assumed; confidence Medium-Low; suggested P1 as a constraint on the F-01/F-06 remedy. Fact needed: clinic network layout and peak sign-ins per source. Prefer the delay on account plus source, with any pure source limit set well above observed peak and expiring.

No other priority changes suggested.

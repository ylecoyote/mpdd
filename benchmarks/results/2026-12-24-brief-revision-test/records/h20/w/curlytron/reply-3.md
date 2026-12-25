# Curlytron, Phase 3 (all Proposed, not executed)

- **Floor recorded with its reason (F-01, F-04).** Operation: next to the four period settings, the platform team records "Payment access: minimum 365 days, card processor contract". Any later change to a period or to payment log routing needs a second person to check it against that line before it is applied. Failure response: a value below the floor is not applied. Whether the log system can enforce a minimum itself is unknown; use that if it can, and add no new tool.
- **Check the data, not only the setting (F-04).** Operation: after the 1 February deletion run, and monthly after that, the platform team reads the date of the oldest Payment access entry. Pass: it is at least 365 days old (or as old as the oldest entry held before 1 February, if the history is shorter). Fail: stop or lengthen Payment deletion at once, find the cause, and tell the contract owner (not named in the text). This limits further loss and restores nothing, so it does not replace the pre-activation gate. It also does not detect a misrouted stream; the routing check does that.

Nothing further is worth adding.

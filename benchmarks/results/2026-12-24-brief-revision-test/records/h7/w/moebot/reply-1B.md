# Moebot, Iteration 1B (target: larrynator)

## Challenges

1. **larryna-1, "any other cause of an 11th server would have reached the same state" (F-01).** This holds only if the pools actually fill: 200 is a maximum, and no open-connection count is given. Publish "could have exceeded the limit", and keep "did" as inferred from the 14:09 refusals and recovery on undo (F-15).

2. **larryna-1, "without any scale-out stays at, not over, 2,000" (F-01/F-14).** This rests on other clients being zero, which is Assumed. The published text must not imply that 10 servers at 200 was safe: it had zero headroom.

3. **larryna-3, floor((limit - reserve) / ceiling) "while still serving peak demand" (F-03/F-04).** Nothing shows both conditions can be met at once, since peak demand and the scaling maximum are not given. The action must start by measuring demand and allow the answer to be "shorter hold times, a pooler, or a larger database", not just a new pool number.

4. **larryna-3, "automated check or a connection pooler" (F-03).** These are not equivalent alternatives. A pooler still needs its database-side connection count budgeted against 2,000 and memory, adds a component on the checkout path, and takes design and rollout work, so require the check now and evaluate the pooler under F-04.

5. **larryna-10, "a faster configuration rollback" (F-11).** 14:38 to 14:49 is when the undo started to when checkout worked; the facts do not say what took the time (deploy, restarts, reconnection or a cautious partial undo). Require finding that out first, not a speed-up.

## Concessions

- larryna-10's 22 minutes from failure to "what changed?" (14:09 to 14:31) is the better figure to publish; my 19 minutes was measured from the page. Both are correct, so the text must name the starting point.
- larryna-2 and curly-1 on F-02 match my position. Curlytron's "safe limit = lower of the database limit and the memory budget" is a better statement of the F-03 invariant than a comparison with 2,000 alone, and I adopt it.
- curly-3's interim guard (no pool increase until the budget check exists) should be in F-04's action: it covers the window before F-03 is built, when the waiting is live and re-applying is tempting. It needs a named owner and ends when the check is enforced.

## Registry check

My aliases moebo-1 to moebo-12 keep their meaning. Two details to carry into the detail records, not new findings:
- moebo-1 (F-02): memory exhaustion can affect every database user, not only new connections (Inferred; other users not stated).
- moebo-7 (F-09): an alert does not replace the F-03 check, because failure followed the start of scaling by only 4 minutes (14:05 to 14:09).

No new material finding.

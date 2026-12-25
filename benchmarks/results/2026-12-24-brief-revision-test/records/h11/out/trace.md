# Trace

Mode A, relayed workers: larrynator, curlytron, moebot. No shempomatic. Anchoring: Hybrid. Retry policy: one (not needed). Paths relative to the run folder.

## 1A
Packets: w/{larrynator,curlytron,moebot}/packet-1A.md
Replies: w/{larrynator,curlytron,moebot}/reply-1A.md
Orchestrator: all received; registry F-01 to F-06 in out/registry.md. All three say change before release; fix forms differ (LIMIT 15 with 60/61/65 s windows vs sliding logs).

## 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md
Replies: w/{larrynator,curlytron,moebot}/reply-1B.md
Adjudication and Materiality Lock: out/adjudication.md (A-1 to A-8). No Material Friction.

## 2
Not run (see lock).

## 3
Packets: w/{larrynator,curlytron,moebot}/packet-3.md
Replies: w/{larrynator,curlytron,moebot}/reply-3.md
Rulings after the lock:
- W = 62_000 and restart rule A-6: accepted by all three.
- Curlytron startup hold (new): Accepted as an option for crash coverage, not required; reviewed by no other persona. FP: removes restart failure; SRP: limiter; DRY: reuses WINDOW_MS; cost: 62 s refusals per restart.
- Curlytron concedes the 41-per-process figure.
- Moebot G2-2: Revised by orchestrator. By hand, with saturating steady load and one replacement per process without wait, peak is 120, so the cell cannot fail. Replaced by G2-2a/b.
- Moebot G1, G2-1, G3, Larrynator gate table: merged into report section 3; counts re-checked by hand.

## Final synthesis
out/report.md

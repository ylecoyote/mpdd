# Larrynator, Iteration 1B

## 1. Critique of Curlytron

- **C-1: accepted.** Same trace and same 196 as mine; the remark that the batch alone admits only 100 is a correct and useful test trap.
- **C-2: accepted, and better than my sliding log.** The bound is sound (window starts at least W apart, so a span of length W touches at most 2 windows, at most 8 x 15 = 120), and it serves 116 of the batch against 100 under my LIMIT=25 log, with no new state. I withdraw my log as the recommended fix. Principle check: the limiter still owns the rule, state is unchanged, and the coupling to 4 and 120 belongs in the constant's comment.
- **C-2/M-3, margin size: the choice is not free (Inferred).** For this client, batch calls served = 4 x (14 + min(15, 6 x (65 - W))) for a window of W seconds between 60 and 65. That is 116 for W up to 62.5, but at Moebot's W = 65 the whole batch falls in the first window and only 56 are served (60 of 244 per cycle). M-3's `65_000` should not be adopted as "cheap hardening" without saying this; `62_000` doubles Curlytron's allowance at no cost to this client.
- **C-3: the bound is valid and the 120-of-batch count checks out, but not for this release.** It sits at exactly 4 x 30 = 120, serves this client only 4 more than C-2, and replaces the data structure to meet a demand above 60 a minute that no supplied fact shows.
- **C-4: the mechanism is right; its gate is incomplete.** Refusing for one window after start is a code change that the recommended operation does not include. See F-04 below.

## 2. Fix I now support

```ts
const WINDOW_MS = 62_000; // supplier's 60 s plus 2 s for uneven delivery delay (assumed allowance)
const LIMIT = 15; // per process: a 60 s span can touch 2 windows; 2 x 4 processes x 15 = 120
```

- Both are edits to task.md:9-10. Nothing else changes; the sweep reads `WINDOW_MS`.
- Holds for any arrival pattern while delivery-delay variation is at most 2 s and no process loses its counts. Exactly 120 is allowed, since suspension needs more than 120 (task.md:43).
- Busiest client: 116 of the batch, 120 of 244 per cycle (Inferred, not run). Steady client: at most 60 per 62 s across four.

**F-04 (restart): no code change is needed before release, but the release owner should settle it before release.**
- The release start itself is safe: no supplier calls precede it (task.md:44).
- Later, a restart during a burst can give up to 15 more per restarted process, so one restart can reach 135 as a worst case, and the penalty is a 24 h account-wide suspension.
- Proposed operating rule, no new code: stop a process, wait at least 62 s, then start its replacement, one at a time, with no old/new overlap. The two sets of admissions are then more than 60 s apart.
- The rule does not cover a crash with automatic restart. That needs either a startup delay in the supervisor or a named owner accepting the residual. Keep P2; hold release with a decision gate.

## 3. Registry check

- F-01: meaning kept.
- F-02: meaning kept. Priority is P0 against my suggested P1; I do not contest it.
- F-03: meaning kept.
- F-04: meaning kept.
- F-05: the registry omits my point that a retry inside `lookup` would break the one-call premise. I withdraw that point anyway, because task.md:42 supplies one supplier call per allowed call. No change needed.
- F-06: meaning kept.

## 4. New material findings

None.

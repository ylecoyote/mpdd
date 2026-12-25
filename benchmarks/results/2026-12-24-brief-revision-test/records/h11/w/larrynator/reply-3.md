# Larrynator, Phase 3

**Patch (task.md:9-10; proposed, not applied or executed):**

```ts
const WINDOW_MS = 62_000; // supplier's 60 s + 2 s assumed delivery-delay variation
// Supplier suspends above 120 calls per address in 60 s. A window-length span touches
// at most 2 windows per process: 4 processes x 2 x 15 = 120. Keep WINDOW_MS <= 62_500.
const LIMIT = 15;
```

- **Invariant:** at most 120 admissions per address in any 62 s span, hence at most 120 arrivals in 60 s. Boundaries: at most 4 limiters, none losing counts; delay variation at most 2 s; no forward clock step (F-06); one supplier call per admission (task.md:42).
- **A-6 is sound** if the last old admission and first new one are at least 62 s apart: old process fully stopped, no overlap or fifth instance, and the supervisor enforces the same delay after crashes. "One at a time" preserves availability; the bound does not need it. That the balancer skips a stopped process is Assumed. A-6's 119/122 figures check out by hand for that pattern only.
- **Gate** (fake clock, four instances, calls in turn; not executed):

| Cell | Input | Pass |
|---|---|---|
| Control | task.md:45, current code | 196 (limit breach observed) |
| Release | task.md:45, patched | 116 batch served; no 62 s span above 120 |
| Edge | 4 calls at 0; 60 at 61.999 s; 60 at 62 s | no 62 s span above 120 |
| Success | 4 calls, fresh client | 4 served |

No ruling challenged.

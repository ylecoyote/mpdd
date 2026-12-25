# Curlytron Phase 3

**W = 62_000: accepted. A-6 restart rule: accepted.** My "41 per process" figure was wrong; A-6's correction stands.

- **Restart residual can be removed in code with no shared state (optional, Proposed).** A new process admits nothing for one window:
```ts
const STARTED = Date.now();
// first line of allow():
if (now - STARTED < WINDOW_MS) return false;
```
Old admissions end before the new process starts, and new ones begin at least 62 s later, so no 60 s span holds both (Inferred, provided the old process stops admitting when the new one starts). It covers crashes, planned restarts and the F-05 exit path, and replaces A-6's procedure. Cost: go-live starts with 62 s in which every call is refused, and each restart refuses that process's share for 62 s. Recommended if nobody will own crash-restart risk; otherwise A-6 as ruled.

- **Delivery-margin residual: no further simplification.** Only measured send-to-supplier delay variation can size it. LIMIT = 14 would add count headroom (112), not time.

- **Check for the startup hold, only if adopted:** fake clock; admit 15, recreate the limiter, offer calls at +0 s and +61.999 s (all refused) and +62 s (admitted).

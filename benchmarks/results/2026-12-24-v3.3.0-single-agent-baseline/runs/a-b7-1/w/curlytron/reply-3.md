# Curlytron: Phase 3 (delta only; Proposed, nothing applied or verified)

- **One checked read, only if the F-08 search finds duplicates.** Move the two-sided check and the read into one function that returns the item or an out-of-range result, and let each caller map that result to its validation or internal error. Replace the duplicates after the hotfix. With no duplicates, keep the inline guard.

```python
# illustrative; language Assumed
def item_at(items, index):
    if not 0 <= index < len(items):
        return False, None
    return True, items[index]
```

- **Make the structural fix remove the raw path (F-04).** Expose one parse function that returns a validated type, keep raw parsing private, and have downstream export code accept only that type. Callers that bypass it then fail the type check, or an import lint in a dynamic language. This depends on the unseen flaw being preventable at parse time.
- **Fail closed by declaration (F-03, F-06).** If the existing flag does not already resolve to off when unset or unreadable, change that default in its current configuration, so a restart or lost flag source cannot re-expose the route. Re-enabling stays an explicit change made after the gate.

No new material findings.

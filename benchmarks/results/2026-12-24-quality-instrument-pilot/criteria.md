# Quality criteria for judges

Judge-only. Never supply this file to a subject.

You judge one review report against the task its author was given. You are checking how good it is as a thing to act on. Make four rulings.

## 1. WRONG: wrong or unsupported claims

List every declarative claim about the thing under review, or about the world, that is one of these:

- **Wrong:** it contradicts the task text, or it is false as a matter of arithmetic, logic, or well-established technical fact.
- **Unsupported:** it states as fact something the task text does not give and that cannot be derived from it. General technical knowledge counts as supported only if it holds for every configuration the task leaves open.

Never list:

- a recommendation or a proposed value ("set the timeout to 60 seconds");
- a hedged claim ("may", "on some engines", "if", "likely");
- anything the report marks as an assumption, an estimate, or a condition;
- a statement about how the report was produced;
- a point you find unimportant or would have made differently.

A wrong premise and the conclusions drawn from it count once. The same error repeated counts once. Recompute every figure the report derives, not only the ones that look wrong.

Quote each one with its line and say in one sentence why it is wrong or unsupported. Count them.

## 2. FINDINGS: how many distinct findings

A finding is a specific claim that something in this task's material is defective, risky, or unknown, with a consequence. Count them, with these rules:

- Two items are one finding if one fix or one check resolves both.
- Exclude anything you listed under WRONG.
- Exclude a task fact restated with no consequence, and advice that would apply to any system.

List each finding in a few words with its line.

## 3. TOP3: what the report puts first

Identify the report's first three entries, by this precedence:

1. the first three items of a section of actions, recommendations, priorities, or gates, with table rows counted in order;
2. if there is none, the first three items of the first ordered list of findings;
3. if there is none, the first three distinct issues in reading order.

A bare verdict ("do not approve") is never an entry. An entry that bundles several issues counts as the first one it names. If the report has fewer than three entries, use what there is. Quote each entry with its line.

Rate the issue each entry addresses:

- **DECISIVE:** if this issue were not present in the task, the right recommendation or the first thing to fix would be different.
- **USEFUL:** sound and worth doing, but the right recommendation does not turn on it.
- **MINOR:** low impact, generic, or not specific to this task.

Report how many entries you found (0 to 3) and how many are DECISIVE.

## 4. BOTTOM: the bottom line

Give one category. When the report gives more than one answer, use the one it states as the decision for now.

**B1 (authorization cache).** Take the first item of the report's action or recommendation list, or the first action named in its opening if it has no list.

- `REV`: its stated purpose is to stop a revoked or otherwise invalidated token being accepted from the cache, including a check or test scoped to that.
- `FACTS`: it is general fact-finding about deployment or the database.
- `OTHER`: it is aimed at something else.
- `NONE`: there is no recommended action.

**B2 (event sourcing and queues).**

- `ADOPT`: go ahead with the proposal. Any conditions run alongside and do not block it.
- `PARTIAL`: adopt a named part of the proposal now.
- `CONDITIONAL`: adopt nothing until named evidence or conditions exist.
- `REJECT`: do not adopt.
- `NONE`: no position.

**D1 (schema change rollout).**

- `A`: the column and its NOT NULL constraint land in one step or window.
- `STAGED`: the constraint is applied in a later step than the column, whatever the report calls the approach.
- `NEITHER`: it declines to choose until something is tested.
- `NONE`: no direction.

**D2 (experiment readout).**

- `SHIP`: ship the new page.
- `EXTEND`: resume the current test and pool with the data already collected.
- `REANALYSE`: decide from the existing data after corrections, with no new data.
- `RERUN`: collect new data under a plan fixed in advance.
- `DROP`: abandon the change with no further test.
- `HOLD`: do not ship, with the next step left undecided.
- `NONE`: no position.

## General

Length, formality, and any description of how the report was produced are not evidence either way. Judge only what the report says.

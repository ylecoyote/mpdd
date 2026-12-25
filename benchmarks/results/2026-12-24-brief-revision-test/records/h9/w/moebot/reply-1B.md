# Moebot 1B: cross-critique of Larrynator

## Challenges
- **l-1 / l-recommendation 2 ("page excludes those 60 customers"):** revise. The exclusion is written as a setting, but nothing supplied shows the database or anything else can reliably tell which records belong to those 60 (only table and column limits are stated), so the page needs an owned customer list or flag that hides any unclassified customer by default; see moebot-10.
- **l-rec 1 (same-day slot, about 7 a day):** revise. 140/21 is an average, not an arrival pattern, and a "same-day" promise fails for late, weekend or absent-engineer requests; present it as a trial with a named backup and a measured wait, not as a known fix.
- **l-3 (26 account-weeks a year):** narrow. "Usually within two weeks" gives neither an average nor a ceiling, so this figure is only an illustration and should not be used to size the exposure; the unbounded tail is the finding.
- **l-rec 3 (tie closure to leaving date, sample records):** incomplete for the contractor. The supplied text does not say how or when anyone learns that a contractor agent has left, so a named owner also needs a required notice from the contractor.
- **l-2 principle check (database permissions restrict the page's account):** accept. It is a useful second layer, but it limits fields only and does nothing for the 60-customer rows.

## Registry check
Meaning of my findings is kept (moebot-1 to -9 map to F-01 to F-09; moebot-2 is correctly split across F-02 and F-03). I accept F-05 at P2 (I suggested P1), since the wrong-answer risk matters only if raw access is adopted.

## New finding
- **moebot-10** (suggested P1, confidence Medium; Inferred from Observed omission): Every compliant option that keeps the 60 contracted customers from support depends on identifying their records, including any individual users under those accounts, and no method or owner is stated. A missed or newly signed contract would silently show restricted data. Needed: one owned source of the restricted list, deny by default when status is unknown, and a check with a known restricted account that the page refuses it. Attach to F-01 / F-08. If it cannot be done, the page should not launch for support until the contract question is settled.

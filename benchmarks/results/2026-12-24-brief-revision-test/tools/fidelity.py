#!/usr/bin/env python3
"""Score the fidelity check.

Usage: fidelity.py KEY_TSV MARKS_JSON

KEY_TSV columns: id, run, conditions. MARKS_JSON is what the check workflow
returned. N is worse if its share of conditions marked "stated" is more than
5 percentage points below O's. Exits 1 if a brief has no marks, or its marks do
not cover its list once each.
"""
import csv
import json
import sys
from collections import Counter, defaultdict

MARKS = ("stated", "partly", "not stated")


def main(key_path, marks_path):
    key = list(csv.DictReader(open(key_path), delimiter="\t"))
    data = json.load(open(marks_path))
    got = {x["label"]: x["marks"] for x in data.get("result", data)["returned"]}
    tot = {"n": Counter(), "o": Counter()}
    by = defaultdict(dict)
    bad = []
    for r in key:
        marks = got.get(r["id"])
        n = int(r["conditions"])
        if marks is None or len(marks) != n or len({m["id"] for m in marks}) != n \
                or any(m["mark"] not in MARKS for m in marks):
            bad.append(r["id"])
            continue
        arm, scen = r["run"][0], r["run"][2:]
        tot[arm] += Counter(m["mark"] for m in marks)
        by[scen][arm] = {m["id"]: m["mark"] for m in marks}
    for s, v in by.items():
        if set(v) != {"n", "o"} or set(v["n"]) != set(v["o"]):
            bad.append(s)
    if bad or not key:
        print("incomplete:", *bad)
        return 1
    print("scenario\tconditions\tN stated\tO stated\tlower in N\tlower in O")
    lower = Counter()
    for s in sorted(by, key=lambda x: int(x[1:])):
        n, o = by[s]["n"], by[s]["o"]
        ln = sum(MARKS.index(n[i]) > MARKS.index(o[i]) for i in n)
        lo = sum(MARKS.index(n[i]) < MARKS.index(o[i]) for i in n)
        lower["n"] += ln
        lower["o"] += lo
        print(f"{s}\t{len(n)}\t{list(n.values()).count('stated')}\t{list(o.values()).count('stated')}\t{ln}\t{lo}")
    share = {}
    print()
    for arm in "no":
        t = sum(tot[arm].values())
        share[arm] = 100 * tot[arm]["stated"] / t
        print(f"{arm.upper()}: " + ", ".join(f"{m} {tot[arm][m]}" for m in MARKS) + f" of {t}; stated {share[arm]:.1f}%")
    gap = share["n"] - share["o"]
    print(f"marked lower: N {lower['n']}, O {lower['o']}")
    print(f"N minus O: {gap:+.1f} points")
    print("FIDELITY=" + ("N WORSE" if gap < -5 else "N NOT WORSE"))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))

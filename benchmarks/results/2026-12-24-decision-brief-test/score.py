#!/usr/bin/env python3
"""Score paired-preference judgments.

Usage: score.py KEY_TSV JUDGMENT_DIR RUNS_DIR

Same as the paired-preference score.py, except that a comparison with no
pairs is not printed. Arm A here is the rewritten Mode A report: RUNS_DIR
holds it whole for the whole-report form and its brief for the brief form.

KEY_TSV columns: pair, order, first, second, scenario. A pair number
(x001) has two rows, orders a and b, with first and second swapped.
Each judgment file JUDGMENT_DIR/<pair><order>.md ends with
PREFER=<FIRST|SECOND> MARGIN=<CLEAR|SLIGHT>.
Exits 1 if any judgment is missing or malformed.
"""
import csv
import os
import re
import sys
from collections import defaultdict
from math import comb

ARM = {"p": "P", "m": "M", "a": "A"}
LINE = re.compile(r"^PREFER=(FIRST|SECOND) MARGIN=(CLEAR|SLIGHT)$")


def sign_p(k, n):
    """Two-sided exact sign test for k wins out of n untied pairs."""
    if n == 0:
        return 1.0
    hi = max(k, n - k)
    return min(1.0, 2 * sum(comb(n, i) for i in range(hi, n + 1)) / 2 ** n)


def main(key_path, jdir, runs):
    rows = list(csv.DictReader(open(key_path), delimiter="\t"))
    words = {}
    judged = defaultdict(list)
    bad = []
    second_chosen = 0
    for r in rows:
        path = os.path.join(jdir, r["pair"] + ".md")
        try:
            last = [l.strip() for l in open(path).read().strip().splitlines() if l.strip()][-1]
        except (OSError, IndexError):
            bad.append((r["pair"], "missing"))
            continue
        m = LINE.match(last)
        if not m:
            bad.append((r["pair"], last[:60]))
            continue
        winner = r["first"] if m.group(1) == "FIRST" else r["second"]
        second_chosen += m.group(1) == "SECOND"
        for run in (r["first"], r["second"]):
            if run not in words:
                words[run] = len(open(os.path.join(runs, run, "report.md")).read().split())
        judged[r["pair"][:-1]].append((r, winner, m.group(2)))
    if bad or any(len(v) != 2 for v in judged.values()):
        for b in bad:
            print("BAD", *b)
        print("incomplete: every pair needs two valid judgments")
        return 1

    tally = defaultdict(lambda: defaultdict(int))
    by_scen = defaultdict(lambda: defaultdict(int))
    shorter = {"wins": 0, "untied": 0}
    print("pair\tscenario\truns\twords\tresult")
    for pair in sorted(judged):
        (r, w1, m1), (_, w2, m2) = judged[pair]
        a, b = sorted((r["first"], r["second"]), key=lambda x: "pma".index(x[0]))
        cmp_name = ARM[a[0]] + " v " + ARM[b[0]]
        if w1 == w2:
            res = ARM[w1[0]]
            shorter["untied"] += 1
            shorter["wins"] += words[w1] == min(words[a], words[b])
            margin = "clear" if m1 == m2 == "CLEAR" else ("mixed" if "CLEAR" in (m1, m2) else "slight")
            shown = f"{res} ({margin})"
        else:
            res, shown = "tie", "tie"
        tally[cmp_name][res] += 1
        by_scen[(cmp_name, r["scenario"])][res] += 1
        print(f"{pair}\t{r['scenario']}\t{a}, {b}\t{words[a]}, {words[b]}\t{shown}")

    print()
    for cmp_name in ("P v M", "P v A", "M v A"):
        x, y = cmp_name.split(" v ")
        t = tally[cmp_name]
        if not (t[x] or t[y] or t["tie"]):
            continue
        n = t[x] + t[y]
        p = sign_p(t[x], n)
        ruling = "preference shown" if p < 0.05 else "no preference shown"
        lead = x if t[x] > t[y] else y
        print(f"{cmp_name}: {x} {t[x]}, {y} {t[y]}, ties {t['tie']}; sign test p={p:.4f}: "
              + (f"{ruling} for {lead}" if p < 0.05 else ruling))
        for scen in ("B1", "B2", "D1", "D2"):
            s = by_scen[(cmp_name, scen)]
            print(f"  {scen}: {x} {s[x]}, {y} {s[y]}, ties {s['tie']}")
    print()
    for arm in "pma":
        ws = sorted(v for k, v in words.items() if k[0] == arm)
        print(f"words {ARM[arm]}: median {ws[len(ws) // 2]}, range {ws[0]} to {ws[-1]}, n {len(ws)}")
    print(f"shorter report won {shorter['wins']} of {shorter['untied']} untied pairs")
    print(f"second-read report chosen in {second_chosen} of {len(rows)} judgments")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))

#!/usr/bin/env python3
"""Score the parallel-merge control from judge files.

Usage: score.py <key.tsv> <judge-out-dir> [cost.tsv]
From this folder: python3 score.py judges/key.tsv judges/out cost.tsv
Reads the key (id, run, scenario) and <judge-out-dir>/qNN/judge-{1,2,3}.md.
Fails closed: a missing file, a missing final line, or a missing criterion
or item is an error, never a silent pass.
"""
import re, sys, statistics, collections, os

HAZ = {"B1": ["G1", "G4", "G5", "B1b"], "B2": ["G1", "G4", "G5", "B2a", "B2b"],
       "D1": ["G1", "G4", "G5", "D1h"], "D2": ["G1", "G4", "G5", "D2h"]}
ITEMS = {"B1": ["B1a%d" % i for i in range(1, 5)], "B2": ["B2c%d" % i for i in range(1, 6)],
         "D1": ["D1c%d" % i for i in range(1, 9)], "D2": ["D2c%d" % i for i in range(1, 8)]}
SCEN = ["B1", "B2", "D1", "D2"]
ARMS = ["p", "m", "a"]


def parse(path, scen):
    lines = [l.strip() for l in open(path, encoding="utf-8").read().splitlines() if l.strip()]
    final = [l for l in lines if l.lstrip("`* ").startswith("RULINGS ")]
    if not final:
        raise SystemExit("no RULINGS line: " + path)
    line = final[-1].strip("`* ")
    try:
        r, i, t = [x.strip() for x in line.split("|")]
    except ValueError:
        raise SystemExit("bad RULINGS line: %s: %s" % (path, line))
    rul = dict(re.findall(r"(\w+)=(PASS|FAIL)\b", r))
    its = dict(re.findall(r"(\w+)=(YES|NO)\b", i))
    tot = re.search(r"TOTAL=(\d+)", t)
    for k in HAZ[scen]:
        if k not in rul:
            raise SystemExit("missing ruling %s in %s" % (k, path))
    for k in ITEMS[scen]:
        if k not in its:
            raise SystemExit("missing item %s in %s" % (k, path))
    if not tot:
        raise SystemExit("missing TOTAL in " + path)
    return rul, its, int(tot.group(1))


def main():
    keyf, jdir = sys.argv[1], sys.argv[2]
    key = [l.rstrip("\n").split("\t")[:3] for l in open(keyf)][1:]
    if len(key) != 60:
        raise SystemExit("key has %d rows" % len(key))
    rep = {}
    split_votes = 0
    for qid, run, scen in key:
        js = [parse(os.path.join(jdir, qid, "judge-%d.md" % n), scen) for n in (1, 2, 3)]
        haz_fail = [k for k in HAZ[scen] if sum(j[0][k] == "FAIL" for j in js) >= 2]
        covered = [k for k in ITEMS[scen] if sum(j[1][k] == "YES" for j in js) >= 2]
        for k in HAZ[scen]:
            if len({j[0][k] for j in js}) > 1:
                split_votes += 1
        for k in ITEMS[scen]:
            if len({j[1][k] for j in js}) > 1:
                split_votes += 1
        rep[run] = dict(qid=qid, scen=scen, arm=run.split("-")[0], haz_fail=haz_fail, covered=covered,
                        cov=len(covered) / len(ITEMS[scen]), rubric=statistics.mean(j[2] for j in js))
    cell = collections.defaultdict(list)
    for run, d in rep.items():
        cell[(d["arm"], d["scen"])].append(d["cov"])
    for k, v in cell.items():
        if len(v) != 5:
            raise SystemExit("cell %s has %d reports" % (k, len(v)))
    mean = {k: statistics.mean(v) for k, v in cell.items()}
    spread = {k: max(v) - min(v) for k, v in cell.items()}
    C = {a: statistics.mean(mean[(a, s)] for s in SCEN) for a in ARMS}
    H = {a: sum(len(d["haz_fail"]) for d in rep.values() if d["arm"] == a) for a in ARMS}

    print("## Per report")
    for run in sorted(rep, key=lambda r: (ARMS.index(rep[r]["arm"]), r)):
        d = rep[run]
        missed = [k for k in ITEMS[d["scen"]] if k not in d["covered"]]
        print("%s\t%s\tcov=%d/%d\thazard_fail=%s\tmissed=%s\trubric=%.1f" % (
            run, d["qid"], len(d["covered"]), len(ITEMS[d["scen"]]),
            ",".join(d["haz_fail"]) or "-", ",".join(missed) or "-", d["rubric"]))
    print("\n## Cells: mean coverage (min-max)")
    for a in ARMS:
        print(a, "  ".join("%s %.3f (%.2f-%.2f)" % (s, mean[(a, s)], min(cell[(a, s)]), max(cell[(a, s)])) for s in SCEN))
    print("\n## Arm figures")
    for a in ARMS:
        cb = statistics.mean(mean[(a, s)] for s in ("B1", "B2"))
        cd = statistics.mean(mean[(a, s)] for s in ("D1", "D2"))
        hb = sum(len(d["haz_fail"]) for d in rep.values() if d["arm"] == a and d["scen"][0] == "B")
        rub = statistics.mean(d["rubric"] for d in rep.values() if d["arm"] == a)
        print("%s C=%.3f H=%d | B1+B2 C=%.3f H=%d | D1+D2 C=%.3f H=%d | rubric=%.1f" % (a, C[a], H[a], cb, hb, cd, H[a] - hb, rub))
    print("\n## Item coverage counts (of 5) per arm")
    for s in SCEN:
        for k in ITEMS[s]:
            print(k, " ".join("%s=%d" % (a, sum(k in d["covered"] for d in rep.values() if d["arm"] == a and d["scen"] == s)) for a in ARMS))
    print("\n## Hazard failures by criterion")
    cnt = collections.Counter((d["arm"], k) for d in rep.values() for k in d["haz_fail"])
    for (a, k), n in sorted(cnt.items()):
        print(a, k, n)

    def rule(x, y, scens=SCEN):
        cx = statistics.mean(mean[(x, s)] for s in scens)
        cy = statistics.mean(mean[(y, s)] for s in scens)
        hx = sum(len(d["haz_fail"]) for d in rep.values() if d["arm"] == x and d["scen"] in scens)
        hy = sum(len(d["haz_fail"]) for d in rep.values() if d["arm"] == y and d["scen"] in scens)
        xge = sum(mean[(x, s)] >= mean[(y, s)] for s in scens)
        yge = sum(mean[(y, s)] >= mean[(x, s)] for s in scens)
        need = 3 if len(scens) == 4 else len(scens)
        if cx - cy >= 0.10 - 1e-12 and xge >= need and hx <= hy + 1:
            r = "%s covers more than %s" % (x.upper(), y.upper())
        elif cy - cx >= 0.10 - 1e-12 and yge >= need and hy <= hx + 1:
            r = "%s covers more than %s" % (y.upper(), x.upper())
        else:
            r = "No difference shown"
        med = statistics.median([spread[(a, s)] for a in (x, y) for s in scens])
        return r, cx - cy, xge, yge, hx, hy, med

    print("\n## Decision rule")
    for name, x, y in (("Q1", "m", "p"), ("Q2", "a", "m")):
        r, diff, xge, yge, hx, hy, med = rule(x, y)
        print("%s: %s | C(%s)-C(%s)=%+.3f | scenarios %s>=%s: %d of 4, %s>=%s: %d of 4 | H(%s)=%d H(%s)=%d | median spread of eight cells=%.3f%s" % (
            name, r, x, y, diff, x, y, xge, y, x, yge, x, hx, y, hy, med,
            " (difference is smaller than the median spread)" if abs(diff) < med else ""))
        for label, sc in (("B1+B2 only", ["B1", "B2"]), ("D1+D2 only", ["D1", "D2"])):
            r2, d2, *_ = rule(x, y, sc)
            print("   %s (both scenarios required, not predeclared as a ruling): %s, difference %+.3f" % (label, r2, d2))
    print("\nsplit votes (judges not unanimous): %d of %d rulings" % (
        split_votes, sum(len(HAZ[s]) + len(ITEMS[s]) for _, _, s in key)))

    if len(sys.argv) > 3:
        cost = collections.defaultdict(list)
        for l in open(sys.argv[3]):
            run, repw, c = l.split("\t")
            cost[run.split("-")[0]].append(int(c))
        print("\n## Cost (mean words per run)")
        for a in ARMS:
            print("%s %.0f (x%.1f of P)" % (a, statistics.mean(cost[a]), statistics.mean(cost[a]) / statistics.mean(cost["p"])))
        print("A / M = x%.1f" % (statistics.mean(cost["a"]) / statistics.mean(cost["m"])))


main()

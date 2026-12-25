#!/usr/bin/env python3
"""Score the paired judgments of the brief revision test.

Usage: score.py KEY_TSV JUDGMENT_DIR MODELS_TSV FIDELITY_TXT [--missing-are-ties]

KEY_TSV columns: pair, order, form, first, second, scenario. A pair has two
rows, orders a and b, with first and second swapped, or one row with order "-"
if a report had no heading that ends its brief. That pair counts as a tie.
Each judgment ends with PREFER=<FIRST|SECOND> MARGIN=<CLEAR|SLIGHT>.
MODELS_TSV is the output of models.py for the counted judgments.
FIDELITY_TXT is the output of fidelity.py.
A missing or malformed judgment stops the script. After its one repeat, add
--missing-are-ties to count its pair as a tie.
"""
import csv
import os
import re
import sys
from collections import Counter, defaultdict
from math import comb

JUDGE = "claude-opus-5-6"
LINE = re.compile(r"^PREFER=(FIRST|SECOND) MARGIN=(CLEAR|SLIGHT)$")
GO_AHEAD = {"h2", "h3", "h12", "h14", "h16"}
COMPARISONS = [("brief", "n", "o", "PRIMARY"), ("whole", "n", "o", "GUARD"),
               ("whole", "a", "p", "secondary"), ("whole", "a", "m", "secondary"),
               ("brief", "a", "p", "secondary"), ("brief", "a", "m", "secondary")]


def sign_p(k, n):
    """Two-sided exact sign test for k wins out of n untied pairs."""
    if n == 0:
        return 1.0
    hi = max(k, n - k)
    return min(1.0, 2 * sum(comb(n, i) for i in range(hi, n + 1)) / 2 ** n)


def count(pairs, x, y):
    c = Counter(p["result"] for p in pairs)
    return c[x], c[y], c["tie"]


def ruling(w, l, x, y):
    p = sign_p(w, w + l)
    if p < 0.05:
        return p, f"preference shown for {(x if w > l else y).upper()}"
    return p, "no preference shown"


def main(key_path, jdir, models_path, fidelity_path, missing_ok=False):
    models = dict(line.rstrip("\n").split("\t") for line in open(models_path) if line.strip())
    fid = [l.strip() for l in open(fidelity_path) if l.startswith("FIDELITY=")]
    if len(fid) != 1:
        print("no single FIDELITY line")
        return 1
    rows = defaultdict(list)
    for r in csv.DictReader(open(key_path), delimiter="\t"):
        rows[r["pair"][:4]].append(r)
    pairs, bad, chosen, margins, total = [], [], Counter(), Counter(), 0
    for pid, rs in sorted(rows.items()):
        r = rs[0]
        base = {"pair": pid, "form": r["form"], "scenario": r["scenario"], "arms": {r["first"][0], r["second"][0]}}
        if r["order"] == "-":
            pairs.append({**base, "result": "tie", "why": "no brief", "asked_model": False})
            continue
        if len(rs) != 2 or rs[0]["first"] != rs[1]["second"] or rs[0]["second"] != rs[1]["first"]:
            print("key is malformed at", pid)
            return 1
        votes, asked = [], True
        for q in rs:
            try:
                last = [l.strip() for l in open(os.path.join(jdir, q["pair"] + ".md")) if l.strip()][-1]
            except (OSError, IndexError):
                last = "missing"
            m = LINE.match(last)
            if not m:
                bad.append((q["pair"], last[:60]))
                continue
            if q["pair"] not in models:
                print("no model recorded for", q["pair"])
                return 1
            asked = asked and models[q["pair"]] == JUDGE
            votes.append((q["first"] if m.group(1) == "FIRST" else q["second"])[0])
            chosen[m.group(1)] += 1
            margins[(r["form"], "".join(sorted(base["arms"])), votes[-1], m.group(2))] += 1
            total += 1
        if len(votes) == 2:
            pairs.append({**base, "result": votes[0] if votes[0] == votes[1] else "tie",
                          "why": "both judges" if votes[0] == votes[1] else "split", "asked_model": asked})
        else:
            pairs.append({**base, "result": "tie", "why": "missing judgment", "asked_model": False})
    for b in bad:
        print("BAD", *b)
    if bad and not missing_ok:
        print("incomplete: repeat these once, then add --missing-are-ties")
        return 1

    print("pair\tform\tscenario\tarms\tresult\twhy")
    for p in pairs:
        print(p["pair"], p["form"], p["scenario"], "".join(sorted(p["arms"])), p["result"], p["why"], sep="\t")
    print()
    got = {}
    for form, x, y, role in COMPARISONS:
        ps = [p for p in pairs if p["form"] == form and p["arms"] == {x, y}]
        if len({p["scenario"] for p in ps}) != 20 or len(ps) != 20:
            print(f"expected 20 pairs for {form} {x} v {y}, found {len(ps)}")
            return 1
        w, l, t = count(ps, x, y)
        p, text = ruling(w, l, x, y)
        same = [q for q in ps if q["asked_model"]]
        sw, sl, st = count(same, x, y)
        got[(form, x, y)] = (text, sw, sl)
        X, Y = x.upper(), y.upper()
        print(f"{role}: {form}, {X} v {Y}: {X} {w}, {Y} {l}, ties {t}; p={p:.4f}: {text}")
        print(f"  both judges {JUDGE}: {X} {sw}, {Y} {sl}, ties {st}, pairs {len(same)}")
        arms = "".join(sorted((x, y)))
        print("  single judgments: " + ", ".join(
            f"{a.upper()} {margins[(form, arms, a, 'CLEAR')]} clear {margins[(form, arms, a, 'SLIGHT')]} slight" for a in (x, y)))
        if (x, y) == ("n", "o"):
            for name, keep in (("H1 to H10", lambda s: int(s[1:]) <= 10), ("H11 to H20", lambda s: int(s[1:]) > 10),
                               ("without go-ahead scenarios", lambda s: s not in GO_AHEAD),
                               ("go-ahead scenarios", lambda s: s in GO_AHEAD)):
                a, b, c = count([q for q in ps if keep(q["scenario"])], x, y)
                print(f"  {name}: {X} {a}, {Y} {b}, ties {c}")
    print()
    print(f"second-read report chosen in {chosen['SECOND']} of {total} judgments")
    b, g = got[("brief", "n", "o")], got[("whole", "n", "o")]
    tests = [("N is preferred when the brief is read alone", b[0] == "preference shown for N"),
             ("O is not preferred when the whole report is read", g[0] != "preference shown for O"),
             ("N is not worse in the fidelity check", fid[0] == "FIDELITY=N NOT WORSE"),
             ("On brief-alone pairs both judged by the model asked for, N won at least as many as O", b[1] >= b[2])]
    for i, (name, ok) in enumerate(tests, 1):
        print(f"{i}. {name}: {'yes' if ok else 'NO'}")
    print("DECISION=" + ("KEEP THE NEW TEXT" if all(ok for _, ok in tests) else "GO BACK TO THE OLD TEXT"))
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    extra = a[4:] == ["--missing-are-ties"]
    if len(a) != (5 if extra else 4):
        sys.exit(__doc__)
    sys.exit(main(*a[:4], missing_ok=extra))

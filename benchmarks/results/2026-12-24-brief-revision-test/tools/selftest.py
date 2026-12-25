#!/usr/bin/env python3
"""Try the tools of this test on made-up data, including data that must fail.

Run from the repository root: python3 -B <this file> [score|fidelity|models|audit|relay|build ...].
With no names it runs every group. The groups are independent, so they can run at
the same time. Uses a temporary folder.
"""
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit  # noqa: E402
import build  # noqa: E402
import fidelity  # noqa: E402
import models  # noqa: E402
import score  # noqa: E402

FAILED = []
ASKED, OTHER = score.JUDGE, "another-model"


def ok(name, cond, detail=""):
    print(("ok    " if cond else "FAIL  ") + name + ("" if cond else f"  {str(detail)[-400:]}"))
    if not cond:
        FAILED.append(name)


def run(fn, *a, **k):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        try:
            code = fn(*a, **k)
        except SystemExit as e:
            code = e.code or 0
    return code, out.getvalue()


def put(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


# --- score.py ---------------------------------------------------------------

def case(d, vote, fid="N NOT WORSE", model=lambda *a: ASKED, drop=(), spoil=(), nobrief=(), **kw):
    """vote(form, x, y, i) gives the winning arm, 'second', or 'first'."""
    key, mod, n = ["pair\torder\tform\tfirst\tsecond\tscenario"], [], 0
    for form, x, y, _ in score.COMPARISONS:
        for i in range(1, 21):
            n += 1
            if (form, x, y, i) in nobrief:
                key.append(f"t{n:03d}\t-\t{form}\t{x}-h{i}\t{y}-h{i}\th{i}")
                continue
            for o, (a, b) in (("a", (x, y)), ("b", (y, x))):
                pid = f"t{n:03d}{o}"
                key.append(f"{pid}\t{o}\t{form}\t{a}-h{i}\t{b}-h{i}\th{i}")
                v = vote(form, x, y, i)
                pick = {"first": "FIRST", "second": "SECOND"}.get(v) or ("FIRST" if v == a else "SECOND")
                if pid not in drop:
                    put(f"{d}/out/{pid}.md", "text\n" + ("PREFER=BOTH" if pid in spoil else f"PREFER={pick} MARGIN=SLIGHT") + "\n")
                mod.append(f"{pid}\t{model(form, x, y, i)}")
    put(f"{d}/key.tsv", "\n".join(key) + "\n")
    put(f"{d}/models.tsv", "\n".join(mod) + "\n")
    put(f"{d}/fid.txt", f"FIDELITY={fid}\n")
    return run(score.main, f"{d}/key.tsv", f"{d}/out", f"{d}/models.tsv", f"{d}/fid.txt", **kw)


def nv(brief_wins, whole_wins=10):
    def vote(form, x, y, i):
        if x == "n":
            return "n" if i <= (brief_wins if form == "brief" else whole_wins) else "o"
        return "second"
    return vote


def test_score(tmp):
    keep, back = "DECISION=KEEP", "DECISION=GO BACK"
    t = lambda name: os.path.join(tmp, "score-" + name)
    for name, args, want in [
        ("N wins 20 to 0: keep", dict(vote=nv(20)), keep),
        ("N wins 15 to 5: keep", dict(vote=nv(15)), keep),
        ("N wins 14 to 6: go back", dict(vote=nv(14)), back),
        ("O wins 20 to 0: go back", dict(vote=nv(0)), back),
        ("second report always chosen: go back", dict(vote=lambda *a: "second"), back),
        ("first report always chosen: go back", dict(vote=lambda *a: "first"), back),
        ("O preferred whole, 15 to 5: go back", dict(vote=nv(20, 5)), back),
        ("O ahead whole, 14 to 6: keep", dict(vote=nv(20, 6)), keep),
        ("fidelity worse: go back", dict(vote=nv(20), fid="N WORSE"), back),
        ("N behind on the asked-for model: go back",
         dict(vote=nv(15), model=lambda f, x, y, i: ASKED if i > 11 else OTHER), back),
        ("mixed models on every pair: keep", dict(vote=nv(20), model=lambda *a: ASKED + "+" + OTHER), keep),
    ]:
        code, out = case(t(name.replace(" ", "_")), **args)
        ok("score: " + name, code == 0 and want in out, out)
    code, out = case(t("ties"), lambda *a: "second")
    ok("score: one-sided reading order gives only ties", out.count("ties 20;") == 6 and "chosen in 240 of 240" in out, out)
    code, out = case(t("m1"), nv(20), drop=["t001a"])
    ok("score: a missing judgment stops it", code == 1 and "BAD t001a" in out, out)
    code, out = case(t("m2"), nv(20), drop=["t001a"], missing_ok=True)
    ok("score: after the repeat it is a tie", code == 0 and "N 19, O 0, ties 1" in out, out)
    code, out = case(t("m3"), nv(20), spoil=["t003b"])
    ok("score: a malformed last line stops it", code == 1 and "BAD t003b" in out, out)
    code, out = case(t("m4"), nv(20), nobrief=[("brief", "n", "o", 4)])
    ok("score: a report without a brief is a tie", code == 0 and "N 19, O 0, ties 1" in out, out)
    d = t("m5")
    case(d, nv(20))
    put(f"{d}/models.tsv", f"t001a\t{ASKED}\n")
    code, out = run(score.main, f"{d}/key.tsv", f"{d}/out", f"{d}/models.tsv", f"{d}/fid.txt")
    ok("score: an unknown serving model stops it", code == 1 and "no model recorded" in out, out)
    ok("score: sign test 15-5, 14-6, 13-3", [round(score.sign_p(*x), 3) for x in ((15, 20), (14, 20), (13, 16))] == [0.041, 0.115, 0.021])


# --- fidelity.py ------------------------------------------------------------

def test_fidelity(tmp):
    def go(name, n_stated, o_stated, total=100, edit=None):
        d = os.path.join(tmp, "fid-" + name)
        put(f"{d}/key.tsv", f"id\trun\tconditions\nc01\tn-h1\t{total}\nc02\to-h1\t{total}\n")
        res = [{"label": c, "marks": [{"id": f"C{i}", "mark": "stated" if i < k else "partly"} for i in range(total)]}
               for c, k in (("c01", n_stated), ("c02", o_stated))]
        if edit:
            edit(res)
        put(f"{d}/m.json", json.dumps({"result": {"returned": res}}))
        return run(fidelity.main, f"{d}/key.tsv", f"{d}/m.json")
    ok("fidelity: 5 points behind is not worse", "FIDELITY=N NOT WORSE" in go("a", 80, 85)[1])
    ok("fidelity: 6 points behind is worse", "FIDELITY=N WORSE" in go("b", 79, 85)[1])
    ok("fidelity: ahead is not worse", "FIDELITY=N NOT WORSE" in go("c", 90, 70)[1])
    ok("fidelity: a missing brief stops it", go("d", 80, 80, edit=lambda r: r.pop())[0] == 1)
    ok("fidelity: a condition marked twice stops it",
       go("e", 80, 80, edit=lambda r: r[0]["marks"].__setitem__(1, r[0]["marks"][0]))[0] == 1)
    ok("fidelity: a missing mark stops it", go("f", 80, 80, edit=lambda r: r[1]["marks"].pop())[0] == 1)


# --- models.py --------------------------------------------------------------

def test_models(tmp):
    def agent(d, name, text, served):
        lines = [{"type": "user", "message": {"role": "user", "content": text}}]
        lines += [{"type": "assistant", "message": {"role": "assistant", "model": m, "content": []}} for m in served]
        put(f"{d}/agent-{name}.jsonl", "\n".join(json.dumps(x) for x in lines) + "\n")
    d, pat = os.path.join(tmp, "models"), r"prompts/(t\d+[ab])\.txt"
    agent(d, "1", "Read /w/prompts/t002b.txt and", [ASKED, ASKED])
    agent(d, "2", "Read /w/prompts/t001a.txt and", [ASKED, OTHER])
    code, out = run(models.main, d, pat)
    ok("models: every serving model is listed", code == 0 and out == f"t001a\t{ASKED}+{OTHER}\nt002b\t{ASKED}\n", out)
    agent(d, "3", "nothing to find", [ASKED])
    ok("models: an agent without an id fails", run(models.main, d, pat)[0] == 1)
    ok("models: an empty folder fails", run(models.main, os.path.join(tmp, "none"), pat)[0] == 1)


# --- audit.py ---------------------------------------------------------------

def test_audit(tmp):
    ws, d = "/Users/x/ws", os.path.join(tmp, "audit")

    def agent(name, text, uses):
        lines = [{"type": "user", "message": {"content": text}},
                 {"type": "assistant", "message": {"model": ASKED, "content": [
                     {"type": "tool_use", "name": t, "input": i} for t, i in uses]}}]
        put(f"{d}/{name}/agent-1.jsonl", "\n".join(json.dumps(x) for x in lines) + "\n")
        return run(audit.main, ws, [f"{d}/{name}"])
    worker = f"sh {ws}/runs/a-h1/relay.sh next moebot"
    path = lambda p: [("Read", {"file_path": p})]
    for name, text, uses, want in [
        ("a worker's own packet", worker, path(f"{ws}/runs/a-h1/w/moebot/packet-1A.md"), 0),
        ("another worker's folder", worker, path(f"{ws}/runs/a-h1/w/curlytron/reply-1A.md"), 1),
        ("the orchestrator's notes", worker, path(f"{ws}/runs/a-h1/out/trace.md"), 1),
        ("another run", worker, path(f"{ws}/runs/a-h11/task.md"), 1),
        ("the repository", worker, [("Bash", {"command": "cat /Users/x/mpdd/key.md"})], 1),
        ("a web search", worker, [("WebSearch", {"query": "q"})], 1),
        ("a judge's own pair", f"Read {ws}/prompts/t001a.txt", path(f"{ws}/pair/t001a/first.md"), 0),
        ("the key", f"Read {ws}/prompts/t001a.txt", path(f"{ws}/key.tsv"), 1),
        ("another judgment", f"Read {ws}/prompts/t001a.txt", path(f"{ws}/out/t001b.md"), 1),
    ]:
        code, out = agent(name.replace(" ", "_"), text, uses)
        ok(f"audit: {name}: {want} flags", code == 0 and f"1 agents, {want} flags" in out, out)
    ok("audit: an agent without a job fails", agent("none", "hello", [])[0] == 1)


# --- relay.sh ---------------------------------------------------------------

def test_relay(tmp):
    d = os.path.join(tmp, "relay")
    put(f"{d}/relay.sh", open(f"{HERE}/relay.sh").read())
    env = dict(os.environ, RELAY_WAIT="2", RELAY_STEP="1", RELAY_LIMIT="60")

    def sh(*a, **e):
        return subprocess.run(["sh", f"{d}/relay.sh", *a], capture_output=True, text=True, env=dict(env, **e))

    def bg(*a):
        return subprocess.Popen(["sh", f"{d}/relay.sh", *a], stdout=subprocess.PIPE, text=True, env=env)
    r = sh("send", "1A", "larrynator")
    ok("relay: a missing packet is refused", r.returncode == 1 and "missing or empty" in r.stderr, r)
    ok("relay: an unknown phase is refused", sh("send", "1a", "larrynator").returncode == 1)
    ok("relay: an unknown persona is refused", sh("next", "nobody").returncode == 1)
    ok("relay: a worker with no packet is told to wait", "WAITING" in sh("next", "moebot").stdout)
    team = ["larrynator", "curlytron"]
    for p in team:
        put(f"{d}/w/{p}/packet-1A.md", "packet")
    w = [bg("next", p) for p in team]
    o = bg("send", "1A", *team)
    got = [x.communicate()[0] for x in w]
    ok("relay: each worker gets its own packet", all(f"PACKET: w/{p}/packet-1A.md" in g for p, g in zip(team, got)), got)
    ok("relay: asking again without a reply repeats the packet", "PACKET: w/larrynator/packet-1A.md" in sh("next", "larrynator").stdout)
    ok("relay: the orchestrator waits while replies are missing", "WAITING for larrynator curlytron" in o.communicate()[0])
    put(f"{d}/w/larrynator/reply-1A.md", "reply")
    ok("relay: a finished worker waits for more", "WAITING" in sh("next", "larrynator").stdout)
    ok("relay: one reply of two is not enough", "WAITING for curlytron" in sh("send", "1A", *team).stdout)
    put(f"{d}/w/curlytron/reply-1A.md", "")
    ok("relay: an empty reply does not count", "PACKET" in sh("next", "curlytron").stdout)
    put(f"{d}/w/curlytron/reply-1A.md", "reply")
    sh("next", "curlytron")
    ok("relay: all replies release the orchestrator", "All phase 1A replies are in" in sh("send", "1A", *team).stdout)
    ok("relay: finish without a report is refused", sh("finish").returncode == 1)
    put(f"{d}/out/report.md", "report")
    put(f"{d}/out/trace.md", "trace")
    ok("relay: finish releases the workers", sh("finish").returncode == 0 and "FINISHED" in sh("next", "moebot").stdout)
    put(f"{d}/w/moebot/packet-2.md", "packet")
    time.sleep(2)
    ok("relay: a run that stands still is given up", "STOPPED" in sh("send", "2", "moebot", RELAY_LIMIT="1", RELAY_WAIT="9").stdout)


# --- build.py ---------------------------------------------------------------

def jobs_of(ws, name):
    line = next(l for l in open(f"{ws}/wf/{name}.js") if l.startswith("const jobs = "))
    return json.loads(line[len("const jobs = "):])


def test_build(tmp):
    ws = os.path.join(tmp, "ws")
    ok("build: a workspace inside the repository is refused", run(build.workspace, os.path.abspath("x"))[0] not in (0, None)
       and "outside" in str(run(build.workspace, os.path.abspath("x"))[0]))
    code, out = run(build.cmd_runs, ws)
    ok("build: run folders are made", code is None and len(os.listdir(f"{ws}/runs")) == 60, out)
    ok("build: the plain arms do not see MPDD", not any("MPDD" in open(f"{ws}/runs/{a}-{s}/task.md").read() for a in "pm" for s in build.SCEN))
    ok("build: making them twice is refused", run(build.cmd_runs, ws)[0] not in (0, None))
    plain = jobs_of(ws, "plain")
    ok("build: 80 first-stage agents and 20 mergers", sum(len(j["first"]) for j in plain) == 80 and sum(bool(j["then"]) for j in plain) == 20)
    a = [j["label"] for i in range(1, 6) for j in jobs_of(ws, f"mode-a-{i}")]
    ok("build: every Mode A run is in one workflow", sorted(a) == sorted(f"a-{s}" for s in build.SCEN))
    ok("build: records need all 20 reports", "missing or empty" in str(run(build.cmd_records, ws)[0]))
    title = "# Plan: review record and decision\n\n"
    for s in build.SCEN:
        for arm in "pma":
            put(f"{ws}/runs/{arm}-{s}/out/report.md", title + f"BRIEF {arm}-{s}\n\n## Part 2: Review Record\n\nRECORD {arm}-{s}\n")
        put(f"{ws}/runs/a-{s}/out/trace.md", "trace")
        put(f"{ws}/runs/a-{s}/out/draft.md", "text\n## Review Record\n")
        put(f"{ws}/runs/a-{s}/w/moebot/reply-1A.md", "reply")
    code, out = run(build.cmd_records, ws)
    files = [os.path.join(r, f) for r, _, fs in os.walk(f"{ws}/records") for f in fs]
    ok("build: records hold no report, draft, skill or relay file",
       code is None and not any(re.search(r"report|draft|skill|relay", f[len(ws):]) for f in files) and len(files) == 60, files[:5])
    cond = [{"id": f"C{i}", "holds": "h", "condition": "c", "quote": "q", "source": "s"} for i in (1, 2, 3)]
    lists = {s: [] if s == "h2" else cond[1:2] if s == "h3" else cond for s in build.SCEN}
    put(f"{tmp}/l0.json", json.dumps({"returned": [{"label": s, "conditions": cond} for s in build.SCEN[1:]]}))
    ok("build: an incomplete set of lists is refused", "does not cover" in str(run(build.cmd_lists, ws, f"{tmp}/l0.json")[0]))
    put(f"{tmp}/l.json", json.dumps({"result": {"returned": [{"label": s, "conditions": lists[s]} for s in build.SCEN]}}))
    code, out = run(build.cmd_lists, ws, f"{tmp}/l.json")
    ok("build: an empty list needs no strike job", "h2: the record holds no" in out and [j["label"] for j in jobs_of(ws, "strike")] == [s for s in build.SCEN if s != "h2"], out)
    rul = lambda ids: [{"id": i, "ruling": "strike" if i == "C2" else "keep", "reason": "", "quote": ""} for i in ids]
    put(f"{tmp}/r0.json", json.dumps({"returned": [{"label": s, "rulings": rul(["C1", "C2"])} for s in build.SCEN if s != "h2"]}))
    ok("build: rulings that skip an entry are refused", "do not match" in str(run(build.cmd_struck, ws, f"{tmp}/r0.json")[0]))
    put(f"{tmp}/r.json", json.dumps({"returned": [{"label": s, "rulings": rul([c["id"] for c in lists[s]])} for s in build.SCEN if s != "h2"]}))
    code, out = run(build.cmd_struck, ws, f"{tmp}/r.json")
    ok("build: struck entries are gone", "55 listed, 19 struck, 36 kept" in out, out)
    rep = lambda arm, c: open(f"{ws}/runs/{arm}-h1/skill/references/reporting.md", "rb").read() == build.at(c, "references/reporting.md")
    ok("build: N has the new text and O the old", rep("n", build.NEW) and rep("o", build.OLD) and not rep("n", build.OLD))
    same = lambda x: sorted(os.path.relpath(os.path.join(r, f), x) for r, _, fs in os.walk(x) for f in fs if "/skill" not in r)
    ok("build: N and O get the same record, without a report",
       same(f"{ws}/runs/n-h1") == same(f"{ws}/runs/o-h1") and "out/report.md" not in same(f"{ws}/runs/n-h1"))
    for s in build.SCEN:
        for arm in "no":
            end = "\n## Appendix\n" if (arm, s) == ("o", "h7") else "\n### **Part 2 - record**\n"
            put(f"{ws}/runs/{arm}-{s}/out/report.md", title + f"BRIEF {arm}-{s}\n{end}RECORD {arm}-{s}\n")
    code, out = run(build.cmd_checks, ws)
    ok("build: a run without a brief heading is left out of the check", "h7: no heading" in out and len(jobs_of(ws, "check")) == 34 and len(jobs_of(ws, "overstate")) == 19, out)
    b = open(f"{ws}/check/c01/brief.md").read()
    ok("build: a brief keeps its title and loses its record", b.startswith(title) and "BRIEF" in b and "RECORD" not in b, b)
    ok("build: a check folder does not name the arm", not re.search(r"\b[no]-h\d", json.dumps(jobs_of(ws, "check"))))
    code, out = run(build.cmd_pairs, ws)
    key = [l.split("\t") for l in open(f"{ws}/key.tsv").read().strip().split("\n")[1:]]
    ok("build: 120 pairs, one of them a tie for lack of a brief", len({k[0][:4] for k in key}) == 120 and len(key) == 239, len(key))
    good = True
    for pid, order, form, first, second, s in key:
        if order == "-":
            good = good and (form, s) == ("brief", "h7") and {first[0], second[0]} == {"n", "o"}
            continue
        for name, run_ in (("first", first), ("second", second)):
            t = open(f"{ws}/pair/{pid}/{name}.md").read()
            cut = form == "brief" and run_[0] in "ano"
            good = good and f"BRIEF {run_}\n" in t and (f"RECORD {run_}\n" in t) != cut
        p = open(f"{ws}/prompts/{pid}.txt").read()
        good = good and ("absence here does not count" in p) == (form == "brief") and f"/pair/{pid}/first.md" in p and f"/out/{pid}.md" in p
    ok("build: every pair holds the right two texts and prompt", good)
    ok("build: judge jobs name no arm", not re.search(r"\b[pmano]-h\d", json.dumps(jobs_of(ws, "judge"))))
    run(build.cmd_again, ws, "judge", "t001a")
    ok("build: a repeat holds only the named job", [j["label"] for j in jobs_of(ws, "judge-again")] == ["t001a"])
    run(build.cmd_again, ws, "mode-a-1", "a-h2")
    ok("build: a repeated Mode A run starts clean", not os.path.exists(f"{ws}/runs/a-h2/out/report.md") and os.path.exists(f"{ws}/failed/a-h2/out/report.md"))
    real = build.manifest
    if os.path.exists(f"{build.REC}/manifest.json"):
        ok("build: the inputs match the manifest", run(build.verify)[0] in (0, None))
        build.manifest = lambda: {**real(), "seed": 1}
        ok("build: a changed input is refused", "do not match" in str(run(build.verify)[0]))
        build.manifest = real


if __name__ == "__main__":
    groups = {"score": test_score, "fidelity": test_fidelity, "models": test_models,
              "audit": test_audit, "relay": test_relay, "build": test_build}
    names = sys.argv[1:] or list(groups)
    if set(names) - set(groups):
        sys.exit(__doc__)
    with tempfile.TemporaryDirectory() as tmp:
        for n in names:
            groups[n](tmp)
    print(f"\n{len(FAILED)} failed" if FAILED else "\nall passed")
    sys.exit(bool(FAILED))

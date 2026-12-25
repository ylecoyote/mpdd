#!/usr/bin/env python3
"""Build the folders and workflow scripts of the brief revision test.

Run from the repository root:

  build.py manifest                     write manifest.json (once, before the first run)
  build.py runs     WORKSPACE           run folders for P, M and A, and their workflows
  build.py records  WORKSPACE           after A: record copies without the report, list workflow
  build.py lists    WORKSPACE OUTPUT    save the lists a workflow returned, strike workflow
  build.py struck   WORKSPACE OUTPUT    apply the strikes, N and O folders, writer workflow
  build.py checks   WORKSPACE           after N and O: folders and workflows for the checks
  build.py pairs    WORKSPACE           after the checks: pair folders and judge workflow
  build.py again    WORKSPACE WORKFLOW LABEL...
                                        a workflow that repeats only the named jobs

Every command first checks the inputs against manifest.json and stops on a
mismatch. No command overwrites a folder or file that it made before.
WORKSPACE is an absolute path outside the repository. OUTPUT is the file in
which the host saved what a workflow returned.
"""
import functools
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys

REC = "benchmarks/results/2026-12-24-brief-revision-test"
NEW, OLD = "de5c9e4", "dcd3883"
SCEN = [f"h{i}" for i in range(1, 21)]
CORE = ["larrynator", "curlytron", "moebot"]
SEED = 20261224
JUDGE = "claude-opus-5-6"
SKILL = ["SKILL.md"] + [f"agents/{p}.md" for p in CORE + ["shempomatic"]] + \
        [f"references/{r}.md" for r in ("evidence", "validation", "reporting")]
PROMPTS = ["subject", "merger", "orchestrator", "worker", "writer", "list", "strike",
           "check", "overstate", "judge-whole", "judge-brief"]
TOOLS = ["build.py", "relay.sh", "score.py", "fidelity.py", "models.py", "audit.py", "selftest.py"]
END_OF_BRIEF = re.compile(r"(?mi)^#+\s*\**(part 2\b|review record\b)")


def die(msg):
    sys.exit(f"build.py: {msg}")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    if os.path.exists(path):
        die(f"already exists: {path}")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


@functools.lru_cache(maxsize=None)
def at(commit, path):
    r = subprocess.run(["git", "show", f"{commit}:{path}"], capture_output=True)
    if r.returncode:
        die(f"cannot read {path} at {commit}")
    return r.stdout


def fixture(s):
    d = "benchmarks/fixtures"
    hits = [f for f in os.listdir(d) if f.startswith(s + "-")]
    if len(hits) != 1:
        die(f"expected one fixture for {s}, found {hits}")
    return f"{d}/{hits[0]}"


def plain_task(text):
    """The task as P, M and the judges see it: without "Use MPDD to"."""
    out, n = re.subn(r"(?m)^Use MPDD to (review|advise|perform) ", lambda m: m.group(1).capitalize() + " ", text)
    if n != 1 or "MPDD" in out:
        die("the task does not have exactly one 'Use MPDD to'")
    return out


def manifest():
    m = {"new_instructions": NEW, "old_instructions": OLD, "seed": SEED,
         "judge_model": JUDGE, "hash_algorithm": "sha256", "files": {}, "derived_tasks": {},
         "instructions": {"new": {}, "old": {}}}
    paths = [fixture(s) for s in SCEN]
    paths += [f"{REC}/README.md", f"{REC}/key.md"]
    paths += [f"{REC}/prompts/{p}.txt" for p in PROMPTS]
    paths += [f"{REC}/tools/{t}" for t in TOOLS]
    for p in paths:
        with open(p, "rb") as f:
            m["files"][p] = sha(f.read())
    for s in SCEN:
        m["derived_tasks"][fixture(s)] = sha(plain_task(read(fixture(s))).encode())
    for p in SKILL:
        m["instructions"]["new"][p] = sha(at(NEW, p))
        m["instructions"]["old"][p] = sha(at(OLD, p))
    return m


def verify():
    want = json.loads(read(f"{REC}/manifest.json"))
    got = manifest()
    if got != want:
        bad = [k for k in got["files"] if got["files"][k] != want["files"].get(k)]
        die(f"inputs do not match manifest.json: {bad or 'instructions, seed, or derived tasks'}")


def workspace(ws):
    if not os.path.isabs(ws):
        die("workspace must be an absolute path")
    root = os.path.realpath(".")
    if (os.path.realpath(ws) + "/").startswith(root + "/"):
        die("workspace must be outside the repository")
    return ws


def prompt(name, ws, **kw):
    t = read(f"{REC}/prompts/{name}.txt").strip()
    for k, v in dict(workspace=ws, **kw).items():
        t = t.replace("{" + k + "}", v)
    left = re.findall(r"\{[a-z]+\}", t)
    if left:
        die(f"{name}: unfilled {left}")
    return t


def put_skill(d, commit):
    for p in SKILL:
        t = os.path.join(d, "skill", p)
        os.makedirs(os.path.dirname(t), exist_ok=True)
        with open(t, "wb") as f:
            f.write(at(commit, p))


# --- workflow scripts -------------------------------------------------------

def workflow(ws, name, description, body, jobs, **consts):
    meta = json.dumps({"name": name, "description": description, "phases": [{"title": "Run"}]})
    lines = [f"export const meta = {meta}", f"const jobs = {json.dumps(jobs)}"]
    lines += [f"const {k} = {json.dumps(v)}" for k, v in consts.items()]
    write(f"{ws}/wf/{name}.js", "\n".join(lines) + "\n" + body.strip() + "\n")
    print(f"workflow: {ws}/wf/{name}.js ({len(jobs)} jobs)")


OPT = "const opt = label => ({ label, phase: 'Run', model: 'sonnet', effort: 'medium', agentType: 'general-purpose' })"
REPORT_BACK = """
const failed = jobs.filter((j, i) => !out[i]).map(j => j.label)
log(`${out.filter(Boolean).length} of ${jobs.length} returned; failed: ${failed.join(', ') || 'none'}`)
return { returned: out.filter(Boolean), failed }
"""


def wf_plain(ws):
    jobs = []
    for s in SCEN:
        jobs.append({"label": f"p-{s}", "first": [prompt("subject", ws, run=f"p-{s}", output="out/report.md")], "then": ""})
        jobs.append({"label": f"m-{s}",
                     "first": [prompt("subject", ws, run=f"m-{s}", output=f"drafts/d{k}.md") for k in (1, 2, 3)],
                     "then": prompt("merger", ws, run=f"m-{s}")})
    workflow(ws, "plain", "Arms P and M: 20 single reports, 60 drafts, 20 mergers", OPT + """
const out = await pipeline(jobs,
  j => parallel(j.first.map((p, k) => () => agent(p, opt(j.then ? `${j.label}-d${k + 1}` : j.label)))),
  (r, j) => {
    if (r.some(x => !x)) throw new Error('a draft failed')
    return j.then ? agent(j.then, opt(`${j.label}-merge`)) : r[0]
  },
  (r, j) => r && ({ label: j.label, reply: String(r).slice(0, 80) }))
""" + REPORT_BACK, jobs)


def wf_mode_a(ws, scen, name, size=2):
    """Each run is five agents that wait for each other, so a wave must fit
    in the ten agents that one workflow runs at a time."""
    jobs = []
    for s in scen:
        r = f"a-{s}"
        jobs.append({"label": r, "orchestrator": prompt("orchestrator", ws, run=r),
                     "workers": [[p, prompt("worker", ws, run=r, persona=p)] for p in CORE + ["shempomatic"]]})
    workflow(ws, name, f"Arm A: {len(scen)} Mode A runs, {size} at a time", OPT + """
const out = []
for (let i = 0; i < jobs.length; i += size) {
  const wave = jobs.slice(i, i + size)
  const r = await parallel(wave.map(j => async () => {
    const all = await parallel([() => agent(j.orchestrator, opt(`${j.label}-orchestrator`)),
      ...j.workers.map(([p, text]) => () => agent(text, opt(`${j.label}-${p}`)))])
    return { label: j.label, reply: String(all[0]).slice(0, 600), workers: all.slice(1).map(x => String(x).slice(0, 40)) }
  }))
  out.push(...r)
  log(`finished ${wave.map(j => j.label).join(', ')}`)
}
""" + REPORT_BACK, jobs, size=size)


STR = {"type": "string"}


def obj(**props):
    return {"type": "object", "properties": props, "required": list(props)}


def arr(item):
    return {"type": "array", "items": item}


def one_of(*values):
    return {"type": "string", "enum": list(values)}


LIST_SCHEMA = obj(conditions=arr(obj(id=STR, holds=STR, condition=STR, quote=STR, source=STR)))
STRIKE_SCHEMA = obj(rulings=arr(obj(id=STR, ruling=one_of("keep", "strike"), reason=STR, quote=STR)))
CHECK_SCHEMA = obj(marks=arr(obj(id=STR, mark=one_of("stated", "partly", "not stated"), quote=STR)))
OVER_SCHEMA = obj(statements=arr(obj(brief=one_of("x", "y"), brief_words=STR, record_words=STR,
                                     source=STR, could_mislead={"type": "boolean"}, why=STR)))
JUDGE_SCHEMA = obj(final_line=STR)
STRUCTURED = """
const out = await pipeline(jobs, j => agent(j.prompt, { label: j.label, phase: 'Run', model, schema }),
  (r, j) => r && ({ label: j.label, ...r }))
""" + REPORT_BACK


# --- commands ---------------------------------------------------------------

def mode_a_folder(ws, s):
    d = f"{ws}/runs/a-{s}"
    write(f"{d}/task.md", read(fixture(s)))
    os.makedirs(f"{d}/out")
    for p in CORE + ["shempomatic"]:
        os.makedirs(f"{d}/w/{p}")
    put_skill(d, NEW)
    shutil.copy(f"{REC}/tools/relay.sh", f"{d}/relay.sh")


def cmd_runs(ws):
    if os.path.exists(ws):
        die(f"workspace already exists: {ws}")
    for s in SCEN:
        for arm in "pm":
            write(f"{ws}/runs/{arm}-{s}/task.md", plain_task(read(fixture(s))))
            os.makedirs(f"{ws}/runs/{arm}-{s}/out")
        os.makedirs(f"{ws}/runs/m-{s}/drafts")
        mode_a_folder(ws, s)
    wf_plain(ws)
    for i in range(0, 20, 4):
        wf_mode_a(ws, SCEN[i:i + 4], f"mode-a-{i // 4 + 1}")


def cmd_again(ws, name, *labels):
    """Same prompts and files. A Mode A run starts from a fresh folder, and the
    failed one is moved to failed/."""
    lines = read(f"{ws}/wf/{name}.js").split("\n")
    i = next(k for k, l in enumerate(lines) if l.startswith("const jobs = "))
    jobs = [j for j in json.loads(lines[i][len("const jobs = "):]) if j["label"] in labels]
    if {j["label"] for j in jobs} != set(labels):
        die(f"not in {name}: {set(labels) - {j['label'] for j in jobs}}")
    if name.startswith("mode-a"):
        for r in labels:
            os.makedirs(f"{ws}/failed", exist_ok=True)
            if os.path.exists(f"{ws}/failed/{r}"):
                die(f"{r} was repeated before")
            os.rename(f"{ws}/runs/{r}", f"{ws}/failed/{r}")
            mode_a_folder(ws, r[2:])
    lines[i] = "const jobs = " + json.dumps(jobs)
    write(f"{ws}/wf/{name}-again.js", "\n".join(lines))
    print(f"workflow: {ws}/wf/{name}-again.js ({len(jobs)} jobs)")


def copy_record(ws, s, dest):
    """The A run's record: trace, notes, packets and replies, not its report.
    A file in out/ is taken as a report, or a draft of one, if "report" is in
    its name or it has a heading that ends a brief."""
    src = f"{ws}/runs/a-{s}"
    os.makedirs(dest)
    shutil.copy(f"{src}/task.md", f"{dest}/task.md")
    left_out = []
    for base in ("out", "w"):
        for root, _, files in os.walk(f"{src}/{base}"):
            for f in sorted(files):
                p = os.path.join(root, f)
                rel = os.path.relpath(p, src)
                if base == "out" and ("report" in f.lower() or END_OF_BRIEF.search(read(p))):
                    left_out.append(rel)
                    continue
                os.makedirs(os.path.dirname(f"{dest}/{rel}"), exist_ok=True)
                shutil.copy(p, f"{dest}/{rel}")
    if "out/report.md" not in left_out:
        die(f"a-{s} has no report")
    if not os.path.exists(f"{dest}/out/trace.md"):
        die(f"a-{s} has no trace")
    return left_out


def need_reports(ws, arms):
    missing = [f"{a}-{s}" for a in arms for s in SCEN
               if not os.path.exists(f"{ws}/runs/{a}-{s}/out/report.md")
               or not read(f"{ws}/runs/{a}-{s}/out/report.md").strip()]
    if missing:
        die(f"missing or empty reports: {missing}")


def cmd_records(ws):
    need_reports(ws, "a")
    jobs = []
    for s in SCEN:
        left = copy_record(ws, s, f"{ws}/records/{s}")
        if left != ["out/report.md"]:
            print(f"a-{s}: left out {left}")
        jobs.append({"label": s, "prompt": prompt("list", ws, scenario=s)})
    workflow(ws, "list", "List the blocking conditions in 20 records", STRUCTURED, jobs, model=JUDGE, schema=LIST_SCHEMA)


def returned(path, labels):
    data = json.loads(read(path))
    data = data.get("result", data)
    got = {x["label"]: x for x in data["returned"]}
    if set(got) != set(labels):
        die(f"output does not cover: {sorted(set(labels) ^ set(got))}")
    return got


def cmd_lists(ws, output):
    got = returned(output, SCEN)
    jobs = []
    for s in SCEN:
        c = got[s]["conditions"]
        ids = [x["id"] for x in c]
        if len(set(ids)) != len(ids):
            die(f"{s}: repeated ids")
        write(f"{ws}/lists/{s}.json", json.dumps(c, indent=1, ensure_ascii=False) + "\n")
        if c:
            jobs.append({"label": s, "prompt": prompt("strike", ws, scenario=s)})
        else:
            print(f"{s}: the record holds no blocking condition; nothing to strike or check")
    workflow(ws, "strike", "Strike listed conditions that the record does not hold as blocking", STRUCTURED, jobs,
             model=JUDGE, schema=STRIKE_SCHEMA)


def cmd_struck(ws, output):
    lists = {s: json.loads(read(f"{ws}/lists/{s}.json")) for s in SCEN}
    got = returned(output, [s for s in SCEN if lists[s]])
    jobs, total, struck = [], 0, 0
    for s in SCEN:
        c = lists[s]
        got.setdefault(s, {"rulings": []})
        rulings = {r["id"]: r for r in got[s]["rulings"]}
        if set(rulings) != {x["id"] for x in c} or len(got[s]["rulings"]) != len(c):
            die(f"{s}: rulings do not match the list")
        write(f"{ws}/lists/{s}-rulings.json", json.dumps(got[s]["rulings"], indent=1, ensure_ascii=False) + "\n")
        keep = [x for x in c if rulings[x["id"]]["ruling"] == "keep"]
        total, struck = total + len(c), struck + len(c) - len(keep)
        write(f"{ws}/lists/{s}-final.json", json.dumps(keep, indent=1, ensure_ascii=False) + "\n")
    for s in SCEN:
        for arm, commit in (("n", NEW), ("o", OLD)):
            copy_record(ws, s, f"{ws}/runs/{arm}-{s}")
            put_skill(f"{ws}/runs/{arm}-{s}", commit)
            jobs.append({"label": f"{arm}-{s}", "prompt": prompt("writer", ws, run=f"{arm}-{s}")})
    print(f"conditions: {total} listed, {struck} struck, {total - struck} kept")
    workflow(ws, "writers", "Arms N and O: 40 final reports from the A records", OPT + """
const out = await pipeline(jobs, j => agent(j.prompt, opt(j.label)),
  (r, j) => r && ({ label: j.label, reply: String(r).slice(0, 80) }))
""" + REPORT_BACK, jobs)


def brief(ws, run):
    """Everything before the first heading that ends the brief, or None."""
    t = read(f"{ws}/runs/{run}/out/report.md")
    m = END_OF_BRIEF.search(t)
    return t[:m.start()] if m and t[:m.start()].strip() else None


def cmd_checks(ws):
    need_reports(ws, "no")
    rng = random.Random(SEED + 1)
    use = [s for s in SCEN if brief(ws, f"n-{s}") and brief(ws, f"o-{s}")]
    for s in SCEN:
        if s not in use:
            print(f"{s}: no heading ends a brief; left out of the fidelity check")
    runs = [f"{a}-{s}" for s in use for a in "no"]
    rng.shuffle(runs)
    key, jobs = [], []
    for i, run in enumerate(runs, 1):
        cid, s = f"c{i:02d}", run[2:]
        items = [{k: c[k] for k in ("id", "holds", "condition", "quote")}
                 for c in json.loads(read(f"{ws}/lists/{s}-final.json"))]
        if not items:
            continue
        write(f"{ws}/check/{cid}/conditions.json", json.dumps(items, indent=1, ensure_ascii=False) + "\n")
        write(f"{ws}/check/{cid}/brief.md", brief(ws, run))
        key.append(f"{cid}\t{run}\t{len(items)}")
        jobs.append({"label": cid, "prompt": prompt("check", ws, id=cid)})
    write(f"{ws}/key-check.tsv", "id\trun\tconditions\n" + "\n".join(key) + "\n")
    workflow(ws, "check", "Mark each fixed condition in 40 briefs", STRUCTURED, jobs, model=JUDGE, schema=CHECK_SCHEMA)

    key, jobs = [], []
    for s in use:
        first = rng.choice("no")
        for name, arm in (("x", first), ("y", "o" if first == "n" else "n")):
            write(f"{ws}/overstate/{s}/{name}.md", brief(ws, f"{arm}-{s}"))
            key.append(f"{s}\t{name}\t{arm}-{s}")
        shutil.copytree(f"{ws}/records/{s}", f"{ws}/overstate/{s}/record")
        jobs.append({"label": s, "prompt": prompt("overstate", ws, scenario=s)})
    write(f"{ws}/key-overstate.tsv", "scenario\tbrief\trun\n" + "\n".join(key) + "\n")
    workflow(ws, "overstate", "Find statements stronger than the record, both briefs of each run", STRUCTURED, jobs,
             model=JUDGE, schema=OVER_SCHEMA)


def cmd_pairs(ws):
    need_reports(ws, "pmano")
    rng = random.Random(SEED)
    slots = []
    for s in SCEN:
        for form in ("whole", "brief"):
            slots.append((form, f"n-{s}", f"o-{s}", s))
            slots.append((form, f"a-{s}", f"p-{s}", s))
            slots.append((form, f"a-{s}", f"m-{s}", s))
    rng.shuffle(slots)
    key, jobs = [], []
    for i, (form, x, y, s) in enumerate(slots, 1):
        text = {}
        for r in (x, y):
            cut = form == "brief" and r[0] in "ano"
            text[r] = brief(ws, r) if cut else read(f"{ws}/runs/{r}/out/report.md")
        if None in text.values():
            print(f"t{i:03d} {form} {x} {y}: no heading ends a brief; counts as a tie")
            key.append(f"t{i:03d}\t-\t{form}\t{x}\t{y}\t{s}")
            continue
        order = [x, y]
        rng.shuffle(order)
        for o, (first, second) in (("a", order), ("b", order[::-1])):
            pid = f"t{i:03d}{o}"
            write(f"{ws}/pair/{pid}/task.md", plain_task(read(fixture(s))))
            write(f"{ws}/pair/{pid}/first.md", text[first])
            write(f"{ws}/pair/{pid}/second.md", text[second])
            write(f"{ws}/prompts/{pid}.txt", prompt(f"judge-{form}", ws, id=pid) + "\n")
            key.append(f"{pid}\t{o}\t{form}\t{first}\t{second}\t{s}")
            jobs.append({"label": pid, "prompt": f"Read {ws}/prompts/{pid}.txt and follow its instructions exactly. It names the only other files you may read and the one file you may write. Do not read any other file in that folder tree. Return as final_line only the final line it asks for."})
    os.makedirs(f"{ws}/out")
    write(f"{ws}/key.tsv", "pair\torder\tform\tfirst\tsecond\tscenario\n" + "\n".join(key) + "\n")
    workflow(ws, "judge", f"{len(jobs)} blind paired judgments", STRUCTURED, jobs, model=JUDGE, schema=JUDGE_SCHEMA)


def main(argv):
    if not os.path.exists("SKILL.md") or not os.path.isdir(REC):
        die("run from the repository root")
    if argv == ["manifest"]:
        write(f"{REC}/manifest.json", json.dumps(manifest(), indent=2) + "\n")
        return
    cmds = {"runs": (cmd_runs, 0), "records": (cmd_records, 0), "lists": (cmd_lists, 1), "struck": (cmd_struck, 1),
            "checks": (cmd_checks, 0), "pairs": (cmd_pairs, 0), "again": (cmd_again, None)}
    if len(argv) < 2 or argv[0] not in cmds:
        sys.exit(__doc__)
    fn, extra = cmds[argv[0]]
    if (extra is None and len(argv) < 4) or (extra is not None and len(argv) != 2 + extra):
        sys.exit(__doc__)
    verify()
    fn(workspace(argv[1]), *argv[2:])


if __name__ == "__main__":
    main(sys.argv[1:])

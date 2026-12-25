#!/usr/bin/env python3
"""List what the agents of a workflow opened outside their own files.

Usage: audit.py WORKSPACE TRANSCRIPT_DIR...

For each agent, finds the job in its first message and flags every path in a
tool call that lies outside that job's files, a worker's look at another
worker's folder or at out/, and any use of web, agent, or skill tools. The
host's own store of an agent's long tool output is not flagged. Flags are for
reading by hand. They change no count. Exits 1 if an agent's job is not found.
"""
import glob
import json
import re
import sys
from collections import Counter

BARRED = ("SendMessage", "Agent", "WebSearch", "WebFetch", "Skill", "Workflow")


def allowed(ws, kind, job, persona, path):
    roots = [f"{ws}/{kind}/{job}"]
    if kind == "records":
        roots += [f"{ws}/lists/{job}.json"]
    if kind == "prompts":
        roots = [f"{ws}/prompts/{job}.txt", f"{ws}/pair/{job}", f"{ws}/out/{job}.md"]
    if not any((path + "/").startswith(r + "/") for r in roots):
        return False
    if persona and re.search(r"/(out|relay)(/|$)", path):
        return False
    return not (persona and re.search(r"/w/\w", path) and f"/w/{persona}" not in path)


def main(ws, dirs):
    n, flags, lost, served = 0, 0, 0, Counter()
    for d in dirs:
        for f in sorted(glob.glob(d + "/agent-*.jsonl")):
            n, job, persona, uses = n + 1, None, None, []
            for line in open(f, encoding="utf-8"):
                o = json.loads(line)
                m = o.get("message") or {}
                if o.get("type") == "user" and job is None:
                    text = json.dumps(m.get("content"))
                    hit = re.search(re.escape(ws) + r"/(runs|records|check|overstate|prompts)/([a-z0-9-]+)", text)
                    if hit:
                        job = hit.groups()
                        p = re.search(r"relay\.sh next (\w+)", text)
                        persona = p.group(1) if p else None
                if o.get("type") == "assistant":
                    served[m.get("model")] += 1
                    uses += [b for b in m.get("content") or [] if isinstance(b, dict) and b.get("type") == "tool_use"]
            if not job:
                print("no job found:", f)
                lost += 1
                continue
            for b in uses:
                if b["name"] in BARRED:
                    print("tool", *job, persona or "", b["name"], sep="\t")
                    flags += 1
                inp = {k: v for k, v in b["input"].items() if k not in ("content", "description", "old_string", "new_string")}
                for path in re.findall(r"(?<![\w.])/(?:Users|private|tmp|etc|var|home)\b[^\s\"'\\;,)|&>]*", json.dumps(inp)):
                    if b["name"] == "StructuredOutput" or "/tool-results/" in path or allowed(ws, *job, persona, path):
                        continue
                    print("path", *job, persona or "", b["name"], path, sep="\t")
                    flags += 1
    print(f"{n} agents, {flags} flags, {lost} without a job; replies by model: {dict(served)}")
    return 1 if lost or not n else 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1].rstrip("/"), sys.argv[2:]))

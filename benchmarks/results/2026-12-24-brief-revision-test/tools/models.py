#!/usr/bin/env python3
"""List the model that served each agent of a workflow.

Usage: models.py TRANSCRIPT_DIR PATTERN

PATTERN is a regular expression with one group that finds the job's id in the
agent's first messages, for example 'prompts/(t\\d+[ab])\\.txt'. Prints
id<TAB>models, where models are every model named in the agent's replies,
joined with "+". Exits 1 if an agent has no id or no reply. If an id was run
more than once, it is printed once for each run.
"""
import glob
import json
import os
import re
import sys


def main(tdir, pattern):
    pat, rows, bad = re.compile(pattern), [], 0
    files = sorted(glob.glob(os.path.join(tdir, "agent-*.jsonl")))
    for path in files:
        jid, models = None, []
        for line in open(path, encoding="utf-8"):
            o = json.loads(line)
            m = o.get("message") or {}
            if o.get("type") == "user" and jid is None:
                hit = pat.search(json.dumps(m.get("content")))
                jid = hit.group(1) if hit else None
            if o.get("type") == "assistant" and m.get("model") and m["model"] not in models:
                models.append(m["model"])
        if not jid or not models:
            print(f"models.py: no id or no reply in {os.path.basename(path)}", file=sys.stderr)
            bad += 1
            continue
        rows.append((jid, "+".join(models)))
    for r in sorted(rows):
        print("\t".join(r))
    return 1 if bad or not files else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))

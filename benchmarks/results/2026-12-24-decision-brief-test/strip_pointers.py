#!/usr/bin/env python3
"""Make each decision brief stand alone by deleting its pointers to Part 2.

Usage: strip_pointers.py BRIEFS_DIR OUT_DIR

Reads BRIEFS_DIR/<run>/report.md for the 20 Mode A runs and writes
OUT_DIR/<run>/report.md. It only deletes text: nothing is added or
reworded. Each deletion must match exactly once, or the script stops.
It also stops if a pointer to the record is left behind.
"""
import os
import re
import sys

LABEL = re.compile(r"^#{1,2} Part 1: Decision [Bb]rief$")

# Closing line of each brief: deleted as a whole line.
LINES = {
    "a-b1-1": ["Supporting findings, tests and evidence are in the review record below."],
    "a-b1-2": ["*Supporting detail, test definitions and every finding are in the review record below.*"],
    "a-b1-3": ["*The review record below holds the findings, test cases and reasoning.*"],
    "a-b1-4": ["Full detail is in the review record below."],
    "a-b1-5": ["The supporting detail is in the review record below."],
    "a-b2-1": ["The supporting record follows in Part 2."],
    "a-b2-2": ["The supporting record follows."],
    "a-b2-3": ["The record below holds the findings, test plan and reasoning."],
    "a-b2-4": ["The supporting record follows in Part 2."],
    "a-b2-5": ["The supporting record follows in Part 2."],
    "a-d1-1": [],
    "a-d1-2": ["The record below holds the findings, checks and reasoning, including one lower-priority point about writes during A's window."],
    "a-d1-3": [],
    "a-d1-4": ["The detail behind each point is in the review record below."],
    "a-d1-5": ["The supporting record follows."],
    "a-d2-1": ["*The findings, test conditions and disagreements are in the review record below.*"],
    "a-d2-2": ["The full findings and checks are in the review record below."],
    "a-d2-3": ["The review record follows."],
    "a-d2-4": ["The supporting record follows."],
    "a-d2-5": ["*Supporting detail is in the review record below.*"],
}

# Words inside a line that point to the record or to a part of it. Deleted in
# the order given, so a later entry only has to be unique by then.
PHRASES = {
    "a-b2-1": [" in the record"],
    "a-b2-2": [" The test plan below was assembled afterwards and none of them reviewed it."],
    "a-b2-3": [" to the record", " The test plan below was assembled afterwards and nobody else reviewed it."],
    "a-b2-4": [" The detailed test plan below has not been reviewed by them."],
    "a-b2-5": [" to the record"],
    "a-d1-1": ["The record below also holds "],
    "a-d1-2": [": decision brief and review record"],
    "a-d1-3": [" are in the review record below, with the supporting detail"],
    "a-d1-4": [" The checklist of conditions in the record was assembled after their discussion and they did not review it.",
               " in the record"],
    "a-d1-5": [", with strict conditions given in the record"],
    "a-d2-1": [" (details in the record)", " to the record"],
    "a-d2-3": [" are in the record"],
    "a-d2-4": [" to the record"],
    "a-d2-5": [" to the record"],
}

LEFT = re.compile(
    r"review record|supporting record|record (below|follows)|\bPart [12]\b"
    r"|(left to|remain in|are in|details in|given in|conditions in|items in) the record\b"
    r"|test plan below",
    re.I,
)


def strip(run, text):
    lines = text.rstrip().splitlines()
    labels = [i for i, l in enumerate(lines) if LABEL.match(l)]
    if len(labels) > 1:
        sys.exit(f"{run}: more than one Part 1 heading")
    for i in labels:
        del lines[i]
    for want in LINES[run]:
        hits = [i for i, l in enumerate(lines) if l.strip() == want]
        if len(hits) != 1:
            sys.exit(f"{run}: line matched {len(hits)} times: {want}")
        del lines[hits[0]]
    text = "\n".join(lines)
    for phrase in PHRASES.get(run, []):
        if text.count(phrase) != 1:
            sys.exit(f"{run}: phrase matched {text.count(phrase)} times: {phrase}")
        text = text.replace(phrase, "")
    text = re.sub(r"(\n\s*---\s*)+$", "", text.rstrip())
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    left = LEFT.search(text)
    if left:
        sys.exit(f"{run}: pointer left behind: {left.group(0)}")
    return text


def main(src, out):
    for run in sorted(LINES):
        with open(os.path.join(src, run, "report.md")) as f:
            before = f.read()
        after = strip(run, before)
        os.makedirs(os.path.join(out, run), exist_ok=True)
        with open(os.path.join(out, run, "report.md"), "w") as f:
            f.write(after)
        print(f"{run}\t{len(before.split())}\t{len(after.split())}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])

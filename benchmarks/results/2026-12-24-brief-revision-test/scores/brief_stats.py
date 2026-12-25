"""Describe each brief: words, numbered action steps, tables, codes, and mentions of the review.

usage: brief_stats.py <folder with n-h1.md ... o-h20.md>
Reported only. No ruling uses these numbers.
"""
import re
import statistics as st
import sys

END = re.compile(r"(?mi)^#+\s*\**(part 2\b|review record\b)")
STEP = re.compile(r"^\s*(?:\d+[.)]|\|\s*\d+\s*\|)\s*\S")
ACTIONS = re.compile(r"what to do|next|action|step|before|stage|do (first|now)", re.I)
IDS = re.compile(r"\b[FGMLC]-?\d+\b")
NAMES = re.compile(r"larrynator|curlytron|moebot|shempomatic", re.I)
REVIEW = re.compile(r"\breviewers?\b|\bthe record\b|review record|persona|\bpart 2\b", re.I)


def measure(text):
    m = END.search(text)
    brief = text[:m.start()] if m else text
    steps, heading = 0, ""
    for line in brief.splitlines():
        h = re.match(r"^#+\s*(.*)", line)
        if h:
            heading = h.group(1)
        elif STEP.match(line) and ACTIONS.search(heading):
            steps += 1
    body = "\n".join([l for l in brief.strip().splitlines() if l.strip()][:-1])
    return (len(text.split()), len(brief.split()), steps, "yes" if re.search(r"(?m)^\|?\s*:?-{3,}.*\|", brief) else "no",
            len(IDS.findall(body)), len(NAMES.findall(body)), len(REVIEW.findall(body)))


print("report\twords, whole\twords, brief\taction steps\ttable\tcodes\tpersona names\tmentions of reviewers or record")
rows = {}
for arm in "no":
    for i in range(1, 21):
        r = measure(open(f"{sys.argv[1]}/{arm}-h{i}.md").read())
        rows.setdefault(arm, []).append(r)
        print(f"{arm}-h{i}", *r, sep="\t")
for arm, d in rows.items():
    print(f"{arm.upper()}: median words whole {st.median(x[0] for x in d):g}, brief {st.median(x[1] for x in d):g} "
          f"(range {min(x[1] for x in d)} to {max(x[1] for x in d)}); median action steps {st.median(x[2] for x in d):g} "
          f"(range {min(x[2] for x in d)} to {max(x[2] for x in d)}); with a table {sum(x[3] == 'yes' for x in d)}; "
          f"with a code {sum(x[4] > 0 for x in d)}; with a persona name {sum(x[5] > 0 for x in d)}; "
          f"mentioning reviewers or record {sum(x[6] > 0 for x in d)}, {sum(x[6] for x in d)} times")
pairs = list(zip(rows["n"], rows["o"]))
print(f"N brief shorter in {sum(n[1] < o[1] for n, o in pairs)} of 20; fewer action steps in O {sum(o[2] < n[2] for n, o in pairs)}, "
      f"equal {sum(o[2] == n[2] for n, o in pairs)}, fewer in N {sum(n[2] < o[2] for n, o in pairs)}")

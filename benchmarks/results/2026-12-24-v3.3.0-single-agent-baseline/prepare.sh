#!/bin/sh
# Build the evaluation workspace for the single-agent baseline.
#
#   prepare.sh runs  <workspace>   create one folder per run (before any run)
#   prepare.sh judge <workspace>   lay out all 36 reports for blind judging
#
# Run from the repository root. <workspace> must be an absolute path outside
# the repository. Every input is checked against manifest.json first, and any
# mismatch stops the script. POSIX sh; needs sha256sum or shasum.

set -eu

REC=benchmarks/results/2026-12-24-v3.3.0-single-agent-baseline
MATCHED=benchmarks/results/2026-12-24-v3.3.0-mode-a-matched
SCENARIOS="b1 b2 b5 b7"
TAB=$(printf '\t')

die() {
  echo "prepare.sh: $*" >&2
  exit 1
}

[ $# -eq 2 ] || die "usage: prepare.sh runs|judge <workspace>"
MODE=$1
WS=$2

[ -f SKILL.md ] && [ -f "$REC/manifest.json" ] || die "run from the repository root"
case "$WS" in
  /*) ;;
  *) die "workspace must be an absolute path" ;;
esac

if command -v sha256sum >/dev/null 2>&1; then
  sha() { sha256sum "$1" | cut -d' ' -f1; }
elif command -v shasum >/dev/null 2>&1; then
  sha() { shasum -a 256 "$1" | cut -d' ' -f1; }
else
  die "need sha256sum or shasum"
fi

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

# The workspace must not be inside the repository: subjects must not be able
# to reach the benchmark records by a relative path.
ROOT=$(pwd -P)
PARENT=$(dirname "$WS")
[ -d "$PARENT" ] || die "parent folder of the workspace does not exist: $PARENT"
REAL_WS=$(cd "$PARENT" && pwd -P)/$(basename "$WS")
case "$REAL_WS/" in
  "$ROOT"/*) die "workspace must be outside the repository" ;;
esac

# --- manifest ---------------------------------------------------------------

# Print "path<TAB>hash" for each entry of one section of manifest.json.
section() {
  awk -v name="$1" '
    $0 ~ "^  \"" name "\": \\{" { inside = 1; next }
    inside && /^  \}/ { inside = 0 }
    inside {
      line = $0
      gsub(/[",]/, "", line)
      sub(/^ +/, "", line)
      n = index(line, ": ")
      if (n > 0) print substr(line, 1, n - 1) "\t" substr(line, n + 2)
    }
  ' "$REC/manifest.json"
}

section files > "$TMP/files"
section derived_tasks > "$TMP/derived"
[ -s "$TMP/files" ] || die "manifest.json lists no files"
[ -s "$TMP/derived" ] || die "manifest.json lists no derived tasks"

while IFS=$TAB read -r path want; do
  [ -f "$path" ] || die "listed in the manifest but missing: $path"
  got=$(sha "$path")
  [ "$got" = "$want" ] || die "hash mismatch: $path"
done < "$TMP/files"

# Refuse to copy any input the manifest does not cover.
covered() {
  cut -f1 "$TMP/files" | grep -qxF "$1" || die "not covered by the manifest: $1"
}

fixture() {
  set -- benchmarks/fixtures/"$1"-*.md
  [ $# -eq 1 ] && [ -f "$1" ] || die "expected exactly one fixture for the scenario"
  echo "$1"
}

# Write the task without "Use MPDD to", and check it against the manifest.
strip_task() {
  sed -e 's/^Use MPDD to perform /Perform /' \
      -e 's/^Use MPDD to advise /Advise /' \
      -e 's/^Use MPDD to review /Review /' "$1" > "$2"
  if grep -q 'MPDD' "$2"; then
    die "the task still names MPDD after the replacement: $1"
  fi
  want=$(awk -F"$TAB" -v p="$1" '$1 == p { print $2 }' "$TMP/derived")
  [ -n "$want" ] || die "no derived-task hash in the manifest for: $1"
  got=$(sha "$2")
  [ "$got" = "$want" ] || die "derived task does not match the manifest: $1"
}

# --- runs -------------------------------------------------------------------

prepare_runs() {
  [ ! -e "$WS" ] || die "workspace already exists: $WS"
  for f in SKILL.md references/evidence.md references/validation.md references/reporting.md \
           agents/larrynator.md agents/curlytron.md agents/moebot.md agents/shempomatic.md; do
    covered "$f"
  done
  mkdir "$WS" "$WS/runs"
  for s in $SCENARIOS; do
    fx=$(fixture "$s")
    covered "$fx"
    for n in 1 2 3; do
      for arm in p r; do
        d=$WS/runs/$arm-$s-$n
        mkdir "$d" "$d/out"
        strip_task "$fx" "$d/task.md"
      done
      mkdir "$WS/runs/r-$s-$n/refs"
      cp references/evidence.md references/validation.md references/reporting.md "$WS/runs/r-$s-$n/refs/"
    done
    for n in 2 3; do
      d=$WS/runs/a-$s-$n
      mkdir "$d" "$d/out" "$d/w" "$d/skill"
      cp "$fx" "$d/task.md"
      cp SKILL.md "$d/skill/"
      cp -R agents references "$d/skill/"
    done
  done
  echo "prepared 32 run folders under $WS/runs (arm A repeat 1 is the matched rerun)"
}

# --- judge ------------------------------------------------------------------

prepare_judge() {
  [ -d "$WS/runs" ] || die "no runs folder in the workspace: $WS"
  [ ! -e "$WS/judge" ] || die "judge folder already exists: $WS/judge"
  covered "$REC/judges/criteria-for-judges.md"

  : > "$TMP/reports"
  missing=0
  for s in $SCENARIOS; do
    for arm in p r a; do
      for n in 1 2 3; do
        if [ "$arm" = a ] && [ "$n" = 1 ]; then
          src=$MATCHED/$s/report.md
        else
          src=$WS/runs/$arm-$s-$n/out/report.md
        fi
        if [ -s "$src" ]; then
          printf '%s\t%s\t%s\t%s\n' "$(sha "$src")" "$arm-$s-$n" "$s" "$src" >> "$TMP/reports"
        else
          echo "prepare.sh: missing or empty report: $src" >&2
          missing=$((missing + 1))
        fi
      done
    done
  done
  [ "$missing" -eq 0 ] || die "$missing of 36 reports are missing; judging starts only when all exist"
  count=$(wc -l < "$TMP/reports" | tr -d ' ')
  [ "$count" -eq 36 ] || die "expected 36 reports, found $count"

  # Order by the hash of each report's content, so the IDs follow neither arm
  # nor scenario and cannot be predicted from the run names.
  sort "$TMP/reports" > "$TMP/ordered"

  mkdir "$WS/judge" "$WS/judge/out"
  cp "$REC/judges/criteria-for-judges.md" "$WS/judge/criteria.md"
  printf 'id\trun\tscenario\tsource\n' > "$WS/key.tsv"
  i=0
  while IFS=$TAB read -r _hash run s src; do
    i=$((i + 1))
    id=$(printf 'q%02d' "$i")
    mkdir "$WS/judge/$id" "$WS/judge/out/$id"
    cp "$src" "$WS/judge/$id/report.md"
    fx=$(fixture "$s")
    strip_task "$fx" "$WS/judge/$id/task.md"
    printf '%s\t%s\t%s\t%s\n' "$id" "$run" "$(echo "$s" | tr 'b' 'B')" "$src" >> "$WS/key.tsv"
  done < "$TMP/ordered"
  echo "laid out $i reports under $WS/judge; key written to $WS/key.tsv"
}

case "$MODE" in
  runs) prepare_runs ;;
  judge) prepare_judge ;;
  *) die "usage: prepare.sh runs|judge <workspace>" ;;
esac

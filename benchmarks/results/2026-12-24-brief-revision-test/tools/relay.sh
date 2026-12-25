#!/bin/sh
# Pass packets and replies between the orchestrator and the workers of one
# Mode A run. It moves no content and changes none: it only says which file is
# ready. State is kept in relay/ beside this script, where no worker may read.
#
#   relay.sh send <phase> <persona>...   orchestrator: hand over packets, wait for replies
#   relay.sh next <persona>              worker: hand over the last reply, wait for a packet
#   relay.sh finish                      orchestrator: the report is written, release the workers
#
# WAIT is how long one call waits, below the shell tool's limit of 600 seconds.
# LIMIT is how long a run may stand still before it is given up.
set -u
WAIT=${RELAY_WAIT:-540}
LIMIT=${RELAY_LIMIT:-3000}
STEP=${RELAY_STEP:-3}
cd "$(dirname "$0")" || exit 1
R=relay
mkdir -p "$R"

die() { echo "relay.sh: $*" >&2; exit 1; }
now() { date +%s; }
note() { printf '%s\t%s\t%s\n' "$(now)" "$1" "$2" >> "$R/log.tsv"; }
idle() {
  last=$(tail -n 1 "$R/log.tsv" 2>/dev/null | cut -f1)
  [ -n "$last" ] || { note start -; last=$(now); }
  echo $(($(now) - last))
}
persona() {
  case "$1" in larrynator|curlytron|moebot|shempomatic) ;; *) die "unknown persona: $1" ;; esac
}

[ $# -ge 1 ] || die "usage: relay.sh send|next|finish"
CMD=$1
shift
START=$(now)

case "$CMD" in
send)
  [ $# -ge 2 ] || die "usage: relay.sh send <phase> <persona>..."
  PH=$1
  shift
  case "$PH" in 1A|1B|1C|2|3) ;; *) die "unknown phase: $PH (use 1A, 1B, 1C, 2 or 3)" ;; esac
  for p in "$@"; do
    persona "$p"
    [ -s "w/$p/packet-$PH.md" ] || die "packet is missing or empty: w/$p/packet-$PH.md"
  done
  for p in "$@"; do
    [ -e "$R/$p.sent-$PH" ] || { : > "$R/$p.sent-$PH"; note "sent-$PH" "$p"; }
  done
  while :; do
    left=""
    for p in "$@"; do [ -e "$R/$p.done-$PH" ] || left="$left $p"; done
    if [ -z "$left" ]; then
      echo "All phase $PH replies are in w/<persona>/reply-$PH.md. Continue as the skill directs: send the next packets if more worker input is needed, or finish out/report.md and run relay.sh finish."
      exit 0
    fi
    [ "$(idle)" -lt "$LIMIT" ] || { note stopped "$left"; echo "STOPPED: no reply from$left"; exit 0; }
    [ $(($(now) - START)) -lt "$WAIT" ] || { echo "WAITING for$left. Run the same command again."; exit 0; }
    sleep "$STEP"
  done
  ;;
next)
  [ $# -eq 1 ] || die "usage: relay.sh next <persona>"
  p=$1
  persona "$p"
  for PH in 1A 1B 1C 2 3; do
    if [ -e "$R/$p.got-$PH" ] && [ ! -e "$R/$p.done-$PH" ]; then
      if [ -s "w/$p/reply-$PH.md" ]; then
        : > "$R/$p.done-$PH"
        note "done-$PH" "$p"
      else
        echo "PACKET: w/$p/packet-$PH.md. Write your complete contribution to w/$p/reply-$PH.md, then run the same command again."
        exit 0
      fi
    fi
  done
  while :; do
    for PH in 1A 1B 1C 2 3; do
      if [ -e "$R/$p.sent-$PH" ] && [ ! -e "$R/$p.got-$PH" ]; then
        : > "$R/$p.got-$PH"
        note "got-$PH" "$p"
        echo "PACKET: w/$p/packet-$PH.md. Write your complete contribution to w/$p/reply-$PH.md, then run the same command again."
        exit 0
      fi
    done
    [ ! -e "$R/finished" ] || { echo "FINISHED"; exit 0; }
    [ "$(idle)" -lt "$LIMIT" ] || { echo "FINISHED"; exit 0; }
    [ $(($(now) - START)) -lt "$WAIT" ] || { echo "WAITING. Run the same command again."; exit 0; }
    sleep "$STEP"
  done
  ;;
finish)
  [ -s out/report.md ] || die "out/report.md is missing or empty"
  [ -s out/trace.md ] || die "out/trace.md is missing or empty"
  : > "$R/finished"
  note finished -
  echo "Finished. Reply with DONE and your summary."
  ;;
*) die "unknown command: $CMD" ;;
esac

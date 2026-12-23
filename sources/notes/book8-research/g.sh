#!/bin/bash
# g.sh name url [name url ...] : robots check, then fetch into dl3; prints code and size
cd /home/bvirrion/repositories/one-course/one-career-book
D=/tmp/claude-1000/s/466890632937/scratchpad/book8/dl3
while [ $# -gt 1 ]; do n=$1; u=$2; shift 2
 r=$(python3 tools/robots_ok.py "$u" | head -1)
 case "$r" in CLOSED*) echo "$n CLOSED ${r:0:120}"; continue;; esac
 c=$(curl -sS -L -m 60 -o "$D/$n.raw" -w '%{http_code} %{content_type}' "$u" 2>&1 | tail -1)
 if head -c 5 "$D/$n.raw" 2>/dev/null | grep -aq '%PDF'; then pdftotext -layout "$D/$n.raw" "$D/$n.txt"; else python3 -I /tmp/claude-1000/s/466890632937/scratchpad/book8/sh/h2t.py "$D/$n.raw" > "$D/$n.txt" 2>/dev/null; fi
 echo "$n [${r%% *}] $c $(wc -c < "$D/$n.txt")"
done

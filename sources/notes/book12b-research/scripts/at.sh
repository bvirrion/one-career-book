#!/usr/bin/env bash
# at.sh : academictransfer.com only (exception named in the brief; its robots.txt allows AI assistants for reference); crawl delay 10 s
B=/tmp/claude-1000/s/970553487341/scratchpad/book12b
while read -r n u; do case "$u" in https://www.academictransfer.com/*) ;; *) echo "$n refused: other host"; continue;; esac
mkdir -p $B/dl/$n; c=$(curl -sL -m 60 -A "book-research-reader/1.0" -o $B/dl/$n/f -w '%{http_code}' "$u"); python3 -I $B/scripts/h2t.py $B/dl/$n/f > $B/pages/$n.txt; echo "$n $c $(wc -w < $B/pages/$n.txt)"; sleep 10; done

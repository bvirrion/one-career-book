#!/bin/bash
# at.sh name url : academictransfer.com only (exception named in the brief)
cd /tmp/claude-1000/s/466890632937/scratchpad/book8/dl3
case "$2" in https://www.academictransfer.com/*) ;; *) echo no; exit 1;; esac
c=$(curl -sS -L -m 60 -o "$1.raw" -w '%{http_code}' "$2"); python3 -I ../sh/h2t.py "$1.raw" > "$1.txt"; echo "$1 $c $(wc -c < $1.txt)"

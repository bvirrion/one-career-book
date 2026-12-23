#!/bin/bash
# get.sh name url : save to dl/name(.html/.pdf) and text to dl/name.txt
cd /tmp/claude-1000/s/466890632937/scratchpad/book8/dl
code=$(curl -sS -L -m 60 -o "$1.raw" -w '%{http_code} %{content_type}' "$2" 2>&1)
if head -c 5 "$1.raw" 2>/dev/null | grep -q '%PDF'; then pdftotext -layout "$1.raw" "$1.txt"; else python3 -I ../sh/h2t.py "$1.raw" > "$1.txt"; fi
echo "$1: $code $(wc -c < "$1.txt")"

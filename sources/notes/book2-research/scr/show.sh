#!/bin/bash
# show.sh name url regex [ctx] [max]: fetch, text, grep
cd /tmp/claude-1000/s/466890632937/scratchpad/book2/dl
bash ../scr/get.sh "$1" "$2"
if file "$1" | grep -q PDF; then pdftotext -layout "$1" "$1.txt"; else python3 -I ../scr/txt.py "$1" > "$1.txt"; fi
wc -lc "$1.txt"
[ -n "$3" ] && grep -niE -C "${4:-2}" "$3" "$1.txt" | cut -c1-260 | head -${5:-60}

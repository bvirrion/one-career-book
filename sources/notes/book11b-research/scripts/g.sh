#!/bin/bash
# g.sh <name> <url> : robots check, fetch into dl/<name>/, text to dl/<name>.txt
S=/tmp/claude-1000/s/970553487341/scratchpad/book11b
n=$1; u=$2; mkdir -p "$S/dl/$n"
r=$(cd /home/bvirrion/repositories/one-course/one-career-book && python3 tools/robots_ok.py "$u" | cut -c1-8)
case "$r" in CLOSED*) echo "$n: ROBOTS CLOSED $u"; exit 1;; esac
c=$(curl -sS -m 90 -L -A "book-research-reader/1.0" -o "$S/dl/$n/f" -w '%{http_code} %{content_type}' "$u" 2>&1)
if file "$S/dl/$n/f" | grep -q PDF; then pdftotext -layout "$S/dl/$n/f" "$S/dl/$n.txt"; else python3 -I "$S/scripts/h2t.py" "$S/dl/$n/f" > "$S/dl/$n.txt"; fi
echo "$n: $r $c words $(wc -w < "$S/dl/$n.txt")"

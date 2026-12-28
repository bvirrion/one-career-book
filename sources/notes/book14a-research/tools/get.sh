#!/bin/bash
# get.sh name url : robots check, fetch, text
S=/tmp/claude-1000/s/970553487341/scratchpad/book14a
n=$1; u=$2; d=$S/dl/$n; mkdir -p "$d"
r=$(cd /home/bvirrion/repositories/one-course/one-career-book && python3 tools/robots_ok.py "$u" 2>&1 | tail -1 | cut -c1-140)
case "$r" in *CLOSED*) echo "$n: $r"; exit;; esac
echo "$u" > "$d/u.txt"
c=$(curl -sS -L -m 60 -A "book-research-reader/1.0" -o "$d/f" -w '%{http_code} %{content_type} %{url_effective}' "$u" 2>&1)
if head -c 5 "$d/f" 2>/dev/null | grep -q '%PDF'; then pdftotext -layout "$d/f" "$d/t.txt" 2>/dev/null; else python3 -I "/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book14a-research/tools/h2t.py" "$d/f" > "$d/t.txt" 2>/dev/null; fi
echo "$n: $r | $c | $(wc -w < "$d/t.txt") words"

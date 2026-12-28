#!/usr/bin/env bash
# get.sh name url : robots check, fetch, text -> dl/name/page.txt
S=/tmp/claude-1000/s/970553487341/scratchpad/book13a
n=$1; u=$2; d=$S/dl/$n; mkdir -p $d
r=$(cd /home/bvirrion/repositories/one-course/one-career-book && timeout 60 python3 tools/robots_ok.py "$u" 2>&1 | tail -1)
case "$r" in *CLOSED*) echo "$n: $r"; exit;; esac
c=$(curl -sS -L -m 90 -A "book-research-reader/1.0" -o $d/raw -w '%{http_code} %{content_type} %{size_download}' "$u" 2>&1)
if head -c 5 $d/raw 2>/dev/null | grep -q '%PDF'; then pdftotext -layout $d/raw $d/page.txt 2>/dev/null
else python3 -I $S/scripts/h2t.py $d/raw > $d/page.txt 2>/dev/null; fi
echo "$n: $(echo $r | cut -c1-60) | $c | words $(wc -w < $d/page.txt)"

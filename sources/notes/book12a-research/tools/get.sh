#!/usr/bin/env bash
# get.sh name url [name url ...]: robots check, polite fetch, text extraction
S=/tmp/claude-1000/s/970553487341/scratchpad/book12a
R=/home/bvirrion/repositories/one-course/one-career-book
one(){ n=$1; u=$2; d=$S/dl/$n; mkdir -p "$d"
r=$(cd $R && python3 tools/robots_ok.py "$u" 2>&1 | tail -1)
case "$r" in *academictransfer*) ;; *CLOSED*) echo "$n: $r"; return;; esac
c=$(curl -sS -L -m 60 -A "book-research-reader/1.0" -o "$d/f" -w '%{http_code} %{content_type} %{size_download} %{url_effective}' "$u" 2>&1)
t=$(file -b --mime-type "$d/f" 2>/dev/null)
if [ "$t" = application/pdf ]; then pdftotext -layout "$d/f" "$d/t.txt" 2>/dev/null; else python3 -I $S/scripts/h2t.py "$d/f" > "$d/t.txt"; fi
echo "$n: $c | $(wc -w < "$d/t.txt") words | ${r:0:60}"; }
while [ $# -gt 1 ]; do one "$1" "$2" & shift 2; done; wait

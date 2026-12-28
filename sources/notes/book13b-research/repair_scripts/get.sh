#!/usr/bin/env bash
# get.sh name url : robots check, download, text
D=/tmp/claude-1000/s/970553487341/scratchpad/book13b/dl; R=/home/bvirrion/repositories/one-course/one-career-book
r=$(cd $R && python3 tools/robots_ok.py "$2" 2>&1 | tail -1 | cut -c1-150); case "$r" in *CLOSED*) echo "$1 CLOSED: $r"; exit;; esac
mkdir -p $D/$1; c=$(curl -sL -m 60 -A "book-research-reader/1.0" -o $D/$1/f -w '%{http_code} %{content_type}' "$2")
if head -c 5 $D/$1/f 2>/dev/null | grep -q '%PDF'; then pdftotext -layout $D/$1/f $D/$1/t.txt; else python3 -I /tmp/claude-1000/s/970553487341/scratchpad/book13b/scripts/h2t.py $D/$1/f > $D/$1/t.txt; fi
echo "$1 $c $(wc -w < $D/$1/t.txt)w | ${r:0:60}"

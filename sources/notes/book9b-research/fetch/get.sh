#!/bin/bash
# get.sh <name> <url> [grep]: robots check, download into its own folder, text in dl/<name>/t.txt
R=/home/bvirrion/repositories/one-course/one-career-book; S=/tmp/claude-1000/s/970553487341/scratchpad/book9b
ok=$(python3 $R/tools/robots_ok.py "$2" 2>&1 | tail -1); case "$ok" in *CLOSED*) echo "$1 $ok"; exit;; esac
d=$S/dl/$1; mkdir -p $d; c=$(curl -sL -m 40 -A "book-research-reader/1.0" -o $d/f -w '%{http_code} %{content_type}' "$2")
if head -c5 $d/f | grep -q %PDF; then pdftotext -layout $d/f $d/t.txt; else python3 -I $S/scripts/h2t.py $d/f > $d/t.txt; fi
echo "== $1 [$c] $(wc -w < $d/t.txt) words | ${ok:0:60}"

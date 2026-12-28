#!/usr/bin/env bash
# get.sh name url : checks robots.txt, saves the page in its own folder and its text in pages/name.txt
B=/tmp/claude-1000/s/970553487341/scratchpad/book12b
r=$(timeout 25 python3 /home/bvirrion/repositories/one-course/one-career-book/tools/robots_ok.py "$2" | tail -1)
case "$r" in CLOSED*) echo "$1 $r"; exit 1;; esac
mkdir -p $B/dl/$1; c=$(curl -sL -m 60 -A "book-research-reader/1.0" -o $B/dl/$1/f -w '%{http_code} %{content_type}' "$2")
if head -c 5 $B/dl/$1/f | grep -q '%PDF'; then pdftotext -layout $B/dl/$1/f $B/pages/$1.txt 2>/dev/null
else python3 -I $B/scripts/h2t.py $B/dl/$1/f > $B/pages/$1.txt; fi
echo "$1 $c ${r%% *} $(wc -w < $B/pages/$1.txt) words"

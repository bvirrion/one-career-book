#!/bin/bash
# get.sh name url : robots check, fetch, text to txt/name.txt
R=/home/bvirrion/repositories/one-course/one-career-book; W=/tmp/claude-1000/s/970553487341/scratchpad/book10b; mkdir -p $W/dl/$1 $W/txt
rb=$(python3 $R/tools/robots_ok.py "$2" | head -1 | cut -c1-8); case "$rb" in CLOSED*) echo "$1 CLOSED"; exit;; esac
c=$(curl -sSL --compressed -m 60 -A "book-research-reader/1.0" -o $W/dl/$1/f -w "%{http_code} %{content_type}" "$2" 2>&1)
if head -c5 $W/dl/$1/f 2>/dev/null | grep -q '%PDF'; then pdftotext -layout $W/dl/$1/f $W/txt/$1.txt 2>/dev/null; else python3 -I $W/scripts/txt.py $W/dl/$1/f > $W/txt/$1.txt; fi
echo "$1 [$rb] $c $(wc -w < $W/txt/$1.txt) words"

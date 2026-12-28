#!/bin/bash
# get.sh <name> <url>: robots check, polite fetch, text to stdout file
R=/home/bvirrion/repositories/one-course/one-career-book
k=$(python3 $R/tools/robots_ok.py "$2" 2>&1 | tail -1); case "$k" in *CLOSED*) echo "$1 $k"; exit;; esac
D=/tmp/claude-1000/s/970553487341/scratchpad/book9a/t/$1; mkdir -p $D
c=$(curl -sSL -m 60 -A "book-research-reader/1.0" -o $D/f -w '%{http_code} %{content_type} %{url_effective}' "$2" 2>&1)
if head -c 5 $D/f 2>/dev/null | grep -q '%PDF'; then pdftotext -q -layout $D/f $D/f.txt; else python3 -I $R/sources/notes/book9a-research/txt.py $D/f > $D/f.txt 2>/dev/null; fi
echo "$1 [${k%% *}] $c $(wc -w < $D/f.txt) words"

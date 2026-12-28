#!/usr/bin/env bash
# pdf.sh name url : robots check, download, text
python3 /home/bvirrion/repositories/one-course/one-career-book/tools/robots_ok.py "$2"; d=/tmp/claude-1000/s/970553487341/scratchpad/book13a/dl/$1; mkdir -p $d
curl -sL --max-time 90 -A "book-research-reader/1.0" -o $d/a.pdf -w '%{http_code} %{content_type} %{size_download}\n' "$2"
head -c4 $d/a.pdf | grep -q '%PDF' && pdftotext -layout $d/a.pdf $d/a.txt 2>/dev/null && wc -w $d/a.txt

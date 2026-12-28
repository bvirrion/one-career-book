#!/usr/bin/env bash
# Sheets of eight pages (4 x 2) at 72 dpi, for the look at the layout of a whole book.  layoutsheets.sh <N> <scratch dir>
set -eu
n=$1; d=$2/lay$n; mkdir -p "$d/p" "$d/s"; cp build/book"$n"/one_career_book_"$n"_*.pdf "$d/book.pdf"; cd "$d"
k=$(pdfinfo book.pdf | awk '/^Pages/{print $2}')
seq 1 14 "$k" | xargs -P 4 -I{} sh -c 'pdftoppm -r 72 -png -f {} -l $(( {} + 13 )) book.pdf p/p'
ffmpeg -loglevel error -y -pattern_type glob -i 'p/p-*.png' -vf 'tile=4x2:padding=8:color=black' -q:v 3 s/s%03d.jpg
echo "$k pages, $(ls s | wc -l) sheets"

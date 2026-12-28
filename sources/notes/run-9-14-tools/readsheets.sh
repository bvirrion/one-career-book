#!/usr/bin/env bash
# Frozen copy of a book's PDF and three-page sheets at 100 dpi for the read-only page readers.
#   readsheets.sh <N> <scratch dir>   -> <scratch>/read<N>/book.pdf and s/s<nnn>.jpg (sheet m holds PDF pages 3m-2 to 3m)
set -eu
n=$1; d=$2/read$n; mkdir -p "$d/p" "$d/s"
cp build/book"$n"/one_career_book_"$n"_*.pdf "$d/book.pdf"
cd "$d"
k=$(pdfinfo book.pdf | awk '/^Pages/{print $2}')
seq 1 14 "$k" | xargs -P 8 -I{} sh -c 'pdftoppm -r 100 -png -f {} -l $(( {} + 13 )) book.pdf p/p'
ffmpeg -loglevel error -y -pattern_type glob -i 'p/p-*.png' -vf 'tile=3x1:padding=14:color=black' -q:v 2 s/s%03d.jpg
echo "$k pages, $(ls s | wc -l) sheets"

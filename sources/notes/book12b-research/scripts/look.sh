#!/bin/bash
# look.sh slug : renders the chapter pages (from page 5) at 130 dpi
S=/tmp/claude-1000/s/970553487341/scratchpad/book12b; F=/home/bvirrion/repositories/one-course/one-career-book/build/book12b/ch/one_career_book_12_$1.pdf
N=$(pdfinfo $F | awk '/^Pages/{print $2}'); for ((i=5;i<=N;i++)); do pdftoppm -png -r 130 -f $i -l $i -singlefile $F $S/png/$1-$i; done; echo "pages $N (chapter $((N-4)))"

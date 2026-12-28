#!/usr/bin/env bash
# view.sh slug: one png per page
S=/tmp/claude-1000/s/970553487341/scratchpad/book13a/pages; mkdir -p $S; P=/home/bvirrion/repositories/one-course/one-career-book/build/book13a/ch/one_career_book_13_$1.pdf
n=$(pdfinfo $P | awk '/Pages/{print $2}'); for p in $(seq 4 $n); do pdftoppm -png -r 130 -f $p -l $p -singlefile $P $S/$1-$p; done; echo $n pages

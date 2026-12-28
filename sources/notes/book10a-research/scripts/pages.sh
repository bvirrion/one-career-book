#!/bin/bash
# pages.sh slug : renders pages at 100 dpi, two side by side
P=/home/bvirrion/repositories/one-course/one-career-book/build/book10a/ch/one_career_book_10_$1.pdf
D=/tmp/claude-1000/s/970553487341/scratchpad/book10a/pg/$1; mkdir -p $D
n=$(pdfinfo $P | awk '/^Pages/{print $2}'); echo pages $n
for i in $(seq 1 $n); do pdftoppm -png -r 130 -f $i -l $i -singlefile $P $D/p$(printf %02d $i); done
ls $D | tr '\n' ' '

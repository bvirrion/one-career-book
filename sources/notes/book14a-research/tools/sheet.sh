#!/bin/bash
# sheet.sh slug : all chapter pages on one sheet (4 across), s.png
P=/tmp/claude-1000/s/970553487341/scratchpad/book14a/pg/$1; O=$P/sh; mkdir -p $O; f=/home/bvirrion/repositories/one-course/one-career-book/build/book14a/ch/one_career_book_14_$1.pdf
n=$(pdfinfo $f | awk '/^Pages/{print $2}'); for i in 0 1 2 3 4 5 6 7 8 9 10 11 12; do [ -f $O/s$i.png ] && rm $O/s$i.png; done
j=0; for p in $(seq 5 $n); do pdftoppm -r 62 -f $p -l $p -png -singlefile $f $O/s$j; j=$((j+1)); done
montage $(for k in $(seq 0 $((j-1))); do echo $O/s$k.png; done) -tile 4x -geometry +4+4 $P/s.png; echo $P/s.png $j

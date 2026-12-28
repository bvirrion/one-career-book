#!/bin/bash
# pg.sh slug : render all pages at 130 dpi, one file per page
cd /home/bvirrion/repositories/one-course/one-career-book
f=build/book14a/ch/one_career_book_14_$1.pdf; o=/tmp/claude-1000/s/970553487341/scratchpad/book14a/pg/$1; mkdir -p $o
n=$(pdfinfo $f | awk '/Pages/{print $2}'); for p in $(seq 5 $n); do pdftoppm -png -r 95 -f $p -l $p -singlefile $f $o/$p; done; echo $n pages in $o

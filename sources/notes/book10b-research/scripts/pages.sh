#!/bin/bash
# pages.sh slug : render pages of the chapter pdf (skip front matter) to pg/<slug>-N.png at 130 dpi, plus print count
R=/home/bvirrion/repositories/one-course/one-career-book; S=/tmp/claude-1000/s/970553487341/scratchpad/book10b/pg; mkdir -p $S
P=$R/build/book10b/ch/one_career_book_10_$1.pdf; N=$(pdfinfo $P | awk '/Pages/{print $2}'); echo pages $N
true
for i in $(seq ${2:-5} $N); do pdftoppm -png -r ${3:-130} -f $i -l $i -singlefile $P $S/$1-$i; done

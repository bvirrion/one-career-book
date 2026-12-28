#!/usr/bin/env bash
# view.sh slug : each page of the chapter build at 130 dpi
R=/home/bvirrion/repositories/one-course/one-career-book; V=/tmp/claude-1000/s/970553487341/scratchpad/book13b/view/$1; mkdir -p $V
p=$R/build/book13b/ch/one_career_book_13_$1.pdf; n=$(pdfinfo $p | awk '/Pages/{print $2}'); echo "pages $n"
for i in $(seq 1 $n); do pdftoppm -png -r 130 -f $i -l $i -singlefile $p $V/p$i; done; ls $V

#!/bin/bash
# look.sh <slug>: one-chapter build and each page as a PNG at 130 dpi in the scratch folder
cd /home/bvirrion/repositories/one-course/one-career-book; tools/build_half.sh 9a $1 | cut -c1-120
O=/tmp/claude-1000/s/970553487341/scratchpad/book9a/look/$1; mkdir -p $O
P=build/book9a/ch/one_career_book_9_$1.pdf; n=$(pdfinfo $P | awk '/^Pages/{print $2}')
f=$(for i in $(seq 1 $n); do pdftotext -f $i -l $i $P - | grep -q "Route in" && echo $i && break; done)
pdftoppm -r 130 -f $f -png $P $O/p; ls $O

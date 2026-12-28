#!/bin/bash
# look.sh slug : pages of a chapter that hold "A working day" .. pay, 2 per sheet
P=/home/bvirrion/repositories/one-course/one-career-book/build/book10a/ch/one_career_book_10_$1.pdf
D=/tmp/claude-1000/s/970553487341/scratchpad/p10a/pg/$1; mkdir -p $D
n=$(pdfinfo $P | awk '/^Pages/{print $2}')
for i in $(seq 1 $n); do pdftoppm -png -r 105 -f $i -l $i -singlefile $P $D/p$i; done
for k in $(seq 1 2 $n); do j=$((k+1)); [ $j -le $n ] && ffmpeg -v error -y -i $D/p$k.png -i $D/p$j.png -filter_complex hstack $D/s$(((k+1)/2)).png || cp $D/p$k.png $D/s$(((k+1)/2)).png; done
echo $n pages $D

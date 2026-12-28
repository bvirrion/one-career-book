#!/bin/bash
# sh.sh slug [first page]: page sheets, two pages side by side, from the built chapter
S=/tmp/claude-1000/s/970553487341/scratchpad/book12a; cd /home/bvirrion/repositories/one-course/one-career-book
f=build/book12a/ch/one_career_book_12_$1.pdf; n=$(pdfinfo $f | awk '/Pages/{print $2}'); a=${2:-5}
for p in $(seq $a $n); do pdftoppm -png -r 130 -f $p -l $p -singlefile $f $S/pg/$1_$p; done
i=0; for p in $(seq $a 2 $n); do q=$((p+1)); i=$((i+1)); c='crop=905:1400:95:30'
if [ $q -le $n ]; then ffmpeg -v error -y -i $S/pg/$1_$p.png -i $S/pg/$1_$q.png -filter_complex "[0]$c[a];[1]$c[b];[a][b]hstack" $S/pg/$1_s$i.png; else ffmpeg -v error -y -i $S/pg/$1_$p.png -vf $c $S/pg/$1_s$i.png; fi; done; echo sheets $i, last page $n

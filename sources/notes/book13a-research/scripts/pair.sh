#!/usr/bin/env bash
# pair.sh slug : profile pages at 130 dpi, margins cut, two to an image
cd /tmp/claude-1000/s/970553487341/scratchpad/book13a/pages
pdf=/home/bvirrion/repositories/one-course/one-career-book/build/book13a/ch/one_career_book_13_$1.pdf
n=$(pdfinfo $pdf | awk '/Pages/{print $2}')
pdftoppm -r 130 -f 5 -l $n -x 95 -y 70 -W 895 -H 1390 -png $pdf q_$1
i=0; s=$1; w=${#n}; l=(); for p in $(seq -f "%0${w}g" 5 $n); do l+=(q_$s-$p.png); done; set -- "${l[@]}"
while [ $# -gt 0 ]; do if [ $# -ge 2 ]; then ffmpeg -loglevel error -y -i $1 -i $2 -filter_complex hstack=inputs=2 pr-$s-$i.png; shift 2; else cp $1 pr-$s-$i.png; shift; fi; echo pr-$s-$i.png; i=$((i+1)); done

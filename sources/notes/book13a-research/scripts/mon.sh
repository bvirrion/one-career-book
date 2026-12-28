#!/usr/bin/env bash
# mon.sh slug : profile pages, three to an image
cd /tmp/claude-1000/s/970553487341/scratchpad/book13a/pages
pdf=/home/bvirrion/repositories/one-course/one-career-book/build/book13a/ch/one_career_book_13_$1.pdf
n=$(pdfinfo $pdf | awk '/Pages/{print $2}')
pdftoppm -r 90 -f 5 -l $n -x 60 -y 40 -W 625 -H 985 -png $pdf m_$1
i=0; set -- "$1" $(ls m_$1-*.png | sort); s=$1; shift
while [ $# -gt 0 ]; do g=("${@:1:3}"); shift ${#g[@]}; a=(); for f in "${g[@]}"; do a+=(-i "$f"); done
 if [ ${#g[@]} -gt 1 ]; then ffmpeg -loglevel error -y "${a[@]}" -filter_complex hstack=inputs=${#g[@]} mon-$s-$i.png; else cp "${g[0]}" mon-$s-$i.png; fi; echo mon-$s-$i.png; i=$((i+1)); done

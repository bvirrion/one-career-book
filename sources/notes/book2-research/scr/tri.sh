#!/bin/bash
# tri.sh p1 p2 p3 ... : pages at 105 dpi, three side by side: pg/tFIRST.png
export PATH=$HOME/texlive/2026/bin/x86_64-linux:$PATH
cd /tmp/claude-1000/s/466890632937/scratchpad/book2/pg
while [ $# -gt 0 ]; do f=$1; a=(); for k in 1 2 3; do [ -z "$1" ] && break; pdftoppm -png -r 105 -x 60 -y 40 -W 750 -H 1130 -f $1 -l $1 -singlefile /home/bvirrion/repositories/one-course/one-career-book/build/book2/one_career_book_2_industrial-trades.pdf q$1; a+=(-i q$1.png); shift; done
n=$(( ${#a[@]}/2 )); if [ $n -gt 1 ]; then ffmpeg -loglevel error -y "${a[@]}" -filter_complex hstack=inputs=$n t$f.png; else cp q$f.png t$f.png; fi; echo t$f.png; done

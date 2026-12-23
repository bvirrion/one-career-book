#!/bin/bash
# quad.sh <first pdf page> <out> : four pages in one picture
P=/home/bvirrion/repositories/one-course/one-career-book/build/book8/one_career_book_8_sciences.pdf; D=/tmp/claude-1000/s/466890632937/scratchpad/book8/pg
for k in 0 1 2 3; do pdftoppm -r 95 -f $(($1+k)) -l $(($1+k)) -singlefile -jpeg $P $D/q$k; done
ffmpeg -loglevel error -y -i $D/q0.jpg -i $D/q1.jpg -i $D/q2.jpg -i $D/q3.jpg -filter_complex "[0][1]hstack[a];[2][3]hstack[b];[a][b]vstack" $D/$2.jpg

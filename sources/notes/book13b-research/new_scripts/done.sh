#!/usr/bin/env bash
# done.sh slug a b : build, checks, progress row, sheets of pages a..b (pairs)
S=/tmp/claude-1000/s/970553487341/scratchpad/book13b; cd $S/scripts
./fin.sh $1 stage-and-music; ./chk.sh $1 | grep -E '^[a-z-]+ +weak|blocks to look'
n=$(pdfinfo /home/bvirrion/repositories/one-course/one-career-book/build/book13b/ch/one_career_book_13_$1.pdf | awk '/Pages/{print $2-4}')
python3 prog.py $1 $n "stint 4 (repair of the weakest pay) running; last career repaired: $1."
i=$2; while [ $i -lt $3 ]; do ./sheet.sh $1 $i $((i+1)); i=$((i+2)); done

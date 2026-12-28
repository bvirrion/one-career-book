#!/bin/bash
# sh4.sh slug: all chapter pages (from p. 5) in sheets of 4 (one row)
S=/tmp/claude-1000/s/970553487341/scratchpad/book12a; cd /home/bvirrion/repositories/one-course/one-career-book
f=build/book12a/ch/one_career_book_12_$1.pdf; n=$(pdfinfo $f | awk '/Pages/{print $2}'); i=0
for a in 5 9; do L=""; F=""; k=0; for p in $(seq $a $((a+3))); do [ $p -le $n ] || continue; pdftoppm -png -r 110 -f $p -l $p -singlefile $f $S/pg/$1_h$p; L="$L -i $S/pg/$1_h$p.png"; F="$F[$k]crop=iw*0.86:ih*0.94:iw*0.07:ih*0.02[a$k];"; k=$((k+1)); done
[ $k -eq 0 ] && continue; i=$((i+1)); if [ $k -eq 1 ]; then ffmpeg -v error -y $L -vf crop=iw*0.86:ih*0.94:iw*0.07:ih*0.02 $S/pg/$1_q$i.png; else X=""; for j in $(seq 0 $((k-1))); do X="$X[a$j]"; done; ffmpeg -v error -y $L -filter_complex "$F${X}hstack=inputs=$k" $S/pg/$1_q$i.png; fi; done; echo $1 $n pages, $i sheets

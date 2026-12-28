#!/bin/bash
# re.sh slug no: expand, build, page pictures (career pages only)
cd /home/bvirrion/repositories/one-course/one-career-book; S=/tmp/claude-1000/s/970553487341/scratchpad/book12a
python3 $S/scripts/mktex.py $S/src/$1.src $2 && tools/build_half.sh 12a $1 | tail -1
f=build/book12a/ch/one_career_book_12_$1.pdf; n=$(pdfinfo $f | awk '/Pages/{print $2}')
for p in $(seq 5 $n); do pdftoppm -png -r 130 -f $p -l $p -singlefile $f $S/pg/$1_$p; done
i=0; for p in $(seq 5 2 $n); do q=$((p+1)); i=$((i+1)); c='crop=905:1400:95:30'; if [ $q -le $n ]; then ffmpeg -v error -y -i $S/pg/$1_$p.png -i $S/pg/$1_$q.png -filter_complex "[0]$c[a];[1]$c[b];[a][b]hstack" $S/pg/$1_s$i.png; else ffmpeg -v error -y -i $S/pg/$1_$p.png -vf $c $S/pg/$1_s$i.png; fi; done; echo sheets $i last $n; python3 tools/profile_size.py 12 | grep " $1$"; ls sources/PAUSE 2>/dev/null; true

#!/bin/bash
# go.sh slug : facts+text+build+render
cd /home/bvirrion/repositories/one-course/one-career-book; S=/tmp/claude-1000/s/970553487341/scratchpad/book11b
[ -e sources/PAUSE ] && echo PAUSE EXISTS
python3 $S/scripts/career.py facts $1 | tail -2; python3 $S/scripts/career.py text $1 || exit 1
python3 tools/ai_stubs.py 2>&1 | grep -E "$1|rror" | head -3
tools/build_half.sh 11b $1
L=build/book11b/ch/one_career_book_11_$1.log; grep -A3 Overfull $L | head -20; grep -iE "undefined" $L | grep -v "ch:" | head -5
python3 tools/pattern_check.py 11 $1 2>&1 | tail -15; python3 tools/profile_size.py 11 2>&1 | grep -E "$1|THIN"
python3 tools/check_prose.py 2>&1 | grep -F "$1" | head
mkdir -p $S/png/$1; n=$(pdfinfo build/book11b/ch/one_career_book_11_$1.pdf | awk '/Pages/{print $2}'); echo pages $n
for p in $(seq 1 $n); do pdftoppm -png -r 130 -f $p -l $p -singlefile build/book11b/ch/one_career_book_11_$1.pdf $S/png/$1/$p; done
cd $S/png/$1; for a in 5 7 9 11; do b=$((a+1)); [ -e $b.png ] && ffmpeg -loglevel error -y -i $a.png -i $b.png -filter_complex hstack s$a.png || cp $a.png s$a.png 2>/dev/null; done
g(){ ffmpeg -loglevel error -y -i $1.png -i $2.png -i $3.png -i $4.png -filter_complex "[0][1]hstack[a];[2][3]hstack[b];[a][b]vstack,scale=1500:-1" $5.png; }
[ -e 12.png ] || cp 5.png 12b.png; if [ -e 12.png ]; then L=12; else L=11; fi
g 5 6 7 8 g1; g 9 10 11 $L g2

#!/bin/bash
# chk.sh <slug>: all checks of one chapter, then page sheets of the one-chapter PDF
cd /home/bvirrion/repositories/one-course/one-career-book; N=sources/notes/book9b-research; S=/tmp/claude-1000/s/970553487341/scratchpad/book9b
python3 tools/colour_check.py 9 $1 | tail -8; python3 tools/pattern_check.py 9 $1 | grep -v "^ *$" | head -30; python3 tools/profile_size.py 9 2>/dev/null | grep "$1"
python3 tools/number_check.py 9 $1 2>&1 | tail -${2:-25}; python3 tools/pay_check.py 9 2>&1 | grep -i "$1" ; python3 tools/pay_twins.py 9 2>&1 | grep -B1 -A1 "$1" | head; python3 -I $N/dup.py $1 | grep -v "rounded\|tabularx\|headings twice"
mkdir -p $S/pg/$1; for f in $S/pg/$1/*.png; do [ -e "$f" ] && unlink "$f"; done
f=build/book9b/ch/one_career_book_9_$1.pdf; k=$(pdfinfo $f | awk '/Pages/{print $2}')
for p in $(seq 1 $k); do pdftoppm -png -r 130 -f $p -l $p -singlefile $f $S/pg/$1/p$p; done; ls $S/pg/$1
cd /tmp/claude-1000/s/970553487341/scratchpad/book9b/pg/$1 && ffmpeg -v error -y -start_number 5 -i p%d.png -vf "scale=900:-1,tile=2x1" s%d.png

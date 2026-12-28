#!/bin/bash
# chk.sh slug prefix "job": estimates, table, build, checks, pages
cd /home/bvirrion/repositories/one-course/one-career-book; S=/tmp/claude-1000/s/970553487341/scratchpad/book12a
ls sources/PAUSE 2>/dev/null
python3 $S/scripts/mkest.py $1 $2 "$3"; python3 tools/pay_table.py $1; python3 tools/ai_stubs.py >/dev/null
python3 tools/check_ledger.py | grep "$1"
tools/build_half.sh 12a $1 2>&1 | tail -3
python3 tools/pattern_check.py 12 $1 | tail -25; python3 tools/number_check.py 12 $1 | tail -25; python3 tools/pay_check.py 12 $1 | tail; python3 tools/profile_size.py 12 | grep "$1"; python3 tools/robots_ok.py --ledger sources/ledger/$1.md | grep -v "OPEN" | head -8
mkdir -p $S/pg; n=$(pdfinfo build/book12a/ch/one_career_book_12_$1.pdf | awk '/Pages/{print $2}'); echo pages $n
for p in $(seq 1 $n); do pdftoppm -png -r 130 -f $p -l $p -singlefile build/book12a/ch/one_career_book_12_$1.pdf $S/pg/$1_$p; done

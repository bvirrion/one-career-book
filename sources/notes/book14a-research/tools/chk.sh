#!/bin/bash
# chk.sh slug: regenerate, build, checks, page images
cd /home/bvirrion/repositories/one-course/one-career-book; S=/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book14a-research/tools
python3 $S/mk.py $S/spec/$1.py; python3 tools/pay_table.py $1 | tail -1; [ -f $S/tx/$1.txt ] && python3 $S/tw.py $1; python3 tools/ai_stubs.py >/dev/null
tools/build_half.sh 14a $1 | tail -1
for t in pattern_check number_check pay_check; do echo "== $t"; python3 tools/$t.py 14 2>&1 | grep -A3 -E "(^|[ /])$1.tex" | cut -c1-330 | head -40; done
python3 tools/check_ledger.py 2>&1 | grep -E "$1"; python3 tools/profile_size.py 14 2>&1 | grep -E " $1"
rm -f /tmp/claude-1000/s/970553487341/scratchpad/book14a/pg/$1/m1.png; bash $S/pg.sh $1; bash $S/mont.sh $1

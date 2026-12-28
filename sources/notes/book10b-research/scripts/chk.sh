#!/bin/bash
# chk.sh slug : pay table, one-chapter build, checks
cd /home/bvirrion/repositories/one-course/one-career-book
python3 tools/ai_stubs.py >/dev/null 2>&1; python3 tools/pay_table.py $1 2>&1 | tail -3
tools/build_half.sh 10b $1
python3 tools/pattern_check.py 10 $1 2>&1 | tail -15
python3 tools/colour_check.py 10 $1 2>&1 | head -${2:-14}
python3 tools/number_check.py 10 2>&1 | grep -i "$1" | grep -v "tex:\(7[0-9]\|8[0-9]\)  *[0-9 ]*$" | head -12
python3 tools/pay_check.py 10 2>&1 | grep -i "$1" | head
python3 tools/profile_size.py 10 2>&1 | grep -i "$1" | head -3
python3 tools/robots_ok.py --ledger sources/ledger/$1.md 2>&1 | grep -v OPEN | head

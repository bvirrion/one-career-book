#!/usr/bin/env bash
# chk.sh slug : stubs, checks, chapter build
cd /home/bvirrion/repositories/one-course/one-career-book
python3 tools/pay_table.py $1; python3 tools/ai_stubs.py 2>&1 | tail -1
python3 tools/pattern_check.py 13 $1; python3 tools/number_check.py 13 $1 2>&1 | tail -15; python3 tools/pay_check.py 13 2>&1 | tail -8
python3 tools/profile_size.py 13 | grep -E "$1|book"
tools/build_half.sh 13a $1 2>&1 | tail -12

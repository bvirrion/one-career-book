#!/bin/bash
# go.sh slug : regenerate, build, check, render
S=/tmp/claude-1000/s/970553487341/scratchpad/book12b
cd /home/bvirrion/repositories/one-course/one-career-book
python3 $S/work/$1.py && python3 tools/pay_table.py $1 && python3 $S/scripts/prof.py $S/work/$1.txt && python3 tools/ai_stubs.py >/dev/null
tools/build_half.sh 12b $1 2>&1 | tail -1; python3 tools/pattern_check.py 12 $1; python3 tools/profile_size.py 12 | grep " $1"; $S/scripts/look.sh $1
python3 tools/check_ledger.py | grep -E "$1"; python3 tools/check_prose.py parts/book12/careers/$1.tex 2>&1 | tail -3
python3 tools/colour_check.py 12 $1 | head -9 | cut -c1-230
$S/scripts/sheet.sh $1 >/dev/null

#!/bin/bash
# make.sh <src> <slug>: chapter from its source, pay table, glance, stubs, one-chapter build, checks
cd /home/bvirrion/repositories/one-course/one-career-book
[ "$1" != - ] && { python3 sources/notes/book9a-research/chap.py "$1" || exit 1; }
python3 tools/pay_table.py $2 | tail -3; python3 sources/notes/book9a-research/glance.py $2
python3 tools/ai_stubs.py 2>&1 | tail -1
tools/build_half.sh 9a $2
python3 tools/colour_check.py 9 $2 | tail -12
python3 tools/profile_size.py 9 2>&1 | grep $2
python3 tools/check_ledger.py 2>&1 | grep -v "ledger/\(study-11\|internal\)" | grep -E "book9a|study-9a|$2|problem" | tail -6
python3 tools/check_prose.py 2>&1 | grep $2 | head

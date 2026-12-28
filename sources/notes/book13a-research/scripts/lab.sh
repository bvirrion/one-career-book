#!/usr/bin/env bash
# lab.sh NN slug : ledger, pay, text and people file again, without a build
cd /tmp/claude-1000/s/970553487341/scratchpad/book13a/careers
python3 c$1.py || exit 1
(cd /home/bvirrion/repositories/one-course/one-career-book && python3 tools/pay_table.py $2 >/dev/null)
[ -f n$1.txt ] && { python3 ../scripts/new.py $1 $2 || exit 1; }
python3 ../scripts/tex.py c$1.txt

#!/usr/bin/env bash
# go.sh NN slug : ledger, pay table, tex, checks, montage
cd /tmp/claude-1000/s/970553487341/scratchpad/book13a/careers
python3 c$1.py || exit 1
(cd /home/bvirrion/repositories/one-course/one-career-book && python3 tools/pay_table.py $2 >/dev/null)
[ -f n$1.txt ] && { python3 ../scripts/new.py $1 $2 || exit 1; }
python3 ../scripts/tex.py c$1.txt || exit 1
grep ",0,\|,10," /home/bvirrion/repositories/one-course/one-career-book/figdata/out/$2_usd.csv | tr '\n' ' '; echo
../scripts/chk.sh $2 | grep -v "^    \|^pay_table\|^images\|^$" | grep -v "to look at" | tail -9

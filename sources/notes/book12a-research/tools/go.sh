#!/bin/bash
# go.sh slug prefix no "job words": facts -> ledger/csv/people/prompt, estimates, tables, src -> tex, build, checks (short output), page sheets
cd /home/bvirrion/repositories/one-course/one-career-book; export S=/tmp/claude-1000/s/970553487341/scratchpad/book12a
ls sources/PAUSE 2>/dev/null
python3 $S/scripts/mkled.py $S/facts/$1.txt && python3 $S/scripts/mkest.py $1 $2 "$4" && python3 tools/pay_table.py $1 || exit 1
python3 $S/scripts/mktex.py $S/src/$1.src $3 || exit 1
python3 tools/ai_stubs.py >/dev/null; python3 tools/check_ledger.py 2>&1 | grep "$1\|$2:" | head
tools/build_half.sh 12a $1 2>&1 | tail -4
for t in pattern_check number_check pay_check; do python3 tools/$t.py 12 $1 | grep -v "^$\|^nothing\|0 blocks" | cut -c1-330 | tail -14; done
python3 tools/colour_check.py 12 $1 | cut -c1-260 | tail -14
python3 tools/profile_size.py 12 | grep " $1$"; python3 tools/robots_ok.py --ledger sources/ledger/$1.md | grep -v "OPEN" | cut -c1-140 | head -6
python3 - <<'P' $1 $2
import re,sys
t=open(f'parts/book12/careers/{sys.argv[1]}.tex').read(); l=open(f'sources/ledger/{sys.argv[1]}.md').read()
own=set(re.findall(r'^\| ('+sys.argv[2]+r':[\w-]+) \|',l,flags=re.M)); print('unused rows:',[x for x in own if x not in t][:12])
P
grep -E ",(0|10)," figdata/out/$1_usd.csv | cut -d, -f1-4 | tr '\n' ' '; echo; grep "Pay}" parts/book12/careers/$1.tex | cut -c1-200
$S/scripts/sh.sh $1

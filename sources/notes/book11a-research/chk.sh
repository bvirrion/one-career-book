#!/bin/bash
# chk.sh <slug>: repository checks of one career, then its PROGRESS row (run from the repo root)
for t in pattern_check pay_check pay_twins; do python3 tools/$t.py 11 2>/dev/null | grep "$1" | sed "s/^/$t: /" | cut -c1-220; done
python3 tools/robots_ok.py --ledger sources/ledger/$1.md 2>/dev/null | grep -v OPEN | cut -c1-160
python3 sources/notes/book11a-research/progress_row.py $1
ls sources/PAUSE 2>/dev/null

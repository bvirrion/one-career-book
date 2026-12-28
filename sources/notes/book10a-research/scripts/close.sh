#!/bin/bash
# close.sh slug: final build, PROGRESS row, copy of the source
S=/tmp/claude-1000/s/970553487341/scratchpad/book10a
bash $S/scripts/go.sh $1 2>&1 | grep -i "exit\|words\|weak\|prose\|refus\|error"
cd /home/bvirrion/repositories/one-course/one-career-book; python3 $S/scripts/prog.py $1; cp $S/src/$1.txt sources/notes/book10a-research/src/; ls sources/PAUSE 2>/dev/null; python3 tools/robots_ok.py --ledger sources/ledger/$1.md 2>&1 | grep -v "^OPEN" | head
python3 tools/glance_check.py 10a | grep "$1"

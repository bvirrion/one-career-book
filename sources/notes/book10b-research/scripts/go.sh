#!/bin/bash
# go.sh slug : spec -> files -> checks -> page list
cd /home/bvirrion/repositories/one-course/one-career-book; S=sources/notes/book10b-research
python3 $S/scripts/mk.py $S/specs/$1.py && $S/scripts/chk.sh $1 $2 && python3 tools/check_ledger.py 2>&1 | grep -i "$1" | head -8; $S/scripts/pages.sh $1 5 130

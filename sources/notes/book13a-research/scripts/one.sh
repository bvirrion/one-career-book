#!/usr/bin/env bash
cd /tmp/claude-1000/s/970553487341/scratchpad/book13a/careers
sed -i '/mon.sh/d' ../scripts/go.sh
bash ../scripts/go.sh $1 $2 | grep -v "^[a-z][a-z],0"; cd /home/bvirrion/repositories/one-course/one-career-book; python3 tools/colour_check.py 13 $2; python3 tools/profile_size.py 13 | grep " $2\b"; bash /tmp/claude-1000/s/970553487341/scratchpad/book13a/scripts/pair.sh $2

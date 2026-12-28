#!/bin/bash
# go.sh slug: make, build, all per-career checks, contact sheets
S=/tmp/claude-1000/s/970553487341/scratchpad/book10a; cd /home/bvirrion/repositories/one-course/one-career-book
true
bash $S/scripts/chk.sh $1
python3 tools/pattern_check.py 10 $1 2>&1 | tail -12; python3 tools/check_prose.py parts/book10/careers/$1.tex 2>&1 | tail -5
python3 tools/pay_check.py 10 $1 2>&1 | grep "$1" | head; python3 tools/number_check.py 10 2>&1 | grep -A6 -i "$1" | head -12
bash $S/scripts/pages.sh $1 >/dev/null; cd $S/pg/$1; ffmpeg -v error -y -start_number 5 -i p%02d.png -vf "scale=660:-1,tile=3x1:padding=6" sh%d.png; ls | grep -c "^p"
cd /home/bvirrion/repositories/one-course/one-career-book; python3 tools/bookref_check.py 10 2>&1 | grep -i "wrong" | grep "$1"

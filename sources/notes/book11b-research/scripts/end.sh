#!/bin/bash
# end.sh slug "next line" : progress row, copy originals back
S=/tmp/claude-1000/s/970553487341/scratchpad/book11b; R=/home/bvirrion/repositories/one-course/one-career-book
python3 $S/scripts/prog.py "$1" "$2" 8
cp $S/w/*.py $S/w/*.txt $R/sources/notes/book11b-research/w/; cp $S/scripts/* $R/sources/notes/book11b-research/scripts/
[ -e $R/sources/PAUSE ] && echo PAUSE EXISTS || echo no pause

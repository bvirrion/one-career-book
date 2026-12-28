#!/bin/bash
# done.sh slug no pages rows "E text" "next" : keep the spec, write the progress row
R=/home/bvirrion/repositories/one-course/one-career-book; S=/tmp/claude-1000/s/970553487341/scratchpad/book12b
cp $S/work/$1.py $S/work/$1.txt $R/sources/notes/book12b-research/specs/; python3 $S/scripts/prog.py "$2" "$3" "$4" "$5" "$6"
ls $R/sources/PAUSE 2>/dev/null

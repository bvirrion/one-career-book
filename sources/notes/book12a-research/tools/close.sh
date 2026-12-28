#!/bin/bash
# close.sh slug groupfile "next text": final tex build, group line, PROGRESS row, copies of src and facts in the repo
cd /home/bvirrion/repositories/one-course/one-career-book; export S=/tmp/claude-1000/s/970553487341/scratchpad/book12a
g=parts/book12/groups/$2.tex; grep -q "careers/$1}" $g || { sed -i 's/^%\(\\part{\)/\1/' $g; echo "\\input{parts/book12/careers/$1}" >> $g; }
python3 $S/scripts/prog.py $1 "$3"; mkdir -p sources/notes/book12a-research/src; cp $S/src/$1.src sources/notes/book12a-research/src/; cp $S/facts/$1.txt sources/notes/book12a-research/src/$1.facts.txt; cp $S/scripts/*.{py,sh} sources/notes/book12a-research/tools/
ls sources/PAUSE 2>/dev/null; tail -1 sources/usage_watch.log | cut -c1-40

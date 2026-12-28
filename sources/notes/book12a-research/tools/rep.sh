#!/bin/bash
# rep.sh slug no prefix "job words": merge, build, check
S=/tmp/claude-1000/s/970553487341/scratchpad/book12a; cd /home/bvirrion/repositories/one-course/one-career-book
python3 $S/scripts/mk2.py $1 && $S/scripts/chk.sh $1 $3 "$4" > /tmp/claude-1000/s/970553487341/scratchpad/book12a/chk_$1.log 2>&1
$S/scripts/re.sh $1 $2 | tail -3
grep -i "no row\|cites\|undefined\|never cited\|unused" $S/chk_$1.log | grep -v "undefined 0" | head
python3 tools/colour_check.py 12 $1

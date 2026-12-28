#!/usr/bin/env bash
# finish.sh <slug> <group> : pay table, stub, add to the group file, references, chapter build, page pairs
cd /home/bvirrion/repositories/one-course/one-career-book
s=$1; g=${2:-lawyers}
python3 tools/pay_table.py $s && python3 tools/ai_stubs.py | head -1
L="\\input{parts/book11/careers/$s}"
grep -qF "$L" parts/book11/groups/$g.tex || echo "$L" >> parts/book11/groups/$g.tex
python3 sources/notes/book11a-research/fix_refs.py
tools/build_half.sh 11a $s 2>&1 | tail -1
B=/tmp/claude-1000/s/970553487341/scratchpad/book11a; P=build/book11a/ch/one_career_book_11_$s.pdf; n=$(pdfinfo $P | awk '/^Pages/{print $2}')
echo "pages $n"; bash $B/scripts/two.sh $P 5 $n $B/img/$s | tr '\n' ' '
python3 tools/check_ledger.py 2>&1 | grep -i "$s\|OK" | head; python3 tools/profile_size.py 11 | grep $s; python3 tools/colour_check.py 11 2>/dev/null | grep $s

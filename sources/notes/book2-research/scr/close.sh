#!/bin/bash
# close.sh slug: ledger + pay (mk.sh), tex (gen.py) unless NOGEN=1, input in book.tex, stub, ledger ids check, size
cd /home/bvirrion/repositories/one-course/one-career-book; S=sources/notes/book2-research/scr
bash $S/mk.sh $1; [ -z "$NOGEN" ] && python3 $S/gen.py $1
grep -q "careers/$1}" parts/book2/book.tex || echo "\\input{parts/book2/careers/$1}" >> parts/book2/book.tex
python3 tools/ai_stubs.py | tail -1; python3 tools/check_ledger.py 2>&1 | tail -6; python3 tools/check_prose.py 2>&1 | tail -4; python3 tools/profile_size.py 2 | grep -E "$1|THIN"; python3 tools/pay_twins.py 2 | tail -n +2; ls sources/PAUSE 2>/dev/null

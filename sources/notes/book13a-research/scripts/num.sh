#!/usr/bin/env bash
# num.sh slug... : official hiring wages by occupation, one page every second
cd /tmp/claude-1000/s/970553487341/scratchpad/book13a
for s in "$@"; do mkdir -p dl/num; [ -s dl/num/$s.html ] || { curl -sS -L -m 60 -A "book-research-reader/1.0" -o dl/num/$s.html https://numerando.com.br/salarios/$s; sleep 1; }
python3 -I scripts/h2t.py dl/num/$s.html | python3 -I scripts/numx.py $s; done

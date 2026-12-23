#!/bin/bash
# mk.sh slug: ledger, pay table, entry and ten-year dollars
cd /home/bvirrion/repositories/one-course/one-career-book
python3 sources/notes/book2-research/mkpay.py sources/notes/book2-research/cfg/$1.py && python3 tools/pay_table.py $1 && python3 /tmp/claude-1000/s/466890632937/scratchpad/book2/scr/usd.py $1 | grep -E ' (0|10) ' | sort -k2,2n -k3,3n

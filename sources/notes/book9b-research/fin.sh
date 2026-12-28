#!/bin/bash
# fin.sh <slug>: gen.py, pay table, glance line on pay and E count, mk.py, one-chapter build
cd /home/bvirrion/repositories/one-course/one-career-book; N=sources/notes/book9b-research
python3 -I $N/gen.py $1 && python3 tools/pay_table.py $1 | tail -2 && python3 -I $N/payline.py $1 && python3 -I $N/mk.py $1 && python3 tools/ai_stubs.py | tail -1 && [ -z "$2" ] && tools/build_half.sh 9b $1

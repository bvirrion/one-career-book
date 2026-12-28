#!/bin/bash
# one.sh <slug>: fin.sh, chk.sh (short) and one overview sheet of the chapter pages
N=/home/bvirrion/repositories/one-course/one-career-book/sources/notes/book9b-research
bash $N/fin.sh $1 2>&1 | grep -vE 'pay_table|stub|jpg'; bash $N/chk.sh $1 2 2>&1 | grep -vE 'png$|omfigure|^ +2[0-9]% +figure' ; grep -A1 Overfull /home/bvirrion/repositories/one-course/one-career-book/build/book9b/ch/one_career_book_9_$1.log | cut -c1-160; bash $N/ovw.sh $1

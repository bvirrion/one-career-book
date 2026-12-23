#!/bin/bash
# show.sh slug : prose and table rows of a chapter, without diagrams and ledger comments
cd /home/bvirrion/repositories/one-course/one-career-book
sed -n '/section{The job}/,$p' parts/book8/careers/$1.tex | grep -vE '\\(node|draw|foreach|toprule|midrule|bottomrule|begin|end|input|setlength|label)|footnotesize|^ *(align|text)|^Country|^$' | sed -E 's/([^\\])%.*/\1/' | cut -c1-420
grep -vE '^\| [a-z]+:[a-z]+-est' sources/ledger/$1.md | sed -n '/## Rows/,$p' | grep '^| [a-z]*:' | cut -d'|' -f2-4 | cut -c1-900
cut -d, -f1-11 data/pay/$1.csv | cut -c1-210

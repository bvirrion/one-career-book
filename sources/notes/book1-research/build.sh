#!/bin/bash
cd /home/bvirrion/repositories/one-course/one-career-book
export PATH=~/texlive/2026/bin/x86_64-linux:$PATH
flock /tmp/claude-1000/s/776036432729/scratchpad/build.lock nice -n 19 latexmk -interaction=nonstopmode -outdir=build/book1 one_career_book_1_building-trades.tex > /tmp/claude-1000/s/776036432729/scratchpad/book1r/build.out 2>&1
echo "latexmk exit $?"
L=build/book1/one_career_book_1_building-trades.log
grep -c "^!" $L | sed 's/^/errors: /'
grep -c "undefined" $L | sed 's/^/undef lines: /'
grep -c "Overfull" $L | sed 's/^/overfull: /'
grep "Output written" $L

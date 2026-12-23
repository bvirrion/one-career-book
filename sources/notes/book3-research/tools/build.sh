#!/bin/bash
cd /home/bvirrion/repositories/one-course/one-career-book
S=/tmp/claude-1000/s/466890632937/scratchpad
flock $S/build3.lock env "PATH=$HOME/texlive/2026/bin/x86_64-linux:$PATH" nice -n 19 latexmk -interaction=nonstopmode -outdir=build/book3 one_career_book_3_service-trades.tex > $S/book3/build8.txt 2>&1
echo "latexmk $?"; tail -2 $S/book3/build8.txt; tools/gates.sh book3 --log 2>&1 | tail -25

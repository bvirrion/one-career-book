#!/bin/bash
# pg.sh FIRST LAST
export PATH=$HOME/texlive/2026/bin/x86_64-linux:$PATH
cd /tmp/claude-1000/s/466890632937/scratchpad/book2; mkdir -p pg
for p in $(seq $1 $2); do pdftoppm -png -r 130 -f $p -l $p -singlefile /home/bvirrion/repositories/one-course/one-career-book/build/book2/one_career_book_2_industrial-trades.pdf pg/p$p; done; ls pg | tr '\n' ' '

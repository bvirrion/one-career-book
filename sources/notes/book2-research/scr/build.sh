#!/bin/bash
cd /home/bvirrion/repositories/one-course/one-career-book
flock /tmp/claude-1000/s/466890632937/scratchpad/build2.lock env "PATH=$HOME/texlive/2026/bin/x86_64-linux:$PATH" nice -n 19 latexmk -interaction=nonstopmode -outdir=build/book2 one_career_book_2_industrial-trades.tex > /tmp/claude-1000/s/466890632937/scratchpad/book2/build.log 2>&1
echo exit $?; L=build/book2/one_career_book_2_industrial-trades.log
grep -nE '^!|Overfull|undefined|Output written' $L | sort | uniq -c | head -20
grep -oE '\\contentsline \{chapter\}\{\\numberline \{[0-9]+\}[^}]*\}\{[0-9]+\}' build/book2/*.toc | sed 's/.*numberline //' | tail -8

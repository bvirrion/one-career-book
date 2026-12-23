#!/bin/bash
cd /home/bvirrion/repositories/one-course/one-career-book
python3 tools/ai_stubs.py | head -1; python3 tools/check_prose.py parts/book8; python3 tools/check_ledger.py parts/book8 | tail -5
flock /tmp/claude-1000/s/466890632937/scratchpad/build.lock env "PATH=$HOME/texlive/2026/bin/x86_64-linux:$PATH" nice -n 19 latexmk -interaction=nonstopmode -outdir=build/book8 one_career_book_8_sciences.tex > /tmp/claude-1000/s/466890632937/scratchpad/book8/build.log 2>&1
tools/gates.sh book8 --log 2>&1 | tail -5; ls sources/PAUSE 2>/dev/null
grep -E '^(Overfull|LaTeX Warning: Ref)' build/book8/one_career_book_8_sciences.log | head
[ -n "$1" ] && /tmp/claude-1000/s/466890632937/scratchpad/book8/sh/pages.sh $1

#!/bin/bash
# v.sh slug...: text and estimates of the chapters, short
cd /home/bvirrion/repositories/one-course/one-career-book
for s in "$@"; do echo "=================== $s"; python3 sources/notes/run-9-14-tools/view12.py $s nocsv | sed '/^.section{Related careers}/,$d' | grep -v '^   N role\|small Common moves\|^.chapter{\|international dollars\|^dollars a year, conv' | grep -v '^\\omimg\|^\\arrayrule\|^Country &\|^\\FloatB\|^\\paystrip\|^$' ; python3 sources/notes/run-9-14-tools/est12.py $s; done

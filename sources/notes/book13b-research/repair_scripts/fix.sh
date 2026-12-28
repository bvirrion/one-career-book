#!/usr/bin/env bash
# fix.sh slug [group] : apply text, build, checks, views
S=/tmp/claude-1000/s/970553487341/scratchpad/book13b; R=/home/bvirrion/repositories/one-course/one-career-book
cd $S/scripts && python3 apply.py $1 && ./fin.sh $1 ${2:-image-and-screen} | grep -E "errors|words|^pages|E cells"; cd $R; python3 tools/colour_check.py 13 $1 | cut -c1-260

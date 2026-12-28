#!/bin/bash
# redo.sh slug: merge new text, build, colour check
S=/tmp/claude-1000/s/970553487341/scratchpad/book12b
cd $S; python3 scripts/resec.py $1 && bash scripts/go.sh $1 2>&1 | grep -vE 'cites|check_ledger' | grep -E 'words|errors|KEYS|Traceback|Error|rows|check_prose|advice|:' | tail -9
cd /home/bvirrion/repositories/one-course/one-career-book; python3 tools/colour_check.py 12 $1

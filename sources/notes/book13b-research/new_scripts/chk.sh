#!/usr/bin/env bash
# chk.sh slug : colour and number checks
cd /home/bvirrion/repositories/one-course/one-career-book; python3 tools/colour_check.py 13b $1 2>&1 | cut -c1-330 | tail -8; python3 tools/number_check.py 13 $1 2>&1 | cut -c1-260 | tail -24

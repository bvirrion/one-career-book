#!/usr/bin/env bash
# fin.sh slug [group] : add to group, stubs, pay table, build, checks, views
S=/tmp/claude-1000/s/970553487341/scratchpad/book13b; R=/home/bvirrion/repositories/one-course/one-career-book; cd $R
ls sources/PAUSE 2>/dev/null
g=parts/book13/groups/${2:-image-and-screen}.tex; grep -q "careers/$1}" $g || echo "\\input{parts/book13/careers/$1}" >> $g
python3 tools/ai_stubs.py >/dev/null 2>&1
tools/build_half.sh 13b $1
python3 tools/pattern_check.py 13 $1 | grep -v '^$' | tail -12; python3 tools/profile_size.py 13 | grep -w "$1"; python3 tools/pay_twins.py 13 2>&1 | grep "$1"
$S/scripts/view.sh $1 | grep -E 'pages|^t'

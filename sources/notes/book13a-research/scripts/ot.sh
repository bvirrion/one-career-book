#!/usr/bin/env bash
# ot.sh name : O*NET task sentences and work-context answers, compact
cd /tmp/claude-1000/s/970553487341/scratchpad/book13a/dl
grep -v '^\s*$' $1/page.txt | sed -n '/Tasks Save Table/,/Find occupations related/p' | grep -E "^ *[A-Z].{45}" | cut -c1-260
echo "-- context"
grep -v '^\s*$' $1/page.txt | sed -n '/Work Context Save/,$p' | awk '/ — /{split($0,a," — "); q=a[1]; n=0; next} /^ *[0-9]+% *$/{p=$1; next} /responded/{getline r; if(n==0 && p!=""){print q": "p" "r}; n++; p=""}' | head -45

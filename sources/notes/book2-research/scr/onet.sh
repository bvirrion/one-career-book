#!/bin/bash
cd /tmp/claude-1000/s/466890632937/scratchpad/book2/dl
c=$1
for k in "o https://www.onetonline.org/link/details/$c" "w https://www.onetonline.org/link/localwages/$c" "s https://www.onetonline.org/link/summary/$c"; do set -- $k; [ -f $1_$c.html ] || bash ../scr/get.sh $1_$c.html "$2" >/dev/null; python3 -I ../scr/txt.py $1_$c.html > $1_$c.txt; done
grep -A14 '^ *Tasks *$' s_$c.txt | grep -E '.{45,}' | cut -c1-170 | head -9
python3 -I ../scr/onet.py o_$c.txt
grep -E 'United States \| \$' w_$c.txt; grep -iE 'Employment \(20|Projected|bachelor|high school dip|less than high' s_$c.txt | cut -c1-200 | head -6

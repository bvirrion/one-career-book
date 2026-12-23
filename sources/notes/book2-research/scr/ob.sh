#!/bin/bash
# ob.sh code: O*NET in short: 10 tasks, context, wages, education
cd /tmp/claude-1000/s/466890632937/scratchpad/book2/dl; c=$1; N=${2:-14}
for k in "o https://www.onetonline.org/link/details/$c" "w https://www.onetonline.org/link/localwages/$c"; do set -- $k; [ -s $1_$c.html ] || bash ../scr/get.sh $1_$c.html "$2" >/dev/null; python3 -I ../scr/txt.py $1_$c.html > $1_$c.txt; done
echo "##### $c"; grep -A60 -E '^ *Tasks *$' o_$c.txt | grep -E '[a-z].{44,}\.' | cut -c1-190 | head -$N
[ -n "$T" ] || python3 -I ../scr/onet.py o_$c.txt | sed -E 's/Continually or almost continually/always/g;s/Every day/daily/g;s/ or more but not every ?d?a?y?/+/g;s/Extremely important/ext/g;s/Very important/very/g' | cut -c1-120
grep -E 'United States \| \$' w_$c.txt | head -1; grep -A14 'How much education' o_$c.txt | tr '\n' ' ' | cut -c1-330; echo; grep -A3 -E '^ *(Education|Related Experience) *$' o_$c.txt | cut -c1-260 | grep -E '.{50}' | head -3; grep -A2 -E 'Employment \(20|Projected' o_$c.txt | tr '\n' ' ' | cut -c1-230; echo

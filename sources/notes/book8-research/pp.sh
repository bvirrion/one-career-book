#!/bin/bash
# pp.sh name... : body of a Prospects job profile, without menus
cd /tmp/claude-1000/s/466890632937/scratchpad/book8/dl3
for f in "$@"; do echo "=== $f"; awk '/^ *View all .*vacancies/{p=1;next} /Written by|Related job profiles|View all courses/{p=0} p' $f.txt | grep -vE '^\s*$|pink|Search |^ *Find |Gain an insight|What do graduates|Copyright' | cut -c1-600 | sed 's/^ *//'; done

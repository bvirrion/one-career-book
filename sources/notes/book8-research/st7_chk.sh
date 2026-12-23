#!/bin/bash
cd /home/bvirrion/repositories/one-course/one-career-book; ls sources/PAUSE 2>/dev/null
for s in "$@"; do python3 tools/check_ledger.py parts/book8 2>&1 | grep -E "$s|OK" ; python3 tools/check_prose.py parts/book8 | tail -3; python3 tools/profile_size.py 8 | grep -- "$s"; echo "E: $(grep -oE '^(fr|nl|es|pt|br|in|id|sa|us|uk),[^,]*,.*,E,' data/pay/$s.csv | cut -c1-2 | sort | uniq -c | tr '\n' ' ')  rows $(grep -c "^| $(grep -oE '\| [a-z]+:' sources/ledger/$s.md | head -1 | tr -d '| ')" sources/ledger/$s.md)"; done
python3 tools/robots_ok.py --ledger sources/ledger/$1.md | grep -v "^OPEN" | tail -8

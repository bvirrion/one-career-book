#!/bin/bash
S=/tmp/claude-1000/s/970553487341/scratchpad/book10a
for p in "$@"; do echo "##### $p"; python3 -I $S/scripts/t.py $S/ncs/$p.html | grep -v '^\s*$' | sed -n '/Average salary/,/Current opportunities\|Apprenticeships in/p' | tr '\n' '/' | sed 's/  */ /g' | cut -c1-6500; echo; done

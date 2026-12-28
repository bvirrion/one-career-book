#!/usr/bin/env bash
# rd.sh name [n words per line] [lines] : body of a fetched page, short lines (menus) dropped
cd /tmp/claude-1000/s/970553487341/scratchpad/book13a/dl
for n in $1; do echo "=== $n"; grep -v '^\s*$' $n/page.txt | sed 's/^ *//' | awk -v m=${2:-6} 'NF>=m && !s[$0]++' | cut -c1-${4:-420} | head -${3:-45}; done

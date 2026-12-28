#!/bin/bash
# s.sh name regex [lines] [width]: text from the first match on
sed 's/  */ /g' /tmp/claude-1000/s/970553487341/scratchpad/book11b/dl/$1.txt | grep -v '^ *$' | awk -v r="$2" 'BEGIN{IGNORECASE=1} f||$0~r{f=1;print}' | head -${3:-30} | cut -c1-${4:-350}

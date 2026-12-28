#!/bin/bash
# pg.sh name 'start regex' [lines] [width] : print a saved page from the first match on
grep -v '^\s*$' /tmp/claude-1000/s/970553487341/scratchpad/book12b/pages/$1.txt | sed 's/  */ /g' | awk -v r="$2" '!f&&$0~r{f=1} f' | head -${3:-40} | cut -c1-${4:-400}

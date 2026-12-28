#!/bin/bash
# b.sh name [maxchars] [regex-start] : body lines only (long lines, or with figures), from the first match of the regex
f=/tmp/claude-1000/s/970553487341/scratchpad/book12b/pages/$1.txt; echo "##### $1"
sed 's/  */ /g' $f | awk -v r="${3:-.}" '!g&&$0~r{g=1} g' | awk 'length($0)>38 || /[0-9€£$]/' | grep -viE 'cookie|privacy|newsletter|^menu|javascript' | cut -c1-900 | head -c ${2:-3500}; echo

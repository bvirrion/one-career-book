#!/bin/bash
# mag.sh: stdin "name path"; fetches magnet.me vacancies and prints pay, years, key lines
S=/tmp/claude-1000/s/970553487341/scratchpad/book9b
while read n p; do bash $S/scripts/get.sh $n "https://magnet.me/nl-NL/vacature/$p" | head -1 | cut -c1-60; echo "   $p"; awk 'length>12' $S/dl/$n/t.txt | grep -iE '€|jaar|ervaring|wft|hbo|mbo|vakantie|uur|reactie' | grep -v 'Gemiddeld\|sollicitatie' | cut -c1-${1:-230} | head -${2:-11}; done

#!/bin/bash
# mpv.sh <name> <job-detail path>: pay, place and experience lines of a michaelpage.fr / .co.in vacancy
S=/tmp/claude-1000/s/970553487341/scratchpad/book9b; H=${3:-www.michaelpage.fr}; bash $S/scripts/get.sh "$1" "https://$H/$2" | cut -c1-60
grep -m1 -E 'Voir la description de poste|View job description' $S/dl/$1/t.txt | cut -c1-430; grep -iE "expérience|[0-9] ans|years|K€|rémunér" $S/dl/$1/t.txt | grep -vE 'par an|Voir la' | awk '!s[$0]++' | cut -c1-260 | head -7

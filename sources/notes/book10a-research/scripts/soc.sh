#!/bin/bash
# soc.sh 4152 ... : ONS SOC 2020 unit group text
for c in "$@"; do grep -n -A32 -E "^ *$c +[A-Z]" /tmp/claude-1000/s/970553487341/scratchpad/book10a/dl/soc2/v1.txt | grep -E -A32 "$c +[A-Z][A-Z]" | grep -vE '^[0-9]+-\s*$' | sed 's/  */ /g' | awk -v c=$c 'NR>1 && /^[0-9]+-? ?[0-9][0-9][0-9][0-9] [A-Z][A-Z]/ && $0 !~ c {exit} {print}' | cut -c1-260; echo ----; done

#!/bin/bash
# mpcol.sh <host> <cc> <keyword...>: listings then vacancies of a michaelpage site
S=/tmp/claude-1000/s/970553487341/scratchpad/book9b; H=$1; C=$2; shift 2; : > $S/$C-raw.txt
for q in "$@"; do bash $S/scripts/get.sh mp$C-$q "https://$H/jobs/$q" >> $S/$C-log.txt 2>&1; grep -hoE '/job-detail/[^"?]*' $S/dl/mp$C-$q/f >> $S/$C-raw.txt; sleep 1; done
sort -u $S/$C-raw.txt | grep -iE "$FILT" > $S/$C-list.txt
while read -r p; do n=$C-$(echo "$p" | grep -oE 'jn-[0-9]+-[0-9]+'); [ -s $S/dl/$n/t.txt ] || { bash $S/scripts/get.sh $n "https://$H$p" >> $S/$C-log.txt 2>&1; sleep 1; }; done < $S/$C-list.txt
echo done $C $(wc -l < $S/$C-list.txt)

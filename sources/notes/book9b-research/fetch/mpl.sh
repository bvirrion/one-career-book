#!/bin/bash
# mpl.sh <name> <listing url>: job links with pay of a listing page
S=/tmp/claude-1000/s/970553487341/scratchpad/book9b; bash $S/scripts/get.sh "$1" "$2"
grep -oE 'href="[^"]*/job-detail/[^"]*"' $S/dl/$1/f | sort -u | cut -c7-190
grep -E '€|INR|₹' $S/dl/$1/t.txt | sort -u | cut -c1-90 | head -30

#!/usr/bin/env bash
# parallel get: lines "name url"
while read -r n u; do [ -n "$n" ] && bash /tmp/claude-1000/s/970553487341/scratchpad/book13a/scripts/get.sh "$n" "$u" & done; wait

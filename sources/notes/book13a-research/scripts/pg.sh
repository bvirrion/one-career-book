#!/usr/bin/env bash
# parallel: reads "name url" lines from stdin
while read -r n u; do [ -n "$n" ] && /tmp/claude-1000/s/970553487341/scratchpad/book13a/scripts/get.sh "$n" "$u" & done; wait

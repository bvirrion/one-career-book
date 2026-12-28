#!/bin/bash
# many.sh : lines "name url" on stdin, in parallel
cd /tmp/claude-1000/s/970553487341/scratchpad/book10b/txt
while read -r n u; do [ -z "$n" ] && continue; ../scripts/get.sh "$n" "$u" 2>/dev/null & done; wait

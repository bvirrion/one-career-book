#!/bin/bash
# multi.sh: reads "name url" lines on stdin, fetches each once
S=/tmp/claude-1000/s/970553487341/scratchpad/book9b; while read -r n u; do [ -n "$n" ] && bash $S/scripts/get.sh $n "$u"; done

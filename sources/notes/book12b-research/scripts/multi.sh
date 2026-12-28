#!/usr/bin/env bash
# multi.sh  (stdin: name url per line), parallel, 45 s each
B=/tmp/claude-1000/s/970553487341/scratchpad/book12b
xargs -P 8 -L 1 timeout 60 $B/scripts/get.sh

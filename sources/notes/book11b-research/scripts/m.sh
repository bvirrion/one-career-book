#!/bin/bash
# m.sh name url name url ... in parallel
while [ $# -gt 1 ]; do /tmp/claude-1000/s/970553487341/scratchpad/book11b/scripts/g.sh "$1" "$2" 2>/dev/null & shift 2; done; wait

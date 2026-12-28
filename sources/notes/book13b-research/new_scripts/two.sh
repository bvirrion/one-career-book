#!/usr/bin/env bash
# two.sh slug p1 p2 [p3 p4..] : pairs side by side
V=/tmp/claude-1000/s/970553487341/scratchpad/book13b/view/$1; shift
while [ $# -ge 2 ]; do ffmpeg -loglevel error -y -i $V/p$1.png -i $V/p$2.png -filter_complex hstack $V/m_$1.png && echo $V/m_$1.png; shift 2; done

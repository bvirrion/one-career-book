#!/usr/bin/env bash
# sheet.sh slug a b : pages a and b side by side
V=/tmp/claude-1000/s/970553487341/scratchpad/book13b/view/$1; ffmpeg -loglevel error -y -i $V/p$2.png -i $V/p$3.png -filter_complex hstack $V/s_$2_$3.png && echo $V/s_$2_$3.png

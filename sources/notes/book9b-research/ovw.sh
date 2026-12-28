#!/bin/bash
# ovw.sh <slug>: one sheet of the eight chapter pages (p5-p12), 4x2
cd /tmp/claude-1000/s/970553487341/scratchpad/book9b/pg/$1 && ffmpeg -v error -y -start_number 5 -i p%d.png -frames:v 1 -vf "scale=640:-1:flags=lanczos,tile=4x2" all.png && echo $PWD/all.png

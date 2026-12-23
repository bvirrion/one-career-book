#!/bin/bash
# pairs.sh slug first last : rendered pages of a chapter two by two (130 dpi), after pages.sh
cd /tmp/claude-1000/s/466890632937/scratchpad/book8/pg
for ((i=$2;i<$3;i+=2)); do ffmpeg -loglevel error -y -i $1-$i.jpg -i $1-$((i+1)).jpg -filter_complex hstack -q:v 4 P-$1-$i.jpg; echo P-$1-$i.jpg; done

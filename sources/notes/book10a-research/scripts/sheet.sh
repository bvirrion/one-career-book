#!/bin/bash
# sheet.sh slug: 4x2 contact sheet of pages 5.. -> pg/<slug>/all.png
cd /tmp/claude-1000/s/970553487341/scratchpad/book10a/pg/$1; ffmpeg -v error -y -start_number 5 -i p%02d.png -vf "scale=560:-1,tile=4x2:padding=6" -frames:v 1 all.png

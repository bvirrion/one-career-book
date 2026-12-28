#!/usr/bin/env bash
# sheet.sh slug: the chapter's page pairs on one picture (pages/sh-<slug>.png)
P=/tmp/claude-1000/s/970553487341/scratchpad/book13a/pages; cd $P
if command -v montage >/dev/null; then montage pr-$1-0.png pr-$1-1.png pr-$1-2.png pr-$1-3.png -tile 2x2 -geometry 1000x+6+6 sh-$1.png
else ffmpeg -v error -y -i pr-$1-0.png -i pr-$1-1.png -i pr-$1-2.png -i pr-$1-3.png -filter_complex "[0]scale=1000:780[a];[1]scale=1000:780[b];[2]scale=1000:780[c];[3]scale=1000:780[d];[a][b]hstack[x];[c][d]hstack[y];[x][y]vstack" -frames:v 1 sh-$1.png; fi; ls -la sh-$1.png

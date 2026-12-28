#!/bin/bash
# sheet.sh slug : joins chapter pages (from page 5) two by two at full 130 dpi size -> png/<slug>-sN.png
cd /tmp/claude-1000/s/970553487341/scratchpad/book12b/png
N=$(pdfinfo /home/bvirrion/repositories/one-course/one-career-book/build/book12b/ch/one_career_book_12_$1.pdf | awk '/^Pages/{print $2}'); k=1
for ((i=5;i<=N;i+=2)); do j=$((i+1)); if [ $j -le $N ]; then ffmpeg -loglevel error -y -i $1-$i.png -i $1-$j.png -filter_complex "[0]crop=890:1350:95:60[a];[1]crop=890:1350:95:60[b];[a][b]hstack" $1-s$k.png; else ffmpeg -loglevel error -y -i $1-$i.png -vf crop=890:1350:95:60 $1-s$k.png; fi; echo $1-s$k.png; k=$((k+1)); done

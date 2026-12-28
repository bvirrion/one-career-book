#!/usr/bin/env bash
# getm.sh <slug> : reads "name url" lines from stdin, get.sh for each, six at a time
s=$1; grep -v '^$' | xargs -P 6 -L 1 bash -c 'timeout 110 bash /home/bvirrion/repositories/one-course/one-career-book/sources/notes/book11a-research/get.sh "$0" "$1" "$2" 2>&1 | tr "\n" " " | cut -c1-230' "$s"

#!/bin/bash
# gets.sh: reads "name url" lines on stdin, six fetches at a time through get.sh
xargs -P 6 -L 1 bash /home/bvirrion/repositories/one-course/one-career-book/sources/notes/book14a-research/tools/get.sh 2>&1 | cut -c1-260

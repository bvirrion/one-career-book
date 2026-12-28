#!/usr/bin/env bash
# tail.sh slug: pages of the chapter and the text of its last page
exec 2>/dev/null; P=/home/bvirrion/repositories/one-course/one-career-book/build/book13a/ch/one_career_book_13_$1.pdf
n=$(pdfinfo $P | awk '/Pages/{print $2}'); echo "$1 pages $((n-4)); last page:"; pdftotext -q -f $n -l $n -layout $P - | awk NF | cut -c1-110

#!/bin/bash
# add.sh slug after-slug : \input line in book.tex
cd /home/bvirrion/repositories/one-course/one-career-book
grep -q "careers/$1}" parts/book3/book.tex || sed -i "s#^\\\\input{parts/book3/careers/$2}\$#&\n\\\\input{parts/book3/careers/$1}#" parts/book3/book.tex
tail -4 parts/book3/book.tex

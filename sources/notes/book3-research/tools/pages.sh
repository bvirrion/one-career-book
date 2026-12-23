#!/bin/bash
# pages.sh slug : prints first/last pdf page of the chapter; renders into pages8/
cd /home/bvirrion/repositories/one-course/one-career-book; S=/tmp/claude-1000/s/466890632937/scratchpad/book3; mkdir -p $S/pages8
A=build/book3/one_career_book_3_service-trades.aux
a=$(grep -o "newlabel{ch:$1}{{[^}]*}{[0-9]*}" $A | grep -o '[0-9]*}$' | tr -d '}'); b=$(grep -o "newlabel{ch:$1:end}{{[^}]*}{[0-9]*}" $A | grep -o '[0-9]*}$' | tr -d '}')
off=${2:-}
if [ -z "$off" ]; then T="$(sed -n 's/.*\\chapter{\([^}]*\)}.*/\1/p' parts/book3/careers/$1.tex)"; for p in $(seq $a $((a+16))); do pdftotext -f $p -l $p build/book3/one_career_book_3_service-trades.pdf - 2>/dev/null | head -12 | grep -qi "^Chapter" && pdftotext -f $p -l $p build/book3/one_career_book_3_service-trades.pdf - | head -12 | grep -qi "$T" && { off=$((p-a)); break; }; done; fi
echo "printed $a-$b offset $off pages $((b-a+1))"
for p in $(seq $((a+off)) $((b+off))); do pdftoppm -png -r 130 -f $p -l $p -singlefile build/book3/one_career_book_3_service-trades.pdf $S/pages8/$1-$((p-off)); done

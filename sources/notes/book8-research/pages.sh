#!/bin/bash
# pages.sh <slug> : render the chapter's pages at 130 dpi, one file per page
cd /home/bvirrion/repositories/one-course/one-career-book
A=build/book8/one_career_book_8_sciences.aux; P=build/book8/one_career_book_8_sciences.pdf
a=$(grep -oP "newlabel\{ch:$1\}\{\{[^}]*\}\{\K[0-9]+" $A); b=$(grep -oP "newlabel\{ch:$1:end\}\{\{[^}]*\}\{\K[0-9]+" $A)
n=$(pdfinfo $P | awk '/^Pages/{print $2}'); 
off=$(python3 - "$P" "$a" <<'PY'
import subprocess,sys
print(0)
PY
)
f=$(grep -oP '\\gdef \\@abspage@last\{\K[0-9]+' $A)
last=$(grep -oP 'newlabel\{ch:[a-z0-9-]*:end\}\{\{[^}]*\}\{\K[0-9]+' $A | sort -n | tail -1)
o=$((n-last)); D=/tmp/claude-1000/s/466890632937/scratchpad/book8/pg; mkdir -p $D
echo "pages $a-$b (pdf $((a+o))-$((b+o)))"
for i in $(seq $a $b); do pdftoppm -r 130 -f $((i+o)) -l $((i+o)) -singlefile -jpeg -jpegopt quality=70 $P $D/$1-$i; done; ls $D | grep "^$1-" | tr '\n' ' '

#!/usr/bin/env bash
# Builds for the run of Books 9-14 (2026-12-23):
#   tools/build_half.sh 9a          half A of Book 9            -> build/book9a/one_career_book_9_a.pdf
#   tools/build_half.sh 9a <slug>   one chapter alone, quick look -> build/book9a/ch/one_career_book_9_<slug>.pdf
#                                   (references to other chapters print ??, and the gates do not read this log)
#   tools/build_half.sh 9           the whole book              -> build/book9/one_career_book_9_<name>.pdf
# At most six builds at a time on the machine (slots shared by all writers), low priority, 3 GB each.
# Prints the last lines of latexmk only on failure; then errors / undefined / overfull and the page count.
set -u
cd "$(dirname "$0")/.."
export PATH="$HOME/texlive/2026/bin/x86_64-linux:$PATH"
h=${1:?usage: tools/build_half.sh 9a [slug] | 9}; slug=${2:-}
n=${h//[ab]/}; ab=${h//[0-9]/}
entry=$(ls one_career_book_"${n}"_*.tex | head -1)
if [ -z "$ab" ]; then
  out=build/book$n; src=$entry
elif [ -n "$slug" ]; then
  out=build/book$h/ch; mkdir -p "$out"; src=$out/one_career_book_${n}_$slug.tex
  printf '\\def\\bookparts{parts/book%s/careers/%s}\\input{%s}\n' "$n" "$slug" "$entry" > "$src.new"
else
  out=build/book$h; mkdir -p "$out"; src=$out/one_career_book_${n}_$ab.tex
  printf '\\def\\bookparts{parts/book%s/half-%s}\\input{%s}\n' "$n" "$ab" "$entry" > "$src.new"
fi
if [ -n "$ab" ]; then cmp -s "$src.new" "$src" && unlink "$src.new" || mv "$src.new" "$src"; fi
slots=/tmp/claude-1000/career-build-slots; mkdir -p "$slots" "$out"
while :; do
  for i in 1 2 3 4 5 6; do
    exec 9>"$slots/$i"
    if flock -n 9; then break 2; fi
  done
  sleep 2
done
t0=$SECONDS
systemd-run --user --scope -q -p MemoryMax=3G nice -n 19 latexmk -interaction=nonstopmode -outdir="$out" "$src" > "$out/latexmk.out" 2>&1
rc=$?
L=$out/$(basename "$src" .tex).log
echo "$h ${slug:-}: latexmk exit $rc, $((SECONDS - t0)) s; errors $(grep -c '^!' "$L"), undefined $(grep -ci undefined "$L"), overfull $(grep -c Overfull "$L"); $(grep -o '([0-9]* pages' "$L" | tail -1 | tr -d '(') -> ${L%.log}.pdf"
if grep -q '^!' "$L"; then grep -A6 '^!' "$L" | head -30; fi
exit $rc

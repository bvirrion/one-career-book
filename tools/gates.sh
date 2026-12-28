#!/usr/bin/env bash
# Gates of the career book:
#   tools/gates.sh <slug> [--log]     one career: prose + ledger of its profile, its pay table
#                                     (--log: build/<slug>/one_career_book_sample_<slug>.log, samples only)
#   tools/gates.sh book<N> [--log]    one book: prose + ledger over parts/book<N>; for every career of the
#                                     book its pay table and its people file; no straight quotes;
#                                     AI stubs listed (a warning); --log: build/book<N>/one_career_book_<N>_*.log
#   tools/gates.sh book<N>a|b [--log] one half of a book of the run of Books 9-14 (sources/halves.tsv): the careers its group
#                                     files \input; ledger errors of other writers' files are counted, not failed;
#                                     --log: build/book<N>a/ (build with tools/build_half.sh <N>a)
#   tools/gates.sh all [--log]        every file, every pay table (--log: every book build)
# The gates read the logs; they do not build. Build first:
#   PATH=~/texlive/2026/bin/x86_64-linux:$PATH nice -n 19 latexmk -outdir=build/book<N> one_career_book_<N>_<slug>.tex
set -u
cd "$(dirname "$0")/.."
s=${1:?usage: tools/gates.sh <slug>|book<N>|all [--log]}
rc=0
log_check() {
  local L=$1
  if [ ! -f "$L" ]; then echo "log $L: MISSING (build first)"; rc=1; return; fi
  local e u o
  e=$(grep -c '^!' "$L"); u=$(grep -ci 'undefined' "$L"); o=$(grep -c 'Overfull' "$L")
  echo "log $L: errors $e, undefined $u, overfull $o"
  [ "$e$u$o" = "000" ] || rc=1
}
if [ "$s" = all ]; then
  python3 tools/check_prose.py parts || rc=1
  python3 tools/check_ledger.py parts || rc=1
  python3 tools/pay_table.py --all || rc=1
  if [ "${2:-}" = "--log" ]; then   # the combined samples build is retired (2026-12-11)
    for L in build/book{[0-9],[0-9][0-9]}/one_career_book_[0-9]*_*.log; do
      log_check "$L"; done
  fi
elif [[ "$s" =~ ^book([0-9]+)([ab])$ ]]; then
  n=${BASH_REMATCH[1]}; h=$n${BASH_REMATCH[2]}
  d=parts/book$n
  groups=$(awk -F'\t' -v h="$h" -v d="$d" '$1==h {print d "/groups/" $2 ".tex"}' sources/halves.tsv)
  slugs=$(grep -h '^\\input{' $groups | sed 's|.*/careers/||; s|}.*||')
  fs=""; ls_=""
  for x in $slugs; do fs="$fs $d/careers/$x.tex $d/people/$x.tex"; ls_="$ls_ sources/ledger/$x.md"; done
  if [ -z "$slugs" ]; then echo "book$h: no career in the group files yet"; else
    python3 tools/check_prose.py $fs || rc=1
    own=$(python3 tools/check_ledger.py $fs | grep -v '^check_ledger'); mine=""; others=0
    while IFS= read -r l; do
      [ -z "$l" ] && continue
      f=${l%%:*}
      if [[ " $fs $ls_ " == *" $f "* || "$f" == sources/ledger/study-$h-* ]]; then mine=1; echo "$l"; else others=$((others+1)); fi
    done <<< "$own"
    if [ -n "$mine" ]; then echo "check_ledger: problems in your files"; rc=1; else echo "check_ledger: OK (own files; $others line(s) in other writers' files)"; fi
    for x in $slugs; do
      python3 tools/pay_table.py "$x" > /dev/null || { echo "pay table $x: FAIL"; rc=1; }
      if [ ! -f "$d/people/$x.tex" ] || ! grep -q "input{$d/people/$x}" "$d/careers/$x.tex"; then
        echo "people $x: MISSING"; rc=1; fi
    done
    q=$(grep -l '^[^%]*"' $fs 2>/dev/null); if [ -n "$q" ]; then echo "straight quotes in: $q"; rc=1; fi
    echo "book$h: $(echo $slugs | wc -w) careers"
  fi
  [ "${2:-}" = "--log" ] && log_check build/book$h/one_career_book_${n}_${BASH_REMATCH[2]:-${h: -1}}.log
elif [[ "$s" =~ ^book([0-9]+)$ ]]; then
  n=${BASH_REMATCH[1]}
  d=parts/book$n
  python3 tools/check_prose.py $d || rc=1
  python3 tools/check_ledger.py $d || rc=1
  for f in $d/careers/*.tex; do
    [ -e "$f" ] || continue
    slug=$(basename "$f" .tex)
    python3 tools/pay_table.py "$slug" > /dev/null || { echo "pay table $slug: FAIL"; rc=1; }
    if [ ! -f "$d/people/$slug.tex" ] || ! grep -q "input{$d/people/$slug}" "$f"; then
      echo "people $slug: MISSING ($d/people/$slug.tex, \\input in the profile)"; rc=1
    fi
  done
  q=$(grep -l '^[^%]*"' $d/*.tex $d/*/*.tex 2>/dev/null)
  if [ -n "$q" ]; then echo "straight quotes in: $q"; rc=1; fi
  stubs=$(python3 tools/ai_stubs.py --list 2>/dev/null | grep "images/book$n/" || true)
  [ -n "$stubs" ] && echo "warning: AI stubs still in place: $(echo $stubs | wc -w)"
  echo "book$n: $(ls $d/studies/*.tex 2>/dev/null | wc -l) study chapters, $(ls $d/careers/*.tex 2>/dev/null | wc -l) careers"
  if [ "${2:-}" = "--log" ]; then
    L=$(ls build/book$n/one_career_book_${n}_*.log 2>/dev/null | head -1)
    log_check "${L:-build/book$n/one_career_book_${n}_.log}"
  fi
else
  f=$(ls parts/samples/profiles/$s.tex parts/book*/careers/$s.tex 2>/dev/null | head -1)
  python3 tools/check_prose.py $f || rc=1
  python3 tools/check_ledger.py $f || rc=1
  python3 tools/pay_table.py "$s" || rc=1
  [ "${2:-}" = "--log" ] && log_check build/$s/one_career_book_sample_$s.log
fi
exit $rc

# per-career checks after layout: chk.sh <slug>
cd /home/bvirrion/repositories/one-course/one-career-book
python3 tools/robots_ok.py --ledger sources/ledger/$1.md 2>&1 | grep -vE "OPEN" | head
python3 tools/number_check.py 11 2>&1 | grep -A3 "^$1" | head -30; python3 tools/pay_check.py 11 2>&1 | grep -A3 "$1" | head
python3 tools/colour_check.py 11 $1 | head -14 | cut -c1-260

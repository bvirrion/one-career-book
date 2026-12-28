cd /home/bvirrion/repositories/one-course/one-career-book
tools/build_half.sh 10a $1 2>&1 | tail -1; python3 tools/profile_size.py 10 | grep -E " $1( |$)"; python3 tools/colour_check.py 10 $1; python3 tools/check_ledger.py 2>&1 | grep -E "$1"

#!/bin/bash
# rd.sh name [min len] [max lines] [max width] [start regex]: text of a fetched page without its menu lines
cd "$(dirname "$0")/../dl"
awk -v m="${2:-45}" -v s="${5:-.}" 'BEGIN{f=0} $0~s{f=1} f&&length($0)>=m' "$1.txt" | sed -E 's/ {2,}/ /g' | awk '!s[$0]++' | head -${3:-40} | cut -c1-${4:-300}

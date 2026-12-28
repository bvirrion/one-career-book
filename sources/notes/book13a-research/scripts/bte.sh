S=/tmp/claude-1000/s/970553487341/scratchpad/book13a/dl/bte
for y in 2026 2025; do for n in $(seq 47 -1 1); do f=$S/${y}_$n; [ -s $f.txt ] && continue
curl -sS -m 240 -A "book-research-reader/1.0" -o $f.pdf https://bte.dgcp.mtsss.gov.pt/completos/$y/bte${n}_$y.pdf && timeout 200 pdftotext -layout $f.pdf $f.txt; [ -f $f.pdf ] && unlink $f.pdf; sleep 1; done; done; echo done

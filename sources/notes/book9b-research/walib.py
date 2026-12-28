"""Writes sources/ledger/study-9b-wa.md (prefix finwa) from downloaded class specifications of the State of Washington.
python3 -I walib.py <folder with wa<N>.txt and wags.txt>"""
import re, sys, os
D = sys.argv[1]; L = '/home/bvirrion/repositories/one-course/one-career-book/sources/ledger/study-9b-wa.md'
IDS = '1576 1575 1382 1574 1494 1493 1377 1381 1376 1042 1040 1039 1593 1591 1589 1588 1587 1586 1585 1584 1580 1579 1578 1577 1558 1557 1556 1555 1554 1553 1604 1603 1602 1601 1615 1614 1613 1612 1545 1544 1543 4440 1548 1547 1546 4679 1571 1572 1570 1569 1552 1551 1550 947 946 945 944 943 1024 1023 1522 1521 1520 1519 1031 1030 1028 1026 180 179 178 177 1006 1005'.split()
sch = {}
for l in open(f'{D}/wags.txt'):
    m = re.match(r'\s*(\d+)\s+Annual\s+(.*)', l)
    if m: sch[m[1]] = [int(x) for x in m[2].split()[:13]]
src, rows = [], []
for n in IDS:
    f = f'{D}/wa{n}.txt'
    t = [l.strip() for l in open(f, encoding='utf8') if l.strip()]
    name = [l for l in t if 'Office of Financial' in l][0].split(' - Office')[0].strip().lower().replace('&', 'and')
    try: i = [k for k, l in enumerate(t) if l.startswith('Category:')][0]
    except IndexError: print('no', n); continue
    r = re.search(r'\d+', t[i+1])[0]; sec = {}; cur = None
    for l in t[i+2:]:
        m = re.match(r'(Class Series Concept|Definition|Distinguishing|Typical Work|Desirable|Legal|Class Spec)', l)
        if m: cur = m[1]; sec[cur] = []; 
        elif cur: sec[cur].append(l)
        if cur == 'Class Spec': break
    j = lambda k, c: re.sub(r'[|]', '/', ' '.join(sec.get(k, [])))[:c].rsplit(' ', 1)[0]
    s = re.sub(r'[^a-z0-9]+', '-', name).strip('-'); key = 'WA-' + n
    src.append(f'| {key} | State of Washington, Office of Financial Management, class specification, {name} | https://ofm.wa.gov/hr-policies/compensation-job-classes/job-classes-salaries/listing/specifications/{n}/ |')
    rows.append(f'| finwa:{s} | United States, State of Washington, {name}, pay range {r}, 1 July 2025, steps A and L, a year: {sch[r][0]:,} and {sch[r][11]:,}; education and experience wanted: {j("Desirable", 700) or "not stated"} | {sch[r][0]}; {sch[r][11]} | USD a year | {key}, WA-GS | 2026-12-23 |')
    rows.append(f'| finwa:{s}-work | United States, the same class, work: {(j("Definition", 500) + " " + j("Typical Work", 1500)).strip()} | list | text | {key} | 2026-12-23 |')
open(L, 'w').write('# Ledger --- state jobs in finance, State of Washington (prefix `finwa`), Book 9, half B, written 2026-12-23\n\nPay ranges and duties of the state\'s own classes; made by `sources/notes/book9b-research/walib.py`. Steps A to L are reached by yearly rises, step M six years after L.\n\n## Sources\n\n| key | source | URL |\n|---|---|---|\n| WA-GS | State of Washington, general service salary schedule, non-represented employees, from 1 July 2025 | https://ofm.wa.gov/wp-content/uploads/sites/default/files/public/shr/CompensationAndJobClasses/Salary%20Schedules/2025SalarSchedules/2025SalarySchedules/GS_NonRep_2025Jul1.pdf |\n' + '\n'.join(src) + '\n\n## Rows\n\n| id | quantity | value | unit | source | accessed |\n|---|---|---|---|---|---|\n' + '\n'.join(rows) + '\n')
print(len(rows))

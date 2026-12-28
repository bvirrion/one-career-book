"""Stint 3: French agreements cited from the federations (AFB, AMAFI) instead of juristique.org."""
import re
L=['study-9a-bank-pay','stockbroker','trader','institutional-salesperson','sales-trader']
for f in L:
    p=f'sources/ledger/{f}.md'; t=open(p,encoding='utf8').read(); o=t
    t=re.sub(r'^\| FP-FR-JUR \|.*$',lambda m:"| FP-FR-JUR | Association Française des Banques, ``Grille de salaires annuels minima de branche au 01/07/2026'' (IDCC 2120, annexes VI and VII) | https://afb.fr/app/uploads/2026/09/Grilles-minima-au-1er-juillet-2026_IDCC-2120-1.pdf |",t,flags=re.M)
    t=t.replace('minimum gross pay a year for 35 hours a week from 1 April 2026','minimum gross pay a year for 35 hours a week from 1 July 2026').replace('level D 23,387 / 23,768','level D 23,524 / 23,768').replace('| 23387--58739 |','| 23524--58739 |')
    sh=' (shared key)' if f!='stockbroker' else ''
    t=re.sub(r'^\| SB-FR-MIN \|.*$',lambda m:f"| SB-FR-MIN | AMAFI (federation of the financial markets firms), L'info sociale no. 5, June 2026, p. 2: minimum pay of the branch (IDCC 2931){sh} | https://www.amafi.fr/pdf-viewer?id=22658 |",t,flags=re.M)
    t=re.sub(r'minimum pay a month from 1 June 2026 from 1,868 \(grade I\.A\) to 4,389 \(III\.C\); a year: grade I\.A 22,248 \(as printed\)','minimum pay a month from 1 January 2026 from 1,854 (grade I.A) to 4,389 (III.C); a year: grade I.A 22,248',t).replace('| 1868; 4389;','| 1854; 4389;')
    if t!=o: open(p,'w',encoding='utf8').write(t); print(f)

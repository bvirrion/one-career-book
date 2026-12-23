from patch import *
p=P("production-line-operator","plineop")
p.c=p.c.rstrip()+'\nR+=["fr-plp-week | France, bac pro Pilote de ligne de production: 33.5 to 34.5 hours of lessons a week, about half of them general subjects; 22 weeks in firms (6, 8 and 8); open also after a CAP; next a BTS, then team leading or training others | 22 | weeks | FR-CIDJ-PLP"]\n'
open(p.cp,'w').write(p.c)
p=P("packaging-technician","packtec")
p.r("lycée Louis Delage (Cognac); Maya Campus Isère (Nivolas-Vermelle), for apprentices","lycées with the diploma of line pilot, such as Renaudeau (Cholet); apprentice centres")
p.r("% ledger: plineop:fr-delage, plineop:fr-maya, elec:fr-affelnet","% ledger: plineop:fr-renau, plineop:fr-plp-week, elec:fr-affelnet")
p.par("France: school or contract",r"""\paragraph{France: half a school week, half a workshop.} The three-year diploma of line pilot has some 34 hours of lessons a week, about half of them general subjects. The pupils add 22 weeks in firms: six in the first
year, then eight and eight. The course is also open after a \loc{CAP}. % ledger: plineop:fr-plp-week""")
open(p.tp,'w').write(p.t)

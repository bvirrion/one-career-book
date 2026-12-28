"""INSEE age codes read as ages (code 27 = ages 23 to 26): ledger rows, pay files, printed ages, boxes of half 13B. RUN ONCE 2026-12-24."""
import re,sys
sys.path.insert(0,'sources/notes/book13b-research/fix'); from h import ed
L={
'camera-operator':[('by age: 23 years 20,000--21,999; 27 years 28,000--29,999; 31, 35 and 39 years 30,000--34,999; 43 and 47 years 35,000--39,999','by age: 19 to 22 years 20,000--21,999; 23 to 26 years 28,000--29,999; 27 to 38 years 30,000--34,999; 39 to 46 years 35,000--39,999')],
'cinematographer':[('27, 31 and 35 years 40,000--49,999; from 39 years 50,000 and more','23 to 34 years 40,000--49,999; from 35 years 50,000 and more')],
'film-director':[('27, 31 and 35 years 40,000--49,999; from 39 years 50,000 and more','23 to 34 years 40,000--49,999; from 35 years 50,000 and more')],
'documentary-maker':[('27, 31 and 35 years 40,000--49,999; from 39 years 50,000 and more','23 to 34 years 40,000--49,999; from 35 years 50,000 and more')],
'film-and-video-editor':[('27 years 28,000--29,999; 31, 35 and 39 years 30,000--34,999','23 to 26 years 28,000--29,999; 27 to 38 years 30,000--34,999')],
'film-and-tv-producer':[('31 years 40,000--49,999; 35 years 50,000 and more; 39 years 40,000--49,999; 43 years and more 50,000 and more','27 to 30 years 40,000--49,999; 31 to 34 years 50,000 and more; 35 to 38 years 40,000--49,999; from 39 years 50,000 and more (31 to 39 sample jobs in each of these bands)'),
 ('entry and 2--3 years the band of the ages 31 to 34, 40,000--49,999; the next band is open, 50,000 and more: 5 years 45,000 x 53.39 / 47.19 = 50,900 and 10 years 45,000 x 69.97 / 47.19 = 66,700, the rises of producers in the Dutch agreement (artbpay:nl-omr) | 40000-49999; 50900; 66700','first post as producer assumed at 27: entry and 2--3 years the band of the ages 27 to 30, 40,000--49,999; 5 years, age 32, the band is open, 50,000 and more: 45,000 x 53.39 / 47.19 = 50,900, the rise of producers in the Dutch agreement (artbpay:nl-omr); 10 years, age 37, the band of 35 to 38 is again 40,000--49,999 between two open ones, so the amount of five years is kept | 40000-49999; 50900')],
'screenwriter':[('27 years 35,000--39,999; 31 and 35 years 40,000--49,999; from 39 years 50,000 and more','23 to 26 years 35,000--39,999; 27 to 34 years 40,000--49,999; from 35 years 50,000 and more'),
 ('counted from 27, the youngest published age: entry and 2--3 years 35,000--39,999; 5 and 10 years the bands at 31 and 35, 40,000--49,999','first post assumed at 24: entry and 2--3 years the band of the ages 23 to 26, the youngest published, 35,000--39,999; 5 years, age 29, the band of 27 to 30, and 10 years, age 34, that of 31 to 34, both 40,000--49,999')],
'production-designer':[('27 years 30,000--34,999, 31 years 35,000--39,999','23 to 26 years 30,000--34,999, 27 to 30 years 35,000--39,999'),('35 years 40,000--49,999, from 39 years 50,000 and more','31 to 34 years 40,000--49,999, from 35 years 50,000 and more')],
'sound-designer':[('27 years 28,000--29,999, 31 years 30,000--34,999','23 to 26 years 28,000--29,999, 27 to 30 years 30,000--34,999'),('31 and 35 years 40,000--49,999','27 to 34 years 40,000--49,999')],
'talent-agent':[('23 years 26,000--27,999; 27 and 31 years 40,000--49,999; 35 years 50,000 and more','19 to 22 years 26,000--27,999; 23 to 30 years 40,000--49,999; 31 to 34 years 50,000 and more')],
'drone-camera-operator':[('27 years 28,000--29,999; 31, 35 and 39 years 30,000--34,999; 43 years 35,000--39,999','23 to 26 years 28,000--29,999; 27 to 38 years 30,000--34,999; 39 to 42 years 35,000--39,999')],
'lighting-technician':[('27 years 28,000--29,999; 31 and 35 years 30,000--34,999; technical assistants (465B), 43 years 35,000--39,999','23 to 26 years 28,000--29,999; 27 to 34 years 30,000--34,999; technical assistants (465B), 39 to 42 years 35,000--39,999')],
'sound-engineer':[('27 years 28,000--29,999; 31 and 35 years 30,000--34,999; 43 years 35,000--39,999','23 to 26 years 28,000--29,999; 27 to 34 years 30,000--34,999; 39 to 42 years 35,000--39,999')]}
L['radio-and-tv-presenter']=L['screenwriter']
for s,ps in L.items():
    f=f'sources/ledger/{s}.md'; t=open(f).read()
    for o,n in ps:
        if t.count(o)!=1: print('!!',s,t.count(o),o[:50])
        t=t.replace(o,n)
    open(f,'w').write(t)
for s in('screenwriter','radio-and-tv-presenter'):
    f=f'data/pay/{s}.csv'; t=open(f).read(); L0=t.split('\n')
    for i,l in enumerate(L0):
        if l.startswith('fr,'):
            a={'0':'23 to 26, first post assumed at 24','2-3':'23 to 26, first post assumed at 24','5':'27 to 30','10':'31 to 34'}[l.split(',')[1]]
            L0[i]=re.sub(r'band of journalists and editors at age \d+',f'"band of journalists and editors, ages {a}"',l)
    open(f,'w').write('\n'.join(L0))
f='data/pay/film-and-tv-producer.csv'; t=open(f).read()
t=t.replace('counted from 31, the youngest published age; the highest band is open: 50,000 and more.','first post assumed at 27, the youngest published age; the highest band is open: 50,000 and more.').replace('band of the 31-year-olds','band of the ages 27 to 30')
t=t.replace('fr,5,50900,50900,year,,2023,E,base,filmpro:fr-est filmpro:fr-bts,,"open band, 50,000 and more; placed by the Dutch rise"','fr,5,50900,50900,year,,2023,E,base,filmpro:fr-est filmpro:fr-bts,,"ages 31 to 34, open band, 50,000 and more; placed by the Dutch rise"')
t=t.replace('fr,10,66700,66700,year,,2023,E,base,filmpro:fr-est filmpro:fr-bts,,"open band, 50,000 and more; placed by the Dutch rise"','fr,10,50900,50900,year,,2023,E,base,filmpro:fr-est filmpro:fr-bts,,"ages 35 to 38, 40,000 to 49,999 between two open bands; amount of five years kept"')
open(f,'w').write(t)
ed('camera-operator',('a year at 23 to \\eur{35000}--\\eur{39999} at 43.','a year at 19 to 22 to \\eur{35000}--\\eur{39999} at 39 to 46.'))
ed('film-and-video-editor',('\\eur{28000} to \\eur{29999} a year at 27\nand \\eur{30000} to \\eur{34999} between 31 and 39.','\\eur{28000} to \\eur{29999} a year at the ages of\n23 to 26 and \\eur{30000} to \\eur{34999} between 27 and 38.'))
ed('film-director',('a year between 27\nand 35 and more than \\eur{50000} from 39.','a year between 23\nand 34 and more than \\eur{50000} from 35.'))
ed('film-and-tv-producer',('a year at the age of 31 and more than \\eur{50000} from 43.','a year at the ages of 27 to 30 and more than \\eur{50000} from 39.'))
ed('screenwriter',('\\eur{39999} at 27 and more than \\eur{50000} from 39.','\\eur{39999} at 23 to 26 and more than \\eur{50000} from 35.'))
ed('radio-and-tv-presenter',('\\eur{39999} a year at 27 and \\eur{40000} to\n\\eur{49999} between 31 and 35.','\\eur{39999} a year at 23 to 26 and \\eur{40000} to\n\\eur{49999} between 27 and 34.'))
ed('production-designer',('at the age of 27, in 2023.','at the ages of 23 to 26, in 2023.'))
ed('drone-camera-operator',('a year at the age of 27.','a year at the ages of 23 to 26.'))
ed('lighting-technician',('workers of the shows at the age of 27 is','workers of the shows at the ages of 23 to 26 is'))
f='sources/notes/book13b-research/fix/boxfix.py'; t=open(f).read()
for o,n in [("official pay of journalists and editors by age, counted from 27. The Netherlands takes","official pay of journalists and editors by age, with a first post assumed at 24. The Netherlands takes"),
 ("official pay of journalists and editors by age, counted from 27. '","official pay of journalists and editors by age, with a first post assumed at 24. '"),
 ("by age, counted from 31; from 35 the band is open, \\\\eur{50000} or more, and this book sets the last two cells just above it with the Dutch rise.","by age, with a first post as producer assumed at 27; from 31 the band is mostly open, \\\\eur{50000} or more, and this book sets the last two cells just above it.")]:
    if t.count(o)!=1: print('!! box',t.count(o),o[:60])
    t=t.replace(o,n)
open(f,'w').write(t)

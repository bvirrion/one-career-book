import csv
R='/home/bvirrion/repositories/one-course/one-career-book/'; P=R+'sources/ledger/study-10b-pay.md'; D='2026-12-23'
s=open(P,encoding='utf8').read().rstrip('\n').split('\n')
ES={r['cno11_major_group'][0]+r['age'][:5]:r['eur_gross_annual_mean'] for r in csv.DictReader(open(R+'data/derived/es_ine_ees2022_age.csv'))}
def es(g): return '; '.join(ES[g+a] for a in('De 25','De 35','De 45'))
UK={(r['age'],r['soc2020']):r['median'] for r in csv.DictReader(open(R+'data/derived/uk_ashe2025r_t20.csv'))}
def uk(k): return '; '.join(UK[a,k] for a in('22-29','30-39','40-49'))
rows=[
('es-prof-age','Spain 2022, professionals with a degree (CNO-11 major group 2), mean gross pay a year: ages 25 to 34; 35 to 44; 45 to 54',es('2'),'EUR a year','INE-EES-AGE'),
('es-tec-age','Spain 2022, technicians and support professionals (CNO-11 major group 3), mean gross pay a year: ages 25 to 34; 35 to 44; 45 to 54',es('3'),'EUR a year','INE-EES-AGE'),
('es-adm-age','Spain 2022, office and accounts staff (CNO-11 major group 4), mean gross pay a year: ages 25 to 34; 35 to 44; 45 to 54',es('4'),'EUR a year','INE-EES-AGE'),
('es-age-place','Method for the Spanish pay by age, work begun at about 23 to 25: entry, 2--3 and 5 years = ages 25 to 34; 10 years = ages 35 to 44','rule','text','INE-EES-AGE'),
('uk-age-24','United Kingdom 2025, business, media and public service professionals (SOC 24), full-time, median gross pay a year: ages 22 to 29; 30 to 39; 40 to 49',uk('24'),'GBP a year','ONS-ASHE-T20'),
('uk-age-35','United Kingdom 2025, business and public service associate professionals (SOC 35), full-time, median gross pay a year: ages 22 to 29; 30 to 39; 40 to 49',uk('35'),'GBP a year','ONS-ASHE-T20'),
('uk-age-11','United Kingdom 2025, corporate managers and directors (SOC 11), full-time, median gross pay a year: ages 22 to 29; 30 to 39; 40 to 49',uk('11'),'GBP a year','ONS-ASHE-T20'),
('uk-age-place','Method for the British pay by age, work begun at about 22: entry, 2--3 and 5 years = ages 22 to 29; 10 years = ages 30 to 39','rule','text','ONS-ASHE-T20'),
('nl-gem-7','Netherlands, municipalities, collective agreement 2025--2027, 1 July 2026, 36 hours a week, scale 7: after 0; 2; 5; 10; 11 steps, one step a year','2875; 3091; 3416; 3957; 4065','EUR a month','NL-GEM26'),
('nl-gem-8','Netherlands, the same, scale 8','3246; 3484; 3841; 4437; 4556','EUR a month','NL-GEM26'),
('nl-gem-9','Netherlands, the same, scale 9','3568; 3846; 4262; 4957; 5096','EUR a month','NL-GEM26'),
('nl-gem-10','Netherlands, the same, scale 10','3824; 4151; 4643; 5460; 5624','EUR a month','NL-GEM26'),
('nl-gem-11','Netherlands, the same, scale 11','4520; 4869; 5391; 6251; 6422','EUR a month','NL-GEM26'),
('nl-gem-12','Netherlands, the same, scale 12','5369; 5715; 6228; 7082; 7253','EUR a month','NL-GEM26'),
('nl-gem-13','Netherlands, the same, scale 13','5958; 6300; 6812; 7666; 7837','EUR a month','NL-GEM26')]
src=['| ONS-ASHE-T20 | ONS, ASHE 2025 (revised), Table 20: pay by age and occupation, via data/derived/uk_ashe2025r_t20.csv | data/derived/PAY_DATA.md |',
'| NL-GEM26 | Salary scales of Dutch municipalities 2026, collective agreement Gemeenten 2025-2027, article 3.3, as printed by Ambtenarensalaris.nl (16 November 2026) | https://ambtenarensalaris.nl/salarisschalen-gemeente/ |']
i=next(k for k,l in enumerate(s) if l.startswith('| PT-APAT26')); s[i:i]=src
s+=[f'| bizbpay:{a} | {b} | {c} | {d} | {e} | {D} |' for a,b,c,d,e in rows]; open(P,'w',encoding='utf8').write('\n'.join(s)+'\n')
p=R+'sources/notes/book10b-research/scripts/mk.py'; m=open(p,encoding='utf8').read()
new='''def esage(g,note):
    """g: prof, tec, adm (INE pay by age of a major group)"""
    v=[int(round(float(x))) for x in _row(f'es-{g}-age')]
    return dict(h=('year','',2022,'base',f'b:es-{g}-age b:es-age-place',note,'INE-EES-AGE'),c=[(v[0],v[0],'O')]*3+[(v[1],v[1],'O')])
def ukage(k,note):
    v=[int(round(float(x))) for x in _row(f'uk-age-{k}')]
    return dict(h=('year','',2025,'base',f'b:uk-age-{k} b:uk-age-place',note,'ONS-ASHE-T20'),c=[(v[0],v[0],'O')]*3+[(v[1],v[1],'O')])
def gem(k,note,own=''):
    v=[int(x) for x in _row(f'nl-gem-{k}')]
    return dict(h=('month',12,2026,'base',f'b:nl-gem-{k} '+own,note,'NL-GEM26'),c=[(x,x,'S') for x in v[:4]])
if __name__=='__main__':'''
m=m.replace("if __name__=='__main__':",new,1).replace("afc=afc,inse=inse)","afc=afc,inse=inse,esage=esage,ukage=ukage,gem=gem)"); open(p,'w',encoding='utf8').write(m)

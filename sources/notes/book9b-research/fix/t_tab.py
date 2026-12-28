from ed import *
E='Erasmus University Rotterdam, economics and business economics & 700 places (2026)','bizbrt:nl-eur'
LE='Universidade de Lisboa, economics & 132 places, last mark 164.8 of 200 (2026)','bizbrt:pt-ul-econ'
LM='Universidade de Lisboa, management & 137 places, last mark 168.6 of 200 (2026)','bizbrt:pt-ul-gest'
KSU='King Saud University & 30~\\% school marks, 70~\\% tests','scideg:sa-ksu'
def nd(i): return ('\\nodata{} & --',i)
R1=lambda s,c,l: row(s,1,c,l)
R1('investment-operations-analyst','Netherlands',E); R1('investment-operations-analyst','India',nd('scideg:in-12')); R1('investment-operations-analyst','United States',nd('scideg:us-wisc'))
for s in ('product-controller','regulatory-reporting-analyst','financial-analyst','financial-planning-and-analysis-analyst'): R1(s,'Netherlands',E)
for s in ('settlements-analyst','regulatory-reporting-analyst','external-auditor','tax-adviser','financial-planning-and-analysis-analyst','cost-accountant'): R1(s,'Portugal',LM if s in('external-auditor','tax-adviser','cost-accountant') else LE)
for s in ('product-controller','settlements-analyst','regulatory-reporting-analyst','financial-controller','chief-financial-officer'): R1(s,'Saudi Arabia',KSU)
R1('settlements-analyst','United States',nd('scideg:us-wisc'))
R1('settlements-analyst','India',('Common selection of the public banks, customer service & 11,403 posts (2026)','finapay:in-csa'))
R1('accounting-technician','Netherlands',('Training centres, business administration and control, level 4 & 73~\\% of students passed','bizart:nl-km-bac'))
R1('bookkeeper','Netherlands',('Training centres, business administration and control, level 4 & 73~\\% of students passed','bizart:nl-km-bac'))
R1('it-auditor','France',('\\loc{DSCG}, national examination & 35.76~\\% passed (2025)','finbsch:fr-dscg'))
R1('it-auditor','Indonesia',('Universitas Indonesia, \\loc{Akuntansi} & 91 admitted of 2,683 in the national test','finbsch:id-ui'))
R1('it-auditor','United Kingdom',('Examination for the title CISA & open to all; title after 5 years of work','itaud:cisa'))
R1('tax-adviser','Netherlands',nd('taxadv:nl-burj'))
R1('tax-adviser','Spain',('Universidad Carlos III, finance and accounting & last mark 11.043 of 14 (2025)','finbsch:es-mad'))
R1('tax-adviser','Brazil',('UFSC Florianópolis, accounting, evening & 139 applicants for 63 places (2026)','finbsch:br-ufsc'))
R1('tax-adviser','Indonesia',('Universitas Indonesia, tax administration & 50 admitted of 1,416 in the national test (2026)','lawbsch:id-pub'))
R1('claims-handler','Brazil',nd('finbpay:br-cg-analista-de-sinistros')); R1('loss-adjuster','Brazil',nd('finbpay:br-cg-inspetor-de-sinistros'))
R1('mortgage-underwriter','United States',nd('finons:loan-edu'))
R1('fraud-investigator','Indonesia',nd('dev:id-s1')); R1('fraud-investigator','Brazil',nd('frauinv:br-vagas')); R1('fraud-investigator','Portugal',nd('dev:pt-lic'))
R1('accounts-payable-clerk','United States',('Training at work & --','finonet:book-edu'))
# routes
R0=lambda s,c,l: row(s,0,c,l)
for s,x in (('claims-handler','secondary school, or a bachelor & none, or 4 years & \\loc{ensino médio}'),('loss-adjuster','secondary school or a bachelor, then practice & none, or 4 years & \\loc{ensino médio}')):
    R0(s,'Brazil',(x,{'claims-handler':'finbpay:br-cg-analista-de-sinistros','loss-adjuster':'finbpay:br-cg-inspetor-de-sinistros'}[s]+', scideg:br-enem, scideg:br-bio'))
R0('insurance-underwriter','Brazil',('bachelor, often in actuarial science & 4 years & \\loc{ensino médio} and Enem','insuund:br-vagas, scideg:br-enem, scideg:br-bio'))
R0('claims-handler','Spain',('higher vocational training or a degree & 4 years for the degree & upper secondary school','finins:es-segjob, claihan:es-sen, scideg:es-ba'))
R0('pension-administrator','United Kingdom',('apprenticeship, level 3, or training on the job & none fixed & five passes at 16, or fewer','pensadm:uk-in, pensadm:uk-oxf'))
R0('accounting-technician','Brazil',('technical course (\\loc{curso técnico em contabilidade}) at upper secondary level & \\nodata{} & \\loc{ensino médio}, finished or under way','accotec:br-ufscar'))
# titles, 43 and 44
D='2026-12-24'
def ns(s,key,txt,url):
    p=lp(s); L=open(p,encoding='utf8').read().split('\n')
    if not any(l.startswith(f'| {key} |') for l in L):
        a=[i for i,l in enumerate(L) if l.startswith('## Rows')][0]
        while not L[a-1].startswith('|'): a-=1
        L.insert(a,f'| {key} | {txt} | {url} |'); open(p,'w',encoding='utf8').write('\n'.join(L))
c='chartered-accountant'
ns(c,'ID-PMK216','Indonesia, Minister of Finance, rule 216/PMK.01/2017 on registered accountants, article 2 (register of accountants)','https://jdih.kemenkeu.go.id/dok/216-pmk-01-2017/view')
ns(c,'SA-WAFEQ','Wafeq, guide to the examination of SOCPA, the Saudi organisation of accountants','https://www.wafeq.com/en/learn-accounting/accounting-certifications/a-practical-guide-to-the-socpa-certification')
ns(c,'US-TX-CPA','Texas State Board of Public Accountancy, questions on the two pathways to the CPA certificate','https://www.tsbpa.texas.gov/news/cpa-certification-frequent/')
led(c,'characc:id-reg','Indonesia, state register of accountants (Akuntan Beregister): a pass in the certification examination of a recognised professional association, membership of the association, at least three years of practice in accounting',3,'years','ID-PMK216')
led(c,'characc:sa-socpa','Saudi Arabia, examination of SOCPA, the national organisation of accountants: open to holders of a bachelor in accounting, or in administration with at least 15 hours of accounting',15,'hours','SA-WAFEQ')
led(c,'characc:us-tx','United States, Texas, certificate of certified public accountant: (A) bachelor or graduate degree, 150 semester hours and one year of work experience; (B) from 1 August 2026, bachelor, 120 semester hours and two years of work experience under a CPA','150; 1; 120; 2','semester hours; years','US-TX-CPA')
e='external-auditor'
ns(e,'ID-PMK154','Indonesia, Minister of Finance, rule 154/PMK.01/2017 on public accountants, article 3 (licence)','https://jdih.kemenkeu.go.id/download/37a6da74-d121-49f3-89fb-21d8a4713f19/154~PMK.01~2017Per.pdf')
led(e,'exteaud:id-ap','Indonesia, licence of public accountant (Akuntan Publik) from the Minister of Finance: a pass in the professional examination for public accountants and at least 1,000 hours of audit work within seven years, 500 of them leading or supervising',"1000; 7; 500",'hours; years','ID-PMK154')
R0(c,'France',('\\loc{expert-comptable}: state diplomas DCG, DSCG and DEC, register of the \\loc{Ordre} & 8 years, 3 of them in training & \\loc{Parcoursup} for the first diploma','characc:fr-cidjroute, finbsch:fr-dcg-enc, characc:fr-reg'))
R0(c,'Netherlands',('\\loc{registeraccountant} (RA): bachelor, master, postmaster; \\loc{accountant-administratieconsulent} (AA): applied bachelor and course & 6 to 9 years, by route & \\loc{vwo} or \\loc{havo} diploma','characc:nl-nba, scideg:nl-ba'))
R0(c,'Spain',('degree in business or accounting; \\loc{auditor de cuentas}: state examination and register & 4 years; more for auditors & \\loc{Bachillerato} and entrance exam','scideg:es-ba, finbsch:es-roac'))
R0(c,'Portugal',('\\loc{contabilista certificado}: degree, 700 hours of training, examination of the \\loc{Ordem} & 3 years and the training & national access contest','dev:pt-lic, characc:pt-occ'))
R0(c,'Brazil',('\\loc{contador}: \\loc{bacharelado} in accounting, registration with the regional council & 4 years & \\loc{Enem} or \\loc{vestibular}','bookke:br-crc, scideg:br-enem, scideg:br-bio'))
R0(c,'Indonesia',('\\loc{Akuntan Beregister}: bachelor (\\loc{S1}), examination of an association of accountants, state register & 4 years, then 3 of practice & school record, national test or own test','characc:id-reg, dev:id-s1, finbsch:id-ugm'))
R0(c,'Saudi Arabia',('bachelor in accounting, then the examination of SOCPA, the national body of accountants & 3 to 4 years, then the examination & school marks and two national tests','characc:sa-socpa, dev:sa-bach, scideg:sa-ksu'))
R0(c,'United States',('certified public accountant (CPA): degree, examination, practice, state licence & 4 to 5 years, then 1 to 2 of practice & own selection by each university','characc:us-ooh, characc:us-tx, scideg:us-wisc'))
R0(e,'France',('\\loc{commissaire aux comptes}: accounting diplomas or a master; then the list of the \\loc{Haute Autorité} & 8 years to the last diploma & \\loc{Parcoursup} for the first','exteaud:fr-bpi, characc:fr-cidjroute, finbsch:fr-dcg-enc'))
R0(e,'Netherlands',('\\loc{registeraccountant} (RA): bachelor, master, postmaster, practical training of 3 years & 7 years and more & \\loc{vwo} diploma','characc:nl-nba, scideg:nl-ba'))
R0(e,'Spain',('\\loc{auditor de cuentas}: degree, recognised course, practical training, state examination & 4 years and the training & \\loc{Bachillerato} and entrance exam','finbsch:es-roac, scideg:es-ba'))
R0(e,'Brazil',('\\loc{contador}: \\loc{bacharelado} in accounting, registration with the regional council & 4 years & \\loc{Enem} or \\loc{vestibular}','bookke:br-crc, scideg:br-enem, scideg:br-bio'))
R0(e,'Indonesia',('\\loc{Akuntan Publik}: bachelor (\\loc{S1}), professional examination, 1,000 hours of audit, licence of the minister & 4 years, then practice & school record, national test or own test','exteaud:id-ap, dev:id-s1, finbsch:id-ugm'))
R0(e,'Saudi Arabia',('bachelor in accounting, then the examination of SOCPA, the national body of accountants & 3 to 4 years, then the examination & school marks and two national tests','characc:sa-socpa, dev:sa-bach, scideg:sa-ksu'))
R0(e,'United States',('bachelor in accounting; certified public accountant (CPA) to sign & 4 to 5 years & own selection by each university','characc:us-ooh, characc:us-tx, scideg:us-wisc'))

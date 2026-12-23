import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="tailor-and-dressmaker"; prefix="tailor"; title="Tailor and dressmaker"
intro="""Pay: agreements in four countries, public scales in India and Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("635A","Tailleurs et couturières qualifiés, ouvriers qualifiés du travail des étoffes (sauf fabrication de vêtements), ouvriers qualifiés de type artisanal du travail du cuir")
nl=nl_mitt(4,4,"indpay:nl-mitt indpay:nl-mitt-sew indpay:nl-mitt-hours","Fashion, interior, carpet and textile agreement, April 2026, group 4 (sample sewer, pattern maker), a step a year; 38 hours a week; 8\\,\\% holiday allowance on top.","group 4")
es=es_tex(((1140.65,1140.65),(1196.39,1250.62),(1250.62,1283.21),(1283.21,1283.21)),0.03,"indpay:es-tex-conf indpay:es-tex-rule minw:es-smi tailor:es-place","National textile agreement, clothing industry, 2026: second craftsman, then first and specialised, with the agreement's bonuses; 14 payments.",("second craftsman","first craftsman, second specialised","specialised craftsman","first specialised craftsman"))
pt=pt_ave("tailor:pt-place","Trade and services agreement of the Aveiro district, 2026: tailor and sewer of the third, second and first class, from the smallest firms to the large ones; the years are assumed; 14 payments.")
_b="indpay:br-ce-vest elec:br-13"
br=[(1720.00,2560.00,"month",13,2026,"A",_b,"Clothing convention of Fortaleza, June 2026: from the floor of a seamstress to that of a tailor; 13 payments.",""),(2560.00,2560.00,"month",13,2026,"A",_b,"","floor of a tailor")]
for p,k,t in (("5",1.03,"one grade"),("10",1.0609,"two grades")):
    v=round(2560*k,2)
    R.append(f"br-est-{p} | Estimate, Brazil, {p} years: the floor of a tailor (indpay:br-ce-vest) times {t} of 3 % (indpay:br-imb-step): 2,560.00 x {k} | {v:.2f} | BRL a month | IP-BR-SINR")
    br.append((v,v,"month",13,2026,"E",f"tailor:br-est-{p} {_b} indpay:br-imb-step","",f"the floor of a tailor raised by {t} of 3\\,\\%"))
globals()["in"]=in_matrix(1,"tailor:in-aiims","Tailor of a central government hospital, pay level 1, a cell a year, dearness allowance of 63\\,\\% added; private shops are not covered.")
id=id_sector("tailor",R,2500000,5729876,"indpay:id-jt-dist","minw:id-ump","From the 2026 minimum wage of Sukoharjo, Central Java, to that of Jakarta.")
sa=sa_w("b","craftsmen, tailors among them")
us=("51-6052","Tailors, Dressmakers, and Custom Sewers",29920,35230,41640,50200,63670)
_u="tailor:uk-ashe"
R+=["uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5413 Tailors and dressmakers, full-time employee jobs: median gross annual pay 25,120, mean 28,007; no other percentile is published | 25120 | GBP a year | ONS-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, 0 and 2--3 years: no lower percentile is published, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: the median of full-time pay (tailor:uk-ashe) | 25120 | GBP a year | ONS-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: from the median of full-time pay (tailor:uk-ashe) to the pay of an experienced tailor in the careers service's profile (tailor:uk-ncs) | 25120--40000 | GBP a year | UK-NCS-TA"]
uk=[(24780,24780,"year","",2026,"E","tailor:uk-est-0 indpay:uk-floor","","the legal minimum for a full-time year"),(24780,24780,"year","",2026,"E","tailor:uk-est-0 indpay:uk-floor","","the legal minimum for a full-time year"),
(25120,25120,"year","",2025,"E","tailor:uk-est-5 "+_u,"","the median"),(25120,40000,"year","",2025,"E","tailor:uk-est-10 tailor:uk-ncs "+_u,"","the median to the careers service's figure for an experienced tailor")]
def _uk(): pass
S=SS("IP-ID-JT","IP-BR-SINR","IP-ES-TEXB","IP-PT-AVE","IP-IN-7CPC","IP-IN-PIB-DA","UK-ASHE-T14")+[
("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
("US-ONET-TA","O*NET OnLine, Tailors, Dressmakers, and Custom Sewers 51-6052.00","https://www.onetonline.org/link/details/51-6052.00"),
("UK-NCS-TA","National Careers Service, job profile Tailor","https://nationalcareers.service.gov.uk/job-profiles/tailor"),
("UK-NCS-DM","National Careers Service, job profile Dressmaker","https://nationalcareers.service.gov.uk/job-profiles/dress-maker"),
("UK-ST0055","Skills England, apprenticeship standard ST0055 Bespoke cutter and tailor","https://skillsengland.education.gov.uk/apprenticeships/st0055-v1-2"),
("ES-RD1679","Real Decreto 1679/2011, título de Técnico Superior en Vestuario a medida y de espectáculos","https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-19598"),
("ES-EDU-VA","Educaweb, notas de corte, Vestuario a Medida y de Espectáculos, Andalucía, 2025","https://www.educaweb.com/notas-corte/ciclos-formativos-grado-superior/textil-confeccion-piel/tecnico-superior-vestuario-medida-espectaculos/andalucia/"),
("ES-EDU-VC","Educaweb, notas de corte, Vestuario a Medida y de Espectáculos, Cataluña, 2025","https://www.educaweb.com/notas-corte/ciclos-formativos-grado-superior/textil-confeccion-piel/tecnico-superior-vestuario-medida-espectaculos/cataluna/"),
("IN-AIIMS-CRE","All India Institute of Medical Sciences, Common Recruitment Examination CRE-2025, notice with the list of posts (12 January 2026)","https://aiimsrishikesh.edu.in/images/upload_documents/cre-3%20upl%20dt%2012th%20Jan%202026.pdf"),
]
R+=[
"es-place | Spain, clothing industry: second craftsman at entry, first or second specialised craftsman from two years, specialised from five, first specialised at ten, the years assumed by this book | 4 | posts | IP-ES-TEXB",
"pt-place | Portugal, tailor and sewer: third class at entry, second after two to three years, first from five, the years assumed by this book | 3 | classes | IP-PT-AVE",
"in-aiims | India, AIIMS (central government hospitals), Tailor Grade III, pay level 1: 10th standard pass and a certificate in tailoring from an ITI or other recognised institution; age 18 to 27; one post, in Bhopal | 1 | post | IN-AIIMS-CRE",
"us-tasks | United States, tailors and custom sewers: measure customers and record measurements; fit garments on customers to see the alterations needed; mark and pin alteration lines; remove stitches with rippers or razor blades; let out or take in seams; sew with needle and thread or machine | 6 | tasks | US-ONET-TA",
"us-jobs | United States, tailors, dressmakers and custom sewers, employees in 2025; openings a year 3,700; the number of jobs is projected to fall until 2035 | 33200 | jobs | US-ONET-TA",
"us-hands | United States, tailors who use their hands almost all the time | 95 | % | US-ONET-TA",
"us-exact | United States, tailors for whom exactness is extremely important | 66 | % | US-ONET-TA",
"us-press | United States, tailors under time pressure every day | 79 | % | US-ONET-TA",
"us-cust | United States, tailors for whom dealing with customers is extremely important | 50 | % | US-ONET-TA",
"us-sit | United States, tailors who sit more than half the time 54, almost all the time 24 | 54 / 24 | % | US-ONET-TA",
"us-week | United States, tailors whose usual week is more than 40 hours 43, 40 hours 37 | 43 / 37 | % | US-ONET-TA",
"us-auto | United States, tailors whose job is not automated at all | 58 | % | US-ONET-TA",
"us-noise | United States, tailors never exposed to disturbing noise | 60 | % | US-ONET-TA",
"us-entry | United States, tailors: usually a high-school diploma, though some posts ask for none; registered apprenticeships exist | 1 | rule | US-ONET-TA",
"uk-tasks | United Kingdom, tailor: speaks with customers about what they want; creates designs; makes or adapts patterns; cuts and assembles the pieces; checks quality at each stage; fits the garment and makes the last adjustments before pressing; repairs and alterations; workshop or factory | 7 | tasks | UK-NCS-TA",
"uk-ncs | United Kingdom, tailor, starter to experienced pay | 22000--40000 | GBP a year | UK-NCS-TA",
"uk-hours | United Kingdom, typical week: tailor 36 to 39 hours, evenings and weekends possible; dressmaker 30 to 37 | 30--39 | hours a week | UK-NCS-TA; UK-NCS-DM",
"uk-app | United Kingdom, tailor: garment maker level 3, pattern cutter level 3, bespoke tailor and cutter level 5 apprenticeships, around 2 years | 3--5 | level | UK-NCS-TA",
"uk-srba | United Kingdom, apprenticeship programme of the Savile Row Bespoke Association, two to six years, by application to a member house; competition for places is strong | 2--6 | years | UK-NCS-TA",
"uk-assist | United Kingdom, tailor: a person may start as assistant to a master tailor in a tailoring house | 1 | rule | UK-NCS-TA",
"uk-folio | United Kingdom, dressmaker: keeping a portfolio of designs and work is recommended, to show skills to employers and clients | 1 | rule | UK-NCS-DM",
"uk-next | United Kingdom, tailor: with experience supervises a workshop team, becomes head or master tailor, trains tailors, sets up a business or works freelance | 4 | posts | UK-NCS-TA",
"uk-dress | United Kingdom, dressmaker: advises on fabrics and styles, quotes costs and time, takes measurements, cuts, tacks for fittings, sews, alters; workshop or home; may specialise in wedding dresses, dance costumes or children's clothes, or work for theatre, television and film; pay variable | 1 | description | UK-NCS-DM",
"uk-app-emp | England, bespoke cutter and tailor standard, written among others with Kathryn Sargent, Dege and Skinner and Glyndebourne Festival Opera | 3 | employers | UK-ST0055",
"es-cycle | Spain, Técnico Superior en Vestuario a Medida y de Espectáculos (higher grade), length; posts named: tailor to measure, costume tailor for shows, dressmaker, pattern maker; classical tailoring is one of its modules | 2000 | hours | ES-RD1679",
"es-cut-a | Spain 2025, same cycle, Andalusia, one public school listed, IES Luís Bueno Crespo (Armilla), cut-off mark of the main group | 6.81 | mark out of 10 | ES-EDU-VA",
"es-cut-c | Spain 2025, same cycle, Catalonia: IES Anna Gironella de Mundet (Barcelona) 6.89, IES de Terrassa 5.00 | 5.00--6.89 | mark out of 10 | ES-EDU-VC",
]
R+=[
"us-alter | United States, tailors: taper trouser legs, narrow lapels, add or remove padding, replace zips, pockets and linings, keep the drape and proportions of the garment | 5 | tasks | US-ONET-TA",
"us-tags | United States, tailors: write the changes asked for on a tag fixed to the garment; estimate the cost from time and material | 2 | tasks | US-ONET-TA",
"us-machine | United States, tailors for whom the speed of a machine is an extremely important part of the pace | 40 | % | US-ONET-TA",
"us-angry | United States, tailors who deal with unpleasant or angry people at least once a year but not every month | 52 | % | US-ONET-TA",
"us-sched | United States, tailors with a regular schedule 75, seasonal work 13 | 75 / 13 | % | US-ONET-TA",
"us-air | United States, tailors who work every day in heated or cooled rooms | 83 | % | US-ONET-TA",
]
S+=[
('FR-CIDJ-CAP', 'CIDJ, Après la 3ème, pourquoi pas un CAP ?', 'https://www.cidj.com/s-orienter/apres-la-3eme/apres-la-3eme-pourquoi-pas-un-cap'),
('FR-ISF-TL', 'Institut pour les Savoir-Faire Français, job sheet Tailleur', 'https://www.institut-savoirfaire.fr/les-metiers-dart/mode-et-accessoires/tailleur'),
('FR-ISF-CF', 'Institut pour les Savoir-Faire Français, job sheet Couturier, couturier flou', 'https://www.institut-savoirfaire.fr/les-metiers-dart/mode-et-accessoires/couturier-couturier-flou'),
('FR-ISF-TV', 'Institut pour les Savoir-Faire Français, training directory, CAP Métiers de la mode, vêtement tailleur', 'https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=v%C3%AAtement%20tailleur&training_type=initial'),
('FR-RNCP42125', 'France compétences, RNCP42125, CAP Métiers de la mode, vêtement tailleur', 'https://www.francecompetences.fr/recherche/rncp/42125/'),
]
R+=[
'fr-job | France, tailor: makes entirely by hand suits, waistcoats, dinner jackets and coats, mostly for men, at times suits for women | 1 | description | FR-ISF-TL',
"fr-flou | France, couturier flou: specialist of women's clothes, supple creations in flowing fabrics; pattern, cut, tacking, assembly, sewing, finishing; mostly in haute couture | 1 | description | FR-ISF-CF",
'fr-cap | France, CAP métiers de la mode, vêtement tailleur, length; then BP vêtement sur mesure, tailor for men or for women, 2 years; complementary tailoring course at the lycée Paul Poiret (Paris), 1 year | 2 | years | FR-ISF-TL',
'fr-cap-do | France, same CAP: structured clothes close to the body (jackets, coats, skirts, trousers), in cloth often stiffened with interlining; the holder cuts, assembles, presses and finishes, in ready-to-wear, couture or craft firms | 4 | operations | FR-RNCP42125',
'fr-lyc | France, schools listed for the CAP vêtement tailleur, among them the lycées Victor Lépine (Caen), Albert de Mun (Paris), Flora Tristan (Montereau), Vincent de Paul (Avignon), Toulouse-Lautrec (Bordeaux) | 5 | schools | FR-ISF-TV',
'fr-shops | France, tailors: about 10,000 in the 1950s; today 150 workshops counted by the federation of master tailors, mostly in the large cities and above all in Paris; a few Paris workshops have 10 to 30 workers, the others are very small firms | 150 | workshops | FR-ISF-TL',
'fr-status | France, tailor: a trained tailor needs five to ten years of practice in a workshop; most are employees of a workshop; an experienced one may work independently, by founding or taking over a firm | 5--10 | years | FR-ISF-TL',
'fr-split | France, tailors who work at home as maker of trousers (culottier), waistcoats (giletier) or buttonholes (boutonnieriste) are paid by the piece | 3 | posts | FR-ISF-TL',
'fr-clients | France, clients of the tailors: wealthy foreigners, bankers, lawyers, politicians, people in the media, men who value the craft; couture houses have their own tailoring workshop; theatres and operas have theirs for costumes | 4 | clients | FR-ISF-TL',
"fr-margin | France, tailors: petite mesure adapts an existing pattern to the client's measurements, grande mesure draws a pattern for the client's own build; industrial half-measure has grown since the 1990s | 3 | services | FR-ISF-TL",
]

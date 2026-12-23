import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="upholsterer"; prefix="uphol"; title="Upholsterer"
intro="""Pay: agreements in four countries, a public scale in Saudi Arabia, legal minimum at entry in Indonesia; indicative cells elsewhere.
Shared rows used: `indpay`, `indrt`, `minw`, `elec`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=("635A","Tailleurs et couturières qualifiés, ouvriers qualifiés du travail des étoffes (sauf fabrication de vêtements), ouvriers qualifiés de type artisanal du travail du cuir")
nl=nl_ibm((("c",1,1),("c",3,4),("d",4,6),("d",6,6)),"uphol:nl-place","Interior-fitting and furniture agreement, July 2026: upholsterer A (group C), then B (group D), a step a year, the move assumed; 8.33\\,\\% holiday allowance on top.")
es=es_wood("mur",(("VI","VI"),("V","V"),("V","IV"),("IV","IV")),"uphol:es-place","Carpentry, cabinetmaking and upholstery agreement of Murcia, 2026: helper, second-class, then first-class craftsman, the years assumed; attendance bonus on top.")
pt=pt_ave("uphol:pt-place","Trade and services agreement of the Aveiro district, 2026: upholsterer of the third, second and first class, from the smallest firms to the large ones; the years are assumed; 14 payments.")
br=br_post("uphol",R,1951.80,2562.45,"indpay:br-sc-est","Pay notice of the Chapecó region, January 2026, upholstery industry: from the floor of an upholsterer's helper to that of an upholsterer; 13 payments.","an upholsterer")
globals()["in"]=in_asi()
id=id_sector("uphol",R,2756501,3137685,"indpay:id-jt-dist","indpay:id-jt-furn","From the 2026 minimum wage of Jepara, Central Java, to the sector minimum for metal furniture in Demak.")
sa=sa_w("b","craftsmen")
us=("51-6093","Upholsterers",31690,37340,46340,54580,63770)
_u="uphol:uk-ashe"
R+=["uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5411 Upholsterers, full-time employee jobs: gross annual pay, 40th percentile 27,377, median 29,365, mean 30,175, 60th percentile 30,647; no other percentile is published | 27377--30647 | GBP a year | ONS-ASHE-T14",
"uk-est-0 | Estimate, United Kingdom, at entry: no lower percentile is published, so the National Living Wage for a full-time year is used (indpay:uk-floor) | 24780 | GBP a year | ONS-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: from the legal minimum (indpay:uk-floor) to the 40th percentile (uphol:uk-ashe) | 24780--27380 | GBP a year | ONS-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: from the 40th percentile to the median (uphol:uk-ashe) | 27380--29360 | GBP a year | ONS-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: from the median to the 60th percentile (uphol:uk-ashe) | 29360--30650 | GBP a year | ONS-ASHE-T14"]
uk=[(24780,24780,"year","",2026,"E","uphol:uk-est-0 indpay:uk-floor","","the legal minimum for a full-time year"),(24780,27380,"year","",2025,"E","uphol:uk-est-2-3 indpay:uk-floor "+_u,"","the legal minimum to the 40th percentile"),
(27380,29360,"year","",2025,"E","uphol:uk-est-5 "+_u,"","the 40th percentile to the median"),(29360,30650,"year","",2025,"E","uphol:uk-est-10 "+_u,"","the median to the 60th percentile")]
S=SS("IP-NL-IBM","IP-ES-MUR","IP-PT-AVE","IP-BR-CHAP","IP-ID-JT","IP-IN-ASI","UK-ASHE-T14")+[
("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
("US-ONET-UP","O*NET OnLine, Upholsterers 51-6093.00","https://www.onetonline.org/link/details/51-6093.00"),
("UK-ST0656","Skills England, apprenticeship standard ST0656 Advanced upholsterer","https://skillsengland.education.gov.uk/apprenticeships/st0656-v1-0"),
("UK-NCS-FM","National Careers Service, job profile Furniture maker","https://nationalcareers.service.gov.uk/job-profiles/furniture-maker"),
]
R+=[
"nl-place | Netherlands, upholsterer: group C (upholsterer A) at entry and after two to three years, group D (upholsterer B) from five years, the years assumed by this book | 2 | groups | IP-NL-IBM",
"es-place | Spain, Murcia: helper at entry, second-class craftsman after two to three years, second to first class at five, first class at ten, the years assumed by this book | 3 | classes | IP-ES-MUR",
"pt-place | Portugal, upholsterer: third class at entry, second after two to three years, first from five, the years assumed by this book | 3 | classes | IP-PT-AVE",
"us-tasks | United States, upholsterers: examine frames, springs and webbing for defects; adjust or replace webbing, padding or springs; build up stuffing of loose fibre, cotton, felt or foam; measure and cut covers from patterns; fit and secure material on frames with hand and power tools, glue or staples; read work orders to decide how much material is needed | 6 | tasks | US-ONET-UP",
"us-jobs | United States, upholsterers, employees in 2025; openings a year on average 1,700; the number of jobs is projected to fall until 2035 | 22700 | jobs | US-ONET-UP",
"us-hands | United States, upholsterers who use their hands almost all the time | 89 | % | US-ONET-UP",
"us-stand | United States, upholsterers who stand almost all the time | 80 | % | US-ONET-UP",
"us-repeat | United States, upholsterers who make the same movements almost all the time | 50 | % | US-ONET-UP",
"us-bend | United States, upholsterers who bend or twist the body almost all the time | 40 | % | US-ONET-UP",
"us-cuts | United States, upholsterers exposed to minor cuts, burns or stings every day | 47 | % | US-ONET-UP",
"us-ppe | United States, upholsterers who wear ordinary protective equipment every day | 57 | % | US-ONET-UP",
"us-press | United States, upholsterers under time pressure every day | 39 | % | US-ONET-UP",
"us-noise | United States, upholsterers exposed every day to noise that disturbs 42, never 31 | 42 / 31 | % | US-ONET-UP",
"us-week | United States, upholsterers whose usual week is more than 40 hours | 22 | % | US-ONET-UP",
"us-auto | United States, upholsterers whose job is not automated at all | 84 | % | US-ONET-UP",
"us-entry | United States, upholsterers: usually a high-school diploma, though some posts ask for none; little or no previous experience to about a year | 1 | rule | US-ONET-UP",
"uk-job | England, advanced upholsterer: prepares and cuts fabrics, creates or repairs frames and joints, chooses and fits suspensions, upholsters the frame; traditional or modern option; alone or in small teams, mostly small craft workshops, also larger factories; deals with colleagues, suppliers and customers | 1 | description | UK-ST0656",
"uk-trad | England, traditional upholsterer: makes single new pieces or renovates old and antique ones by hand, layer by layer, with coil springs, animal hair, coir, hessian, linen scrim and wadding | 1 | description | UK-ST0656",
"uk-mod | England, modern upholsterer: understands frame construction; adds padding, springs and covers to chairs and sofas, to a specification | 1 | description | UK-ST0656",
"uk-titles | England, job titles of the standard: automotive, development, furniture, marine, traditional upholsterer, upholstery technician | 6 | titles | UK-ST0656",
"uk-hides | England, advanced upholsterer: finds the faults in leather hides and proposes how to use them | 1 | rule | UK-ST0656",
"uk-app | England, advanced upholsterer apprenticeship, level 3, typical duration | 24 | months | UK-ST0656",
"uk-app-emp | England, employers that helped write the standard, among others: Harrison Spinks, DFS, Silentnight, Hypnos, G Plan, Duresta, Senator, Rolls-Royce | 8 | employers | UK-ST0656",
"uk-app-ent | United Kingdom, advanced (level 3) apprenticeship: usually five GCSEs at grades 9 to 4 or equivalent, English and maths included; colleges teach traditional and modern upholstery | 5 | GCSEs | UK-NCS-FM",
"uk-hours | United Kingdom, furniture maker, typical week; evenings, weekends or shifts possible | 40--44 | hours a week | UK-NCS-FM",
"uk-manage | England, advanced upholsterer: may lead team members; reports to a production manager or a managing director | 1 | rule | UK-ST0656",
"uk-next | United Kingdom, furniture making: with experience workshop supervisor or quality control manager; with training furniture or interior design, restoration of antiques; own business in bespoke pieces | 5 | posts | UK-NCS-FM",
]
R+=[
"us-customers | United States, upholsterers: talk over fabrics, colours and styles with customers and give a price; work with interior designers; keep a record of the time spent on each job; collect and deliver furniture | 4 | tasks | US-ONET-UP",
"us-finish | United States, upholsterers: sew rips, make tufting with needle and thread; fix buttons, buckles, trims and grommets; bind the edges of cut fabric so that they do not fray | 3 | tasks | US-ONET-UP",
"us-exact | United States, upholsterers for whom exactness is extremely important | 48 | % | US-ONET-UP",
"us-kneel | United States, upholsterers who kneel, crouch or stoop about half the time | 58 | % | US-ONET-UP",
"us-pace | United States, upholsterers for whom the speed of a machine does not set the pace at all | 52 | % | US-ONET-UP",
"us-sched | United States, upholsterers with a regular schedule 89, seasonal work 11 | 89 / 11 | % | US-ONET-UP",
"us-contact | United States, upholsterers in constant contact with others 48 | 48 | % | US-ONET-UP",
"us-air | United States, upholsterers who work every day in heated or cooled rooms | 62 | % | US-ONET-UP",
"uk-fire | England, advanced upholsterer: knows the rules of the trade, on the flammability of furniture among others | 1 | rule | UK-ST0656",
"uk-leather | England, faults of leather an upholsterer has to spot: scuffs, scratches, stains, burn marks, water marks, discolouration | 6 | faults | UK-ST0656",
"uk-lead | England, advanced upholsterer: runs projects from the idea to the finished piece, gives estimates, writes specifications and working procedures, coaches a team | 4 | duties | UK-ST0656",
"uk-polish | England, traditional upholsterer: knows the finishes of the wood that stays visible, French polishing for example | 1 | rule | UK-ST0656",
]
S+=[
('FR-CIDJ-TA', "CIDJ, Tapissier d'ameublement (9 December 2024)", 'https://www.cidj.com/s-orienter/metiers/tapissier-tapissiere-d-ameublement'),
('FR-ISF-TA', "Institut pour les Savoir-Faire Français, job sheet Tapissier d'ameublement et/ou tapissier décorateur", 'https://www.institut-savoirfaire.fr/les-metiers-dart/ameublement-et-decoration/tapissier-dameublement-etou-tapissier-decorateur'),
('FR-ISF-TS', "Institut pour les Savoir-Faire Français, training directory, CAP Tapissier d'ameublement en siège", 'https://www.institut-savoirfaire.fr/recherche-de-formation?keywords=tapissier%20si%C3%A8ge&training_type=initial'),
('FR-RNCP37248', "France compétences, RNCP37248, CAP Tapissier d'ameublement en siège", 'https://www.francecompetences.fr/recherche/rncp/37248/'),
]
R+=[
"fr-job | France, tapissier d'ameublement: measures, cuts, pads with horsehair or latex foam, fixes the fabric, adds trimmings; also curtains, wall hangings, bedspreads, covers, cushions, mattresses; may lay carpets and blinds | 1 | description | FR-CIDJ-TA",
'fr-style | France, CAP tapissier en siège: the holder identifies the style of a seat, takes it apart, glues loose blocks again, builds up natural padding (plant fibre, horsehair), draws the cutting plan, covers, adds trimmings and decorative nails | 7 | activities | FR-RNCP37248',
'fr-visits | France, small firm: regular trips to customers; in industry fewer trips, and work that is more repetitive and more specialised | 1 | rule | FR-CIDJ-TA',
'fr-work | France, craft upholstery, share of turnover: making 51 %, restoration 38 %; customers are private people, hotels, offices, cultural places, events | 51 / 38 | % | FR-ISF-TA',
'fr-firms | France, craft firms of upholstery in 2015, against 6,550 in 2005 (figures of the trade union UNAMA) | 4400 | firms | FR-ISF-TA',
'fr-own | France, upholstery and saddlery: 12,800 people at work, 44 % of them not employees; an upholsterer mostly has craft status, with a workshop and shop, and employs one or two upholsterers on average | 44 | % | FR-ISF-TA',
"fr-cap | France, CAP tapissier d'ameublement en siège or en décor 1 to 3 years; then bac pro artisanat et métiers d'art 2 years, BP or BTM 2 years | 1--3 | years | FR-ISF-TA",
'fr-start | France, pay of a beginner: the minimum wage (minw:fr-smic) | 1897 | EUR a month | FR-CIDJ-TA',
"fr-after | France, tapissier d'ameublement: may move to interior decoration, to restoration, or set up a business; also sells fabrics and accessories in the shop | 3 | paths | FR-CIDJ-TA",
"fr-lyc | France, schools listed for the CAP en siège, among others: lycée Napoléon (L'Aigle), lycée de l'Atlantique (Royan), La Bonne Graine (Paris), the campus of Joué-lès-Tours, the centre of Liffol-le-Grand | 5 | schools | FR-ISF-TS",
]

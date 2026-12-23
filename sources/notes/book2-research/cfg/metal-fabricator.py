import sys,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"common.py")).read())
slug="metal-fabricator"; prefix="metfab"; title="Metal fabricator"
intro="""Pay: metal agreements of France, the Netherlands, the Madrid region and Portugal; Nuclep; BEML and BHEL; the federal wage schedule of
the Norfolk area; the British agreement of engineering construction. Shared rows used: `indpay`, `indrt`, `minw`, `elec`, `machop`, `bls`, `gaseng`."""
order=["fr","nl","es","pt","br","in","id","sa","us","uk"]
R=[]
fr=('634B','skilled metalworkers and locksmiths','Serrurier construction métallique; Charpentier métallier; Métallier')  # 2026-12-23: survey band (notes, Stint 11)
nl=nl_mt("e",(3002,3111,3154,3263,3411),"metfab:nl-place","group E")
es=es_met([(7,7),(5,5),(5,5),(5,4)],"metfab:es-place")
pt=pt_aim([(9,9),(8,8),(7,7),(7,7)],"metfab:pt-place")
br=br_nuc(("A","EF","G","HI"),"metfab:br-place")
globals()["in"]=in_psu("metfab:in-place")
id=id_min()
sa=sa_w("b","craftsmen")
us_note="No current agreement of a steel fabrication shop was found: points of the national pay distribution, read as years."
us=("51-2041","Structural Metal Fabricators and Fitters",37960,45610,51330,61250,72280)
uk=[(24784.5,24784.5,"year","",2026,"E","metfab:uk-est-0 indpay:uk-floor","No British agreement for fabrication workshops was found; large construction sites pay more, by the agreement quoted below the table.","the legal minimum for a full-time year"),
(27270,32960,"year","",2025,"E","metfab:uk-est-2-3 forgew:uk-ashe-op metfab:uk-ashe","","from the first quartile of metal machine operatives to the 30th percentile of plate workers, smiths and moulders"),
(32960,36690,"year","",2025,"E","metfab:uk-est-5 metfab:uk-ashe","","the 30th percentile to the median of plate workers, smiths and moulders"),
(36690,40020,"year","",2025,"E","metfab:uk-est-10 metfab:uk-ashe","","the median to the 60th percentile")]
S=SS("IP-FR-MET","IP-NL-MT","IP-ES-MET","IP-PT-AIM10","IP-BR-NUCP","IP-IN-BHEL","IP-US-FWS","IP-UK-NAECIB")+[
("FR-CIDJ-ME","CIDJ, Métallier / Métallière","https://www.cidj.com/s-orienter/metiers/metallier-metalliere"),
("FR-CIDJ-CH","CIDJ, Chaudronnier / Chaudronnière","https://www.cidj.com/s-orienter/metiers/chaudronnier-chaudronniere"),
("IN-DGT-WS","Directorate General of Training, Welder (Structural), Craftsmen Training Scheme","https://dgt.gov.in/sites/default/files/2023-12/Welder%20(Structural)_CTS2.0_NSQF-3.pdf"),
("US-OPM-3820","Office of Personnel Management, job grading standard for Shipfitting, 3820","https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-federal-wage-system-positions/standards/3800/fws3820.pdf"),
("US-ONET-MF","O*NET OnLine, Structural Metal Fabricators and Fitters 51-2041.00","https://www.onetonline.org/link/details/51-2041.00"),
("ONET-W-MF","O*NET OnLine, local wages 51-2041, Bureau of Labor Statistics wage data 2025","https://www.onetonline.org/link/localwages/51-2041.00"),
("UK-SE-0607","Skills England, ST0607, Metal fabricator, level 3, version 1.3","https://skillsengland.education.gov.uk/apprenticeships/st0607-v1-3"),
("ONS-ASHE-T14","ONS, Annual Survey of Hours and Earnings 2025, Table 14 (occupation), via data/derived/uk_ashe2025r_t14.csv","data/derived/PAY_DATA.md"),
]
R+=[
"fr-place | France, national metalworking agreement: a metal fabricator placed in classes 3 to 4 at entry, 4 to 5 after two years, 5 to 6 after five, 6 to 7 after ten, assumed by this book | 3--7 | classes | IP-FR-MET",
"nl-place | Netherlands, metal and engineering agreement: a metal fabricator placed in group E, with the machinist, assumed by this book | E | group | IP-NL-MT",
"es-place | Spain, Madrid metal agreement: group 7 at entry (third-class craftsman), group 5 from two years, groups 5 to 4 after ten, assumed by this book | 7 / 5 / 4 | groups | IP-ES-MET",
"pt-place | Portugal, metalworking agreement: serralheiro civil, who makes, mounts and repairs metal structures and frames, in grade 9 at entry, 8 after two years, 7 from five; the years are assumed by this book | 9--7 | grades | IP-PT-AIM10",
"br-place | Brazil, Nuclep: plate work and tracing are in categories E to G, under guidance and then under supervision; from H planning and guiding others | A--I | categories | IP-BR-NUCP",
"in-place | India: the two public companies hire fitters and welders, who build the structures; this book uses their pay | 1 | assumption | IP-IN-BHEL",
"uk-est-0 | Estimate, United Kingdom, entry: the National Living Wage for a full-time year (indpay:uk-floor) | 24784.5 | GBP a year | ONS-ASHE-T14",
"uk-est-2-3 | Estimate, United Kingdom, 2--3 years: from the first quartile of metal machine operatives (forgew:uk-ashe-op) to the 30th percentile of plate workers, smiths and moulders (metfab:uk-ashe) | 27270--32960 | GBP a year | ONS-ASHE-T14",
"uk-est-5 | Estimate, United Kingdom, 5 years: the 30th percentile to the median of plate workers, smiths and moulders (metfab:uk-ashe) | 32960--36690 | GBP a year | ONS-ASHE-T14",
"uk-est-10 | Estimate, United Kingdom, 10 years: the median to the 60th percentile of the same group (metfab:uk-ashe) | 36690--40020 | GBP a year | ONS-ASHE-T14",
"fr-cidj | France, métallier: traces and cuts metal in sheets, plates or tubes from drawings or models; hand tools, bending machines, shears, rollers; joins by welding, bolts, rivets or glue; in industry traces by computer | 1 | list | FR-CIDJ-ME",
"fr-cidj-cond | France, same sheet: noisy workshop, often in shifts; strict safety rules and special clothing; heavy loads moved often, with or without trolleys and overhead cranes | 1 | list | FR-CIDJ-ME",
"fr-cidj-where | France, same sheet: small and medium firms for cars, machines, aircraft, petrochemicals, energy and valves; in building makes and fits doors, windows, gates and locks | 1 | list | FR-CIDJ-ME",
"fr-cidj-pay | France, same sheet: gross monthly pay of a beginner: from the legal minimum to 2,100 | 2100 | EUR a month | FR-CIDJ-ME",
"fr-cidj-study | France, same sheet: CAP métallier, CAP réalisations industrielles en chaudronnerie ou soudage; bac pro Ouvrages du bâtiment: métallerie; BTS Architectures en métal | 3 | levels | FR-CIDJ-ME",
"fr-cidj-next | France, same sheet: with a further certificate team or workshop leader; in small craft firms may start a business and work on building sites | 1 | statement | FR-CIDJ-ME",
"fr-chaud | France, bac pro Technicien en chaudronnerie industrielle and BTS after it, for plate, pipes and structures | 2 | levels | FR-CIDJ-CH",
"in-weld | India, ITI trade Welder (Structural): one year, 1,200 hours and 150 in a firm or project; entry after class 8; 20 trainees a unit; cutting of plates by gas and plasma, welding of plates and tubes, bending and straightening for structures | 1200 | hours | IN-DGT-WS",
"us-fws | United States, federal standard for shipfitting, grade 10: lays out plates and beams from drawings and templates, rolls, bends and cuts them, assembles them along working lines, checks positions again and again, braces the assembly against the distortion of welding, fits it with jacks, wedges and hammers; straightens parts with torches; also tanks, buildings, bridges and cranes | 10 | grade | US-OPM-3820",
"us-risk | United States, same standard: often lifts, pulls and carries up to 23 kg; stands, stoops, kneels, crawls, climbs ladders and stagings; works in shops and aboard ships, often in bad weather; vibration, noise, fumes, flying particles, welding flashes; eyes, lungs, broken bones, burns, falls from ladders | 23 | kg | US-OPM-3820",
"us-tasks | United States, structural metal fabricators and fitters: study drawings for materials and order of tasks; lay out; run brakes, rolls, shears, flame cutters and drills; position, align, fit and weld parts; move parts by hand or crane; check with squares and tapes | 1 | list | US-ONET-MF",
"us-ctx | United States, structural metal fabricators and fitters: contaminants every day 81; noise every day 76; standing almost all the time 51; near dangerous equipment every day 52; minor cuts and burns every day 52; very hot or cold every day 33; being exact extremely important 48 | 81 / 76 / 51 / 52 / 52 / 33 / 48 | % | US-ONET-MF",
"us-ctx2 | United States, same group: being exact or accurate extremely important 48, very important 38, together | 86 | % | US-ONET-MF",
"us-week | United States, same group: more than 40 hours a week 65, 40 hours 35; time pressure every day 43; protective equipment every day 100; teamwork extremely important 49 | 65 / 35 / 43 / 100 / 49 | % | US-ONET-MF",
"uk-app | United Kingdom, Metal fabricator apprenticeship, level 3: 42 months | 42 | months | UK-SE-0607",
"uk-work | United Kingdom, same standard: rolled steel joists, columns, channels, plate and sheet; bridges, oil rigs, ships and submarines, petrochemical plants, cranes, platforms, aircraft, car and machine parts; alone or in teams, in factories or on site; steel, aluminium and titanium from 0.5 to over 20 mm; from parts lifted by hand to structures that need several cranes | 0.5--20 | mm | UK-SE-0607",
"uk-ashe | United Kingdom, ASHE 2025 Table 14, SOC 2020 5212 Metal plate workers, smiths, moulders and related occupations, full-time employee jobs, gross annual pay: P30 32,959.1; median 36,685.8; P60 40,024.6 | 36685.8 | GBP a year | ONS-ASHE-T14",
]

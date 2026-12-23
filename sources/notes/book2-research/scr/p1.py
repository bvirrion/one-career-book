import sys; sys.path.insert(0,sys.path[0]); from patch import *
CAPS=("FR-CIDJ-CAP","CIDJ, Après la 3ème, pourquoi pas un CAP ?","https://www.cidj.com/s-orienter/apres-la-3eme/apres-la-3eme-pourquoi-pas-un-cap")
# ---- 1 production line operator
p=P("production-line-operator","plineop"); p.drop()
p.add([CAPS,("FR-CIDJ-PLP","CIDJ, Bac professionnel PLP, pilote de ligne de production (9 September 2024)","https://www.cidj.com/s-orienter/diplomes/bac-professionnel-plp-pilote-de-ligne-de-production"),
("FR-AMPERE","Lycée Ampère (Vendôme), bac pro Pilote de ligne de production","https://www.lycee-ampere41.com/formation/bac-pro-pilote-de-ligne-de-production"),
("FR-RENAU","Lycée Renaudeau (Cholet), Pilote de ligne de production","https://lycee-renaudeau.fr/formations/pilote-de-ligne-de-production-plp/")],
["fr-cap | France, a CAP is prepared in two years after lower secondary, in a vocational lycée or as an apprentice; time in firms on the school route 12 to 14 weeks (for the CAP Conducteur d'installations de production, level 3, see plineop:fr-cap-job) | 2 | years | FR-CIDJ-CAP",
"fr-bac-len | France, bac pro Pilote de ligne de production, length after lower secondary; about half of the 33.5 to 34.5 hours a week are vocational; 22 weeks in firms (6, 8 and 8) | 3 | years | FR-CIDJ-PLP",
"fr-ampere | France, lycée Ampère, same diploma: 20 weeks in firms over three years; school route through Affelnet after lower secondary, apprentices from 15 to 29 with a signed contract | 20 | weeks | FR-AMPERE",
"fr-renau | France, lycée Renaudeau, same diploma: 3 years, 20 weeks in firms, 29.5 hours of teaching a week; entry after lower secondary, after a CAP or after a first general year, on the school file | 20 | weeks | FR-RENAU"])
p.r("vocational lycées such as Louis Delage (Cognac); apprentice centres such as Maya Campus (Nivolas-Vermelle)","vocational lycées such as Ampère and Renaudeau; apprentice centres")
p.r("% ledger: plineop:fr-delage, plineop:fr-maya, elec:fr-affelnet","% ledger: plineop:fr-ampere, plineop:fr-renau, elec:fr-affelnet")
p.par("France: two schools, two results",r"""\paragraph{France: school or firm.} The lycée Ampère takes pupils through the national allocation system Affelnet, and apprentices between 15 and 29 who bring a signed contract. At the lycée Renaudeau
the school file decides, after lower secondary, after a \loc{CAP} or after a first general year. Pupils of both schools spend 20 weeks in firms over the three years. In the whole country, 39\,\% of the
leavers of a vocational baccalaureate at school are in work six months later, and 64\,\% after an apprenticeship. % ledger: plineop:fr-ampere, plineop:fr-renau, stappr:fr-ij-lyc-bac, stappr:fr-ij-app-bac""")
p.save()
# ---- 3 food
p=P("food-production-operative","foodop"); p.drop()
p.add([("FR-AGRO","Agrorientation, CAP agricole Opérateur en industries agroalimentaires","https://www.agrorientation.com/trouver-ma-formation/trouver-une-formation/cap-agricole-operateur-en-industries-agroalimentaires"),
("FR-RNCP38876","France compétences, RNCP38876, CAP agricole Opérateur en industries agroalimentaires","https://www.francecompetences.fr/recherche/rncp/38876/"),
("FR-RNCP37699","France compétences, RNCP37699, bac pro Production en industries pharmaceutiques, alimentaires et cosmétiques","https://www.francecompetences.fr/recherche/rncp/37699/"),
("FR-YVETOT","Campus d'Yvetot, bac pro PIPAC","https://campus-yvetot.fr/formation-diplomante/bac-professionnel-production-en-industries-pharmaceutiques-alimentaires-et-cosmetiques-pipac-lycee/"),
("FR-HAVEL","Lycée Václav Havel (Bègles), bac pro PIPAC","http://www.lyceevaclavhavel.fr/nos-formations/bac-professionnel-bio-industries-de-transformation-bit"),
("FR-CIDJ-OF","CIDJ, Opérateur de fabrication agroalimentaire",CJ+"operateur-operatrice-de-fabrication-agroalimentaire")],
["fr-capa | France, CAP agricole Opérateur en industries agroalimentaires, option machines or option food processing; two years at the school of Précieux, by apprenticeship or continuing training | 2 | years | FR-AGRO",
"fr-capa-do | France, same diploma: reads the production plan and the recipes; starts, sets, feeds and maintains machines; takes samples for the laboratory; records the lots made; takes machines apart, cleans and disinfects them; sorts waste; passes instructions to the next crew | 7 | activities | FR-RNCP38876",
"fr-pipac | France, bac pro Production en industries pharmaceutiques, alimentaires et cosmétiques: a highly qualified production operator who may become line operator, or work in the quality laboratory; biology, fermentation, microbiological safety; shift work and unusual hours are possible | 1 | description | FR-RNCP37699",
"fr-nap | France, same diploma, Campus d'Yvetot: 3 years after lower secondary; pass rate in 2024 90 %; 6 weeks in firms in the first year, then twice 8; leads to work or to a BTS | 3 | years | FR-YVETOT",
"fr-chat | France, same diploma, lycée Václav Havel: 3 years, time in firms | 22 | weeks | FR-HAVEL",
"fr-cidj | France, food production operator: weighs and checks raw materials, tests and samples, checks finished products; most often in shifts of two or three crews (2x8, 3x8), with peaks of activity; open with a CAP, a higher level leads faster to team leader | 1 | description | FR-CIDJ-OF"])
p.r("% ledger: foodop:uk-entry, foodop:fr-pipac","% ledger: foodop:uk-entry, foodop:fr-cidj")
p.rr("There is hardly any selection. Experience on a line helps. In France","than start work.","There is hardly any selection. Experience on a line helps. In France a \\loc{CAP} opens the job, and a higher diploma leads faster to the post of team\nleader.")
p.r("lycées such as Napoléon (L'Aigle) and Le Chatelier (Marseille); apprentice centres","the campus of Yvetot and the lycée Václav Havel, among others; apprentice centres")
p.r("French apprentices learn to\ntrace lots, to take samples and to record data,","French apprentices learn to\nrecord the lots, to take samples and to pass instructions to the next crew,")
p.r("\\loc{CAP agricole Opérateur en industries agroalimentaires}, apprentices only;","\\loc{CAP agricole Opérateur en industries agroalimentaires}, for apprentices and adults;")
p.r("foodop:fr-capa, foodop:fr-pipac\nNether","foodop:fr-capa, foodop:fr-nap\nNether")
p.par("France: a diploma that leads to another",r"""\paragraph{France: factory or laboratory.} The three-year \loc{bac pro} for medicines, food and cosmetics teaches fermentation and the safety of the product, next to the machines. Its holders run part of a
production, and may move to a line or to the quality laboratory. On the campus of Yvetot 90\,\% passed in 2024; the pupils spend 22 weeks in firms. The two-year agricultural
diploma has one option for machines and one for food processing. % ledger: foodop:fr-pipac, foodop:fr-nap, foodop:fr-chat, foodop:fr-capa""")
p.save()
# ---- 4 meat
p=P("meat-process-worker","meatpw"); p.drop()
p.add([("FR-CMAB","CMA Formation Bretagne, CAP Boucher","https://www.cma-formation-bretagne.fr/diplomes/cap-boucher/"),
("FR-OBSAL","Observatoire prospectif des métiers et des qualifications dans les métiers de l'alimentation, Synthèse des formations (data 2021/22)","https://www.observatoire-metiers-alimentation.fr/wp-content/uploads/2024/01/Synthese_Formations_alimentation-V28-08.pdf")],
["fr-cap | France, CAP boucher in two years as an apprentice: 12 weeks a year at the centre, 40 in the firm; it leads to a butcher's shop, the meat counter of a supermarket, a processing workshop, an industrial firm or a canteen kitchen | 2 | years | FR-CMAB",
"fr-cap-out | France, CAP boucher, only by apprenticeship: 5,590 apprentices in 2021/22, 128 training centres in 2021, 81 % passed in 2021; 48 % went on studying, and the employment rate six months after the course was 68 % | 5590 | apprentices | FR-OBSAL"])
p.par("France: a diploma for two worlds",r"""\paragraph{France: a diploma for two worlds.} The two-year \loc{CAP boucher} leads to butcher's shops, supermarket counters, processing workshops and industrial firms. It is taken as an
apprentice, 40 weeks a year in the firm: \num{5590} young people were on the course in 2021/22, in 128 centres. 81\,\% passed, and nearly half went on training. The branch certificate for the slaughter line is
only for people attached to a firm of the trade. % ledger: meatpw:fr-cap, meatpw:fr-cap-out, meatpw:fr-cqp""")
p.r("apprentice centres and vocational schools for the CAP;","apprentice centres for the CAP;")
p.r("an employer's contract, or year-9 marks through Affelnet \\\\ % ledger: meatpw:fr-cap, meatpw:fr-cqp, elec:fr-affelnet","an employer's contract \\\\ % ledger: meatpw:fr-cap, meatpw:fr-cap-out, meatpw:fr-cqp")
p.save()
# ---- 5 packaging
p=P("packaging-technician","packtec"); p.drop()
p.add([("FR-CIDJ-LA","CIDJ, Conducteur de ligne de production alimentaire",CJ+"conducteur-conductrice-de-ligne-de-production-alimentaire")],
["fr-pla | France, operator of a food production and packing line: sets the machines to the specification, starts, watches and corrects the run; checks throughout; fills in the production records; most factories run in cycles of two or three crews (2x8, 3x8), weekends and public holidays possible | 1 | description | FR-CIDJ-LA",
"fr-pla-pay | France, same job, gross monthly pay of a beginner: the minimum wage (minw:fr-smic) | 1897 | EUR a month | FR-CIDJ-LA",
"fr-pla-fix | France, same job: makes the first diagnosis and routine maintenance, and reports major incidents to the maintenance technicians; in some firms coordinates a small team; after some years team leader, workshop or production coordinator, trainer, or, with further training, maintenance and quality | 5 | posts | FR-CIDJ-LA",
"fr-pla-body | France, same job: long standing, repeated movements, heavy or bulky loads, noise of the machines; rooms at a controlled temperature, sometimes cold | 5 | demands | FR-CIDJ-LA"])
p.r("The technician reads the orders of\nthe day: quantities, rates and quality. % ledger: plineop:fr-cap-job, packtec:fr-pla","The technician prepares the post and has the\nsettings asked for by the specification at hand. % ledger: plineop:fr-cap-job, packtec:fr-pla")
p.r("From then on the eye goes from the machine to the screen and back.","From then on the technician watches the run and corrects it.")
p.r("does not\ncover goes to the maintenance technician.","does not\ncover goes to the maintenance technician.") if False else None
p.r("A fault that the written procedure does not\ncover goes to the maintenance technician.","A small fault is found and put right on the spot; a serious one goes to the\nmaintenance technician.")
p.r("The lot, the stops and the\nwork done on the machines are written down.","The lot numbers go on the\nlabels, and the production records are filled in.")
p.r("eight hours, day and night, sometimes seven days a week.","eight hours, and may run at weekends and on public holidays.") if "eight hours, day and night, sometimes seven days a week." in p.t else None
p.r("The French careers office gives \\eur{1897} a month for a beginner on an automated line.","The French youth information centre CIDJ puts the beginner on a food packing line at the minimum wage, \\eur{1897} a month.")
p.r("% ledger: packtec:fr-pla-pay, packtec:fr-bts","% ledger: packtec:fr-pla-pay, minw:fr-smic, packtec:fr-bts")
p.r("Crews follow one another around the clock on the large lines. % ledger: packtec:fr-pla","Most French food factories work in cycles of two or three crews. % ledger: packtec:fr-pla\n\\item \\textbf{Loads and cold.} The French job sheet adds heavy or bulky loads, and rooms that are sometimes cold. % ledger: packtec:fr-pla-body")
p.save()
# ---- 6 printing
p=P("printing-press-operator","prpress"); p.drop()
p.add([("FR-CIDJ-PO","CIDJ, Conducteur de presse offset",CJ+"conducteur-conductrice-de-presse-offset"),
("FR-RNCP38567","France compétences, RNCP38567, bac pro Réalisation de produits imprimés et plurimédia","https://www.francecompetences.fr/recherche/rncp/38567/"),
("FR-SEPR","SEPR (Lyon), bac pro Réalisation de produits imprimés et plurimédia, option B","https://www.sepr.edu/formations/bac-pro-realisation-de-produits-imprimes-et-plurimedia-option-b-production-imprimee/"),
("FR-LAFAY","Lycée La Fayette (Clermont-Ferrand), same diploma","https://lycee-lafayette-clermont.fr/formation/bac-pro-produits-imprimes-et-plurimedia/"),
("FR-INSEE-IMP","INSEE Première 2122, Les entreprises de l'imprimerie depuis 2010","https://www.insee.fr/fr/statistiques/9025306")],
["fr-job | France, offset press operator: works from the technical file (paper, colours, number of copies); sets the machine, chooses the inks by their composition and the paper, fixes the printing plate (calage); makes trials, changes the settings, gives the approval to run (bon à rouler), checks quality during the run; small maintenance of the press and its controls | 7 | tasks | FR-CIDJ-PO",
"fr-hours | France, offset press operator: workshops often run with rotating crews; work may be at night, sometimes at weekends and on public holidays | 1 | rule | FR-CIDJ-PO",
"fr-desk | France, offset press operator: most settings are made with automatic systems and control screens; asks for knowledge of automation, electronics, mechanics and computing | 4 | subjects | FR-CIDJ-PO",
"fr-alone | France, offset press operator: alone at a machine that is sometimes very noisy; has to act fast after a breakdown or a printing fault | 1 | rule | FR-CIDJ-PO",
"fr-optb | France, bac pro, option B printed products: offset, gravure, screen and digital printing; doses inks and solvents, takes part in cutting and folding; jobbing printers and newspaper printers | 4 | processes | FR-RNCP38567",
"fr-market | France, printing, 2023: 15,800 firms, 38,000 employees in full-time equivalents, 76 % of them in small and medium firms; some 2,000 firms lost in eight years; volume printed down by about 30 % from 2010 to 2023, newspapers by nearly half, books by 3 % | 38000 | employees | FR-INSEE-IMP",
"fr-bac | France, bac pro Réalisation de produits imprimés et plurimédia, option B, length at the SEPR in Lyon, school route; apprentices are taken too | 3 | years | FR-SEPR",
"fr-bac-out | France, SEPR Lyon, option B, all routes together, 2026: 6 candidates registered, all of them passed | 6 | candidates | FR-SEPR",
"fr-bac-schools | France, lycée La Fayette, Clermont-Ferrand, same diploma, 3 years: 4 to 6 weeks in firms in the first year, 6 to 8 in the second, 8 in the last; one possible next step is the BTS ERPC | 8 | weeks | FR-LAFAY",
"fr-next | France, offset press operator: with experience a more complex press, from four to eight colours, or head of the workshop | 2 | posts | FR-CIDJ-PO"])
p.r("\\glance{Hours}{36 hours a week in the Dutch agreement, 40 or more in the US; nights and weekends on call, above all in newspaper printing.}","\\glance{Hours}{36 hours a week in the Dutch agreement, 40 or more in the US; in France often rotating crews, at times at night.}")
p.r("\\item inks the press and fixes the plates on the cylinders;","\\item chooses the inks and fixes the printing plates on the press;")
p.r("\\paragraph{Offset and the others.} Most French press operators run an offset press, where inked plates meet rubber cylinders that\nprint the paper. The Spanish","\\paragraph{Offset and the others.} An offset press prints from a plate that carries the text and the pictures. The French diploma also covers gravure, screen and digital printing, and the operator\ntakes part in cutting and folding. The Spanish")
p.r("% ledger: prpress:fr-job, prpress:es-cycle \n","% ledger: prpress:fr-job, prpress:es-cycle\n") if "prpress:es-cycle \n" in p.t else None
p.par("From hand to console",r"""\paragraph{Screens.} Most settings are now made through automatic systems and control screens. The French job sheet therefore asks for some automation, electronics, mechanics and computing. 51\,\% of US operators call their job
moderately automated. % ledger: prpress:fr-desk, prpress:us-auto""")
p.r("The press is inked and the plates are fixed on their cylinders. Margins, pressure, and the way the\npaper enters and leaves are set. The French trade calls this work the \\loc{calage}.","The inks are chosen for the paper, and the printing plate is fixed on the machine. The French trade calls this work the \\loc{calage}. The press is then set for the\norder.")
p.r("In France some operators, above all in newspaper printing, are on call at night or at weekends. The others work by day, with deadlines that grow\nshorter; 85","French workshops often run with rotating crews, at times at night, at weekends and on public\nholidays. 85")
p.par("France: a diploma that leads to another",r"""\paragraph{France: small classes.} At the SEPR in Lyon six candidates sat the \loc{bac pro} for printed products in 2026, and all passed. At the lycée La Fayette, in Clermont-Ferrand, the pupils spend
between 18 and 22 weeks in firms over three years. The next step may be a BTS in the management of printing projects. % ledger: prpress:fr-bac-out, prpress:fr-bac-schools""")
p.r("vocational lycées such as Don Bosco, Alfred Costes, Édouard Branly and Étienne Mimard","schools such as the SEPR (Lyon) and the lycée La Fayette (Clermont-Ferrand)")
p.r("% ledger: prpress:fr-bac-schools, elec:fr-affelnet","% ledger: prpress:fr-bac, prpress:fr-bac-schools, elec:fr-affelnet")
p.r(" A feeling for colour belongs to the trade. % ledger: prpress:us-exact, prpress:fr-body"," % ledger: prpress:us-exact")
p.r("\\item \\textbf{Weight.} Rolls of paper are heavy, and the trade asks for good physical condition. % ledger: prpress:fr-body","\\item \\textbf{Alone at the machine.} In France the operator is often alone at a press, and has to act fast when it stops or prints a fault. % ledger: prpress:fr-alone")
p.r("In France the volume of print has fallen with digital media. Most French printers are found around\nParis.","In France printers employed \\num{38000} people in 2023. The volume printed fell by about 30\\,\\%\nbetween 2010 and 2023: newspapers lost nearly half, books only 3\\,\\%.")
p.r("% ledger: prpress:fr-job, prpress:es-cycle\n","% ledger: prpress:fr-job, prpress:fr-optb, prpress:es-cycle\n")
p.save()
# ---- 7 textile
p=P("textile-machine-operator","texop"); p.drop()
p.add([("FR-LMD","La Martinière Diderot (Lyon), BTS Innovation textile","https://www.lamartinierediderot.fr/bts-innovation-textile/"),
("FR-PS-8202","Parcoursup, BTS Innovations textiles, option Traitements, lycée La Martinière-Diderot, figures of 2026","https://dossier.parcoursup.fr/Candidats/public/fiches/afficherFicheFormation?g_ta_cod=8202"),
("FR-CIDJ-TX","CIDJ, Conducteur de machines de fabrication de produits textiles",CJ+"conducteur-conductrice-de-machines-de-fabrication-de-produits-textiles")],
["fr-tech | France, BTS Innovation textile, La Martinière Diderot: options structures (yarns and fabrics) and treatments (dyeing, printing, finishing); placements of 4 weeks at the end of the first year and 6 in the second; leads to production manager, quality technician, technical sales | 2 | years | FR-LMD",
"fr-tech-adm | France, same course, option treatments, 2026: 15 places, 123 applicants, 73 ranked, 60 received an offer, 11 entered | 15 | places | FR-PS-8202",
"fr-cidj | France, textile machine operator: open without a diploma, although a CAP or a bac pro helps; loads bobbins or fabric, starts, sets and programs the machines, first-level maintenance, fills in the production report; works in crews (2x8, 3x8) in noise, mostly in small and medium firms; the experienced coordinate operators; next team leader, workshop or production manager | 1 | description | FR-CIDJ-TX"])
p.r("France & hire and training; for the technician, \\loc{BTS Innovation textile} & ---; 2 y & upper-secondary diploma for the BTS \\\\ % ledger: texop:fr-tech","France & hire, no diploma asked; for the technician, \\loc{BTS Innovation textile} & ---; 2 y & none for the operator; school file for the BTS \\\\ % ledger: texop:fr-cidj, texop:fr-tech, texop:fr-tech-adm")
p.r("France & the mill; schools of the BTS for technicians & \\nodata \\\\ % ledger: texop:fr-tech","France & the mill; for technicians La Martinière Diderot (Lyon), among others & 15 places in the option treatments in 2026, 123 applicants, 60 offers \\\\ % ledger: texop:fr-tech, texop:fr-tech-adm")
p.par("The textile technician",r"""\paragraph{The textile technician.} In France a two-year course after upper secondary, the \loc{BTS Innovation textile}, trains future technicians: yarns and fabrics in one option, dyeing, printing and finishing in the other. It
leads to posts in quality and in the management of production. % ledger: texop:fr-tech

\paragraph{Without a diploma.} The French job sheet of the youth information centre says that the job is open without one. The experienced operator may coordinate others, then become team leader or workshop
manager. % ledger: texop:fr-cidj""")
p.save()

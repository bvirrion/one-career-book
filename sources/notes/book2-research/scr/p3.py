import sys; from patch import *
IF="https://www.institut-savoirfaire.fr/les-metiers-dart/"
IFS=lambda q:"https://www.institut-savoirfaire.fr/recherche-de-formation?keywords="+q+"&training_type=initial"
# small corrections of the first pass
p=P("sewing-machinist","sewmac"); p.r("sewmac:us-sched, sewmac:fr-job","sewmac:us-sched")
p.r("as a bundle of flat pieces. The machinist joins them. The machinist does the whole assembly, or only a part of\nit:","as a bundle of flat pieces. The machinist joins them, all of them or only\nsome:")
p.save()
p=P("tailor-and-dressmaker","tailor")
p.r("The cut decides everything, and cloth cut too short cannot be put back: for two tailors in three exactness is extremely important. Customers are not always pleased, and half","The garment has to fit one person, with no other to compare it with. Not every customer is pleased: half")
p.r("% ledger: tailor:us-exact, tailor:us-angry","% ledger: tailor:uk-tasks, tailor:us-angry")
p.par("Paid by the piece",r"""\paragraph{Paid by the piece.} The French home workers who make trousers, waistcoats or buttonholes have no monthly pay, only a price for each piece. A British dressmaker tells the customer the cost and the time before
starting. % ledger: tailor:fr-split, tailor:uk-dress""")
p.r("They work at home for the workshops and are paid by the\npiece.","They can work at\nhome.")
p.save()
# ---- 10 upholsterer
p=P("upholsterer","uphol"); p.drop()
p.add([("FR-CIDJ-TA","CIDJ, Tapissier d'ameublement (9 December 2024)",CJ+"tapissier-tapissiere-d-ameublement"),
("FR-ISF-TA","Institut pour les Savoir-Faire Français, job sheet Tapissier d'ameublement et/ou tapissier décorateur",IF+"ameublement-et-decoration/tapissier-dameublement-etou-tapissier-decorateur"),
("FR-ISF-TS","Institut pour les Savoir-Faire Français, training directory, CAP Tapissier d'ameublement en siège",IFS("tapissier%20si%C3%A8ge")),
("FR-RNCP37248","France compétences, RNCP37248, CAP Tapissier d'ameublement en siège","https://www.francecompetences.fr/recherche/rncp/37248/")],
["fr-job | France, tapissier d'ameublement: measures, cuts, pads with horsehair or latex foam, fixes the fabric, adds trimmings; also curtains, wall hangings, bedspreads, covers, cushions, mattresses; may lay carpets and blinds | 1 | description | FR-CIDJ-TA",
"fr-style | France, CAP tapissier en siège: the holder identifies the style of a seat, takes it apart, glues loose blocks again, builds up natural padding (plant fibre, horsehair), draws the cutting plan, covers, adds trimmings and decorative nails | 7 | activities | FR-RNCP37248",
"fr-visits | France, small firm: regular trips to customers; in industry fewer trips, and work that is more repetitive and more specialised | 1 | rule | FR-CIDJ-TA",
"fr-work | France, craft upholstery, share of turnover: making 51 %, restoration 38 %; customers are private people, hotels, offices, cultural places, events | 51 / 38 | % | FR-ISF-TA",
"fr-firms | France, craft firms of upholstery in 2015, against 6,550 in 2005 (figures of the trade union UNAMA) | 4400 | firms | FR-ISF-TA",
"fr-own | France, upholstery and saddlery: 12,800 people at work, 44 % of them not employees; an upholsterer mostly has craft status, with a workshop and shop, and employs one or two upholsterers on average | 44 | % | FR-ISF-TA",
"fr-cap | France, CAP tapissier d'ameublement en siège or en décor 1 to 3 years; then bac pro artisanat et métiers d'art 2 years, BP or BTM 2 years | 1--3 | years | FR-ISF-TA",
"fr-start | France, pay of a beginner: the minimum wage (minw:fr-smic) | 1897 | EUR a month | FR-CIDJ-TA",
"fr-after | France, tapissier d'ameublement: may move to interior decoration, to restoration, or set up a business; also sells fabrics and accessories in the shop | 3 | paths | FR-CIDJ-TA",
"fr-lyc | France, schools listed for the CAP en siège, among others: lycée Napoléon (L'Aigle), lycée de l'Atlantique (Royan), La Bonne Graine (Paris), the campus of Joué-lès-Tours, the centre of Liffol-le-Grand | 5 | schools | FR-ISF-TS"])
p.r("a furniture factory; many set up on their own.} % ledger: uphol:fr-work, uphol:fr-own","a furniture factory; in France nearly half work on their own account.} % ledger: uphol:fr-visits, uphol:fr-own")
p.r("In France the \\loc{tapissier} also\nmakes curtains and hangs fabric on walls. % ledger: uphol:uk-titles, uphol:fr-job, uphol:fr-work","In France the \\loc{tapissier} also\nmakes curtains and hangs fabric on walls. % ledger: uphol:uk-titles, uphol:fr-job")
p.par("Knowing the styles",r"""\paragraph{Knowing the styles.} The French certificate asks its holder to tell the style of a seat before taking it apart. The new padding may be natural, of plant fibre and
horsehair. % ledger: uphol:fr-style""")
p.r("% ledger: uphol:fr-job, uphol:us-tasks\n\n\\paragraph{Webbing","% ledger: uphol:fr-style, uphol:us-tasks\n\n\\paragraph{Webbing")
p.par("At a customer's home",r"""\paragraph{At a customer's home.} In a small French firm the upholsterer often drives to customers. In a factory the trips are fewer, and the work is more repetitive and more
specialised. % ledger: uphol:fr-visits""")
p.r("& 2 y; 3 y & end of lower secondary \\\\ % ledger: uphol:fr-cap","& 1--3 y; 2 y & end of lower secondary \\\\ % ledger: uphol:fr-cap")
p.r("\\loc{lycées professionnels} Augustin Boismard, Bertrand Du Guesclin, Georges Lamarque, Joseph Savina, Victor Lépine, among others","\\loc{lycées} Napoléon (L'Aigle) and de l'Atlantique (Royan), La Bonne Graine (Paris), Liffol-le-Grand, among others")
p.par("France: most go on studying",r"""\paragraph{France: seat or room.} The \loc{CAP} has two versions, one for seats and one for the fabrics of a room. The holder may add a \loc{bac pro} or a craft diploma, two years
each. % ledger: uphol:fr-cap""")
p.par("The first pay",r"""\paragraph{The first pay.} The French youth information centre puts a beginner at the minimum wage, \eur{1897} a month. % ledger: uphol:fr-start, minw:fr-smic""")
p.par("A side business",r"""\paragraph{Old and new.} In the French craft firms the making of new pieces brings 51\,\% of the turnover, and restoration 38\,\%. Many also sell fabrics in the
shop. % ledger: uphol:fr-work, uphol:fr-after""")
p.r("Many also sell fabrics in the\nshop.","The shop also sells\nfabrics.")
p.r("\\item \\textbf{Loads.} Furniture to fetch and bring back is often heavy. % ledger: uphol:fr-visits\n","")
p.r("France counts \\num{3500} craft\nfirms. % ledger: uphol:us-jobs, uphol:us-auto, uphol:fr-firms","France had \\num{4400} craft\nfirms in 2015, against \\num{6550} ten years before. % ledger: uphol:us-jobs, uphol:us-auto, uphol:fr-firms")
p.par("A workshop of one's own",r"""\paragraph{A workshop of one's own.} 44\,\% of the people who work in French upholstery and saddlery are not employees. A master upholsterer has a workshop with a shop, and one or two upholsterers on
the payroll. % ledger: uphol:fr-own""")
p.par("Prototypes and design",r"""\paragraph{Prototypes and design.} Prototypes for factories are one of the jobs named by the English standard. With more training the way is open to furniture or interior design, or to the restoration of
antiques. % ledger: uphol:uk-titles, uphol:uk-next, uphol:fr-after""")
p.r("% ledger: uphol:uk-next, uphol:fr-own, uphol:fr-work, uphol:uk-manage","% ledger: uphol:uk-next, uphol:fr-own, uphol:uk-titles, uphol:uk-manage")
p.save()
# ---- 11 cabinetmaker
p=P("cabinetmaker-and-furniture-maker","cabin"); p.drop()
p.add([("FR-CIDJ-EB","CIDJ, Ébéniste (21 December 2024)",CJ+"ebeniste"),
("FR-ISF-EB2","Institut pour les Savoir-Faire Français, job sheet Ébéniste",IF+"ameublement-et-decoration/ebeniste"),
("FR-ISF-CE","Institut pour les Savoir-Faire Français, training directory, CAP Ébéniste",IFS("CAP%20%C3%A9b%C3%A9niste")),
("FR-RNCP37538","France compétences, RNCP37538, CAP Ébéniste","https://www.francecompetences.fr/recherche/rncp/37538/")],
["fr-job | France, ébéniste: defines the model with the customer, chooses the wood, draws the plan, cuts, makes the joints, veneers, fits the metal parts; mostly in the workshop; knows the history of furniture; copies or restores old pieces; interior fittings, also in boats and aircraft | 1 | description | FR-CIDJ-EB",
"fr-cond | France, ébéniste: mostly standing, in noise and dust | 3 | demands | FR-CIDJ-EB",
"fr-own | France, ébéniste: self-employed craftsman or employee, mostly of small craft firms; after some years workshop head or own business; a beginner has the minimum wage | 1 | rule | FR-CIDJ-EB",
"fr-cap | France, CAP ébéniste 2 years; then BMA ébéniste 2 years, or the craft diplomas BTM and BTMS | 2 | years | FR-ISF-EB2",
"fr-cap-do | France, CAP ébéniste: works under a head of firm or workshop; makes simple pieces, draws plans, prepares the finish, protects and packs, helps with the installation; after some months in the firm works more on their own; jobs ébéniste, wood carver | 5 | activities | FR-RNCP37538",
"fr-clients | France, ébéniste: customers are mostly private people; single pieces or small series; wood, but also Corian, textile, metal and glass; restoration is a speciality; fitting-out is a growing market | 1 | rule | FR-ISF-EB2",
"fr-lyc | France, schools listed for the CAP ébéniste, among others: lycée Napoléon (L'Aigle), lycée du Pays d'Aunis (Surgères), lycée Boutet de Monvel (Lunéville), La Bonne Graine (Paris) | 4 | schools | FR-ISF-CE"])
p.r("% ledger: cabin:fr-shift, cabin:fr-own\n","% ledger: cabin:fr-shift, cabin:fr-clients\n")
p.r("bring\nwork.","XX") if False else None
p.r(" Kitchens above all bring\nwork."," The market for fitted interiors is\ngrowing.")
p.par("Restoring and copying",r"""\paragraph{Restoring and copying.} Some cabinetmakers restore old furniture or copy it, and need to know its history. Others specialise in the interiors of boats and
aircraft. % ledger: cabin:fr-job, cabin:fr-clients""")
p.par("Neighbouring crafts",r"""\paragraph{Neighbouring crafts.} The carver works from the same training: the French certificate names wood carving among its jobs. % ledger: cabin:fr-cap-do""")
p.par("What has to be known",r"""\paragraph{What has to be known.} The maker draws the plans, writes the cutting lists, and knows the modern boards: plywood, fibreboard, faced chipboard. The history of furniture
belongs to the trade in France. % ledger: cabin:fr-job, cabin:fr-cap-do, cabin:uk-jigs""")
p.r("% ledger: cabin:us-tasks, cabin:fr-job\n\n\\paragraph{A question","% ledger: cabin:us-tasks\n\n\\paragraph{A question")
p.r("% ledger: cabin:fr-job, cabin:uk-duties\n\n\\paragraph{The week","% ledger: cabin:us-tasks, cabin:uk-duties\n\n\\paragraph{The week")
p.r("often followed by a \\loc{BNMA} or \\loc{BTM}","then a \\loc{BMA} or \\loc{BTM} for some")
p.r("and other vocational \\loc{lycées} &","and \\loc{lycées} such as Napoléon (L'Aigle), Pays d'Aunis (Surgères) and Boutet de Monvel (Lunéville) &")
p.r("elec:fr-affelnet, cabin:fr-boulle\nNeth","elec:fr-affelnet, cabin:fr-boulle, cabin:fr-lyc\nNeth")
p.par("France: a first step",r"""\paragraph{France: a first step.} The \loc{CAP} leads to simple pieces, made under the eye of a workshop head. After some months in the firm the young cabinetmaker works more
alone. % ledger: cabin:fr-cap-do""")
p.rr("\\paragraph{France: a hard door later on.}","% ledger: cabin:fr-hard\n\n","")
p.par("Hard to live from furniture alone",r"""\paragraph{France: the minimum to begin with.} The youth information centre puts a beginner at the minimum wage. Customers are mostly private people, who order one piece or a
few. % ledger: cabin:fr-own, cabin:fr-clients""")
p.r("Customers may expect a perfect surface, and the cabinetmaker has to explain that wood does not always allow it. Varnish can run or blister, and then has to be\ncorrected. % ledger: cabin:fr-clients, cabin:uk-finish","Varnish can run, blister or scratch, and then has to be corrected. The days are spent standing, in noise and\ndust. % ledger: cabin:uk-finish, cabin:fr-cond")
p.par("Small firms",r"""\paragraph{Small firms.} 96\,\% of the French furniture firms have fewer than ten employees. The cabinetmaker there talks with the customer, draws and
builds. % ledger: cabin:fr-firms, cabin:fr-job""")
p.par("Beyond furniture",r"""\paragraph{Beyond furniture.} In France the fitting out of interiors is a growing market. Some of these pieces go into boats and aircraft. % ledger: cabin:fr-clients, cabin:fr-job""")
p.par("A workshop of one's own",r"""\paragraph{A workshop of one's own.} In France a cabinetmaker may, after some years, run a workshop as an employee or open one. British makers of bespoke pieces also set up their own
business. % ledger: cabin:fr-own, cabin:uk-next""")
p.save()
# ---- 12 wood machinist
p=P("wood-machinist","woodmac"); p.drop()
p.add([("FR-RNCP37304","France compétences, RNCP37304, CAP Conducteur-opérateur de scierie","https://www.francecompetences.fr/recherche/rncp/37304/"),
("FR-RNCP37308","France compétences, RNCP37308, bac pro Technicien de fabrication bois et matériaux associés","https://www.francecompetences.fr/recherche/rncp/37308/"),
("FR-MFB-CS","Métiers Forêt Bois, CAP Conducteur-opérateur de scierie","https://www.metiers-foret-bois.org/diplomes/cap-conducteur-operateur-de-scierie"),
("FR-MFB-TF","Métiers Forêt Bois, bac pro Technicien de fabrication bois et matériaux associés","https://www.metiers-foret-bois.org/diplomes/bac-pro-technicien-de-fabrication-bois-et-materiaux-associes"),
("FR-CIDJ-PS","CIDJ, Conducteur de portique de scierie",CJ+"conducteur-conductrice-de-portique-de-scierie"),
("FR-AGRESTE","Agreste, Récolte de bois et production de sciages en 2023 (Chiffres et données, January 2025), table of firms by region","https://agreste.agriculture.gouv.fr/agreste-web/download/publication/publie/Chd2501/cd2025-1_BoisSciages2023.pdf")],
["fr-job | France, CAP conducteur-opérateur de scierie: chooses the logs by the order, marks the cuts so as to get the most out of the log, removes foreign bodies, cross-cuts and debarks; mounts and sets the saws, saws within the time given; dries, treats, sorts and stacks; resharpens tools, first-level maintenance | 8 | activities | FR-RNCP37304",
"fr-cabin | France, crane operator of a sawmill: unloads the logs, stores them by species, diameter and length, feeds the machines by the day's instructions, alone in the cabin; exposed to dust; has to hold the CACES for overhead and gantry cranes; a beginner has the minimum wage (minw:fr-smic); next post head of the log yard | 1 | description | FR-CIDJ-PS",
"fr-mills | France, 2023: firms with a sawmill, 298 of them in Auvergne-Rhône-Alpes, 197 in Nouvelle-Aquitaine, 173 in Grand Est, 160 in Bourgogne-Franche-Comté | 1162 | firms | FR-AGRESTE",
"fr-cap | France, CAP conducteur-opérateur de scierie, after lower secondary; five schools in the whole country; next step the bac pro technicien de scierie | 2 | years | FR-MFB-CS",
"fr-bac | France, bac pro technicien de fabrication bois et matériaux associés: 3 years after lower secondary, 2 after a CAP of the same field; 44 schools in the whole country, 38 of them full-time, 21 with apprentices | 2--3 | years | FR-MFB-TF",
"fr-next | France, same bac pro: workshop technician for small and medium series; follows and checks the production, may take responsibility in a team; one job named is sawmill manager | 1 | description | FR-RNCP37308"])
p.r("The operator chooses the logs for each order and sets\nthe saws so as to waste little wood.","The operator chooses the logs for each order and marks\nthe cuts so as to waste little wood.")
p.par("From the cabin",r"""\paragraph{From the cabin.} At the entrance of the sawmill a crane operator, alone in a cabin, unloads the logs, sorts them by species and size, and feeds the machines. In France this post needs a certificate for overhead
cranes. % ledger: woodmac:fr-cabin""")
p.r("& 3 y; 2 y & end of lower secondary \\\\ % ledger: woodmac:fr-bac","& 3 y, or 2 y after a CAP; 2 y & end of lower secondary \\\\ % ledger: woodmac:fr-bac")
p.r("The sawmills look for people: too few young people choose this job in France. % ledger: woodmac:fr-mills, indrt:es-cut-cma","The places are few in number rather than hard to get: in Andalusia a pass was enough in 2025. % ledger: woodmac:fr-cap, indrt:es-cut-cma")
p.r("\\loc{lycées} Le Corbusier, Paul Langevin and André Malraux, among others; \\loc{CFA des industries du bois}","44 schools for the \\loc{bac pro}, 21 of them with apprentices; five for the sawmill \\loc{CAP}")
p.r("% ledger: woodmac:fr-lyc, woodmac:fr-cfa, elec:fr-affelnet","% ledger: woodmac:fr-bac, woodmac:fr-cap, elec:fr-affelnet")
p.par("France: apprentices find work sooner",r"""\paragraph{France: 44 schools and five.} The \loc{bac pro} in wood manufacture is taught in 44 schools. The certificate for sawmills has only five, although the country counts \num{1162} firms with a sawmill, most of
them in the regions of forests and mountains. % ledger: woodmac:fr-bac, woodmac:fr-cap, woodmac:fr-mills""")
p.r("firms with a sawmill, most of\nthem in the regions of forests and mountains.","firms with a sawmill, a quarter of\nthem in the region of Lyon and the Alps.")
p.rr("\\paragraph{Fewer sawmills, open doors.}","% ledger: woodmac:fr-mills\n\n",r"""\paragraph{What the sawmill course covers.} The two years go from the log yard to the drying kiln: choosing and marking the logs, setting the saws, drying, sorting, and sharpening the
tools. % ledger: woodmac:fr-job, woodmac:fr-cap

""")
p.par("The French sawmill",r"""\paragraph{The French sawmill.} A beginner at the log crane has the minimum wage, \eur{1897} a month. % ledger: woodmac:fr-cabin, minw:fr-smic""")
p.r("In French sawmills this takes several years and further\ntraining.","The French \\loc{bac pro} names the manager of a sawmill among its\njobs.")
p.save()
# ---- 13 boat builder
p=P("boat-builder","boat"); p.drop()
p.add([("FR-CIDJ-CM","CIDJ, Charpentier de marine (31 May 2026)",CJ+"charpentier-charpentiere-de-marine"),
("FR-ISF-CM","Institut pour les Savoir-Faire Français, job sheet Charpentier de marine",IF+"architecture-et-patrimoine-bati/charpentier-de-marine"),
("FR-ISF-CMF","Institut pour les Savoir-Faire Français, training directory, charpentier de marine",IFS("charpentier%20de%20marine")),
("FR-RNCP38409","France compétences, RNCP38409, CAP Charpentier de marine","https://www.francecompetences.fr/recherche/rncp/38409/"),
("FR-RNCP38410","France compétences, RNCP38410, BP Charpentier de marine","https://www.francecompetences.fr/recherche/rncp/38410/")],
["fr-job | France, shipwright: mostly the upkeep and restoration of boats, some new ones; studies the naval architect's plans, draws the boat at full size (épure), chooses moulded wood, plywood or solid wood, builds the skeleton, lays the planks, caulks, fits partitions, ladders and furniture | 1 | description | FR-CIDJ-CM",
"fr-yard | France, traditional yards generally have no more than about ten people; the shipwright mostly works in a team, and takes trainees and apprentices | 10 | people | FR-ISF-CM",
"fr-place | France, shipwright: mostly an employee of a boat builder or a maintenance yard; mostly in the workshop, at times outdoors on the quay; physical work in narrow spaces; hiring is rather rare, as composites replace wood | 1 | description | FR-CIDJ-CM",
"fr-bp | France, BP charpentier de marine, by apprenticeship; its holder traces, makes prototypes, runs a site and leads a team | 2 | years | FR-ISF-CM; FR-RNCP38410",
"fr-cap | France, CAP charpentier de marine, length; CAP and BP are mostly taken after a first diploma in wood | 2 | years | FR-ISF-CM",
"fr-learn | France, CAP charpentier de marine: tracing at full size, templates, machining, laying glass cloth and resin as reinforcement, fitting, screwing, riveting and gluing, planing and sanding the hull, caulking, repair; works under a more qualified person | 8 | skills | FR-RNCP38409",
"fr-lyc | France, schools listed for the CAP charpentier de marine: lycée Edmond Doucet (Équeurdreville-Hainneville), lycée de la mer (Gujan-Mestras), lycée Poinso-Chapuis (Marseille), and one in Quimper | 4 | schools | FR-ISF-CMF",
"fr-trad | France: no more than about fifteen yards build or repair wooden boats, out of more than 90,000 jobs in shipbuilding and repair; repair now exceeds building; when European rules limited fishing boats in the 1990s, the yards turned to pleasure craft and traditional boats | 15 | yards | FR-ISF-CM",
"fr-next | France, shipwright: may become team leader or set up a business | 2 | paths | FR-CIDJ-CM"])
p.r("works on the hull, the deck, the mast and all the large wooden pieces. Today these craftspeople hardly build new boats:\nthey restore fishing boats, traditional boats and pleasure craft.","draws the boat at full size from the architect's plans, builds its skeleton, lays the planks and caulks the seams. Most of the work is\nupkeep and restoration; a few boats are new.")
p.par("Who asks for it",r"""\paragraph{Fifteen yards.} No more than about fifteen French yards still build or repair wooden boats. When European rules limited the number of fishing boats, they turned to pleasure craft and traditional
boats. % ledger: boat:fr-trad""")
p.r("Its outline is drawn on thin plywood, and the new plank is sawn a little too\nlarge. % ledger: boat:fr-job, boat:fr-learn","Its outline is taken on a template, and the new plank is sawn a little too\nlarge. % ledger: boat:fr-learn")
p.r("the seams are\ncaulked. % ledger: boat:fr-job","the seams are\ncaulked. % ledger: boat:fr-learn")
p.r("then \\loc{BP} for those with two years of work & 2 y; 2 y","then \\loc{BP} as an apprentice & 2 y; 2 y")
p.par("What the French course teaches",r"""\paragraph{What the French course teaches.} The pupils trace the parts of a boat at full size and make templates. Then they machine and fit the parts, lay glass cloth and resin as reinforcement, sand the hull, caulk, and learn to
repair. The holder works under a more qualified person. % ledger: boat:fr-learn""")
p.r("A French holder of a wood diploma may take the boat course in one year instead of two.","In France most take the boat diplomas after a first one in wood.")
p.r("\\loc{lycée} Edmond Doucet, \\loc{lycée} Pierre Guéguin, \\loc{lycée} de la mer, among others","\\loc{lycées} Edmond Doucet (Équeurdreville-Hainneville), de la mer (Gujan-Mestras) and Poinso-Chapuis (Marseille); one school in Quimper")
p.par("France: many go on",r"""\paragraph{France: four schools.} The directory of French crafts lists four schools for the certificate, all by the sea. Two of them, Edmond Doucet and the \loc{lycée} de la mer, also teach the
\loc{BP}. % ledger: boat:fr-lyc""")
p.r("four schools for the certificate, all by the sea.","four schools for the certificate, all near the coast.")
p.r("A French shipwright works alone or in a team, in yards of about ten craftspeople at most.","French traditional yards have about ten people at most, and the shipwright mostly works in a team.")
p.r("In France\nmany traditional yards have closed, but the restoration of old sailing ships and classic pleasure boats supports the trade. % ledger: boat:us-jobs, boat:fr-trad","In France\nposts for shipwrights are rather rare, because composites replace wood. % ledger: boat:us-jobs, boat:fr-place")
p.r("The French shipwright can become foreman, then head of a yard, or set up alone.","The French shipwright can become team leader or set up alone. The \\loc{BP} prepares for running a site.")
p.r("ends, at \\eur{1037.45} a month. % ledger: boat:fr-next, boat:pt-rebo","ends, at \\eur{1037.45} a month. % ledger: boat:fr-next, boat:fr-bp, boat:pt-rebo")
p.rr("\\paragraph{Out of the boatyard.}","% ledger: boat:fr-next\n\n","")
p.r("some set up their own yard.} % ledger: boat:uk-env, boat:fr-next","some set up their own yard.} % ledger: boat:uk-env, boat:fr-place, boat:fr-next")
p.c=p.c.replace("two of them","two of them")
p.save()

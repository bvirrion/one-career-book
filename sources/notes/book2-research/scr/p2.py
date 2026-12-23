import sys; from patch import *
IF="https://www.institut-savoirfaire.fr/les-metiers-dart/"
IFS=lambda q:"https://www.institut-savoirfaire.fr/recherche-de-formation?keywords="+q+"&training_type=initial"
CAPS=("FR-CIDJ-CAP","CIDJ, Après la 3ème, pourquoi pas un CAP ?","https://www.cidj.com/s-orienter/apres-la-3eme/apres-la-3eme-pourquoi-pas-un-cap")
p=P("printing-press-operator","prpress")
p.after("The technician",r"""\paragraph{A bigger press.} In France an experienced operator moves to a more complex press, with four to eight colours, or becomes head of the workshop. % ledger: prpress:fr-next""")
p.r("The next step may be a BTS in the management of printing projects.","One possible next step is the \\loc{BTS} in communication projects.")
p.save()
# ---- 8 sewing
p=P("sewing-machinist","sewmac"); p.drop()
p.add([CAPS,("FR-SPF-ME","Savoir pour faire (committee of the French fashion and luxury industry), Mécanicienne couturière en confection (18 November 2022)","https://www.savoirpourfaire.fr/medias/metier-couturiere-confection"),
("FR-SPF-RE","Savoir pour faire, Recrutements: les branches Couture et Habillement","https://www.savoirpourfaire.fr/metiers-couture-habillement-recrutement"),
("FR-RNCP38729","France compétences, RNCP38729, bac pro Métiers de la couture et de la confection","https://www.francecompetences.fr/recherche/rncp/38729/"),
("FR-SEPR-C","SEPR (Lyon), bac pro Métiers de la couture et de la confection","https://www.sepr.edu/formations/bac-pro-metiers-de-la-couture-et-de-la-confection/"),
("FR-ISF-CO","Institut pour les Savoir-Faire Français, training directory, bac pro Métiers de la couture et de la confection",IFS("couture%20et%20de%20la%20confection"))],
["fr-job | France, sewing machinist (mécanicienne couturière en confection): does all or part of the operations that make a garment; assembles the fabrics on the sewing machine and checks the quality; patience, rigour, a good eye; asks for real technical skill | 1 | description | FR-SPF-ME",
"fr-cap | France, a CAP (here métiers de la mode) is prepared in two years after lower secondary, in a vocational lycée or as an apprentice | 2 | years | FR-CIDJ-CAP",
"fr-bac | France, bac pro Métiers de la couture et de la confection, length at the SEPR in Lyon, school route; 17 candidates registered in 2026, all routes together, 94.4 % passed; next step a BTS in fashion or work | 3 | years | FR-SEPR-C",
"fr-lyc | France, lycées listed for the bac pro, among them Heinlex (Saint-Nazaire), Léon Blum (Le Creusot), Jean Guéhenno (Fougères), François Clouet (Tours) | 4 | schools | FR-ISF-CO",
"fr-houses | France, holders of the bac pro sew for clothing, protective equipment, sport, medicine (lumbar belts, corsets, surgical drapes) and industry (tarpaulins, airbags, textile gaskets, packaging) | 5 | markets | FR-RNCP38729",
"fr-next | France, same diploma: may specialise as production inspector, cutting technician or production instructor; with further training production manager, pattern maker, prototype maker, workshop head | 7 | posts | FR-RNCP38729",
"fr-need | France, clothing branch: sewers, cutters, prototype makers and pattern makers are among the jobs firms struggle to fill; often permanent contracts; newcomers are accompanied on arrival | 4 | jobs | FR-SPF-RE"])
p.r("do","do") if False else None
p.r("% ledger: sewmac:fr-job, sewmac:us-tasks\n\\begin{itemize}","% ledger: sewmac:fr-job, indpay:nl-mitt-sew, sewmac:us-tasks\n\\begin{itemize}")
p.r("In series production each\nmachinist does one or a few of the seams, and the garment passes from table to table:","The machinist does the whole assembly, or only a part of\nit:")
p.r("sewmac:fr-job, indpay:nl-mitt-sew, sewmac:us-tasks","sewmac:fr-job, sewmac:us-tasks")
p.par("Several machines",r"""\paragraph{Several machines.} A Spanish course lists the machines: industrial sewing machines on one side, embroidery machines on the other. Cutting, marking and pressing are posts of their
own. % ledger: sewmac:es-cycle""")
p.par("More than clothes",r"""\paragraph{More than clothes.} The French diploma leads to workshops that make lumbar belts, corsets and surgical drapes, protective clothing, truck covers and even airbags. Among the firms that
wrote the British apprenticeship are Brook Taverner, David Nieper, DFS and Cameron Balloons. % ledger: sewmac:fr-houses, sewmac:uk-app-emp""")
p.par("One seam or the whole piece",r"""\paragraph{Real skill.} The French fashion industry presents the job as a technical one: it takes patience, rigour and a good eye, and the machinist checks the quality of the
assembly. % ledger: sewmac:fr-job""")
p.par("Who gives the orders",r"""\paragraph{Posts to fill.} In France sewers are among the workers the clothing firms struggle to find, with cutters, pattern makers and prototype makers. The contracts are often
permanent. % ledger: sewmac:fr-need""")
p.par("Helping out",r"""\paragraph{A repair.} A sewn item comes back to be mended. The machinist changes the needle or the setting, and sews it again. More than half of US operators say that an error has no serious
consequence. % ledger: sewmac:us-extra, sewmac:uk-tasks, sewmac:us-error""")
p.r(" Some French workshops run two shifts of eight hours, with frequent peaks of work.","")
p.un("fr-shift","fr-heavy")
p.r("\\glance{Hours}{38 to 42 hours a week in Britain; day work, or two teams, in France.} % ledger: sewmac:uk-hours, sewmac:fr-job","\\glance{Hours}{38 to 42 hours a week in Britain; 40 for most US operators, a quarter work more.} % ledger: sewmac:uk-hours, sewmac:us-week")
p.r("among them Adrien Testud, Camille Claudel, Diderot, Flora Tristan","among them Heinlex (Saint-Nazaire), Léon Blum (Le Creusot), Jean Guéhenno (Fougères) and François Clouet (Tours)")
p.rr("\\paragraph{France: most go on studying.}","% ledger: sewmac:fr-after, sewmac:fr-bac",r"""\paragraph{France: from preparation to control.} The three-year \loc{bac pro} teaches the pupil to prepare the post, to sew within the time given, to check the product and to improve the way the workshop is
run. % ledger: sewmac:fr-bac, sewmac:fr-bac-do""")
p.r("\\item \\textbf{Weight.} Some posts involve lifting: rolls of fabric, machine parts, irons. % ledger: sewmac:fr-heavy","\\item \\textbf{Posture.} A third bend or twist almost all the time. British guidance asks for seats that allow a good posture. % ledger: sewmac:us-bend, sewmac:uk-hse")
p.r("The repetition, and yet the work never stands still: products change with each season, and new machines and new rates have to be learnt.","The repetition, against the clock.")
p.r("% ledger: sewmac:fr-change, sewmac:us-pace, sewmac:us-rep","% ledger: sewmac:us-press, sewmac:us-pace, sewmac:us-rep")
p.par("A second machine",r"""\paragraph{Inside the workshop.} The holder of the French diploma may specialise in quality control, in cutting or in teaching others. With further training come pattern making, prototypes and the head of the
workshop. British machinists also become supervisors, trainers and production managers. % ledger: sewmac:fr-next, sewmac:uk-next""")
p.r("ledger: sewmac:us-entry, sewmac:uk-app, sewmac:fr-job, sewmac:es-cycle","ledger: sewmac:us-entry, sewmac:uk-app, sewmac:es-cycle")
p.r("\\glance{The job}{Sews clothes, linen, covers and other cloth goods in series on industrial machines; often one step of the garment.}","\\glance{The job}{Sews clothes, covers and other cloth goods on industrial machines; the whole assembly or a part of it.}")
p.r("sewmac:uk-app, sewmac:fr-job, indrt:br-fic-costur, sewmac:fr-bac","sewmac:uk-app, sewmac:in-hire, indrt:br-fic-costur, sewmac:fr-bac")
p.r("% ledger: sewmac:fr-job, sewmac:uk-app, sewmac:es-cycle","% ledger: indpay:pt-vest-car, sewmac:uk-app, sewmac:es-cycle")
p.r("sewmac:in-hire","indpay:pt-vest-car")
p.c=p.c.rstrip()+'\nR+=["fr-bac-do | France, same diploma: organises and sets the post, prepares the operations, makes the products within the time given and checks them, takes part in improving production | 4 | activities | FR-RNCP38729"]\n'
p.save()
# ---- 9 tailor
p=P("tailor-and-dressmaker","tailor"); p.drop()
p.add([CAPS,("FR-ISF-TL","Institut pour les Savoir-Faire Français, job sheet Tailleur",IF+"mode-et-accessoires/tailleur"),
("FR-ISF-CF","Institut pour les Savoir-Faire Français, job sheet Couturier, couturier flou",IF+"mode-et-accessoires/couturier-couturier-flou"),
("FR-ISF-TV","Institut pour les Savoir-Faire Français, training directory, CAP Métiers de la mode, vêtement tailleur",IFS("v%C3%AAtement%20tailleur")),
("FR-RNCP42125","France compétences, RNCP42125, CAP Métiers de la mode, vêtement tailleur","https://www.francecompetences.fr/recherche/rncp/42125/")],
["fr-job | France, tailor: makes entirely by hand suits, waistcoats, dinner jackets and coats, mostly for men, at times suits for women | 1 | description | FR-ISF-TL",
"fr-flou | France, couturier flou: specialist of women's clothes, supple creations in flowing fabrics; pattern, cut, tacking, assembly, sewing, finishing; mostly in haute couture | 1 | description | FR-ISF-CF",
"fr-cap | France, CAP métiers de la mode, vêtement tailleur, length; then BP vêtement sur mesure, tailor for men or for women, 2 years; complementary tailoring course at the lycée Paul Poiret (Paris), 1 year | 2 | years | FR-ISF-TL",
"fr-cap-do | France, same CAP: structured clothes close to the body (jackets, coats, skirts, trousers), in cloth often stiffened with interlining; the holder cuts, assembles, presses and finishes, in ready-to-wear, couture or craft firms | 4 | operations | FR-RNCP42125",
"fr-lyc | France, schools listed for the CAP vêtement tailleur, among them the lycées Victor Lépine (Caen), Albert de Mun (Paris), Flora Tristan (Montereau), Vincent de Paul (Avignon), Toulouse-Lautrec (Bordeaux) | 5 | schools | FR-ISF-TV",
"fr-shops | France, tailors: about 10,000 in the 1950s; today 150 workshops counted by the federation of master tailors, mostly in the large cities and above all in Paris; a few Paris workshops have 10 to 30 workers, the others are very small firms | 150 | workshops | FR-ISF-TL",
"fr-status | France, tailor: a trained tailor needs five to ten years of practice in a workshop; most are employees of a workshop; an experienced one may work independently, by founding or taking over a firm | 5--10 | years | FR-ISF-TL",
"fr-split | France, tailors who work at home as maker of trousers (culottier), waistcoats (giletier) or buttonholes (boutonnieriste) are paid by the piece | 3 | posts | FR-ISF-TL",
"fr-clients | France, clients of the tailors: wealthy foreigners, bankers, lawyers, politicians, people in the media, men who value the craft; couture houses have their own tailoring workshop; theatres and operas have theirs for costumes | 4 | clients | FR-ISF-TL",
"fr-margin | France, tailors: petite mesure adapts an existing pattern to the client's measurements, grande mesure draws a pattern for the client's own build; industrial half-measure has grown since the 1990s | 3 | services | FR-ISF-TL"])
p.r("In France the \\loc{tailleur} makes men's clothes and the \\loc{couturier flou} women's. % ledger: tailor:fr-job","In France the \\loc{tailleur} makes suits and coats, mostly for men, entirely by hand. The \\loc{couturier flou} makes supple clothes for women, in flowing fabrics. % ledger: tailor:fr-job, tailor:fr-flou")
p.par("A chain of specialists",r"""\paragraph{A chain of specialists.} Some French tailors make only trousers, only waistcoats or only buttonholes. They work at home for the workshops and are paid by the
piece. % ledger: tailor:fr-split""")
p.par("Dozens of hours",r"""\paragraph{Two ways to measure.} In the \loc{petite mesure} a ready pattern is adapted to the client. In the \loc{grande mesure} the pattern is drawn for one body alone, with its slopes and
curves. % ledger: tailor:fr-margin""")
p.r("drawn for one body alone, with its slopes and\ncurves.","drawn for one body\nalone.")
p.par("Who comes to the shop",r"""\paragraph{Who comes to the shop.} The clients of French tailors are well-off visitors from abroad, and bankers, lawyers or politicians whose work asks for a good suit. Couture houses have tailoring
workshops of their own, and so have operas and theatres. % ledger: tailor:fr-clients""")
p.r(" In France this work brings more business than new suits. % ledger: tailor:us-tasks, tailor:fr-shops"," % ledger: tailor:us-tasks")
p.par("Before a delivery",r"""\paragraph{Before a delivery.} The last adjustments are made and the garment is pressed. 79\,\% of US tailors feel time pressure every
day. % ledger: tailor:uk-tasks, tailor:us-press""")
p.r("% ledger: tailor:fr-job, tailor:uk-dress","% ledger: tailor:uk-tasks, tailor:uk-dress")
p.par("France: school or workshop",r"""\paragraph{France: school, then the workshop.} The two-year \loc{CAP} teaches structured clothes: cutting, assembling, pressing, finishing. The lycée Paul Poiret, in Paris, adds a year for tailoring. Then come five to ten
years of practice before a tailor masters the craft. % ledger: tailor:fr-cap, tailor:fr-cap-do, tailor:fr-status""")
p.r("vocational \\loc{lycées} and apprentice centres &","\\loc{lycées} Victor Lépine (Caen), Albert de Mun (Paris), Flora Tristan (Montereau), Vincent de Paul (Avignon), Toulouse-Lautrec (Bordeaux), among others &")
p.r("% ledger: elec:fr-affelnet, tailor:fr-after","% ledger: elec:fr-affelnet, tailor:fr-lyc")
p.r("\\loc{CAP métiers de la mode}, option \\loc{vêtement tailleur} or \\loc{vêtement flou} & 2 y &","\\loc{CAP métiers de la mode, vêtement tailleur}, then \\loc{BP vêtement sur mesure} & 2 y; 2 y &")
p.r("% ledger: tailor:fr-cap\n","% ledger: tailor:fr-cap, elec:fr-affelnet\n")
p.par("The shop's own account",r"""\paragraph{Paid by the piece.} The French makers of trousers, waistcoats and buttonholes who work at home are paid for each piece. A British dressmaker gives the customer a price before starting, from the cost and the
time. % ledger: tailor:fr-split, tailor:uk-dress""")
p.r("Over half sit for more than half the day. In France tailors also\nstand for long. % ledger: tailor:us-sit, tailor:fr-cond","Over half sit for more than half the\nday. % ledger: tailor:us-sit")
p.par("What is hard",r"""\paragraph{What is hard.} The cut decides everything, and cloth cut too short cannot be put back: for two tailors in three exactness is extremely important. Customers are not always pleased, and half of the tailors meet angry or unpleasant people a few times a
year. % ledger: tailor:us-exact, tailor:us-angry""")
p.par("Where the work is",r"""\paragraph{Where the work is.} France had some \num{10000} tailors in the 1950s. Today it has about 150 workshops, most of them in the large cities and above all in Paris. A few have 10 to 30 workers; the others are very
small. % ledger: tailor:fr-shops""")
p.par("A shop of one's own",r"""\paragraph{A shop of one's own.} Most French tailors are employees of a workshop. With experience some found a firm or take one over. In Britain tailors also work
freelance. % ledger: tailor:fr-status, tailor:uk-next""")
p.r("\\glance{Status}{Often self-employed; or employee of a workshop, a fashion house, a shop, a theatre.}","\\glance{Status}{Employee of a workshop, a fashion house or a theatre; some have their own shop.}")
p.r("% ledger: tailor:fr-status, tailor:uk-dress}","") if False else None
p.save()

exec(open("/tmp/claude-1000/s/466890632937/scratchpad/book2/scr/ed.py").read())
load("tailor-and-dressmaker")
line("Portugal & \\loc{Modista","Portugal & \\loc{Modista de Atelier} (level 4), as a \\loc{curso profissional}; \\loc{Alfaiataria} (level 5) & 3 y; \\num{1200}--\\num{1675} h & 9th year completed; age 18 and 12th year completed \\\\ % ledger: indrt:pt-cnq-tailor, elec:pt-cp, indrt:pt-modatex5")
line("Brazil & short course","Brazil & short course \\loc{Alfaiate} or \\loc{Costureiro} & 240 h; 160 h & primary school completed; second stage of primary school begun \\\\ % ledger: indrt:br-fic-alfaiate, indrt:br-fic-alfaiate-min, indrt:br-fic-costur, indrt:br-fic-costur-min")
line("Saudi Arabia & hire","Saudi Arabia & technical college programme in fashion design, or hire as a craftsman & 2.5 y & upper secondary certificate for the college \\\\ % ledger: indrt:sa-tvtc-maj, elec:sa-tvtc-col, indpay:sa-def")
line("Portugal & courses","Portugal & MODATEX, the training centre of the textile and clothing industries & for its level 5 courses, age 18 and the 12th year \\\\ % ledger: indrt:pt-modatex5")
line("Saudi Arabia & the workshop","Saudi Arabia & technical colleges of the TVTC; the workshop & \\nodata \\\\ % ledger: indrt:sa-tvtc-maj, indpay:sa-def")
before("\\paragraph{Dozens of hours.}","""\\paragraph{A chain of specialists.} A suit can pass through many hands. In French workshops the cutter chalks and cuts, another worker prepares pockets and linings, and the
\\loc{apiéceur} assembles. Trousers, waistcoats and even buttonholes have their own
specialists. % ledger: tailor:fr-split

""")
before("\\input{parts/book2/people/tail","""\\paragraph{Who comes to the shop.} Some customers find no size that fits in ordinary shops; others dress for a wedding or a reception. Fashion houses also hand work out, and
theatres order costumes. % ledger: tailor:fr-clients

""")
before("\\paragraph{A price.} A new","""\\paragraph{Changing the style.} Not every alteration is about size. An old jacket gets narrower lapels and less padding, a pair of trousers a tapered leg. The proportions of the garment have to
survive the change. % ledger: tailor:us-alter

""")
before("\\section{Pay by experience}","""\\paragraph{Portugal: two levels.} The vocational course for dressmakers takes three years after the 9th year of school. Tailoring is taught one level higher, to adults who have finished
secondary school; a course of \\num{1675} hours holds more than 675 hours in a firm. % ledger: elec:pt-cp, indrt:pt-cnq-tailor, indrt:pt-modatex5

""")
before("\\paragraph{Accidents in figures.}","""\\paragraph{What is hard.} The smallest mistake can undo several hours of work. New fabrics are sometimes harder to sew than wool or cotton, and the tailor has to learn them as they
come. % ledger: tailor:fr-error, tailor:fr-newcloth

\\paragraph{Rooms and hours.} 83\\,\\% of US tailors work every day in heated or cooled rooms. The schedule is regular for 75\\,\\% and seasonal for
13\\,\\%. % ledger: tailor:us-air, tailor:us-sched

""")
before("\\paragraph{Master tailor.}","""\\paragraph{Where the work is.} France has about 150 workshops of master tailors, most of them in Paris and the large cities. A few have several dozen sewers; the others often have no employee.
Alterations give more work: clothes shops, department stores and dry cleaners hire for them. % ledger: tailor:fr-shops, tailor:fr-paris

""")
save()
load("sewing-machinist")
line("Portugal & \\loc{Costureiro","Portugal & \\loc{Costureiro/a} (level 2), or trainee in a firm & up to 2 y & from age 15, with six years of schooling or less \\\\ % ledger: indrt:pt-cnq-sewing, indrt:pt-cef, indpay:pt-vest-car")
line("Brazil & short courses","Brazil & industrial apprenticeship \\loc{Confecção do Vestuário}; short course \\loc{Costureiro Industrial do Vestuário} & 911 h; 200 h & age 16 to 22; second stage of primary school begun \\\\ % ledger: indrt:br-senai-mg-vest, indrt:br-fic-costind, indrt:br-fic-costur-min")
line("Brazil & schools that","Brazil & SENAI schools of Juiz de Fora and Patos de Minas (Minas Gerais) & 47 places in 2026; tests of Portuguese and mathematics \\\\ % ledger: indrt:br-senai-mg-vest, indrt:br-senai-mg-test")
before("\\input{parts/book2/people/sew","""\\paragraph{Who gives the orders.} France has about 200 fashion houses. They pass part of the sewing on to smaller workshops, which also work for ready-made clothes, the army, hospitals and
sport. % ledger: sewmac:fr-houses

""")
before("\\paragraph{The check.}","""\\paragraph{Small parts.} The next bundle needs more than a seam: an elastic, a zip, a row of buttons. Loose threads are cut, and the number of finished pieces is written
down. % ledger: sewmac:us-extra

\\paragraph{Helping out.} A colleague is behind with an order. The team leader sends help, and the experienced machinist shows a newcomer the basic
movements. % ledger: sewmac:fr-help

""")
before("\\section{Pay by experience}","""\\paragraph{Brazil: two classes.} In Minas Gerais the industry's training service SENAI offers 47 apprenticeship places in garment making for 2026, 22 in Juiz de Fora and 25 in Patos de Minas. The course
lasts 911 hours and is free. % ledger: indrt:br-senai-mg-vest, indrt:br-senai-mg-test

""")
before("\\paragraph{Accidents in figures.}","""\\paragraph{What is hard.} The repetition, and yet the work never stands still: products change with each season, and new machines and new rates have to be learnt. For a quarter of US operators the
machine sets the pace. % ledger: sewmac:fr-change, sewmac:us-pace, sewmac:us-rep

\\paragraph{Irregular hours.} A third of US operators have an irregular schedule. Some French workshops run two shifts of eight hours, and peaks of orders are
frequent. % ledger: sewmac:us-sched, sewmac:fr-shift, sewmac:fr-heavy

""")
before("\\paragraph{Samples.}","""\\paragraph{A second machine.} The first step up is another machine. After some years a French sewer may lead a team, check quality, or move to luxury garments and assemble them from the first
step to the last. % ledger: sewmac:fr-next

""")
save()

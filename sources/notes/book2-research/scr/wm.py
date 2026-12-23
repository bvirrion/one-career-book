import sys
def load(s):
    global t,p; p=f"parts/book2/careers/{s}.tex"; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
def line(start,new):
    global t
    L=t.split("\n"); k=[i for i,l in enumerate(L) if l.startswith(start)]
    assert len(k)==1,(start,len(k)); L[k[0]]=new; t="\n".join(L)
def save(): open(p,"w").write(t)
load("upholsterer")
rep("Padded furniture burns easily, so fabrics and fillings fall under flammability rules. In England an advanced\nupholsterer has to know them.","Upholstered furniture falls under flammability rules, and in England an advanced\nupholsterer has to know them.")
rep("Buttons, trims and a row of nails go on last.","Buttons and trims go on last.")
rep("The programme goes from\nhand stitches and cushions to armchairs","The programme goes from\nhand stitches to armchairs")
rep("A mistake in the cutting shows, and it costs fabric or leather. In a hide the upholsterer has to spot scratches, stains, burns\nand water marks before the first cut.","In a hide the upholsterer has to spot scratches, stains, burns\nand water marks, and still find a way to use the leather.")
save()
load("wood-machinist")
line("Brazil & short course","Brazil & industrial apprenticeship \\loc{Marcenaria}; short course \\loc{Operador de Máquinas de Marcenaria} & 911 h; 160 h & age 16 to 22; the first years of primary school \\\\ % ledger: indrt:br-senai-mg-marc, indrt:br-fic-marcmaq, indrt:br-fic-marcmaq-min")
line("Portugal & hire as","Portugal & courses for young people of level 2; hire as a second-class machine operator & --- & from age 15, with six years of schooling or less \\\\ % ledger: indrt:pt-cef, indpay:pt-mad")
line("Brazil & schools that","Brazil & SENAI schools of Contagem and Ubá (Minas Gerais) & 62 places in cabinetmaking in 2026; tests of Portuguese and mathematics \\\\ % ledger: indrt:br-senai-mg-marc, indrt:br-senai-mg-test")
rep("\\paragraph{The sawmill.}","""\\paragraph{After the machine.} In a small factory the same person may do more than cut. The English standard for wood products includes sanding, gluing,
painting, fitting locks and glass, and packing. % ledger: woodmac:uk-dutymore

\\paragraph{Knowing the material.} Solid wood, plywood and fibreboard behave differently under the cutter. The operator learns the kinds of wood, the order of
sanding grits, and which glue holds what. % ledger: woodmac:uk-know

\\paragraph{The sawmill.}""")
rep("\\section{How selective it is, and where to study}","""\\paragraph{Starting without a course.} In Britain a labourer on a building site or an assistant in a furniture firm can be trained at the machines and then
specialise. In the US most posts ask for a high-school diploma, and a few months to a year of
practice. % ledger: woodmac:uk-assist, woodmac:us-entry

\\section{How selective it is, and where to study}""")
rep("\\section{Pay by experience}","""\\paragraph{Spain: a pass is often enough.} In 2025 the last pupil admitted to the course had 5.00 out of 10, the pass mark, in Córdoba, Cádiz and Granada. The highest
cut-off found was 6.33, in Barcelona. % ledger: indrt:es-cut-cma, indrt:es-cut-cmb

\\paragraph{Netherlands: one in four does not finish.} The course for machine operators in the furniture industry takes two to three years. 74\\,\\% of the students leave with the
diploma. % ledger: indrt:nl-mo

\\section{Pay by experience}""")
rep("\\item \\textbf{Standing and repeating.}","""\\item \\textbf{Heat and cold.} 92\\,\\% work in halls without climate control. A quarter have very hot or very cold air every
day. % ledger: woodmac:us-hot, woodmac:us-temp
\\item \\textbf{Standing and repeating.}""")
rep("\\paragraph{Accidents in figures.}","""\\paragraph{The dangerous machines.} The British code counts as high-risk every machine fed by hand. Circular saws, band saws, surface planers and spindle moulders are on the list
however the wood is fed. % ledger: woodmac:uk-mach18

\\paragraph{What is hard.} The work is monotonous and exact at once: 55\\,\\% call exactness extremely important, and half are under time pressure every day.
Others depend on it too: 37\\,\\% carry a very high responsibility for the safety of their
colleagues. % ledger: woodmac:us-exact, woodmac:us-press, woodmac:us-repeat, woodmac:us-resp

\\paragraph{How automatic it is.} Computer control has not emptied the workshops. 24\\,\\% of US operators say that their job is not automated at all, and 48\\,\\% only
slightly. % ledger: woodmac:us-auto

\\paragraph{Accidents in figures.}""")
rep("\\paragraph{Leading the machine shop.}","""\\paragraph{What changes with experience.} The Dutch agreement shows the steps: a machine operator A, then an operator B, then the wood machinist, two groups above the
start. % ledger: indpay:nl-ibm-posts

\\paragraph{Leading the machine shop.}""")
rep("The careers service gives \\gbp{23000} for a beginner and \\gbp{31000} for an experienced\nmachinist. % ledger: woodmac:uk-ncs","""The careers service gives \\gbp{23000} for a beginner and \\gbp{31000} for an experienced
machinist. % ledger: woodmac:uk-ncs

\\paragraph{The French sawmill.} A beginner at the controls of a sawmill earns from \\eur{1897} a month. % ledger: woodmac:fr-start""")
save()

p="parts/book2/careers/upholsterer.tex"; t=open(p).read()
def after(a,new):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,a+new)
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
import re
L=t.split("\n")
def line(start,new):
    k=[i for i,l in enumerate(L) if l.startswith(start)]
    assert len(k)==1,(start,len(k)); L[k[0]]=new
line("Spain & \\loc{Tapicería y Cortinaje}","Spain & \\loc{Tapicería y Cortinaje} (basic vocational title) & \\num{2000} h & age 15 to 17, from the third year of lower secondary \\\\ % ledger: indrt:es-tap, indrt:es-gb-entry")
line("Brazil & hire as an upholsterer","Brazil & industrial apprenticeship \\loc{Estofamento de Móveis}, or hire as a helper & 911 h & age 16 to 22; at least the last year of primary school \\\\ % ledger: indrt:br-senai-mg-estof, indrt:br-senai-mg-req, indpay:br-sc-est")
line("Spain & schools with the basic title","Spain & schools with the basic title & proposal of the teachers or request of the family \\\\ % ledger: indrt:es-tap, indrt:es-gb-entry")
line("Brazil & the workshop","Brazil & SENAI school of Ubá (Minas Gerais) & 22 places in 2026; tests of Portuguese and mathematics \\\\ % ledger: indrt:br-senai-mg-estof, indrt:br-senai-mg-test")
line("India & firms with apprentices","India & firms with apprentices, and industrial training institutes for the basic training & \\nodata \\\\ % ledger: indrt:in-ats-uph")
t="\n".join(L)
after("\\paragraph{Knowing the styles.}","")
rep("\\input{parts/book2/people/upholsterer}","""\\paragraph{Vehicles.} The Indian curriculum describes the vehicle upholsterer as a job of its own. It covers the seats of cars, buses,
railway coaches and aircraft, the lining of roofs and doors, and the layers that keep out sound and
draughts. % ledger: indrt:in-ats-uphj, indrt:in-ats-uphh

\\paragraph{Rules on fire.} Padded furniture burns easily, so fabrics and fillings fall under flammability rules. In England an advanced
upholsterer has to know them. % ledger: uphol:uk-fire

\\paragraph{Advice and prices.} In a workshop open to the public, the upholsterer also talks over fabrics, colours and styles, and says
what the work will cost. Some decorate whole rooms together with interior designers. % ledger: uphol:us-customers

\\input{parts/book2/people/upholsterer}""")
rep("\\paragraph{At a customer's home.}","""\\paragraph{Finishing.} Buttons, trims and a row of nails go on last. Cut edges have been bound so that they do not fray, and the hours spent are
written down for the bill. % ledger: uphol:us-finish, uphol:us-customers

\\paragraph{At a customer's home.}""")
rep("\\section{Pay by experience}","""\\paragraph{What an Indian apprentice covers.} The two years count \\num{1000} hours of basic training and \\num{3120} in the firm. The programme goes from
hand stitches and cushions to armchairs and sofas with rolled arms, then to the seats of auto-rickshaws, cars, trucks and railway
coaches. % ledger: indrt:in-ats-uphh

\\paragraph{Brazil: a class in a furniture town.} In Minas Gerais the industry's training service SENAI runs one upholstery class, in Ubá, with 22
places for 2026. Pupils are 16 to 22 years old, and the course is free. % ledger: indrt:br-senai-mg-estof, indrt:br-senai-mg-test

\\section{Pay by experience}""")
rep("\\paragraph{A side business.}","""\\paragraph{The first pay.} The French careers service gives \\eur{1897} a month for a beginner. % ledger: uphol:fr-start

\\paragraph{A side business.}""")
rep("\\item \\textbf{Loads.}","""\\item \\textbf{Close to the floor.} 58\\,\\% kneel, crouch or stoop about half the time. % ledger: uphol:us-kneel
\\item \\textbf{Loads.}""")
rep("\\paragraph{Accidents in figures.}","""\\paragraph{What is hard.} A mistake in the cutting shows, and it costs fabric or leather. In a hide the upholsterer has to spot scratches, stains, burns
and water marks before the first cut. 48\\,\\% of US upholsterers call exactness extremely important in their
work. % ledger: uphol:uk-leather, uphol:uk-hides, uphol:us-exact

\\paragraph{What is calm.} The hours are regular for 89\\,\\%, and for half no machine sets the pace. 62\\,\\% work every day in heated or cooled
rooms. % ledger: uphol:us-sched, uphol:us-pace, uphol:us-air

\\paragraph{Accidents in figures.}""")
rep("\\paragraph{Leading a workshop.}","""\\paragraph{What changes with experience.} A beginner prepares and cuts parts to a specification. An advanced upholsterer writes the specification, gives the
estimate and follows a piece from the idea to the finished chair. % ledger: uphol:uk-lead, uphol:uk-job

\\paragraph{Leading a workshop.}""")
open(p,"w").write(t)

import re
exec(open("/tmp/claude-1000/s/466890632937/scratchpad/book2/scr/ed.py").read())
load("cabinetmaker-and-furniture-maker")
m=re.search(r"France counted \\num\{12449\} furniture firms in 2021, 96\\,\\% of them with fewer than ten\s+employees\.",t); assert m
t=t.replace(m.group(0),"France counted \\num{12449} furniture firms in 2021."); save()
load("sewing-machinist")
m=re.search(r"\\paragraph\{One region, two wages\.\}.*?\n\n",t,re.S); t=t.replace(m.group(0),"")
m=re.search(r"\\paragraph\{Irregular hours\.\}.*?\n\n",t,re.S); t=t.replace(m.group(0),"")
i=t.index("\\paragraph{The week.}"); print(t[i:i+420])
save()

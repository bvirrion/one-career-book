"""nums.py slug…  prose numbers 1,234(.56) -> \\num{1234.56} in src/<slug>.txt"""
import re,sys
for s in sys.argv[1:]:
    p=f"src/{s}.txt"; o=[]; n=0
    for l in open(p):
        if not l.startswith("@note"):
            l,k=re.subn(r'(?<![\d{.,])(\d{1,3}(?:,\d{3})+(?:\.\d+)?)(?![\d,])',lambda m:"\\num{"+m.group(1).replace(",","")+"}",l); n+=k
        o.append(l)
    open(p,"w").writelines(o); print(s,n)

"""chapter ends (lines on the last page) and names on more than two pages of a chapter. Use: pages.py <text of the PDF>"""
import re,sys,collections
P=open(sys.argv[1],encoding='utf8').read().split('\f')
st=[i for i,p in enumerate(P) if re.search(r'^\s*Chapter \d+\s*$',p,re.M) or re.search(r'^\s*CHAPTER \d+\s*$',p,re.M)]
print(len(st),'chapters')
def n(p): return len([l for l in p.split('\n') if l.strip()])
name=lambda i: re.sub(r'\s+',' ',' '.join(l for l in P[i].split('\n') if l.strip())[:60])
for a,b in zip(st,st[1:]+[len(P)]):
    e=b-1
    while e>a and n(P[e])<2: e-=1
    if n(P[e])<9: print('SHORT END p',e+1,n(P[e]),name(a))
NM=re.compile(r"State Bank of India|ABN AMRO|Rabobank|New Jersey|Calif(?:ornia|or-)|New Mexico|UWV|San Antonio|Bank Central Asia|Union Bank|Oxfordshire|Handelsbanken|Washington|Vanderlande|EQT|Oregon|Bolbec|Hampton|Long Beach|NFU Mutual|Univé|PGGM|BNG|ASN Bank|KPMG|EY\b|Zurich|GIC Re|DocuSign|Goldman|JPMorgan|Bank of England|Maryland|Ventura|FBI|Baltimore|HSBC|Swiss Re|Aon|Lloyd|Univers\w+ Utrecht|Maassluis|Rotterdam")
for a,b in zip(st,st[1:]+[len(P)]):
    C=collections.defaultdict(set)
    for i in range(a,b):
        for m in NM.finditer(P[i]): C[m[0]].add(i+1)
    B={k:sorted(v) for k,v in C.items() if len(v)>2}
    if B: print(a+1,name(a)[:45],B)

"""dup.py : inside each chapter of Book 3, repeated paragraph titles and near-equal sentences"""
import re,os,collections
C={'France','Netherlands','Spain','Portugal','Brazil','India','Indonesia','Saudi Arabia','United States','United Kingdom','California','England'}
for f in sorted(os.listdir('parts/book3/careers')):
    t=open('parts/book3/careers/'+f).read()
    c=collections.Counter(re.findall(r'\\paragraph\{([^}]*)\}',t))
    d=[k for k,v in c.items() if v>1 and k.rstrip('.?') not in C]
    t=re.sub(r'(?s)\\begin\{(omfigure|dated|ataglance)\}.*?\\end\{\1\}','',re.sub(r'%.*','',t).replace('\\,\\','%'))
    S=[]
    for x in re.split(r'(?<=[.?!])\s|\n\n|\\item',t):
        w=[y for y in re.findall(r"[a-z0-9]+",re.sub(r'\\(paragraph|textbf|loc)\{[^}]*\}','',x).lower()) if len(y)>3]
        if 5<=len(w)<60: S.append((set(w),' '.join(x.split())))
    nd=[(a[1],b[1]) for i,a in enumerate(S) for b in S[i+1:] if len(a[0]&b[0])/min(len(a[0]),len(b[0]))>=.7]
    if d or nd: print('##',f[:-4],d); [print('   ',a[:170],'\n      ||',b[:170]) for a,b in nd[:8]]

"""gaps.py dir : from 50-dpi grey renders, pages with an empty band inside or a short foot"""
import sys,glob,re,subprocess
def rows(f):
    b=open(f,'rb').read(); m=re.match(rb'P5\s+(\d+)\s+(\d+)\s+(\d+)\s',b); w,h=int(m[1]),int(m[2]); d=b[m.end():]
    return h,[min(d[k*w:(k+1)*w])<200 for k in range(h)]
ch={}
fs=sorted(glob.glob(sys.argv[1]+'/e-*.pgm'))
import collections
txt=subprocess.run(['pdftotext','-layout',sys.argv[2],'-'],text=True,capture_output=True).stdout.split('\f')
start={i:int(m[1]) for i,t in enumerate(txt) if (m:=re.match(r'\s*Chapter (\d+)\s*\n',t))}
ends={i-1 for i in start}; cur=None
for i,f in enumerate(fs):
    cur=start.get(i,cur)
    if cur is None: continue
    H,ink=rows(f); y=[k for k in range(H) if ink[k] and H*0.075<k<H*0.92]
    if not y: print('EMPTY',i-19,cur); continue
    g=[(b-c,c) for c,b in zip(y,y[1:])]; m=max(g); foot=H*0.915-y[-1]
    fl=[]
    if i not in start and m[0]>45: fl.append(f'gap {m[0]/H:.2f}@{m[1]/H:.2f}')
    if foot/H>0.18 and i not in ends: fl.append(f'foot {foot/H:.2f}')
    L=[l for l in txt[i].split('\n') if l.strip()]
    if len(L)>1 and re.match(r'\s*\d+\.\d+\s{2,}[A-Z]',L[-2]) : fl.append('HEADING LAST')
    if fl: print(f'p{i-19} ch{cur}',*fl)

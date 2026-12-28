import sys,re
sys.path.insert(0,'/tmp/claude-1000/s/970553487341/scratchpad/book10a/scripts')
from t import txt
for p in sys.argv[1:]:
    L=[l.strip() for l in txt(p).split('\n') if l.strip()]
    print('=====',p.split('/')[-1], next((l for l in L if 'alary' in l or 'alarial' in l),''))
    num=re.compile(r'^[£$€R]*\s?[\d.,]+$')
    out=[];i=0
    while i<len(L):
        if i+3<len(L) and not num.match(L[i]) and all(num.match(L[i+k]) for k in (1,2,3)):
            print(L[i],'|',' | '.join(L[i+1:i+4])); i+=4
        else: i+=1

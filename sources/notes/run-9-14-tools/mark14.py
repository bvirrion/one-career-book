"""mark14.py a|b < lines 'lineno STATUS text': change the first word OPEN of that line of the findings file to 'STATUS (text)'."""
import sys,os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
f=f'{R}/book14-step3-findings-{sys.argv[1]}.md'; t=open(f,encoding='utf8').read().split('\n'); n=0
for l in sys.stdin:
    if not l.strip(): continue
    k,s,x=l.strip().split(' ',2); rng=range(int(k.split('-')[0]),int(k.split('-')[-1])+1)
    for i in rng:
        if t[i-1].startswith('OPEN |'): t[i-1]=f'{s} ({x})'+t[i-1][4:]; n+=1
        else: print('not open',i,t[i-1][:60])
open(f,'w',encoding='utf8').write('\n'.join(t)); print(n,'marked;',sum(l.startswith('OPEN |') for l in t),'open')

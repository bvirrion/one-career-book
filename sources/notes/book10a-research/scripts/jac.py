import sys,re
for n in sys.argv[1:]:
    L=[l.strip(' |') for l in open(f'/tmp/claude-1000/s/970553487341/scratchpad/book10a/dl/x/{n}/f.txt').read().split('\n')]; L=[l for l in L if l]
    a=next((i for i,l in enumerate(L) if l.startswith('Location:')),0); b=next((i for i,l in enumerate(L) if l.startswith('Share on social')),len(L))
    print('#####',n,L[0][:90],'::',re.sub(r'(£|&)',r'\1',' / '.join(L[a:b]))[:int(2600)])

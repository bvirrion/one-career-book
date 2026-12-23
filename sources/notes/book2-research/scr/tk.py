import sys,re
for s in sys.argv[1:]:
    L=[l.strip() for l in open(f'dl/o_{s}.txt') if l.strip()]
    i=[k for k,l in enumerate(L) if re.match(r'Tasks?$|Tasks',l)]
    # tasks: long lines ending with '.' starting with a verb after heading
    T=[]
    for k,l in enumerate(L):
        if l.endswith('.') and 30<len(l)<330 and l not in T and not re.search(r'O\*NET|occupation|website|Share',l): T.append(l)
    print('==',s); print('\n'.join('- '+t for t in T[:46]))

import sys,re
D='/tmp/claude-1000/s/970553487341/scratchpad/d/'
for s in sys.argv[1:]:
    L=open(D+s+'.txt',encoding='utf8').read().split('\n'); out=[];mode='top'
    for l in L:
        if '§{' in l: 
            mode={'The job':'job','A working day':'day','Pay by experience':'pay','Routes in':'r','Where it leads':'lead'}.get(l.split('§{')[1].rstrip('}'),'x'); n=0
        if l.startswith('PAY'): mode='all'
        n=globals().get('n',0)
        if mode=='all' or l.startswith('######') or mode in('day','pay') or 'TIKZ' in l: out.append(l);continue
        if mode=='job':
            k=globals().setdefault('k',{});k[s]=k.get(s,0)+1
            if k[s]<=2 or re.search(r'{>|apart|[Nn]eighbour|[Nn]ot the|differ|banker|analyst|trader|manager',l): out.append(l)
    print('\n'.join(out))

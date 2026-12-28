import re,sys,glob,os
cc={'France':'fr','Netherlands':'nl','Spain':'es','Portugal':'pt','Brazil':'br','India':'in','Indonesia':'id','Saudi Arabia':'sa','United States':'us','United Kingdom':'uk'}
W=int(sys.argv[1])
cur=None;D={}
for l in open('/tmp/claude-1000/s/970553487341/scratchpad/book14/cells.txt'):
    if l.startswith('##'): cur=l.split()[1];D[cur]=[]
    elif cur and re.match(r'\d',l): D[cur].append(l.rstrip())
for s in sys.argv[2:]:
    print('####',s)
    cs=[]
    for l in D[s]:
        print(l[:240]); m=re.match(r'\d+\w ([A-Z][a-zA-Z ]+):',l)
        if m and cc.get(m[1]) and cc[m[1]] not in cs: cs.append(cc[m[1]])
    for l in open('sources/ledger/'+s+'.md'):
        m=re.match(r'\| (\w+):(\w\w)-(\S+) \| (.*?) \|',l)
        if m and m[2] in cs and '-est' not in l[:40] and not re.match(r'pay|wage|task|calc|scale|spine|step',m[3]):
            print(f' {m[1]}:{m[2]}-{m[3]} {m[4][:W]}')

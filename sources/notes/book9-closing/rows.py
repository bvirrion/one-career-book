"""rows.py <slug>: own ledger rows without estimates, plus shared rows cited in the chapter; short."""
import re,sys,glob
s=sys.argv[1];L=[l for l in open(f'sources/ledger/{s}.md',encoding='utf8') if re.match(r'\| [a-z0-9]+:',l)]
own=set()
for l in L:
    c=[x.strip() for x in l.strip().strip('|').split('|')];own.add(c[0])
    if re.search(r'-est|-calc|-near',c[0]): continue
    print(c[0],'|',c[1],'|',c[2] if c[2] not in('text','list','rule') else '')
t=open(f'parts/book9/careers/{s}.tex',encoding='utf8').read();ids=set(re.findall(r'[a-z0-9]+:[A-Za-z0-9-]+',' '.join(re.findall(r'% ledger:(.*)',t))))-own
print('-- shared:')
for f in glob.glob('sources/ledger/*.md'):
    for l in open(f,encoding='utf8'):
        m=re.match(r'\| ([a-z0-9]+:[A-Za-z0-9-]+) \|',l)
        if m and m[1] in ids and not re.search(r'-est|people|pop:|minw|scideg|dev:',m[1]):
            c=[x.strip() for x in l.strip().strip('|').split('|')];ids.discard(m[1]);print(c[0],'|',c[1][:420],'|',c[2] if c[2] not in('text','list','rule') else '')

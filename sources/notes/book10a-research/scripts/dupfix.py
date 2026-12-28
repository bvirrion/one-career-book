import json,re,glob
fn='/home/bvirrion/.claude/projects/-home-bvirrion-repositories-one-course/b28edc5c-ff8b-44ec-ae47-e6802e3fd5b9/subagents/agent-a75a44a58dadc6611.jsonl'
done={}
for l in open(fn,encoding='utf8'):
    if 'fix.py' not in l: continue
    d=json.loads(l); c=(d.get('message') or {}).get('content')
    if not isinstance(c,list): continue
    for b in c:
        if b.get('type')=='tool_use' and b['name']=='Bash':
            for m in re.finditer(r"fix\.py ([a-z-]+) <<'E'\n(.*?)\nE(?:\n|$)",b['input'].get('command',''),re.S): done[m[1]]=m[2]
for slug,txt in done.items():
    cmds=[];cur=None
    for l in txt.split('\n'):
        m=re.match(r'^(P|I|D|S|G|M|B|C)\|(.*)$',l)
        if m: cur=[m[1],m[2],[]]; cmds.append(cur)
        elif cur: cur[2].append(l)
    seen={}
    p=f'parts/book10/careers/{slug}.tex'; s=open(p,encoding='utf8').read(); ch=0
    for k,a,t in cmds:
        if k!='P': continue
        t='\n'.join(t).strip('\n')
        if a in seen:
            first=seen[a]
            if t=='' : print(slug,'EMPTY second',a); continue
            if first in s: print(slug,a,'first present already'); continue
            assert s.count(t)==1,(slug,a,s.count(t))
            s=s.replace(t,first); ch+=1
            # now old pay paragraph
            i=s.index('\\section{Pay by experience}'); j=s.find('\\paragraph{'+a+'}',i); assert j>0,(slug,a)
            e=s.find('\n\n',j); print(slug,a,'| old:',s[j:j+90].replace('\n',' '))
            s=s[:j]+t+s[e:]
        else: seen[a]=t
    if ch: open(p,'w',encoding='utf8').write(s)
print(sorted(done))

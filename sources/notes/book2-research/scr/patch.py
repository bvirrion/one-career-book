"""patch helper: P(slug) loads cfg and tex; .drop() deletes Onisep lines of the cfg; .add(S,R); .r(a,b) exact tex replacement; .un(ids) removes ids from ledger comments; .save()"""
import re
R0='/home/bvirrion/repositories/one-course/one-career-book/'
CJ="https://www.cidj.com/s-orienter/metiers/"
class P:
    def __init__(s,slug,pre):
        s.slug,s.pre=slug,pre; s.cp=R0+f'sources/notes/book2-research/cfg/{slug}.py'; s.tp=R0+f'parts/book2/careers/{slug}.tex'
        s.c=open(s.cp).read(); s.t=open(s.tp).read(); s.old=[]; s.new=[]
    def drop(s):
        L=s.c.split('\n'); K=[]
        for l in L:
            if 'FR-ONISEP' in l:
                m=re.match(r'\s*"([\w-]+) \|',l)
                if m: s.old.append(m.group(1))
                elif not l.strip().startswith('("FR-ONISEP'): print('ODD LINE',l[:120])
            else: K.append(l)
        s.c='\n'.join(K)
    def add(s,S,R):
        s.c=s.c.rstrip()+'\nS+=[\n'+''.join(f'{x!r},\n' for x in S)+']\nR+=[\n'+''.join(f'{x!r},\n' for x in R)+']\n'
        s.new+=[x.split(' | ')[0] for x in R]
    def r(s,a,b):
        n=s.t.count(a)
        if n!=1: print('COUNT',s.slug,n,a[:90]); return
        s.t=s.t.replace(a,b)
    def rr(s,start,end,b):
        """replace from start to end inclusive"""
        i=s.t.find(start); 
        if i<0 or s.t.count(start)!=1: print('START',s.slug,s.t.count(start),start[:80]); return
        j=s.t.find(end,i)
        if j<0: print('END',s.slug,end[:60]); return
        s.t=s.t[:i]+b+s.t[j+len(end):]
    def par(s,title,b):
        """replace the whole paragraph that opens with \\paragraph{title}"""
        a='\\paragraph{'+title+'.}'
        i=s.t.find(a)
        if i<0: print('PAR',s.slug,title); return
        j=s.t.find('\n\n',i); s.t=s.t[:i]+b.strip('\n')+s.t[j:]
    def after(s,title,b):
        a='\\paragraph{'+title+'.}'; i=s.t.find(a)
        if i<0: print('AFTER',s.slug,title); return
        j=s.t.find('\n\n',i); s.t=s.t[:j]+'\n\n'+b.strip('\n')+s.t[j:]
    def un(s,*ids):
        for x in ids:
            y=re.escape(s.pre+':'+x)+r'(?![\w-])'
            s.t=re.sub(y+r', ','',s.t); s.t=re.sub(r', '+y,'',s.t)
            if re.search(y,s.t): print('ALONE',s.slug,x)
    def save(s):
        gone=[x for x in s.old if x not in s.new]
        for x in gone:
            if re.search(re.escape(s.pre+':'+x)+r'(?![\w-])',s.t): print('STILL USED',s.slug,x)
        for x in s.new:
            if not re.search(re.escape(s.pre+':'+x)+r'(?![\w-])',s.t): print('UNUSED',s.slug,x)
        open(s.cp,'w').write(s.c); open(s.tp,'w').write(s.t)
        print(s.slug,'old',len(s.old),'replaced',len(s.old)-len(gone),'removed',len(gone),gone,'rows new',len(s.new))

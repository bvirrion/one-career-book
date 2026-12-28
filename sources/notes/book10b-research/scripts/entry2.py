"""entry2.py [--go]: routes tables of half 10B: rules instead of 'none named', both columns in lower case as in the rest of the book."""
import re,sys
GO='--go' in sys.argv
S=open('sources/notes/book10b-research/scripts/slugs.txt').read().split()
KEEP={'GCSEs','MBA','EU','Lisbon:','Lisbon,','Montreuil:','Rotterdam:','Carlos','Universitas','Air','BTS','BUT'}
def rule(c,mid,led):
    h=lambda x:x in led
    if c=='France':
        if h('fr-hec'): return 'competitive examination after a preparatory class',''
        if re.search(r'\bBUT\b|\bBTS\b',mid): return 'school record',''
        return '--',''
    if c=='Netherlands':
        if h('nl-mbo') or h('nl-km-jam'): return '--',''
        if h('nl-uva'): return r'\loc{vwo}; the track in English selects',''
        if 'university bachelor' in mid: return r'\loc{vwo}, or \loc{havo} for the \loc{hbo}',''
        return r'\loc{havo}, \loc{vwo} or \loc{mbo} level 4',''
    if c=='Spain': return 'entrance mark of the university',''
    if c=='Portugal': return ('marks and a national examination','') if h('pt-ul-gest') else ('--','')
    if c=='Brazil':
        if 'bachelor' in mid.lower() or 'Bacharelado' in mid: return 'national examination Enem for public universities','scideg:br-enem, '
        return '--',''
    if c=='India':
        if h('in-iim'): return 'common test CAT','' if h('in-iimk') else 'bizbsch:in-iimk, '
        if h('scideg:in-12') or h('dev:in-ug'): return 'class 12 passed; a test for some subjects','' if h('scideg:in-12') else 'scideg:in-12, '
        return '--',''
    if c=='Indonesia':
        if h('id-ui-'): return 'school record or national test',''
        if h('dev:id-s1'): return 'school record or national test','engcy:id-snbt, '
        return '--',''
    if c=='United States': return ('depends on the college','') if 'bachelor' in mid and h('us-wisc') else ('--','')
    if c=='United Kingdom':
        if h('uk-se-b2b'): return 'a post in a firm',''
        if 'apprenticeship' in mid and ('degree' in mid): return 'A levels for a degree','scideg:uk-york, '
        return '--',''
    return '--',''
def low(x):
    m=re.match(r'\\loc\{(Vwo|Havo|Mbo)\}',x)
    if m: return x.replace(m[1],m[1].lower(),1)
    w=x.split()[0] if x.split() else ''
    return x if w in KEEP or not x[:1].isupper() else x[0].lower()+x[1:]
for s in S:
    p='parts/book10/careers/%s.tex'%s; T=open(p).read()
    m=re.search(r'Entry condition or rule.*?\\bottomrule',T,re.S); B=m[0].split('\n')
    for i,l in enumerate(B):
        r=re.match(r'^(\w[\w ]+?) & (.*) & ([^&]*?) & ([^&]*?) \\\\% ledger: (.*)$',l)
        if not r: 
            if '&' in l and i: print('??',s,l[:90])
            continue
        c,q,y,e,led=r.groups()
        if e=='none named':
            e,add=rule(c,q,led)
            if add: led=add+led
            print(s,'|',c,'|',e,'|',add)
        if s=='production-planner' and c=='France': e='school record'
        if s=='chief-operating-officer' and c=='Brazil' and y=='--': y='3'
        if s=='franchise-owner' and c=='Portugal':
            q=r'no diploma named (\loc{franquiado})'; y='--'; e='--'
        e={'none':'--','after the 9th class':'after class 9 (course for adults)','National examination in mathematics to enter in Lisbon':'marks and a national examination','National examination with mathematics':'marks and a national examination'}.get(e,e)
        B[i]='%s & %s & %s & %s \\\\%% ledger: %s'%(c,low(q),y,low(e),led)
    N=T[:m.start()]+'\n'.join(B)+T[m.end():]
    if GO: open(p,'w').write(N)

"""Closing pass of Book 14: labels S/A -> E (assumed grade or pace), new figures. Applied once (2026-12-23)."""
import csv,re,sys,io
P={'coastguard':'coastg','mountain-rescuer':'mounres','civil-protection-officer':'civioff','fire-officer':'fireoff','sea-rescue-crew-member':'seamem',
'electro-technical-officer':'elecoff','tram-and-metro-driver':'tramdri','air-traffic-controller':'aircon','railway-traffic-controller':'railcon','railway-signaller':'railsig','airport-operations-manager':'airpman'}
CN=dict(fr='France',nl='Netherlands',es='Spain',pt='Portugal',br='Brazil',id='Indonesia',sa='Saudi Arabia',us='United States',uk='United Kingdom');CN['in']='India'
A4=['0','2-3','5','10'];L3=['2-3','5','10']
REL=[ # slug, cc, points, method
('coastguard','id',A4,'grade II/c of the civil service assumed'),
('coastguard','in',A4,'level 3 of the public pay table, the entry level of sailors, assumed'),
('coastguard','pt',L3,'published pay positions of the maritime police, pace assumed'),
('sea-rescue-crew-member','pt',L3,'published pay positions of the crews, pace assumed'),
('mountain-rescuer','in',['0','2-3','5'],'level 3 of the public pay table, the level of constables, assumed'),
('civil-protection-officer','id',['5','10'],'grade III/b assumed'),
('fire-officer','id',['10'],'grade III/b assumed'),
('civil-protection-officer','uk',L3,'published pay ranges of two councils, pace assumed'),
('electro-technical-officer','pt',A4,'pay of a ship electrician, a rating below the officers'),
('tram-and-metro-driver','br',A4,'lowest wage of all staff of the metro'),
('air-traffic-controller','br',L3,'pay at entry kept, because later levels are not published'),
('railway-traffic-controller','fr',A4,'class 4 to class 5 of the branch assumed from a project of 2019'),
]
# full new rows: slug,cc,point,low,high,period,per_year,year,kind,basis,ledger,note,method
st=5671.17*.025; s6=5073.59*.025
f=lambda x:f'{x:.2f}'
NEW=[]
R='railway-traffic-controller'
for p,a,b in (('0',4120.96,4120.96),('2-3',4120.96+2*st,4120.96+3*st),('5',4120.96+5*st,4120.96+5*st),('10',4120.96+10*st,4120.96+10*st)):
    NEW.append((R,'nl',p,f(a),f(b),'month','12','2026','A','base','railcon:nl-scale'+('' if p=='0' else ' railcon:nl-step'),'Agreement of the infrastructure company, scale 7 with its yearly rise; allowances and choice budget left out.' if p=='0' else '',''))
T=63.1920
for p,a,b in (('0',.65,.65),('2-3',.80,.85),('5',.95,.95),('10',1,1)):
    NEW.append((R,'us',p,f'{T*a:.4f}',f'{T*b:.4f}','hour','2080','2026','A','base','railcon:us-metro','Commuter railway of Los Angeles, agreement of 2026: a share of the full rate that grows with the months of service; overtime left out.' if p=='0' else '',''))
S='railway-signaller'
for p,a,b in (('2-3',3819.82+s6,3819.82+2*s6),('5',3819.82+4*s6,3819.82+4*s6),('10',3819.82+9*s6,3819.82+9*s6)):
    NEW.append((S,'nl',p,f(a),f(b),'month','12','2026','A','base','railsig:nl-scale railsig:nl-step','',''))
M='airport-operations-manager'
NEW+=[(M,'uk','0','50700','50700','year','','2026','S','total','airpman:uk-ork','Published pay of small public airports in Scotland: head of six island airfields, bottom and top of the grade, then manager of one airport.',''),
(M,'uk','2-3','50700','53620','year','','2026','E','total','airpman:uk-est-2-3 airpman:uk-ork','','published grade of the head of six island airfields, pace assumed'),
(M,'uk','5','53620','53620','year','','2026','E','total','airpman:uk-est-5 airpman:uk-ork','','published grade of the head of six island airfields, pace assumed'),
(M,'uk','10','56153','56153','year','','2026','E','total','airpman:uk-est-10 airpman:uk-hial','','published pay of the manager of a regional airport')]
touched={}
def load(s):
    if s not in touched: touched[s]=list(csv.reader(open(f'data/pay/{s}.csv')))
    return touched[s]
est={}
for s,cc,pts,m in REL:
    for r in load(s):
        if r[0]==cc and r[1] in pts:
            assert r[7] in 'SA',r
            base=r[9]; i=f'{P[s]}:{cc}-est-{r[1]}'
            r[7]='E'; r[9]=i+' '+base; r[11]=m
            est.setdefault(s,[]).append((i,cc,r[1],m,base,r[2],r[3],r[4]))
for n in NEW:
    s,*row=n
    for k,r in enumerate(load(s)):
        if r[0]==row[0] and r[1]==row[1]:
            if len(r)!=len(row): raise SystemExit((r,row))
            touched[s][k]=list(row)
    if row[7]=='E': est.setdefault(s,[]).append((row[8+1].split()[0],row[0],row[1],row[11],' '.join(row[9].split()[1:]),row[2],row[3],row[4]))
CUR=dict(fr='EUR',nl='EUR',es='EUR',pt='EUR',br='BRL',id='IDR',sa='SAR',us='USD',uk='GBP');CUR['in']='INR'
D='2026-12-23'
extra={R:[f'| railcon:nl-step | Netherlands, the same agreement: a fixed rise of 2.5 per cent of the top of the scale each 1 April until the top; computed for scale 7: 141.78 a month a year; after 2, 3, 5 and 10 years {f(4120.96+2*st)}; {f(4120.96+3*st)}; {f(4120.96+5*st)}; {f(4120.96+10*st)} | 2.5; 141.78; {f(4120.96+2*st)}; {f(4120.96+3*st)}; {f(4120.96+5*st)}; {f(4120.96+10*st)} | %; EUR a month | NL-PR-CAO | {D} |',
 f'| railcon:us-metro | United States, Los Angeles commuter railway, agreement July 2026 to June 2027: rail traffic controller 63.1920 an hour at the full rate; new staff 65 % for five months, 70 % to 12 months, 75 % to 18, 80 % to 24, 85 % after 36, 90 % after 48, 95 % after 60 and 100 % after 72 months; computed for 2,080 hours: 85,436 at 65 %, 105,151 at 80 %, 111,723 at 85 %, 124,867 at 95 %, 131,439 at the full rate | 63.1920; 65; 80; 85; 95; 72; 85436; 131439 | USD an hour; %; months; USD a year | US-SCRRA-26 | {D} |'],
S:[f'| railsig:nl-step | Netherlands, the same agreement: a fixed rise of 2.5 per cent of the top of the scale each 1 April until the top; computed for scale 6 from its lowest amount after the training of 8 to 9 months: 126.84 a month a year; after 2, 3, 5 and 10 years {f(3819.82+s6)}; {f(3819.82+2*s6)}; {f(3819.82+4*s6)}; {f(3819.82+9*s6)} | 2.5; 126.84; {f(3819.82+s6)}; {f(3819.82+2*s6)}; {f(3819.82+4*s6)}; {f(3819.82+9*s6)} | %; EUR a month | NL-PR-CAO | {D} |'],
M:[f'| airpman:uk-ork | United Kingdom, Orkney, February 2026: airfield superintendent, manages the daily work of six island airfields under the rules of the aviation authority; reports to a service manager; 35 hours a week; 50,700 to 53,620 a year with the islands allowance; qualification of level 3, driving licence, training for the certificate of a firefighting supervisor within six months | 6; 35; 50700; 53620; 3; 6 | airfields; hours; GBP a year; level; months | UK-ORK-AIR | {D} |',
f'| airpman:uk-hial | United Kingdom, Stornoway, March 2026: airport manager of a regional airport 56,153 a year for 35 hours; several years of leading people; budgets, contracts, projects; knowledge of airport infrastructure and aviation law | 56153; 35 | GBP a year; hours | UK-HIAL-26 | {D} |',
f'| airpman:nl-rtha | Netherlands, Rotterdam The Hague Airport, December 2026: airport operations officer 3,155.08 to 4,681.62 a month for 36 hours, without the extra for irregular hours; vocational level or higher, English, driving licence; internal training of about 40 weeks; about 30 colleagues in four functions; duty manager is a possible next step | 3155.08; 4681.62; 36; 40; 30 | EUR a month; hours; weeks; people | NL-RTHA-26 | {D} |',
f'| airpman:nl-rtha2 | Netherlands, the same: allocates gates and stands, checks runway and apron, guides aircraft, takes alarm calls; selection by a first talk, an assessment, a day with the team and a security check | text | text | NL-RTHA-26 | {D} |',
f'| airpman:fr-enac | France, national school of civil aviation: advanced master in airport management of one year, 75 credits, with airport certification and safety, crisis management, terminals and finance; a period in a company and a thesis | 1; 75 | year; credits | FR-ENAC-AM | {D} |']}
src={R:['| US-SCRRA-26 | Southern California Regional Rail Authority, collective bargaining agreement with ATU Local 1277, 1 July 2026 to 30 June 2027, Article 20 and Appendix A | https://metrolinktrains.com/globalassets/about/careers/collective-bargaining-agreement---scrra--atu-local-1277.pdf |'],
M:['| UK-ORK-AIR | Orkney Islands Council, vacancy airfield superintendent, February 2026 | https://myjobscotland.gov.uk/councils/orkney-islands-council/jobs/airfield-superintendent-461618 |',
'| UK-HIAL-26 | Highlands and Islands Airports, vacancy airport manager Stornoway, March 2026 | https://myjobscotland.gov.uk/organisations/highlands-and-islands-airports-limited-hial/jobs/airport-manager-stornoway-airport-466182 |',
'| NL-RTHA-26 | Rotterdam The Hague Airport, vacancy airport operations officer, December 2026 | https://werkenbij.eindhovenairport.nl/vacatures/airport-operations-officer-5/ |',
'| FR-ENAC-AM | ENAC, Mastère Spécialisé Airport Management, course catalogue | https://formations.enac.fr/fr/formations/feuilleter-le-catalogue/sciences-technologies-sante-STS/mastere-specialise-7/mastere-specialise-airport-management-119605.html |']}
old={R:['railcon:nl-est-2-3','railcon:nl-est-5','railcon:nl-est-10','railcon:us-est-2-3','railcon:us-est-5','railcon:us-est-10'],S:['railsig:nl-est-2-3','railsig:nl-est-5','railsig:nl-est-10'],M:['airpman:uk-est-0','airpman:uk-est-2-3','airpman:uk-est-5','airpman:uk-est-10']}
for s,rows in touched.items():
    lf=f'sources/ledger/{s}.md'; L=open(lf).read().rstrip('\n').split('\n')
    srcof={}
    for l in L:
        c=[x.strip() for x in l.strip('|').split('|')]
        if len(c)>=6: srcof[c[0]]=c[4]
    L=[l for l in L if not any(l.startswith(f'| {o} |') for o in old.get(s,[]))]
    li=max(i for i,l in enumerate(L) if l.startswith('| ') and l.count('|')==4)
    L[li+1:li+1]=src.get(s,[])
    end=max(i for i,l in enumerate(L) if l.startswith(f'| {P[s]}:'))
    add=extra.get(s,[])[:]
    for i,cc,pt,m,base,lo,hi,per in est.get(s,[]):
        sid=next((srcof[b] for b in base.split() if b in srcof),None)
        if sid is None:
            for b in base.split():
                import glob
                for g in glob.glob('sources/ledger/*.md'):
                    mm=re.search(r'^\| '+re.escape(b)+r' \|.*',open(g).read(),re.M)
                    if mm: sid=mm[0].strip('| ').split('|')[4].strip(); break
                if sid: break
        if s==M: sid='UK-HIAL-26' if 'hial' in base else 'UK-ORK-AIR'
        q=lo if lo==hi else f'{lo}; {hi}'
        assert not any(l.startswith(f'| {i} |') for l in L),i
        add.append(f"| {i} | Estimate, {CN[cc]} {pt.replace('-','--')} years: {m} ({base.replace(' ',', ')}) | {q} | {CUR[cc]} a {per} | {sid} | {D} |")
    L[end+1:end+1]=add
    open(lf,'w').write('\n'.join(L)+'\n')
    with open(f'data/pay/{s}.csv','w',newline='') as o: csv.writer(o,lineterminator='\n').writerows(rows)
    ne=sum(r[7]=='E' for r in rows)
    t=f'parts/book14/careers/{s}.tex'; x=open(t).read()
    mm=re.search(r'(\d+) cells? \(\\textsf\{E\}\)',x); print(s,'E',mm[1],'->',ne)
    x=x[:mm.start(1)]+str(ne)+x[mm.end(1):]
    for o in old.get(s,[]):
        if o.endswith('0') and 'airpman:uk' in o and o!='airpman:uk-est-10' or 'uk-est' not in o: x=re.sub(r', '+re.escape(o)+r'(?![\w-])','',x)
    b0=x.index('\\begin{measure}');b1=x.index('\\end{measure}',b0); box=x[b0:b1]
    ids=[e[0] for e in est.get(s,[])]+[a.split('|')[1].strip() for a in extra.get(s,[]) if 'step' in a or 'metro' in a or 'uk-' in a]
    ids=[i for i in ids if i not in box]
    x=x[:b0]+box.rstrip('\n')+(', '+', '.join(ids) if ids else '')+'\n'+x[b1:]
    open(t,'w').write(x)

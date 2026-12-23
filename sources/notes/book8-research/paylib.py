"""Common pay cells of the graduate laboratory sciences (scales of study-sciences-pay.md); each call writes the cells and,
for an estimate, its ledger row in the career's own ledger."""
P=('0','2-3','5','10')
def lab(pt): return pt.replace('-','--')
def common(c,p,job,fr='ie-ir',nl='S',pt='insa',br='pcce',ind='icmr',nlwhy='',ptwhy=''):
    IE=((1944.50,1944.50),(2047.88,2106.95),(2200.48,2200.48),(2648.46,2648.46)); IR=((2289.09,2289.09),(2417.09,2550.00),(2682.92,2682.92),(3372.11,3372.11))
    frn={'ie':"Public research bodies, study engineer, index pay without bonuses.",'ir':"National research centre, research engineer, first class, index pay without bonuses.",'ie-ir':"Public research bodies, study engineer (low) and research engineer (high), index pay without bonuses."}[fr]
    for i,pt_ in enumerate(P):
        l,h={'ie':IE[i],'ir':IR[i],'ie-ir':(IE[i][0],IR[i][1])}[fr]
        c.pay('fr',pt_,l,h,'month',12,2026,'S',{'ie':'scipay:fr-ie','ir':'scipay:fr-ir','ie-ir':'scipay:fr-ie scipay:fr-ir'}[fr]+' scipay:fr-itcorps',frn if i==0 else '')
    N=((3496.31,3496.31),(3854.80,4132.76),(4636.63,4636.63),(5535.40,5535.40))
    for i,pt_ in enumerate(P):
        l,h=N[i]
        if nl=='E': c.est('nl-est-'+pt_,f'Netherlands {lab(pt_)} years: central government scale 10 (scipay:nl-rijk), '+nlwhy,f'{l}'if l==h else f'{l}; {h}','EUR a month','FNV-RIJK')
        c.pay('nl',pt_,l,h,'month',12,2026,nl,(f'{p}:nl-est-{pt_} ' if nl=='E' else 'biol:nl-rivm ')+'scipay:nl-rijk',"Central government scale 10, one step a year, without the personal choice budget." if i==0 else '','scale 10 assumed' if nl=='E' else '')
    S=((36675.74,36675.74),(36675.74,37382.34),(37382.34,37382.34),(38795.54,38795.54))
    for i,pt_ in enumerate(P):
        l,h=S[i]; k='EESS'[i]
        if k=='E': c.est('es-est-'+pt_,f"Spain {lab(pt_)} years: the research council's A1 post of level 24 (scipay:es-csic), assumed to be the first post",f'{l}' if l==h else f'{l}; {h}','EUR a year','ES-CSIC-23201; ES-IBSALUT-2026')
        c.pay('es',pt_,l,h,'year','',2026,k,(f'{p}:es-est-{pt_} ' if k=='E' else '')+'scipay:es-csic',"National research council, technical research post of group A1, level 24, with seniority." if i==0 else '','level 24 assumed from the first post' if k=='E' else '')
    for i,pt_ in enumerate(P):
        v=(1499.15,1499.15,1499.15,1762.31)[i]; k='E' if (pt!='insa' or i>1) else 'S'
        why={0:'first position of the técnico superior career (scipay:pt-ts)',1:'first position of the career kept (scipay:pt-ts)',2:'first position of the career kept (scipay:pt-ts)',3:'second position of the career (scipay:pt-ts)'}[i]
        if k=='E': c.est('pt-est-'+pt_,f'Portugal {lab(pt_)} years: '+why+ptwhy,f'{v}','EUR a month','DGAEP-SRAP')
        c.pay('pt',pt_,v,v,'month',14,2026,k,(f'{p}:pt-est-{pt_} ' if k=='E' else 'scipay:pt-insa ')+'scipay:pt-ts occth:pt-14',"Public service, técnico superior, first then second position; 14 payments." if i==0 else '',('degree career of the public service assumed, ' if pt!='insa' else '')+('second position' if i==3 else 'first position') if k=='E' else '')
    if br=='pcce':
        for i,(l,h) in enumerate(((5215.39,5215.39),(5651.82,5883.55),(6375.89,6375.89),(7794.61,7794.61))): c.pay('br',P[i],l,h,'month',13,2026,'S','biol:br-ufscar scipay:br-pcce scipay:br-pcc-step occth:br-13',"Federal universities, biologist of class E, basic pay, one step a year; 13 payments." if i==0 else '')
    else:
        T=((7710.83,8082.63,'class A, step I'),(7958.35,8475.01,'class A, steps III to IV'),(8477.64,8886.44,'class B, step I'),(9928.86,10407.66,'class B, step VI'))
        for i,(l,h,w) in enumerate(T):
            c.est('br-est-'+P[i],f'Brazil {lab(P[i])} years: graduate staff of public biomedical research, tecnologista {w}, at 80 and 100 points (scipay:br-tecbio), assumed for a {job}',f'{l}; {h}','BRL a month','MGI-T91')
            c.pay('br',P[i],l,h,'month',13,2026,'E',f'{p}:br-est-{P[i]} scipay:br-tecbio occth:br-13',"Public biomedical research, graduate technologist, performance pay at 80 (low) and 100 points; 13 payments." if i==0 else '',w)
    if ind=='icmr': I=((56100,56100),(59500,61300),(65000,65000),(75400,75400)); led='scipay:in-icmrb scipay:in-l10 occth:in-incr'; n="Medical research council, scientist B, pay level 10, one step a year, basic pay without allowances."
    else: I=((44900,44900),(47600,49000),(52000,52000),(60400,60400)); led='qca:in-nib scipay:in-l7 occth:in-incr'; n="National institute testing biological medicines, junior scientist, pay level 7, one step a year, basic pay without allowances."
    for i,(l,h) in enumerate(I): c.pay('in',P[i],l,h,'month',12,2026,'S',led,n if i==0 else '')
    D=((2785700,2785700),(2873500,2964000),(3089300,3089300),(3390500,3533900))
    for i,(l,h) in enumerate(D):
        c.est('id-est-'+P[i],f'Indonesia {lab(P[i])} years: no pay of the job published; civil-service basic pay of a degree entrant (scipay:id-pns3), assumed for a {job}',f'{l}' if l==h else f'{l}; {h}','IDR a month','ID-BKN-PP5')
        c.pay('id',P[i],l,h,'month',12,2024,'E',f'{p}:id-est-{P[i]} scipay:id-pns3',"No published pay found: civil-service basic pay of a graduate, without allowances." if i==0 else '','graduate civil servant assumed')
    A=((7010,7010),(7740,8105),(8835,8835),(10660,10660))
    for i,(l,h) in enumerate(A):
        c.est('sa-est-'+P[i],f'Saudi Arabia {lab(P[i])} years: no published pay found; general civil-service scale, grade 7 (scipay:sa-g7), assumed for a science graduate',f'{l}' if l==h else f'{l}; {h}','SAR a month','SA-PSAU-GEN')
        c.pay('sa',P[i],l,h,'month',12,2024,'E',f'{p}:sa-est-{P[i]}',"No published pay found: general civil-service scale, grade 7, basic pay." if i==0 else '','grade 7 of the general scale assumed for a science graduate')
def us(c,p,p10,med,row,group,note):
    g=med-p10; v=(p10,round(p10+g/4),round(p10+g/2),med); m=(f'10th percentile of {group} ({row})','a quarter of the way from the 10th percentile to the median','half way from the 10th percentile to the median','median')
    for i,pt_ in enumerate(P):
        c.est('us-est-'+pt_,f'United States {lab(pt_)} years: {m[i]}',str(v[i]),'USD a year','US-MNM')
        c.pay('us',pt_,v[i],v[i],'year','',2025,'E',f'{p}:us-est-{pt_} {row}',note if i==0 else '',('10th percentile','between the 10th percentile and the median','between the 10th percentile and the median','median')[i])
IDS=lambda p,cc:[f'{p}:{cc}-est-{x}' for x in P]
def researcher(c,p,job):
    """Careers counted from the first post after the doctorate: the public research scales of physicist.md (phys)."""
    def go(cc,vals,per,n,yr,kinds,led,note):
        for i,(l,h) in enumerate(vals):
            k=kinds[i]; c.pay(cc,P[i],l,h,per,n,yr,k,(f'{p}:{cc}-est-{P[i]} ' if k=='E' else '')+led,note if i==0 else '',METH.get((cc,i),'') if k=='E' else '')
    METH={('in',2):'level 11 of the government scale assumed',('in',3):'level 12 of the government scale assumed'}
    go('fr',((2358.01,2900),(2535.23,3400),(2781.37,4000),(3189.96,4500)),'month',12,2026,'SSSS','phys:fr-crcn phys:fr-ctr',"Public research: chargé de recherche base pay (low), contract-researcher grid of a university (high), without the researchers' bonus.")
    go('nl',((3706,4925),(4051,5425),(4599,5760),(5425,6437)),'month',12,2026,'SSSS','phys:nl-scales phys:nl-ufo',"University scales of postdocs and researchers, 10 (low) and 11 (high), without holiday and year-end payments.")
    go('es',((30600,30600),(30600,36720),(36720,36720),(38735,43400)),'year','',2025,'SSSS','phys:es-jdc phys:es-ryc phys:es-titular',"National research contracts Juan de la Cierva, then Ramón y Cajal, and a university professor.")
    go('pt',((2408.11,2408.11),(2408.11,2408.11),(2408.11,3576.56),(3576.56,3851.67)),'month',14,2026,'SSSS','phys:pt-invjr phys:pt-aux',"Public research career: junior, then assistant researcher; 14 payments.")
    go('br',((13753.96,14840.35),(13753.96,16060.43),(15308.15,17380.79),(16877.23,20674.61)),'month',13,2026,'SSSS','phys:br-prof phys:br-ct',"Federal university professor with a doctorate (low) and research-institute researcher (high); 13 payments.")
    for i,(l,h),w in ((2,(69700,71800),'level 11, cells 2 to 3 (scipay:in-l11)'),(3,(83600,86100),'level 12, cells 3 to 4 (scipay:in-l12)')): c.est('in-est-'+P[i],f'India {lab(P[i])} years: basic pay of the central government scale, {w}, assumed for the post of {job} after the doctorate',f'{l}; {h}','INR a month','IN-7CPC-RULES')
    go('in',((58000,58000),(67000,67000),(69700,71800),(83600,86100)),'month',12,2026,'SSEE','phys:in-ra scipay:in-l11 scipay:in-l12',"Research associate after the doctorate, without house rent; then levels 11 and 12 of the government scale, assumed.")
    go('id',((4003600,4003600),(4095000,4095000),(4189300,4970000),(5283900,5433400)),'month',12,2026,'SSSS','phys:id-pns phys:id-tf',"Government researchers: civil-service basic pay plus the researchers' functional allowance.")
    go('sa',((11100,11100),(12090,12585),(13575,14555),(16050,17920)),'month',12,2025,'SSSS','phys:sa-fac',"University faculty scale, assistant professor (high: after promotion), basic pay; latest official table found.")
RESLED='phys:fr-crcn, phys:fr-ctr, phys:nl-scales, phys:nl-ufo, phys:es-jdc, phys:es-ryc, phys:es-titular, phys:pt-invjr, phys:pt-aux, phys:br-prof, phys:br-ct, phys:in-ra, scipay:in-l11, scipay:in-l12, phys:id-pns, phys:id-tf, phys:sa-fac'

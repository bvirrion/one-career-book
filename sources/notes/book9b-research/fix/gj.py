from ns import *
import subprocess
def after(s,frag,new):
    p=path(s); t=open(p).read(); m=re.search(r'\s+'.join(re.escape(w) for w in frag.split()),t)
    if not m: print('!! after',s,frag); return
    i=t.index('% ledger: ',m.end()); j=t.index('\n',i); open(p,'w').write(t[:i]+'% ledger: '+new+t[j:])
s='accounts-payable-clerk'
after(s,'confirms that the bill may be paid.','accocler:uk-two')
S(s,'Employers choose from the applications by experience and by knowledge of the software.','Employers choose from the applications. Experience counts most, and a certificate in bookkeeping can help.')
after(s,'a certificate in bookkeeping can help.','accocler:nl-bam, accocler:nl-rot')
row(s,0,'United States',('high school diploma or some college & \\nodata{} & the employer\'s choice','finonet:book-edu, bls:bookkeeping-accounting-and-auditing-clerks'))
after('chief-financial-officer','Experience in several industries is an advantage.','chieoff:br-way')
for s in ['financial-analyst','chief-financial-officer','treasury-analyst','financial-controller','accounts-payable-clerk','corporate-tax-manager','internal-auditor','it-auditor','forensic-accountant','external-auditor','chartered-accountant','tax-adviser']: orphans(s)
G={'accounting-technician':'US-GJA US-SACR US-JUNEAU','accounts-payable-clerk':'US-STL US-DC US-WEBB US-SUN US-LA','bookkeeper':'US-ELKO','chief-financial-officer':'US-JEFF US-WS US-DEL US-DES US-SPR','credit-controller':'US-BURL US-GJC','financial-analyst':'US-LB-PFA US-LV-FA US-SCV-FA','financial-controller':'US-PG US-CC US-COA US-ANA','forensic-accountant':'US-VENT-FA US-ELP-FA','internal-auditor':'US-OC-IA US-HENRY-IA','it-auditor':'US-SA-ITA US-TRAVIS-ISA US-CO-ITA US-PA-ITA','payroll-administrator':'US-HAMPTON US-PALM US-GJ','pension-administrator':'US-WY','treasury-analyst':'US-OAK US-NASH US-VIC US-MESQ'}
allt=subprocess.run("cat parts/book9/careers/*.tex parts/book9/people/*.tex pay/*/*.csv pay/*.csv parts/book9/*.tex 2>/dev/null",shell=True,cwd=R,capture_output=True,text=True).stdout
for s,k in G.items():
    ks=k.split(); L=open(lp(s),encoding='utf8').read().split('\n'); out=[]
    for l in L:
        c=[x.strip() for x in l.split('|')]
        if len(c)>7 and any(x in re.split(r'[, ]+',c[-3]) for x in ks):
            if re.search(r'\b'+re.escape(c[1])+r'(?![\w-])',allt): print('still cited',s,c[1]); out.append(l); continue
            continue
        out.append(l)
    open(lp(s),'w',encoding='utf8').write('\n'.join(out)); unsrc(s,*ks)

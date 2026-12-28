# replaces the withdrawn Saudi guide by ZenHR figures and ratios (careers 1-12)
import re,csv,io
T={'rep':(6000,9000,15000),'mid':(10500,15500,25000),'mm':(12000,18000,28000),'buy':(7900,11500,17300),'se':(10400,15600,26000),'sto':(4900,7200,11400)}
ID={'rep':'bizbpay:sa-zen-sal','mid':'bizbpay:sa-zen-sal bizbpay:sa-zen-sm bizbpay:sa-mid','mm':'bizapay:sa-zen-mm','buy':'bizbpay:sa-zen-proc bizbpay:sa-ratio-buy','se':'bizbpay:sa-zen-sal bizbpay:sa-ratio-se','sto':'bizbpay:sa-zen-sm bizbpay:sa-ratio-sto'}
NOTE={'rep':"Guide of an HR software firm, sales representatives.",'mid':"Guide of an HR software firm, halfway between sales representatives and sales managers.",'mm':"Guide of an HR software firm, marketing managers.",'buy':"Guide of an HR software firm, procurement managers, lowered by the ratio of the two jobs in the US.",'se':"Guide of an HR software firm, sales representatives, raised by the ratio of the two jobs in the US.",'sto':"Guide of an HR software firm, sales managers, lowered by the ratio of the two jobs in the US."}
CAR={'account-manager':('accoman','rep'),'business-development-manager':('busiman','mid'),'e-commerce-manager':('eman','mm'),'fashion-merchandiser':('fashmer','buy'),'franchise-owner':('franown','sto'),'key-account-manager':('keyman','mid'),'medical-sales-representative':('medirep','rep'),'pre-sales-consultant':('precon','se'),'retail-buyer':('retabuy','buy')}
SRC="| SA-ZENHR | ZenHR, Saudi Arabia Salary Guide 2025 (monthly minimum, median, maximum of the middle level, 3 to 7 years) | https://www.zenhr.com/en/salary-guide-ksa |"
def cells(k):
    a,b,c=T[k]; m='ZenHR guide, '
    return [('0',int(round(a*.9/50)*50),m+'minimum less a tenth'),('2-3',a,m+'minimum'),('5',b,m+'median'),('10',c,m+'maximum')]
if __name__=='__main__':
    for s,(p,k) in CAR.items():
        f=f'data/pay/{s}.csv'; t=open(f,encoding='utf8').read().split('\n'); out=[]; done=False
        for l in t:
            if l.startswith('sa,'):
                if not done:
                    for i,(y,v,m) in enumerate(cells(k)):
                        b=io.StringIO(); csv.writer(b,lineterminator='').writerow(['sa',y,v,v,'month',12,2025,'E','base',f'{p}:sa-est-{y} {ID[k]} bizbpay:place-sa',NOTE[k] if i==0 else '',m]); out.append(b.getvalue())
                    done=True
            else: out.append(l)
        open(f,'w',encoding='utf8').write('\n'.join(out))
        f=f'sources/ledger/{s}.md'; t=open(f,encoding='utf8').read(); c={y:(v,m) for y,v,m in cells(k)}
        t='\n'.join(SRC if l.startswith('| SA-MP27 |') else l for l in t.split('\n')) if '| SA-ZENHR |' not in t else '\n'.join(l for l in t.split('\n') if not l.startswith('| SA-MP27 |'))
        def r(mm):
            y=mm.group(1); v,m=c[y]; return f'| {p}:sa-est-{y} | Estimate, SA, {y} years: {m}; from {ID[k]} bizbpay:place-sa | {v} | SAR a month | SA-ZENHR | 2026-12-23 |'
        t,n=re.subn(r'\| '+p+r':sa-est-([\d-]+) \|.*',r,t); print(s,n,'SA-MP27' in t)
        open(f,'w',encoding='utf8').write(t)
        f=f'parts/book10/careers/{s}.tex'; t=open(f,encoding='utf8').read()
        t=t.replace(" The pages of the Saudi guide call its figures yearly, but their size fits only a month's pay, and they are read here as monthly.",'')
        t=re.sub(r'bizbpay:sa-mp-\w+, bizbpay:place-samp',ID[k].replace(' ',', ')+', bizbpay:place-sa',t)
        open(f,'w',encoding='utf8').write(t)

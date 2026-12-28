import sys,csv;sys.path.insert(0,'sources/notes/book9-closing')
import relabel as R
def edit(s,ch,note=None):
    p=f'data/pay/{s}.csv';T=list(csv.reader(open(p,encoding='utf8')));h=T[0]
    for r in T[1:]:
        k=(r[0],r[1])
        if k in ch:
            for a,v in ch[k].items(): r[h.index(a)]=str(v)
    csv.writer(open(p,'w',encoding='utf8',newline=''),lineterminator='\n').writerows(T)
if __name__=='__main__':
    edit('portfolio-manager',{('id','5'):dict(kind='G',method='',ledger='finainv:id-pur')})
    p='sources/ledger/portfolio-manager.md';t=open(p).read();t='\n'.join(l for l in t.split('\n') if 'id-est-near' not in l);open(p,'w').write(t)
    R.src['BT-FR-PCS']='| BT-FR-PCS | INSEE (France), nomenclature PCS 2003, profession 545b, commercial employees of banks: list of job titles | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/545b |'
    R.src['PB-FR-PCS']='| PB-FR-PCS | INSEE (France), nomenclature PCS 2003, profession 467a, staff in charge of bank customers: list of job titles | https://www.insee.fr/fr/metadonnees/pcs2003/professionRegroupee/467a |'
    R.addrow('bank-teller','banktel:fr-titles','France: the titles that INSEE counts in PCS 545B include guichetier, caissier-guichetier, animateur de guichet and chargé d’accueil in banks','list','text','BT-FR-PCS')
    R.addrow('personal-banker','persban:fr-titles','France: the titles that INSEE counts in PCS 467A include chargé de clientèle, conseiller de clientèle and conseiller commercial below the rank of cadre','list','text','PB-FR-PCS')
    edit('bank-teller',{('fr',q):dict(kind='O',method='',ledger='finapay:fr-545b banktel:fr-titles') for q in R.A})
    n='National median band of pay by age for staff in charge of private and business customers below the rank of cadre: ages 19--22, 23--26, 27--30 and 31--34, first post at about 21.'
    v={'0':(30000,34999),'2-3':(40000,49999),'5':(40000,49999),'10':(40000,49999)}
    edit('personal-banker',{('fr',q):dict(low=v[q][0],high=v[q][1],year=2023,kind='O',ledger='finapay:fr-467a persban:fr-titles',method='',note=n if q=='0' else '') for q in R.A})
    edit('equity-research-analyst',{('in','5'):dict(low=3000000,high=3000000,kind='E',method='highest fixed pay of an investment specialist at the same bank, for whom six years are asked',ledger='finaprg:in-wmpay finaprg:in-wmis equiana:in-est-5'),
      ('in','10'):dict(kind='G',method='',ledger='finaprg:in-wmres'),('in','0'):dict(note='Officer scale I of the public banks, then the highest fixed pay of two contract posts at one of them: investment specialist (six years asked) and lead of equity research (aged 30 to 45).')})
    R.addrow('equity-research-analyst','equiana:in-est-5','Estimate, India, 5 years: highest fixed pay of an investment specialist at the State Bank, who studies products and portfolios and needs six years (finaprg:in-wmpay, finaprg:in-wmis)','3000000','INR a year','FG-IN-SBIW')

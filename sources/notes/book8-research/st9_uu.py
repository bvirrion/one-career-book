import glob,os
D='/tmp/claude-1000/s/466890632937/scratchpad/book8/dl9/'
U={l.split('\t')[0]:l.split('\t')[2].strip() for l in open(D+'urls.txt') if l.count('\t')>=2}
for f in glob.glob(D+'lm-*.txt'): n=os.path.basename(f)[3:-4]; U['lm-'+n]='https://www.laventureduvivant.fr/metiers/'+n
N={'hort':'horticultural-worker','hortm':'horticultural-manager','agron':'agronomist','farmmgr':'farm-manager','poultry':'poultry-farmer','fishfw':'fish-farmer','farmer':'farmer','green':'groundsperson'}
for k,v in N.items(): U.setdefault('ncs-'+k,'https://nationalcareers.service.gov.uk/job-profiles/'+v)
O={'on-9013':'11-9013.00','on-9021':'25-9021.00','on-1013':'19-1013.00','on-1011':'19-1011.00','on-fish':'33-3031.00'}
for k,v in O.items(): U.setdefault(k,'https://www.onetonline.org/link/details/'+v)

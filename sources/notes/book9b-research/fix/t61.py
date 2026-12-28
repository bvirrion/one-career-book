from ns import *
t=open(path('fraud-investigator')).read(); a='and \\eur{35000} to \\eur{40000} later. % ledger: '; i=t.index(a)+len(a); j=t.index('\n',i); open(path('fraud-investigator'),'w').write(t[:i]+'frauinv:fr-insee'+t[j:])
for p in __import__('glob').glob(R+'parts/book9/careers/*.tex'):
    pass

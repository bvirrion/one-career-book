"""rmrow.py slug id [id] : delete own rows no longer used"""
import sys,re
from career import R
f=R+f'sources/ledger/{sys.argv[1]}.md'; L=open(f).read().split('\n')
ids=sys.argv[2:]; K=[l for l in L if not any(re.match(rf'\| {re.escape(i)} \|',l) for i in ids)]; print('deleted',len(L)-len(K)); open(f,'w').write('\n'.join(K))

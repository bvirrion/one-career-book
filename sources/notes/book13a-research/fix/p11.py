import sys; sys.path.insert(0,'sources/notes/run-9-14-tools')
from lib13a import *
def secdel(s,title):
    S(s); t=e._get(); i=t.index('\\section{How selective'); a=t.index('\\paragraph{'+title+'}',i); b=t.index('\n',t.index('% ledger:',a)); print(t[a:b]); e._put(t[:a]+t[b+1:].lstrip('\n'))
secdel('interior-designer','The American examination.'); secdel('animator','Spain.'); secdel('motion-graphics-designer','India.')
done()

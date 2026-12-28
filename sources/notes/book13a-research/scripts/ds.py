"""ds.py cNN.py "KEY" "title" "url" : adds a source to S"""
import sys
f,k,t,u=sys.argv[1:]; x=open(f).read()
if "'%s':("%k not in x: open(f,'w').write(x.replace('S={\n','S={\n%r:(%r,%r),\n'%(k,t,u),1))

import sys,re
R='/home/bvirrion/repositories/one-course/one-career-book/sources/ledger/'
import glob
D={}
for f in glob.glob(R+'study-10a-*.md')+glob.glob(R+'study-us-bls-9-14.md')+glob.glob(R+'study-10b-*.md')+glob.glob(R+'study-sciences-pay.md')+glob.glob(R+'study-minimum-wage.md'):
    for l in open(f):
        m=re.match(r'\| ([a-z0-9]+:[^ |]+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|',l)
        if m: D[m[1]]=(m[2],m[3],m[4],m[5])
for a in sys.argv[1:]:
    for k in D:
        if re.fullmatch(a if ':' in a else 'bizapay:'+a,k): print(k,'|',' | '.join(D[k]))

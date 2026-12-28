import sys,re,json
for p in sys.argv[1:]:
    t=open(p,encoding='utf8').read()
    t=re.sub(r'\\x([0-9a-fA-F]{2})',lambda m:chr(int(m[1],16)),t); t=re.sub(r'\\u([0-9a-fA-F]{4})',lambda m:chr(int(m[1],16)),t); t=t.replace('\\/','/')
    seen=set(); print('=====',p)
    for m in re.finditer(r'"jobCategory":"([^"]*)"|"jobTitle":"([^"]*)","salaryLow":(\d+),"salaryHigh":(\d+),"salaryMidpoint":(\d+)',t):
        if m[1] is not None: 
            c=m[1]
            if ('c',c) not in seen: print('##',c); seen.add(('c',c))
        else:
            k=(m[2],m[3],m[4],m[5])
            if k not in seen: print('%s | %s / %s / %s'%(m[2],m[3],m[5],m[4])); seen.add(k)

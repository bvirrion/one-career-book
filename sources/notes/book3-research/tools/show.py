import re,sys
t=open(f'spec/{sys.argv[1]}.txt').read()
skip={'people','img','fig','table','pay','map','sources','related'}
for m in re.finditer(r'(?ms)^@@(\w+)(.*?)(?=^@@|\Z)',t):
    if m[1] in skip or m[1] in('codes','title','paywho','job_en','slug','prefix'): continue
    print('@@'+m[1]+m[2].rstrip())

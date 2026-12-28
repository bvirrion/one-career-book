import sys,re
# gr.py name regex [n] [width]
n=int(sys.argv[3]) if len(sys.argv)>3 else 4; w=int(sys.argv[4]) if len(sys.argv)>4 else 150
t=re.sub(r'\s+',' ',open(f'/tmp/claude-1000/s/970553487341/scratchpad/book10b/txt/{sys.argv[1]}.txt',encoding='utf8',errors='replace').read())
print(f'== {sys.argv[1]} / {sys.argv[2]}  ({len(t)})')
last=-1;k=0
for m in re.finditer(sys.argv[2],t):
    if m.start()<last: continue
    print('  •',t[max(0,m.start()-w):m.end()+w]); last=m.end()+w; k+=1
    if k>=n: break

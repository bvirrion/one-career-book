f () 
{ 
    python3 - "$1" "$2" "${3:-500}" <<'P'
import sys,re
t=re.sub(r'\s+',' ',open(sys.argv[1]).read()); n=int(sys.argv[3]); last=-9999
for m in re.finditer(sys.argv[2],t,re.I):
    if m.start()-last<n: continue
    last=m.start(); print('>>',t[max(0,m.start()-n//4):m.start()+n]); 
P

}

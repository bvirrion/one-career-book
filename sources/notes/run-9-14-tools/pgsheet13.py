"""Page sheets for reading: pgsheet13.py first last [cols rows width]; margins cropped. Writes pg/s-<first>.jpg"""
import sys,subprocess,os
D='/tmp/claude-1000/s/970553487341/scratchpad/c13/pg/'
a,b=int(sys.argv[1]),int(sys.argv[2]); c,r,w=(list(map(int,sys.argv[3:6]))+[4,2,500])[:3] if len(sys.argv)>3 else (4,2,500)
n=c*r
for k in range(a,b+1,n):
    f=[D+'p-%03d.jpg'%i for i in range(k,min(k+n,b+1)) if os.path.exists(D+'p-%03d.jpg'%i)]; x=[]
    for i in f: x+=['-i',i]
    fl=''.join(f'[{i}]crop=iw*0.84:ih*0.90:iw*0.08:ih*0.04,scale={w}:-2[v{i}];' for i in range(len(f)))
    h='h0'
    lay='|'.join(('+'.join(['w0']*(i%c)) or '0')+'_'+('+'.join(['h0']*(i//c)) or '0') for i in range(len(f)))
    fl+=''.join(f'[v{i}]' for i in range(len(f)))+(f'xstack=inputs={len(f)}:layout={lay}:fill=white' if len(f)>1 else 'null')
    subprocess.run(['ffmpeg','-loglevel','error','-y']+x+['-filter_complex',fl,'-frames:v','1','-q:v','3',D+'s-%03d.jpg'%k]); print(D+'s-%03d.jpg'%k)

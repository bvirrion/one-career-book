import sys,json,subprocess,re,os
PDF=sys.argv[1]; t=subprocess.run(['pdftotext','-layout',PDF,'-'],capture_output=True,text=True).stdout.split('\f')
lead=[i+1 for i,p in enumerate(t) if re.search(r'^\s*(\d+\.\d+\s+)?Where it leads\s*$',p,re.M) and i>14]
print(len(lead),lead[:23])
def sheet(name,pp,r):
    d=f'fin/s-{name}'; os.makedirs(d,exist_ok=True)
    for i,p in enumerate(pp): subprocess.run(['pdftoppm','-r',str(r),'-f',str(p),'-l',str(p),'-png','-singlefile',PDF,f'{d}/{i:02d}'])
    subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate','1','-i',f'{d}/%02d.png','-vf',f'tile=4x{(len(pp)+3)//4}:padding=6:color=black','-frames:v','1',f'fin/{name}.png'])
sheet('L1',lead[:8],72); sheet('L2',lead[8:16],72); sheet('L3',lead[16:23],72)
_,m,p=json.load(open('fin/p.json')); k=sorted(set(m[:23]+p[:23])); print(len(k),k)
for n in range(0,len(k),8): sheet(f'P{n//8+1}',k[n:n+8],76)

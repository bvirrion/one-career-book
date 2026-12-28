import sys,subprocess,os
from PIL import Image,ImageChops
# sheet.py pdf first last outprefix [n]
pdf,a,b,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
n=int(sys.argv[5]) if len(sys.argv)>5 else 2
ims=[]
for p in range(a,b+1):
    subprocess.run(['pdftoppm','-png','-r','115','-f',str(p),'-l',str(p),'-singlefile',pdf,out+'_t'],check=True)
    im=Image.open(out+'_t.png').convert('RGB'); im.load()
    w,h=im.size
    im=im.crop((int(w*.07),int(h*.03),int(w*.93),int(h*.97)))
    ims.append(im)
for k in range(0,len(ims),n):
    g=ims[k:k+n]; W=sum(i.size[0] for i in g)+10*(len(g)-1); H=max(i.size[1] for i in g)
    s=Image.new('RGB',(W,H),(80,80,80)); x=0
    for i in g: s.paste(i,(x,0)); x+=i.size[0]+10
    s.save(f'{out}_{a+k:03d}.png'); print(f'{out}_{a+k:03d}.png',s.size)
os.unlink(out+'_t.png')

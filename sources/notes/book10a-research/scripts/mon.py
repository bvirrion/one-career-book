import sys,os
from PIL import Image
d,a=sys.argv[1],115
for k in range(3):
    ims=[Image.open(f'{d}/p-{n}.png') for n in range(a+k*32,a+k*32+32) if os.path.exists(f'{d}/p-{n}.png')]
    w,h=ims[0].size; c=Image.new('RGB',(8*(w+4),4*(h+4)))
    for i,m in enumerate(ims): c.paste(m,((i%8)*(w+4),(i//8)*(h+4)))
    c.save(f'{d}/m{k}.png')

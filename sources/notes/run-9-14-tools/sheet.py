import glob,os,subprocess,sys
S='/tmp/claude-1000/s/970553487341/scratchpad/'
seen=set(open(S+'seen.txt').read().split()) if os.path.exists(S+'seen.txt') else set()
fs=[f for n in range(9,15) for f in glob.glob('images/book%d/ai/*.jpg'%n) if os.path.getsize(f)>20000 and f+':%d'%os.path.getmtime(f) not in seen]
fs.sort(key=os.path.getmtime); fs=fs[:int(sys.argv[1]) if len(sys.argv)>1 else 24]
tag=str(len(seen))
for i in range(0,len(fs),6):
    g=fs[i:i+6]; a=[]
    for f in g: a+=['-i',f]
    n=len(g); 
    sc=';'.join('[%d]scale=760:506:force_original_aspect_ratio=decrease,pad=764:512[v%d]'%(k,k) for k in range(n))
    lay='|'.join('%d_%d'%((k%2)*770,(k//2)*517) for k in range(n))
    fl=sc+(';'+''.join('[v%d]'%k for k in range(n))+'xstack=inputs=%d:layout=%s'%(n,lay) if n>1 else '')
    o=S+'sheet_%s_%d.jpg'%(tag,i//6)
    subprocess.run(['ffmpeg','-loglevel','error','-y']+a+['-filter_complex',fl,'-frames:v','1','-q:v','4',o])
    print(o,[os.path.basename(f)[:-4] for f in g])
open(S+'seen.txt','a').write('\n'.join(f+':%d'%os.path.getmtime(f) for f in fs)+'\n')

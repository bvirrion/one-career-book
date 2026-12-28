import glob,re,os
have={os.path.basename(f)[:-4] for f in glob.glob('parts/book12/careers/*.tex')}
g=''.join(open(f'parts/book12/groups/{x}.tex').read() for x in('education','languages-and-writing','sport'))
have={h for h in have if '{parts/book12/careers/%s}'%h in g}
for f in glob.glob('parts/book12/careers/*.tex'):
    if os.path.basename(f)[:-4] not in have: continue
    s=open(f).read(); n=re.sub(r'%REF:([a-z-]+)\n',lambda m:' (\\cref{ch:%s})'%m[1] if m[1] in have else m[0],s)
    if n!=s: open(f,'w').write(n); print(f)

import os, re, glob
DOCS='/home/uker/my/wiki/docs'
tot=0; files={}
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    lines=open(f,encoding='utf-8').read().split('\n')
    c=0
    for i,l in enumerate(lines):
        s=l.strip()
        if s.startswith('$$') and s.endswith('$$') and len(s)>4:
            prev = lines[i-1] if i>0 else ''
            nxt = lines[i+1] if i+1<len(lines) else ''
            ind = ' '*(len(l)-len(l.lstrip()))
            if prev.strip()!='' and not prev.strip().startswith('$$'):
                c+=1
            if nxt.strip()!='':
                c+=1
    if c: files[rel]=c; tot+=c
print('total missing blank-line slots:', tot, 'in', len(files), 'files')
for k,v in sorted(files.items(), key=lambda x:-x[1])[:15]: print(v,k)

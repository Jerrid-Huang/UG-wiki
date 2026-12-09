import os, re, glob
DOCS='/home/uker/my/wiki/docs'
fixed=0
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    lines=open(f,encoding='utf-8').read().split('\n')
    out=[]
    i=0
    changed=False
    while i < len(lines):
        l=lines[i]; s=l.strip()
        ind=' '*(len(l)-len(l.lstrip()))
        if s.startswith('$$') and s.endswith('$$') and len(s)>4:
            if out and out[-1].strip()!='' and not out[-1].strip().startswith('$$'):
                out.append(ind); fixed+=1; changed=True
            out.append(l)
            # 后一行
            if i+1 < len(lines) and lines[i+1].strip()!='':
                out.append(ind); fixed+=1; changed=True
            i+=1
            continue
        out.append(l); i+=1
    if changed:
        open(f,'w',encoding='utf-8').write('\n'.join(out))
print('inserted blank lines:', fixed)

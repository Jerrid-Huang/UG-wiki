import os, re, glob
DOCS='/home/uker/my/wiki/docs'
self_links=[]; dup_h2=[]
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    t=open(f,encoding='utf-8').read()
    for m in re.finditer(r'\]\(([^)#]+\.md)', t):
        tgt=os.path.normpath(os.path.join(os.path.dirname(f), m.group(1)))
        if os.path.abspath(tgt)==os.path.abspath(f): self_links.append((rel, m.group(1)))
    h2=[l for l in t.split('\n') if l.startswith('## ')]
    if len(h2)!=len(set(h2)): dup_h2.append((rel, [x for x in h2 if h2.count(x)>1]))
print('self links:', len(self_links), self_links[:5])
print('duplicate h2:', len(dup_h2), dup_h2[:5])

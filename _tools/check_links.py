import os, re
DOCS='/home/uker/my/wiki/docs'
bad=[]
link_re=re.compile(r'\]\(([^)\s]+?)(#[^)]*)?\)')
for root, dirs, files in os.walk(DOCS):
    for fn in sorted(files):
        if not fn.endswith('.md'): continue
        p=os.path.join(root,fn); rel=os.path.relpath(p,DOCS)
        t=open(p,encoding='utf-8').read()
        for m in link_re.finditer(t):
            tgt=m.group(1)
            if tgt.startswith(('http','mailto:','#')): continue
            if '.md' not in tgt: continue
            abs_p=os.path.normpath(os.path.join(os.path.dirname(p), tgt))
            if not os.path.exists(abs_p):
                bad.append((rel, tgt))
print('broken links:', len(bad))
for b in bad[:25]: print(b)

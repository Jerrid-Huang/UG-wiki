import os, re, glob, collections
DOCS='/home/uker/my/wiki/docs'
sents=collections.defaultdict(set)
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    if os.path.basename(f) in ('index.md','guide.md','all-pages.md'): continue
    t=open(f,encoding='utf-8').read()
    t=re.sub(r'\$\$.*?\$\$','',t,flags=re.S)
    for s in re.split(r'[。！？\n]', t):
        s=s.strip()
        if len(s)>=45 and not s.startswith('-') and not s.startswith('|'):
            sents[s].add(rel)
dups=[(s,v) for s,v in sents.items() if len(v)>1]
print('duplicate long sentences:',len(dups))
for s,v in dups[:12]:
    print(' ', s[:60], '->', list(v)[:3])

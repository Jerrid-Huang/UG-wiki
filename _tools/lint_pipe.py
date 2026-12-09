import os, re, glob
DOCS='/home/uker/my/wiki/docs'
FENCE=chr(96)*3
hits=[]
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    lines=open(f,encoding='utf-8').read().split('\n')
    infence=False
    for i,l in enumerate(lines):
        st=l.strip()
        if st.startswith(FENCE) or st.startswith('~~~'):
            infence = not infence; continue
        if infence: continue
        if not st.startswith('|'): continue
        for m in re.finditer(r'\$([^$\n]+)\$', l):
            seg=m.group(1)
            if '|' in seg and '\\|' not in seg:
                hits.append((rel,i+1,st[:90]))
print('table math with raw pipe:', len(hits))
for h in hits[:20]: print(h)

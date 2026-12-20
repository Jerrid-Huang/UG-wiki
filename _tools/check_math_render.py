import os, re, glob
DOCS='/home/uker/my/wiki/docs'; SITE='/home/uker/my/wiki/site'
FENCE=chr(96)*3
pat=re.escape(FENCE)+r'.*?'+re.escape(FENCE)
mism=[]
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    if os.path.basename(f) in ('index.md','guide.md','about.md','all-pages.md'): continue
    t=open(f,encoding='utf-8').read()
    t=re.sub(pat,'',t,flags=re.S)
    t=re.sub(r'`[^`]*`','',t)
    md_blocks = t.count('$$')//2
    hp = os.path.join(SITE, rel.replace('.md','/index.html'))
    if not os.path.exists(hp): mism.append((rel,'NO HTML')); continue
    h=open(hp,encoding='utf-8').read()
    html_blocks = len(re.findall(r'<div class="arithmatex">', h))
    if md_blocks != html_blocks:
        mism.append((rel, md_blocks, html_blocks))
print('pages with block-math mismatch:', len(mism))
for m in mism[:15]: print(m)

import re, glob, os
DOCS='/home/uker/my/wiki/docs'
skip={'appendix/sources.md','about.md','guide.md'}
pats=[
 (r'（讲义\s*p\.\s*[0-9]+(?:\s*[–\-]\s*[0-9]+)?）',''),
 (r'（讲义第\s*[0-9]+\s*讲[^）]*）',''),
 (r'（[^）]*讲义[^）]*p\.\s*[0-9]+[^）]*）',''),
 (r'（[^）]*教材[^）]*p\.\s*[0-9]+[^）]*）',''),
 (r'，?\s*(?:见|参见)\s*讲义\s*p\.\s*[0-9]+(?:\s*[–\-]\s*[0-9]+)?',''),
 (r'讲义\s*p\.\s*[0-9]+(?:\s*[–\-]\s*[0-9]+)?',''),
 (r'教材\s*p\.\s*[0-9]+(?:\s*[–\-]\s*[0-9]+)?',''),
 (r'第\s*[0-9]+\s*讲的',''),
 (r'讲义用','这里用'),
 (r'讲义取','这里取'),
 (r'讲义把','这里把'),
 (r'讲义中','本节中'),
 (r'教材中','本节中'),
 (r'教材指出',''),
 (r'教材用',''),
 (r'教材把','这里把'),
 (r'讲义只','本节只'),
]
changed=0
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    if rel in skip: continue
    s=open(f,encoding='utf-8').read(); o=s
    for a,b in pats: s=re.sub(a,b,s)
    s=re.sub(r'[ \t]+\n','\n',s)
    if s!=o:
        open(f,'w',encoding='utf-8').write(s); changed+=1
print('files changed', changed)

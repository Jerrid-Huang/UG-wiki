import os, re, glob, json
DOCS='/home/uker/my/wiki/docs'
tot={'pages':0,'lines':0,'abs':0,'det':0,'ex':0,'hw':0,'chars':0,'links':0}
rows=[]
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    if os.path.basename(f) in ('index.md','guide.md'): continue
    t=open(f,encoding='utf-8').read()
    d={'p':rel,'lines':len([l for l in t.split('\n') if l.strip()]),
       'abs':len(re.findall(r'^!!! abstract',t,re.M)),'det':len(re.findall(r'^\?\?\?',t,re.M)),
       'ex':len(re.findall(r'^!!! example',t,re.M)),'links':len(re.findall(r'\]\([^)]+\.md',t)),
       'chars':len(t)}
    rows.append(d)
    for k in ('lines','abs','det','ex','links','chars'): tot[k]+=d[k]
    tot['pages']+=1
hw=sum(len(re.findall(r'^\d+\.\s', open(os.path.join(DOCS,r['p']),encoding='utf-8').read(), re.M)) for r in rows)
print('pages',tot['pages'],'lines',tot['lines'],'chars',tot['chars'],'abstract',tot['abs'],'details',tot['det'],'example',tot['ex'],'links',tot['links'])
print('avg lines', round(tot['lines']/tot['pages'],1), 'avg chars', round(tot['chars']/tot['pages']))
by={}
for r in rows:
    k=r['p'].split('/')[0]
    by.setdefault(k,{'n':0,'l':0,'d':0}).update()
    by[k]['n']+=1; by[k]['l']+=r['lines']; by[k]['d']+=r['det']
print(json.dumps({k:(v['n'],v['l'],v['d']) for k,v in by.items()}, ensure_ascii=False))

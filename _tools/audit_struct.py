import os, re, glob
DOCS='/home/uker/my/wiki/docs'
rows=[]
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    if os.path.basename(f) in ('index.md','guide.md'): continue
    t=open(f,encoding='utf-8').read()
    if '本页为占位页' in t: continue
    rows.append({
      'p':rel,
      'tip': '!!! tip "前置与后续"' in t,
      'ex': bool(re.search(r'^##\s*例题', t, re.M)),
      'hw': bool(re.search(r'^##\s*习题', t, re.M)),
      'rel': bool(re.search(r'^##\s*相关页面', t, re.M)),
      'src': bool(re.search(r'^##\s*教材出处', t, re.M)),
      'num': len(re.findall(r'^##\s*[0-9]+\.', t, re.M)),
      'cn': len(re.findall(r'^##\s*[一二三四五六七八九十]+、', t, re.M)),
    })
miss = {k: [r['p'] for r in rows if not r[k]] for k in ('tip','ex','hw','rel','src')}
print('pages', len(rows))
for k,v in miss.items():
    print(k, 'missing', len(v), v[:6])
print('mixed numbering pages:', sum(1 for r in rows if r['cn']>0), 'cn-style;', sum(1 for r in rows if r['num']>2), 'arabic')
print('samples cn:', [r['p'] for r in rows if r['cn']>0][:8])

import os, re, sys
ROOT='/home/uker/my/wiki'
LOG=os.path.join(ROOT,'_meta/split_log.tsv')
NAV=os.path.join(ROOT,'mkdocs.yml')
rows=[]
for line in open(LOG,encoding='utf-8').read().split('\n')[1:]:
    if not line.strip(): continue
    parts=line.split('\t')
    if len(parts)<3: continue
    d,orig,news=parts[0],parts[1],parts[2]
    lst=[p for p in news.split(';') if p]
    rows.append((orig,lst))
txt=open(NAV,encoding='utf-8').read().split('\n')
out=[]; added=0
for line in txt:
    out.append(line)
    m=re.match(r'^(\s*)- (.+)$', line)
    if not m: continue
    ind, rest = m.group(1), m.group(2)
    # 取路径部分
    path = rest.split(': ',1)[1] if ': ' in rest else rest
    for orig, lst in rows:
        if path.strip()==orig:
            for p in lst:
                entry='%s- %s'%(ind,p)
                if entry not in txt and entry not in out:
                    out.append(entry); added+=1
open(NAV,'w',encoding='utf-8').write('\n'.join(out))
print('added nav entries:', added)

import os, re, glob
DOCS='/home/uker/my/wiki/docs'
cmds = ['dot','frac','sqrt','alpha','beta','gamma','delta','lambda','mu','sigma','omega','pi','theta','sum','int','infty','le','ge','ne','to','times','cdot','approx','equiv','subset','in','forall','exists','partial','nabla','hat','bar','vec','mathbb','mathcal','binom','left','right','quad','qquad','text','begin','end','prod','lim','log','exp','max','min','deg','gcd']
pat = re.compile(r'(?<![\\A-Za-z])(' + '|'.join(cmds) + r')(?![A-Za-z])')
hits=[]
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    for i,l in enumerate(open(f,encoding='utf-8').read().split('\n')):
        if l.startswith('    ') or l.startswith('|') : pass
        # 只在公式片段内检查
        for m in re.finditer(r'\$\$?([^$\n]{1,400})\$\$?', l):
            seg=m.group(1)
            for mm in pat.finditer(seg):
                tok=mm.group(1)
                # 排除数学里正常的英文单词语境（如 \text{} 内）
                hits.append((rel,i+1,tok,seg[max(0,mm.start()-30):mm.start()+30]))
print('suspicious bare latex command tokens:', len(hits))
from collections import Counter
c=Counter(h[2] for h in hits); print(c.most_common(12))
for h in hits[:25]: print(h[0], h[1], h[2], '|', h[3].replace('\n',' ')[:70])

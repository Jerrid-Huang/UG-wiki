import os, re, glob
DOCS='/home/uker/my/wiki/docs'
cmds = ['frac','sqrt','dot','alpha','beta','gamma','delta','lambda','sigma','omega','theta','infty','times','cdot','approx','equiv','forall','exists','partial','nabla','mathbb','mathcal','binom','prod','lim','quad','left','right','sum','int','pi','mu','rho','phi','psi','chi','eta','kappa','nu','tau','xi','zeta']
pat = re.compile(r'(?<![\\A-Za-z])(' + '|'.join(cmds) + r')(?![A-Za-z])')
hits=[]
for f in sorted(glob.glob(DOCS+'/**/*.md', recursive=True)):
    rel=os.path.relpath(f,DOCS)
    for i,l in enumerate(open(f,encoding='utf-8').read().split('\n')):
        for m in re.finditer(r'\$\$?([^$\n]{1,600})\$\$?', l):
            seg=m.group(1)
            for mm in pat.finditer(seg):
                tok=mm.group(1)
                # 过滤：\mathrm{...} 内的、以及 x.left 这类成员访问
                pre=seg[max(0,mm.start()-12):mm.start()]
                if 'mathrm{' in pre or 'text{' in pre: continue
                if pre.endswith('.') or pre.endswith('_') or pre.endswith('^'): continue
                hits.append((rel,i+1,tok,seg[max(0,mm.start()-35):mm.start()+35]))
print('possible mangled commands:', len(hits))
for h in hits[:30]: print(h[0], h[1], h[2], '|', h[3][:80])

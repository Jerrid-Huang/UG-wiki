import os, re, sys, glob
DOCS='/home/uker/my/wiki/docs'
CLAIM=re.compile(r'^!{3}\s+(abstract|theorem)\s+"(定义|定理|命题|引理|推论|性质|公理|假设|事实)\s*[0-9]')
GOAL=re.compile(r'^\**\s*(要证|即证|只需证|目标|我们要证|下面证明|下证)')
def audit(path):
    lines=open(path,encoding='utf-8').read().split('\n')
    out=[]
    for i,l in enumerate(lines):
        m=re.match(r'^(\s*)\?{3}\s+note\s+"((?:证明|推导)(?:（[^）]*）)?)"', l)
        if not m: continue
        kind=m.group(2); claim=None; claimline=None
        for j in range(i-1, max(-1,i-30), -1):
            if re.match(r'^\s*!{3}\s+(abstract|theorem)\s+"', lines[j]):
                claim=(j+1, lines[j].strip()); break
            if re.match(r'^\s*!{3}\s+(example|tip|note|abstract)', lines[j]) and j>i-30:
                break
        if claim is None:
            out.append((i+1, kind, 'NO-CLAIM', lines[i].strip()))
        elif not CLAIM.match(claim[1]):
            out.append((i+1, kind, 'CLAIM-NOT-NUMBERED', claim[1][:70]))
        k=i+1
        while k < len(lines) and lines[k].strip()=='': k+=1
        body=lines[k].strip() if k < len(lines) else ''
        if not GOAL.match(body):
            out.append((i+1, kind, 'NO-GOAL-LINE', body[:70]))
    return out
args=[a for a in sys.argv[1:] if a]
files=args if args else sorted(glob.glob(DOCS+'/**/*.md', recursive=True))
bad=0; files_bad=0
for f in files:
    if os.path.basename(f) in ('guide.md','index.md','about.md','all-pages.md'): continue
    if not os.path.exists(f):
        f=os.path.join(DOCS, f[5:] if f.startswith('docs/') else f)
    v=audit(f)
    if v:
        files_bad+=1; bad+=len(v)
        print('==', os.path.relpath(f,DOCS))
        for x in v: print('   line %-4d %-6s %s  %s'%(x[0],x[1],x[2],x[3]))
print('SUMMARY: %d violations in %d files'%(bad, files_bad))

import os, re
ROOT='/home/uker/my/wiki'; DOCS=ROOT+'/docs'
MODULES = [
 ("数学", ["math/logic","math/logic-formal","math/linear-algebra","math/real-analysis","math/analysis","math/calculus",
           "math/ode","math/numerical-linear-algebra","math/numerical-analysis","math/probability","math/math-physics",
           "math/statistics","opt","graph"]),
 ("物理", ["physics/quantum","physics/qm","physics/electromagnetism","physics/mechanics","physics/thermal","physics/circuits",
           "electronics","electronics/digital","electronics/analog"]),
 ("计算机", ["systems","systems/ics","systems/co","systems/db","systems/os","systems/network","ds","algo","misc","compiler","ml"]),
]
def title_of(rel):
    p=os.path.join(DOCS,rel)
    if not os.path.exists(p): return os.path.basename(rel)
    for line in open(p,encoding='utf-8'):
        if line.startswith('# '): return line[2:].strip()
    return os.path.basename(rel)
def pages(d):
    if not os.path.isdir(os.path.join(DOCS,d)): return []
    fs=[f for f in sorted(os.listdir(os.path.join(DOCS,d))) if f.endswith('.md') and f!='index.md']
    return [d+'/'+f for f in fs]
def q(s): return '"%s"'%s.replace('"','\\"')
L=['nav:','  - 首页: index.md','  - 阅读指南: guide.md']
seen=set()
for mod, subs in MODULES:
    modidx={'数学':'math/index.md','物理':'physics/index.md','计算机':'cs/index.md'}[mod]
    L.append('  - %s:'%q(mod))
    L.append('      - %s'%modidx)
    seen.add(modidx)
    for d in subs:
        ps=pages(d); idx=d+'/index.md'
        if not ps and not os.path.exists(os.path.join(DOCS,idx)): continue
        name=title_of(idx)
        L.append('      - %s:'%q(name))
        if os.path.exists(os.path.join(DOCS,idx)):
            L.append('          - %s'%idx); seen.add(idx)
        for p in ps:
            L.append('          - %s: %s'%(q(title_of(p)), p)); seen.add(p)
L.append('  - %s:'%q("附录"))
L.append('      - appendix/index.md'); seen.add('appendix/index.md')
for p in pages('appendix'):
    L.append('      - %s: %s'%(q(title_of(p)), p)); seen.add(p)
L.append('  - 关于本站: about.md'); seen.add('about.md')
# 兜底：把漏掉的页面挂到附录下
missing=[]
for root, dirs, files in os.walk(DOCS):
    for f in files:
        if not f.endswith('.md'): continue
        rel=os.path.relpath(os.path.join(root,f),DOCS).replace(os.sep,'/')
        if rel not in seen: missing.append(rel)
if missing:
    L.append('  - %s:'%q("其他页面"))
    for p in sorted(missing): L.append('      - %s: %s'%(q(title_of(p)), p))
navtxt='\n'.join(L)+'\n'
cfg=open(ROOT+'/mkdocs.yml',encoding='utf-8').read()
new=re.sub(r'\nnav:\n[\s\S]*?\n(?=markdown_extensions:)', '\n'+navtxt+'\n', cfg, count=1)
assert new!=cfg, 'nav unchanged'
open(ROOT+'/mkdocs.yml','w',encoding='utf-8').write(new)
print('nav pages:', navtxt.count(': ')+0, 'missing:', len(missing))
for m in missing[:5]: print('  MISSING', m)

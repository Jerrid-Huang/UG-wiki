import os, re
ROOT='/home/uker/my/wiki'; DOCS=ROOT+'/docs'
MODULES = [
 ("数学", ["math/logic","math/logic-formal","math/linear-algebra","math/real-analysis","math/functional-analysis","math/analysis","math/calculus",
           "math/ode","math/numerical-linear-algebra","math/numerical-analysis","math/probability","math/math-physics","math/complex-analysis",
           "math/statistics","math/ml-math","opt","graph","or"]),
 ("物理", ["physics/mechanics","physics/optics","physics/electromagnetism","physics/modern","physics/quantum","physics/qm",
           "physics/thermal","physics/signals","physics/circuits","electronics","electronics/digital","electronics/analog"]),
 ("计算机", ["systems","systems/ics","systems/co","systems/db","systems/os","systems/network","ds","algo","misc","compiler","ml"]),
]
# 需要分组的子模块：目录 -> [(组名, [文件名...])]
GROUPS = {
 "math/ml-math": [
   ("数学语言", ["linear-algebra.md","analytic-geometry.md"]),
   ("微分与概率", ["vector-calculus.md","probability-distributions.md"]),
   ("优化与模型", ["continuous-optimization.md","models-from-data.md"]),
 ],

 "opt": [
   ("导论与凸分析", ["intro.md","convex-sets.md","convex-sets-basics.md","convex-sets-common.md","convex-sets-operations.md",
                     "convex-functions.md","convex-functions-basics.md","convex-functions-operations.md","convex-functions-conjugate-quasiconvex.md"]),
   ("最优性与对偶", ["optimality.md","duality.md","duality-basics.md","duality-strong.md","duality-sensitivity.md"]),
   ("一阶与二阶方法", ["gradient-descent.md","gradient-descent-stepsize.md","gradient-descent-convergence.md","gradient-descent-nonconvex.md",
                      "gradient-accelerated.md","gradient-accelerated-subgradient.md","gradient-accelerated-proximal.md","gradient-accelerated-momentum.md",
                      "newton.md","newton-classical.md","newton-damped-inexact.md","newton-quasinewton.md"]),
   ("约束与分解算法", ["dual-algorithms.md","dual-algorithms-dual-problem.md","dual-algorithms-proximal.md","dual-algorithms-chambolle-pock.md",
                     "alm.md","alm-penalty-multiplier.md","alm-general-constraints.md","alm-basis-pursuit-dual.md",
                     "admm.md","admm-derivation.md","admm-convergence.md","admm-applications.md"]),
   ("随机方法与前沿", ["sgd.md","sgd-sampling.md","sgd-convergence.md","sgd-momentum-adaptive.md",
                     "variance-reduction.md","variance-reduction-sag-saga.md","variance-reduction-svrg.md","variance-reduction-nonconvex-adaptive.md"]),
   ("建模与内点法", ["boyd-modeling.md","boyd-interior-point.md","boyd-gp-relaxation.md"]),
 ],
 "graph": [
   ("图与树", ["basics.md","graph-basic.md","trees.md","connectivity.md","planar.md"]),
   ("匹配与网络流", ["matching.md","network-flow.md","maxflow.md"]),
   ("特殊图与矩阵", ["euler-hamilton.md","coloring.md","digraph.md","graph-matrix.md","scale-free.md"]),
   ("图论算法", ["sssp.md","apsp.md","mst.md"]),
 ],
 "algo": [
   ("复杂度与分析方法", ["asymptotics.md","recurrences.md","probabilistic.md","amortized.md"]),
   ("排序与选择", ["elementary-sorting.md","quicksort.md","heapsort.md","linear-sorting.md","order-statistics.md"]),
   ("算法设计", ["divide-conquer.md","dp.md","greedy.md"]),
   ("进阶专题", ["fft.md","online-algorithms.md","erickson-backtracking.md","erickson-flow-app.md"]),
 ],
 "math/math-physics": [
   ("复变函数", ["complex.md","analytic.md","integration.md","series.md","residue.md","conformal.md","laplace-transform.md"]),
   ("数学物理方程", ["pde-modeling.md","separation.md","special-functions.md","integral-transform.md"]),
 ],
}
def title_of(rel):
    p=os.path.join(DOCS,rel)
    if not os.path.exists(p): return os.path.basename(rel)
    for line in open(p,encoding='utf-8'):
        if line.startswith('# '): return line[2:].strip()
    return os.path.basename(rel)
def ordered_pages(d):
    base=os.path.join(DOCS,d)
    if not os.path.isdir(base): return []
    files=[f for f in os.listdir(base) if f.endswith('.md') and f!='index.md']
    order=[]
    idx=os.path.join(base,'index.md')
    if os.path.exists(idx):
        txt=open(idx,encoding='utf-8').read()
        for m in re.finditer(r'\]\(([A-Za-z0-9_\-\.]+\.md)\)', txt):
            f=m.group(1)
            if f in files and f not in order: order.append(f)
    rest=[f for f in sorted(files) if f not in order]
    return [d+'/'+f for f in order+rest]
def q(s): return '"%s"'%s.replace('"','\\"')
L=['nav:','  - 首页: index.md','  - 阅读指南: guide.md']
seen={'index.md','guide.md'}
for mod, subs in MODULES:
    modidx={'数学':'math/index.md','物理':'physics/index.md','计算机':'cs/index.md'}[mod]
    L.append('  - %s:'%q(mod)); L.append('      - %s'%modidx); seen.add(modidx)
    for d in subs:
        ps=ordered_pages(d); idx=d+'/index.md'
        if not ps and not os.path.exists(os.path.join(DOCS,idx)): continue
        L.append('      - %s:'%q(title_of(idx)))
        if os.path.exists(os.path.join(DOCS,idx)):
            L.append('          - %s'%idx); seen.add(idx)
        groups=GROUPS.get(d)
        if groups:
            used=set()
            for gname, gfiles in groups:
                gp=[d+'/'+f for f in gfiles if os.path.exists(os.path.join(DOCS,d,f))]
                if not gp: continue
                L.append('          - %s:'%q(gname))
                for p in gp:
                    L.append('              - %s: %s'%(q(title_of(p)), p)); seen.add(p); used.add(p)
            leftover=[p for p in ps if p not in used]
            if leftover:
                L.append('          - %s:'%q("其他"))
                for p in leftover:
                    L.append('              - %s: %s'%(q(title_of(p)), p)); seen.add(p)
        else:
            for p in ps:
                L.append('          - %s: %s'%(q(title_of(p)), p)); seen.add(p)
L.append('  - %s:'%q("附录")); L.append('      - appendix/index.md'); seen.add('appendix/index.md')
for p in ordered_pages('appendix'):
    L.append('      - %s: %s'%(q(title_of(p)), p)); seen.add(p)
L.append('  - 关于本站: about.md'); seen.add('about.md')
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
print('nav lines:', navtxt.count(chr(10)), 'missing:', len(missing))

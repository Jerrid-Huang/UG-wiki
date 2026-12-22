import os, re, json
ROOT='/home/uker/my/wiki'; DOCS=ROOT+'/docs'

MODULES = [
 ("数学", "math/index.md", [
   ("分析与方程", ["math/analysis","math/calculus","math/real-analysis","math/complex-analysis","math/ode","math/functional-analysis"]),
   ("代数与离散", ["math/linear-algebra","math/logic","math/logic-formal","math/graph"]),
   ("概率与统计", ["math/probability","math/statistics"]),
   ("计算数学与运筹", ["math/numerical-analysis","math/numerical-linear-algebra","math/opt","math/or"]),
   ("交叉与应用", ["math/math-physics","math/ml-math"]),
 ]),
 ("物理", "physics/index.md", [
   ("经典物理", ["physics/mechanics","physics/thermal","physics/electromagnetism","physics/optics"]),
   ("近代与量子", ["physics/modern","physics/quantum","physics/qm"]),
 ]),
 ("电子与信息", "electronics/index.md", [
   ("电路与电子", ["electronics/circuits","electronics/analog","electronics/digital"]),
   ("信号与系统", ["electronics/signals"]),
 ]),
 ("计算机", "cs/index.md", [
   ("计算机基础", ["cs/ds","cs/algo"]),
   ("计算机系统", ["cs/systems"]),
   ("语言与智能", ["cs/compiler","cs/ml"]),
 ]),
]

GROUPS = {
 "math/opt": [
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
 "math/math-physics": [
   ("复变函数", ["complex.md","analytic.md","integration.md","series.md","residue.md","conformal.md","laplace-transform.md"]),
   ("数学物理方程", ["pde-modeling.md","separation.md","special-functions.md","integral-transform.md"]),
 ],
 "math/ml-math": [
   ("数学语言", ["linear-algebra.md","analytic-geometry.md"]),
   ("微分与概率", ["vector-calculus.md","probability-distributions.md"]),
   ("优化与模型", ["continuous-optimization.md","models-from-data.md"]),
 ],
 "cs/algo": [
   ("复杂度与分析", ["asymptotics.md","recurrences.md","probabilistic.md","amortized.md"]),
   ("排序与选择", ["elementary-sorting.md","quicksort.md","heapsort.md","linear-sorting.md","order-statistics.md",
                  "internal-sorting.md","external-sorting.md"]),
   ("算法设计", ["divide-conquer.md","dp.md","greedy.md"]),
   ("图算法", ["graph/mst.md","graph/sssp.md","graph/apsp.md","graph/network-flow.md","graph/maxflow.md","graph/erickson-flow-app.md"]),
   ("进阶专题", ["fft.md","online-algorithms.md","erickson-backtracking.md"]),
   ("算法专题", ["topics/index.md","topics/bit-tricks.md","topics/number-theory.md","topics/string.md","topics/geometry.md",
                "topics/counting.md","topics/np.md","topics/approximation.md"]),
 ],
 "cs/ml": [
   ("机器学习基础", ["bishop-probabilistic.md","density-estimation.md","latent-variable-models.md","approximate-inference.md",
                   "monte-carlo.md","graphical-models.md"]),
   ("深度学习", ["d2l-linear-mlp.md","d2l-cnn.md" if False else "d2l-cnn.md","d2l-rnn-attention.md","prince-neural.md","bishop-deep.md",
                "deep-learning-training.md","deep-practice.md","autoencoders.md","representation-learning.md",
                "bishop-generative.md","prince-generative.md","language-models.md"]),
 ],
}

SYSTEM_SUBS = [
   "cs/systems/ics", "cs/systems/co", "cs/systems/os", "cs/systems/network", "cs/systems/db",
]

def q(s): return json.dumps(s, ensure_ascii=False)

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
        txt=open(idx,encoding='utf-8').read() if False else open(idx,encoding='utf-8').read()
        for m in re.finditer(r'\]\(([A-Za-z0-9_\-\.]+\.md)\)', txt):
            f=m.group(1)
            if f in files and f not in order: order.append(f)
    rest=[f for f in sorted(files) if f not in order]
    return [d+'/'+f for f in order+rest]

L=[]; seen=set()

def emit_page(path, indent):
    if path in seen:
        return
    seen.add(path)
    L.append(indent + '- %s: %s' % (q(title_of(path)), path))

def emit_direction(d, indent, groups=None):
    idx=d+'/index.md'
    L.append(indent + '- %s:' % q(title_of(idx)))
    base=indent+'    '
    if os.path.exists(os.path.join(DOCS,idx)):
        L.append(base + '- %s' % idx); seen.add(idx)
    if groups is not None:
        used=set()
        for gname, gfiles in groups:
            gp=[d+'/'+f for f in gfiles if os.path.exists(os.path.join(DOCS,d,f))]
            if not gp: continue
            L.append(base + '- %s:' % q(gname))
            for p in gp:
                L.append(base+'    - %s: %s' % (q(title_of(p)), p)); seen.add(p); used.add(p)
        leftover=[p for p in ordered_pages(d) if p not in used]
        if leftover:
            L.append(base + '- %s:' % q('其他'))
            for p in leftover:
                L.append(base+'    - %s: %s' % (q(title_of(p)), p)); seen.add(p)
    else:
        for p in ordered_pages(d):
            L.append(base + '- %s: %s' % (q(title_of(p)), p)); seen.add(p)

# build nav
L.append('nav:')
L.append('  - 首页: index.md')
L.append('  - 阅读指南: guide.md')
seen.update(['index.md','guide.md'])

for mod, modidx, areas in MODULES:
    L.append('  - %s:' % q(mod))
    L.append('      - %s' % modidx); seen.add(modidx)
    for area, dirs in areas:
        if mod == '计算机' and area == '计算机系统':
            # 计算机系统 area: systems index + five sub-directions
            L.append('      - %s:' % q(area))
            L.append('          - cs/systems/index.md'); seen.add('cs/systems/index.md')
            for d in SYSTEM_SUBS:
                emit_direction(d, '          ')
            continue
        if len(dirs)==1 and title_of(dirs[0]+'/index.md') == area:
            emit_direction(dirs[0], '      ', GROUPS.get(dirs[0]))
            continue
        L.append('      - %s:' % q(area))
        for d in dirs:
            emit_direction(d, '          ', GROUPS.get(d))
L.append('  - %s:' % q('附录'))
L.append('      - appendix/index.md'); seen.add('appendix/index.md')
for p in ordered_pages('appendix'):
    L.append('      - %s: %s' % (q(title_of(p)), p)); seen.add(p)

missing=[]
for root, dirs, files in os.walk(DOCS):
    for f in files:
        if not f.endswith('.md'): continue
        rel=os.path.relpath(os.path.join(root,f),DOCS).replace(os.sep,'/')
        if rel not in seen: missing.append(rel)
if missing:
    L.append('  - %s:' % q('其他页面'))
    for p in sorted(missing):
        L.append('      - %s: %s' % (q(title_of(p)), p))
navtxt='\n'.join(L)+'\n'
cfg=open(ROOT+'/mkdocs.yml',encoding='utf-8').read()
new=re.sub(r'\nnav:\n[\s\S]*?\n(?=markdown_extensions:)', '\n'+navtxt+'\n', cfg, count=1)
assert new!=cfg, 'nav unchanged'
open(ROOT+'/mkdocs.yml','w',encoding='utf-8').write(new)
print('nav lines:', navtxt.count('\n'), 'missing:', len(missing))
for m in missing[:50]: print('MISSING', m)

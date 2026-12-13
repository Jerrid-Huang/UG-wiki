import os, re, yaml
ROOT='/home/uker/my/wiki'; DOCS=ROOT+'/docs'
cfg=open(ROOT+'/mkdocs.yml',encoding='utf-8').read()
# 先取回当前（可能是坏的）nav 之前备份的路径顺序：改从旧文件读
old=open('/tmp/nav_backup.txt',encoding='utf-8').read() if os.path.exists('/tmp/nav_backup.txt') else None
paths=[]
start=cfg.index('nav:'); end=cfg.index('markdown_extensions:')
# 用 grep 顺序恢复：从上一版 mkdocs.yml 的备份不可用，改为扫描目录顺序
def order(d):
    fs=[f for f in sorted(os.listdir(os.path.join(DOCS,d))) if f.endswith('.md') and f!='index.md']
    return [d+'/'+f for f in fs]
def order_by(cur, d):
    return [p for p in cur if p.startswith(d+'/') and p.endswith('.md') and not p.endswith('index.md')]
# 从上一版 nav（已坏）里尽量提取路径
import re as _re
prev=_re.findall(r':\s*((?:math|opt|graph|ds|algo|misc|systems|compiler|electronics|physics|appendix)/[A-Za-z0-9_/\-]+\.md)\s*$', cfg, _re.M)
def title_of(rel):
    p=os.path.join(DOCS,rel)
    if not os.path.exists(p): return rel
    for line in open(p,encoding='utf-8'):
        if line.startswith('# '): return line[2:].strip()
    return rel
def files_of(d):
    o=[p for p in prev if p.startswith(d+'/') and not p.endswith('index.md')]
    on_disk=[d+'/'+f for f in sorted(os.listdir(os.path.join(DOCS,d))) if f.endswith('.md') and f!='index.md']
    missing=[p for p in on_disk if p not in o]
    return o+missing
def q(s): return '"%s"'%s.replace('"','\\"')
tree=[
 ("首页","index.md"),
 ("阅读指南","guide.md"),
 ("数学",[
   "math/index.md",
   ("形式逻辑",["math/logic-formal/index.md"]+files_of("math/logic-formal")),
   ("线性代数",["math/linear-algebra/index.md"]+files_of("math/linear-algebra")),
   ("实分析",["math/real-analysis/index.md"]+files_of("math/real-analysis")),
   ("常微分方程",["math/ode/index.md"]+files_of("math/ode")),
   ("数理逻辑",["math/logic/index.md"]+files_of("math/logic")),
   ("数值线性代数",["math/numerical-linear-algebra/index.md"]+files_of("math/numerical-linear-algebra")),
   ("微积分",["math/calculus/index.md","math/calculus/single-variable-differential.md","math/calculus/single-variable-integral.md","math/calculus/space-analytic-geometry.md","math/calculus/multivariable-differential.md","math/calculus/multiple-integrals.md","math/calculus/series.md"]),
   ("数值分析",["math/numerical-analysis/index.md"]+files_of("math/numerical-analysis")),
   ("概率与随机过程",["math/probability/index.md"]+files_of("math/probability")),
   ("统计推断",["math/statistics/index.md"]+files_of("math/statistics")),
   ("数学物理方法",["math/math-physics/index.md",
      ("复变函数",["math/math-physics/complex.md","math/math-physics/analytic.md","math/math-physics/integration.md","math/math-physics/series.md","math/math-physics/residue.md","math/math-physics/conformal.md","math/math-physics/laplace-transform.md"]),
      ("数学物理方程",["math/math-physics/pde-modeling.md","math/math-physics/separation.md","math/math-physics/special-functions.md","math/math-physics/integral-transform.md"])]),
   ("最优化",["opt/index.md",
      ("导论与凸分析",["opt/intro.md","opt/convex-sets.md","opt/convex-functions.md"]),
      ("最优性与对偶",["opt/optimality.md","opt/duality.md"]),
      ("一阶与二阶方法",["opt/gradient-descent.md","opt/gradient-accelerated.md","opt/newton.md"]),
      ("约束与分解算法",["opt/dual-algorithms.md","opt/alm.md","opt/admm.md"]),
      ("随机方法与前沿",["opt/sgd.md","opt/variance-reduction.md"]),
      ("凸优化经典（Boyd）",["opt/boyd-modeling.md","opt/boyd-interior-point.md","opt/boyd-gp-relaxation.md"])]),
   ("图论",["graph/index.md",
      ("图与树",["graph/basics.md","graph/graph-basic.md","graph/trees.md","graph/connectivity.md","graph/planar.md"]),
      ("匹配与网络流",["graph/matching.md","graph/network-flow.md","graph/maxflow.md"]),
      ("特殊图与矩阵",["graph/euler-hamilton.md","graph/coloring.md","graph/digraph.md","graph/graph-matrix.md","graph/scale-free.md"]),
      ("图论算法",["graph/sssp.md","graph/apsp.md","graph/mst.md"])]),
 ]),
 ("物理",[
   "physics/index.md",
   ("量子物理",["physics/quantum/index.md"]+["physics/quantum/light.md","physics/quantum/wave-particle.md","physics/quantum/origins.md","physics/quantum/schrodinger.md","physics/quantum/measurement.md","physics/quantum/hydrogen.md","physics/quantum/spin.md","physics/quantum/many-electron.md","physics/quantum/atomic-physics.md","physics/quantum/qubit.md","physics/quantum/quantum-tech.md"]),
   ("量子力学",["physics/qm/index.md"]+["physics/qm/formalism.md","physics/qm/pictures.md","physics/qm/cohen-states.md","physics/qm/angular-momentum.md","physics/qm/cohen-spin.md","physics/qm/symmetry-conservation.md","physics/qm/approximation-methods.md","physics/qm/perturbation-scattering.md","physics/qm/dirac-equation.md"]),
   ("热力学",["physics/thermal/index.md","physics/thermal/kinetic-theory.md","physics/thermal/thermodynamics-laws.md","physics/thermal/transport-phase.md"]),
   ("经典力学",["physics/mechanics/index.md"]+["physics/mechanics/central-force.md","physics/mechanics/oscillations.md","physics/mechanics/rigid-body.md","physics/mechanics/analytical-mechanics.md","physics/mechanics/fluid-mechanics.md"]),
   ("电磁学",["physics/electromagnetism/index.md"]+["physics/electromagnetism/electrostatics.md","physics/electromagnetism/magnetostatics.md","physics/electromagnetism/boundary-value.md","physics/electromagnetism/multipoles-dielectrics.md","physics/electromagnetism/maxwell-waves.md","physics/electromagnetism/radiation.md","physics/electromagnetism/relativistic-ed.md","physics/electromagnetism/waveguides.md"]),
   ("电子",[
      "electronics/index.md",
      ("电路分析",["physics/circuits/index.md","physics/circuits/resistive-networks.md","physics/circuits/transient-analysis.md","physics/circuits/ac-phasors.md","physics/circuits/s-domain.md","physics/circuits/frequency-resonance.md","physics/circuits/two-port.md","physics/circuits/distributed.md"]),
      ("数字电路",["electronics/digital/index.md"]+files_of("electronics/digital")),
      ("模拟电路",["electronics/analog/index.md"]+files_of("electronics/analog")),
   ]),
 ]),
 ("计算机",[
   "cs/index.md",
   ("数据结构",["ds/index.md"]+files_of("ds")),
   ("算法",["algo/index.md",
      ("复杂度与分析方法",["algo/asymptotics.md","algo/recurrences.md","algo/probabilistic.md","algo/amortized.md"]),
      ("排序与选择",["algo/elementary-sorting.md","algo/quicksort.md","algo/heapsort.md","algo/linear-sorting.md","algo/order-statistics.md"]),
      ("算法设计",["algo/divide-conquer.md","algo/dp.md","algo/greedy.md"]),
      ("Erickson 专题",["algo/erickson-backtracking.md","algo/erickson-flow-app.md"]),
      ("算法技巧",["algo/fft.md","algo/online-algorithms.md"])]),
   ("专题",["misc/index.md"]+files_of("misc")),
   ("计算系统",[
      "systems/index.md",
      ("计算机组成",["systems/ics/index.md"]+files_of("systems/ics")),
      ("计算机组成 (RISC-V)",["systems/co/index.md"]+files_of("systems/co")),
      ("操作系统",["systems/os/index.md"]+files_of("systems/os")),
      ("计算机网络",["systems/network/index.md"]+files_of("systems/network")),
      ("数据库系统",["systems/db/index.md","systems/db/relational-model.md","systems/db/storage-index.md","systems/db/query-processing.md","systems/db/transactions-architectures.md","systems/db/distributed-data.md"]),
   ]),
   ("机器学习",["ml/index.md"]+files_of("ml")),
   ("编译原理",["compiler/index.md"]+files_of("compiler")),
 ]),
 ("附录",["appendix/index.md"]+files_of("appendix")),
 ("关于本站","about.md"),
]
L=[]
def emit(node, depth):
    pad='  '*depth
    if isinstance(node,str):
        L.append('%s- %s'%(pad, node)); return
    name, val = node
    if isinstance(val,str):
        L.append('%s- %s: %s'%(pad, q(name), val)); return
    L.append('%s- %s:'%(pad, q(name)))
    for child in val:
        if isinstance(child,str): L.append('%s    - %s'%(pad, child))
        else: emit(child, depth+2)
L.append('nav:')
for node in tree: emit(node,1)
navtxt='\n'.join(L)+'\n'
new=_re.sub(r'\nnav:\n[\s\S]*?\n(?=markdown_extensions:)', '\n'+navtxt+'\n', cfg, count=1)
assert new!=cfg
open(ROOT+'/mkdocs.yml','w',encoding='utf-8').write(new)
yaml.safe_load(open(ROOT+'/mkdocs.yml',encoding='utf-8').read())
print('nav ok, lines:', navtxt.count('\n'))
print('\n'.join(L[:14]))

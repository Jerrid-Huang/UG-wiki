import os, re, json
DOCS='/home/uker/my/wiki/docs'
def title_of(rel):
    p=os.path.join(DOCS,rel)
    for line in open(p,encoding='utf-8'):
        if line.startswith('# '):
            return line[2:].strip()
    return rel
spec = [
 ("数学", [("数值线性代数","math/numerical-linear-algebra",['norms','gauss-lu','orthogonal-qr','least-squares','classical-iteration','krylov-cg','eigenvalue','svd']),
           ("数值分析","math/numerical-analysis",['error-arithmetic','nonlinear-equations','linear-systems-direct','interpolation','approximation','numerical-integration','ode']),
           ("概率与随机过程","math/probability",['basics','poisson','markov-chain','continuous-markov','stationary','brownian','martingale']),
           ("数理逻辑","math/logic",['preliminaries','propositional','predicate','formal-arithmetic','incompleteness']),
           ("数学物理方法","math/math-physics",['complex','analytic','integration','series','residue','conformal','laplace-transform','pde-modeling','separation','special-functions','integral-transform'])]),
 ("最优化", [(None,"opt",['intro','convex-sets','convex-functions','optimality','duality','gradient-descent','gradient-accelerated','newton','dual-algorithms','alm','admm','sgd','variance-reduction'])]),
 ("数据结构", [(None,"ds",['elementary-ds','hash','bst','red-black','btree','heap-ds','dsu'])]),
 ("算法", [(None,"algo",['asymptotics','recurrences','probabilistic','amortized','elementary-sorting','quicksort','heapsort','linear-sorting','order-statistics','divide-conquer','dp','greedy'])]),
 ("图论", [(None,"graph",['basics','trees','graph-basic','mst','sssp','apsp','connectivity','matching','network-flow','maxflow','euler-hamilton','coloring','planar','digraph','graph-matrix','scale-free'])]),
 ("专题", [(None,"misc",['bit-tricks','number-theory','string','geometry','np','approximation'])]),
 ("计算机系统", [("计算机系统概论 (ICS)","systems/ics",['representation','logic-structures','von-neumann','isa-lc3','assembly','data-structures','io','c-programming','pointers']),
                 ("操作系统","systems/os",['intro','structure','process','scheduling','sync','deadlock','memory','virtual-memory','filesystem','io-storage','protection','case-studies']),
                 ("计算机网络","systems/network",['layers','application','transport','tcp','network-layer','routing','link','wireless','security','multimedia'])]),
 ("编译原理", [(None,"compiler",['intro','grammar','lexer','ll','lr','sdt','runtime','optimize'])]),
 ("电子电路", [("数字电路","electronics/digital",['number-systems','boolean-simplification','combinational','latches','sequential','counters','memory','adc-dac','hdl']),
               ("模拟电路","electronics/analog",['semiconductor','diode','bjt','mosfet','amplifier-basics','frequency-response','feedback','opamp','power-supply','oscillators'])]),
 ("量子物理", [(None,"physics/quantum",['light','wave-particle','origins','schrodinger','measurement','hydrogen','spin','many-electron','qubit','quantum-tech'])]),
 ("附录", [(None,"appendix",['all-pages','notation','glossary','sources','roadmap'])]),
]
TAB_INDEX={'数学':'math','最优化':'opt','数据结构':'ds','算法':'algo','图论':'graph','专题':'misc','计算机系统':'systems','编译原理':'compiler','电子电路':'electronics','量子物理':'physics','附录':'appendix'}
def q(s): return '"%s"'%s.replace('"','\\"')
lines=['nav:','  - 首页: index.md','  - 阅读指南: guide.md']
for tab, groups in spec:
    lines.append('  - %s:'%q(tab))
    if len(groups)==1 and groups[0][0] is None:
        d=groups[0][1]
        lines.append('      - %s/index.md'%TAB_INDEX[tab])
        for f in groups[0][2]:
            rel='%s/%s.md'%(d,f)
            lines.append('      - %s: %s'%(q(title_of(rel)), rel))
    else:
        lines.append('      - %s/index.md'%tab_dir(tab) if False else '      - %s/index.md'%TAB_INDEX[tab])
        for gt, d, files in groups:
            lines.append('      - %s:'%q(gt))
            lines.append('          - %s/index.md'%d)
            for f in files:
                rel='%s/%s.md'%(d,f)
                lines.append('          - %s: %s'%(q(title_of(rel)), rel))
lines.append('  - 关于本站: about.md')
nav='\n'.join(lines)+'\n'
cfg=open('/home/uker/my/wiki/mkdocs.yml',encoding='utf-8').read()
new=re.sub(r'\nnav:\n[\s\S]*?\n(?=markdown_extensions:)', '\n'+nav+'\n', cfg, count=1)
assert new!=cfg, 'nav replace failed'
open('/home/uker/my/wiki/mkdocs.yml','w',encoding='utf-8').write(new)
print(nav[:1200])

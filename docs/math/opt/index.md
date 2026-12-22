# 最优化

本区收录 49 个知识点页面：从凸集与凸函数出发，经最优性条件与对偶理论，讲到梯度法、牛顿法、增广拉格朗日、ADMM 与随机优化，并补充凸优化建模、几何规划与内点法。

## 阅读顺序

**基础与理论**：[机器学习与最优化](intro.md) → [凸集](convex-sets.md)（概览，下辖 [凸集、凸组合与凸包](convex-sets-basics.md) → [常见凸集与范数](convex-sets-common.md) → [保凸运算与分离超平面](convex-sets-operations.md)） → [凸函数](convex-functions.md)（概览，下辖 [凸函数的定义与一二阶判据](convex-functions-basics.md) → [Jensen 不等式与保凸运算](convex-functions-operations.md) → [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)） → [最优性条件](optimality.md) → [对偶理论](duality.md)（概览，下辖 [Lagrange 函数与弱对偶](duality-basics.md) → [Slater 条件与鞍点](duality-strong.md) → [互补松弛与敏感性](duality-sensitivity.md)）

**一阶方法**：[梯度下降法](gradient-descent.md)（概览，下辖 [迭代格式与步长](gradient-descent-stepsize.md) → [光滑与强凸假设下的收敛率](gradient-descent-convergence.md) → [结构性条件与非凸收敛](gradient-descent-nonconvex.md)） → [梯度类方法与加速](gradient-accelerated.md)（概览，下辖 [次梯度法与投影梯度法](gradient-accelerated-subgradient.md) → [邻近算子与近似点梯度法](gradient-accelerated-proximal.md) → [重球法与 Nesterov 加速](gradient-accelerated-momentum.md)）

**二阶与分解方法**：[牛顿法](newton.md)（概览，下辖 [经典牛顿法与局部二次收敛](newton-classical.md) → [阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) → [拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md)） → [对偶算法](dual-algorithms.md)（概览，下辖 [从原问题到对偶问题](dual-algorithms-dual-problem.md) → [对偶近似点梯度法](dual-algorithms-proximal.md) → [原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md)） → [增广拉格朗日函数法](alm.md)（概览，下辖 [二次罚函数与乘子更新](alm-penalty-multiplier.md) → [一般约束与收敛性](alm-general-constraints.md) → [基追踪与对偶视角](alm-basis-pursuit-dual.md)） → [交替方向乘子法](admm.md)（概览，下辖 [推导与迭代格式](admm-derivation.md) → [收敛性](admm-convergence.md) → [应用与变体](admm-applications.md)）

**大规模与随机方法**：[随机优化算法](sgd.md)（概览）→ [随机梯度与采样](sgd-sampling.md) → [动量与自适应步长](sgd-momentum-adaptive.md) → [随机梯度的收敛性](sgd-convergence.md) → [方差缩减与前沿](variance-reduction.md)（概览，下辖 [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) → [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) → [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)）

**建模与补充**：[凸优化建模：LP、QP、SOCP、SDP](boyd-modeling.md) → [内点法](boyd-interior-point.md) → [几何规划与凸松弛](boyd-gp-relaxation.md)。三页按需读，不进入主线的必读顺序：建模页整理 LP/QP/SOCP/SDP 的语法与转换，内点法页把障碍法接到牛顿法与对偶上，几何规划页讲对数变换这一精确凸化。

开头的十四页是理论主干：不知道什么是凸、不知道 KKT 条件，后面所有算法的收敛性都无从谈起；凸集一组四页按「概览 → 定义与凸包 → 常见凸集 → 拼装与分离」的顺序读，凸函数一组四页按「概览 → 定义与一二阶判据 → Jensen 与保凸运算 → 共轭与凸性推广」的顺序读，对偶理论一组四页按「概览 → 对偶函数与弱对偶 → Slater 与鞍点 → 互补松弛与敏感性」的顺序读。中间二十四页是确定性算法（梯度下降一组四页、梯度加速一组四页、牛顿法一组四页、对偶算法一组四页、增广拉格朗日一组四页、交替方向乘子法一组四页），最后八页面向机器学习的大规模场景（随机优化一组四页、方差缩减一组四页）。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [机器学习与最优化](intro.md) | 优化问题的标准形式与分类、机器学习中的典型优化问题、算法评价指标与课程地图 |
| [凸集](convex-sets.md) | 凸集主题的概览：三张子页的分工、判定流程、一题串讲与小结 |
| [凸集、凸组合与凸包](convex-sets-basics.md) | 仿射集与凸集的定义、凸组合与凸包的最小性、仿射包与锥组合、凸集对交、和与缩放的封闭性 |
| [常见凸集与范数](convex-sets-common.md) | 范数与 Cauchy–Schwarz 不等式、超平面与半空间、多面体与单纯形、球与椭球、范数锥、半正定锥 |
| [保凸运算与分离超平面](convex-sets-operations.md) | 仿射映射与透视变换的保凸性、适当锥与广义不等式、对偶锥、分离与支撑超平面 |
| [凸函数](convex-functions.md) | 凸函数主题的概览：三张子页的分工、判定流程、一题串讲与小结 |
| [凸函数的定义与一二阶判据](convex-functions-basics.md) | 广义实值函数与适当函数、上方图判据、凸函数与强凸函数的定义、一阶条件、二阶条件 |
| [Jensen 不等式与保凸运算](convex-functions-operations.md) | Jensen 不等式、非负加权和与仿射复合、逐点上确界、部分最小化、与标量函数复合和透视 |
| [共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) | 共轭函数的定义与闭凸性、双共轭、拟凸函数、对数凸与对数凹、$K$-凸函数 |
| [最优性条件](optimality.md) | 解的存在性、无约束一阶与二阶条件、约束问题的 KKT 条件、凸问题的最优性 |
| [对偶理论](duality.md) | 对偶主题的概览：三张子页的分工、记号约定、阅读顺序与一题串讲 |
| [Lagrange 函数与弱对偶](duality-basics.md) | Lagrange 函数与对偶函数、对偶函数的凹性、对偶问题与对偶间隙、弱对偶原理、扰动集上的支撑函数 |
| [Slater 条件与鞍点](duality-strong.md) | 约束品性与相对内点、Slater 强对偶定理与分离超平面证明、$\mu=0$ 的排除、鞍点与强对偶的等价 |
| [互补松弛与敏感性](duality-sensitivity.md) | 互补松弛与严格互补松弛、扰动问题的对偶函数、敏感性不等式、影子价格与次梯度 |
| [梯度下降法](gradient-descent.md) | 一阶方法的总入口：迭代格式与两个问题、三页核心结论一览表、阅读路线与入口例题 |
| [梯度下降的迭代格式与步长](gradient-descent-stepsize.md) | 下降方向与迭代格式、局部二次模型、二次目标上的最优常数步长、精确线搜索、Armijo 回溯、Wolfe 与 Goldstein 准则 |
| [光滑与强凸假设下的收敛率](gradient-descent-convergence.md) | $L$-光滑与 $m$-强凸、二次上界引理、凸情形的 $O(1/k)$、强凸情形的 $Q$-线性收敛、条件数的作用 |
| [结构性条件与非凸收敛](gradient-descent-nonconvex.md) | 局部强凸性、PŁ 条件与规则性条件、过参数化线性回归与隐式正则、非凸下降到稳定点、鞍点 |
| [梯度类方法与加速](gradient-accelerated.md) | 这一组页面的总入口：三条主线（非光滑与约束、复合问题、加速）的分工、三类方法的成本与速率对照、术语速查 |
| [次梯度法与投影梯度法](gradient-accelerated-subgradient.md) | 次梯度与次微分、次梯度的存在性与最优性条件、次梯度法的 $O(1/\sqrt{k})$、投影的非扩张性、投影梯度法的收敛与常用投影公式 |
| [邻近算子与近似点梯度法](gradient-accelerated-proximal.md) | 邻近算子的良定义与变分刻画、$\ell_1$ 与核范数的软阈值、复合问题与 ISTA、一次迭代的二次模型解释、$O(1/k)$ 收敛与步长选择 |
| [重球法与 Nesterov 加速](gradient-accelerated-momentum.md) | 动量与阻尼系统、二次问题的谱半径、Nesterov 的 $O(1/k^2)$ 与最优性下界、连续极限与 Lyapunov 分析 |
| [牛顿法](newton.md) | 二阶方法的总入口：三页分工、三类方法的代价与速率对照、统一记号与入口例题 |
| [经典牛顿法与局部二次收敛](newton-classical.md) | 梯度法在二次模型上的条件数依赖、牛顿方程与经典牛顿法、正定二次函数上一步到达最优点、仿射不变性、局部 $Q$-二次收敛定理 |
| [阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) | 牛顿方向的下降性、阻尼牛顿法与步长限制、海瑟矩阵不正定时的二次正则化、非精确牛顿法与强迫序列、Newton–CG |
| [拟牛顿条件、BFGS 与 L-BFGS](newton-quasinewton.md) | 割线方程、曲率条件与 Wolfe 线搜索、SR1 与 BFGS 公式、变分解释、BFGS 的正定性、$Q$-超线性收敛、L-BFGS 与三类方法的对比 |
| [对偶算法](dual-algorithms.md) | 对偶算法主题的概览：两条路线（只在对偶变量上迭代 / 两类变量交替更新）的分工与代价对照、记号表、三张子页的读法、一个把 $(P)$ 与 $(D)$ 各写一遍的短例题 |
| [从原问题到对偶问题](dual-algorithms-dual-problem.md) | 分离形式与原–对偶问题、对偶问题为何适合一阶方法、强凸函数共轭的 $\frac{1}{\mu}$-Lipschitz 光滑性、复合项 $f^{*}(-A^T\boldsymbol{z})$ 的 Lipschitz 常数 $\frac{\lVert A\rVert_2^2}{\mu}$ |
| [对偶近似点梯度法](dual-algorithms-proximal.md) | 对偶次梯度法与近似点格式、Moreau 分解与原始变量还原、交替极小的原始形式、范数项与分块范数的投影步、可分结构上的并行 |
| [原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) | 极小–极大问题与鞍点、PDHG 的近似点形式、Chambolle–Pock 的外推、部分原始–对偶间隙、遍历平均的 $\mathcal{O}(1/N)$ 速率与点列收敛 |
| [增广拉格朗日函数法](alm.md) | 这一组页面的总入口：约束问题的统一记号、增广拉格朗日函数、乘子项的作用、三个子页的导览 |
| [二次罚函数与乘子更新](alm-penalty-multiplier.md) | 罚因子为何必须趋于无穷、增广拉格朗日函数与罚函数/乘子法的关系、乘子更新格式、乘子精确时的严格局部极小性、罚因子的增长节奏 |
| [一般约束与收敛性](alm-general-constraints.md) | 松弛变量与消元、$\max$ 型乘子更新、纯不等式问题的紧凑形式、可检查的不精确条件、Slater 条件下的收敛性 |
| [基追踪与对偶视角](alm-basis-pursuit-dual.md) | 基追踪问题与有限步终止、乘子的次梯度刻画、ALM 与对偶近似点算法的等价、盒投影与软阈值 |
| [交替方向乘子法](admm.md) | ADMM 主题的概览：统一问题设定、记号表、三张子页的分工、一题串讲与结论速查 |
| [ADMM 的推导与迭代格式](admm-derivation.md) | 增广拉格朗日函数与两块耦合的困难、三步交替格式、三个子问题的形态、缩放形式及其推导、与 ALM 的关系、Douglas–Rachford 分裂与等价性 |
| [ADMM 的收敛性](admm-convergence.md) | 原始残差与对偶残差、单步迭代的近似 KKT 条件、Lyapunov 下降不等式与收敛定理、多块反例、收敛率与停机准则 |
| [ADMM 的应用与变体](admm-applications.md) | 线性化子问题的两条出口、缓存分解与优化转移、自适应罚因子、多块更新、LASSO 的完整迭代与对偶形式、consensus 形式 |
| [随机优化算法](sgd.md) | 随机优化的概览：有限和问题、估计/方向/极限三条主线、三页的读法与记号约定 |
| [随机梯度与采样](sgd-sampling.md) | 有限和形式、SGD 格式与无偏性、小批量与随机洗牌、无放回采样降方差、批大小与线性缩放 |
| [动量与自适应步长](sgd-momentum-adaptive.md) | 动量法与指数加权展开、Nesterov 格式的等价改写、AdaGrad、RMSProp、Adam 与偏差修正 |
| [随机梯度的收敛性](sgd-convergence.md) | 强凸固定步长与递减步长的收敛率、凸问题的加权平均、计算量比较、学习率调度 |
| [方差缩减与前沿](variance-reduction.md) | 方差缩减主题的概览：三张子页的分工、三种方法的成本对照表、方差项为何是主要矛盾 |
| [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) | 一步方差分解、控制变量的偏差与方差、SAG 的梯度表与有偏方向、SAGA 的差分修正、两者的线性收敛与内存代价 |
| [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) | 检查点与 epoch 的代价、方向的无偏性、方差随到最优点距离衰减、线性收敛率与计算量对照 |
| [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) | $\epsilon$-稳定点、SARAH 的递归梯度与偏差结构、非凸计算量对照、锐度与 SAM、符号动量 LION |
| [凸优化建模：LP、QP、SOCP、SDP](boyd-modeling.md) | LP/QP/SOCP/SDP 的建模范式、转换技巧与包含关系 |
| [内点法](boyd-interior-point.md) | 障碍函数、中心路径与原始–对偶内点法 |
| [几何规划与凸松弛](boyd-gp-relaxation.md) | 几何规划的对数变换、精确凸化与拉格朗日松弛 |

# 最优化

本区收录 31 个知识点页面：从凸集与凸函数出发，经最优性条件与对偶理论，讲到梯度法、牛顿法、增广拉格朗日、ADMM 与随机优化。

## 阅读顺序

**基础与理论**：[机器学习与最优化](intro.md) → [凸集](convex-sets.md)（概览，下辖 [凸集、凸组合与凸包](convex-sets-basics.md) → [常见凸集与范数](convex-sets-common.md) → [保凸运算与分离超平面](convex-sets-operations.md)） → [凸函数](convex-functions.md) → [最优性条件](optimality.md) → [对偶理论](duality.md)

**一阶方法**：[梯度下降法](gradient-descent.md)（概览，下辖 [迭代格式与步长](gradient-descent-stepsize.md) → [光滑与强凸假设下的收敛率](gradient-descent-convergence.md) → [结构性条件与非凸收敛](gradient-descent-nonconvex.md)） → [梯度类方法与加速](gradient-accelerated.md)（概览，下辖 [次梯度法与投影梯度法](gradient-accelerated-subgradient.md) → [邻近算子与近似点梯度法](gradient-accelerated-proximal.md) → [重球法与 Nesterov 加速](gradient-accelerated-momentum.md)）

**二阶与分解方法**：[牛顿法](newton.md) → [对偶算法](dual-algorithms.md) → [增广拉格朗日函数法](alm.md)（概览，下辖 [二次罚函数与乘子更新](alm-penalty-multiplier.md) → [一般约束与收敛性](alm-general-constraints.md) → [基追踪与对偶视角](alm-basis-pursuit-dual.md)） → [交替方向乘子法](admm.md)

**大规模与随机方法**：[随机优化算法](sgd.md)（概览）→ [随机梯度与采样](sgd-sampling.md) → [动量与自适应步长](sgd-momentum-adaptive.md) → [随机梯度的收敛性](sgd-convergence.md) → [方差缩减与前沿](variance-reduction.md)

前八页是理论主干：不知道什么是凸、不知道 KKT 条件，后面所有算法的收敛性都无从谈起；凸集一组四页按「概览 → 定义与凸包 → 常见凸集 → 拼装与分离」的顺序读。中间部分是确定性算法（梯度下降一组四页、梯度加速一组四页、牛顿法、对偶算法、增广拉格朗日一组四页），最后几页面向机器学习的大规模场景。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [机器学习与最优化](intro.md) | 优化问题的标准形式与分类、机器学习中的典型优化问题、算法评价指标与课程地图 |
| [凸集](convex-sets.md) | 凸集主题的概览：三张子页的分工、判定流程、一题串讲与小结 |
| [凸集、凸组合与凸包](convex-sets-basics.md) | 仿射集与凸集的定义、凸组合与凸包的最小性、仿射包与锥组合、凸集对交、和与缩放的封闭性 |
| [常见凸集与范数](convex-sets-common.md) | 范数与 Cauchy–Schwarz 不等式、超平面与半空间、多面体与单纯形、球与椭球、范数锥、半正定锥 |
| [保凸运算与分离超平面](convex-sets-operations.md) | 仿射映射与透视变换的保凸性、适当锥与广义不等式、对偶锥、分离与支撑超平面 |
| [凸函数](convex-functions.md) | 凸函数定义与一阶/二阶判别、保凸运算、Jensen 不等式、拟凸与对数凸 |
| [最优性条件](optimality.md) | 解的存在性、无约束一阶与二阶条件、约束问题的 KKT 条件、凸问题的最优性 |
| [对偶理论](duality.md) | Lagrange 对偶函数、弱对偶、Slater 条件与强对偶、鞍点刻画、敏感性分析 |
| [梯度下降法](gradient-descent.md) | 一阶方法的总入口：迭代格式与两个问题、三页核心结论一览表、阅读路线与入口例题 |
| [梯度下降的迭代格式与步长](gradient-descent-stepsize.md) | 下降方向与迭代格式、局部二次模型、二次目标上的最优常数步长、精确线搜索、Armijo 回溯、Wolfe 与 Goldstein 准则 |
| [光滑与强凸假设下的收敛率](gradient-descent-convergence.md) | $L$-光滑与 $m$-强凸、二次上界引理、凸情形的 $O(1/k)$、强凸情形的 $Q$-线性收敛、条件数的作用 |
| [结构性条件与非凸收敛](gradient-descent-nonconvex.md) | 局部强凸性、PŁ 条件与规则性条件、过参数化线性回归与隐式正则、非凸下降到稳定点、鞍点 |
| [梯度类方法与加速](gradient-accelerated.md) | 这一组页面的总入口：三条主线（非光滑与约束、复合问题、加速）的分工、三类方法的成本与速率对照、术语速查 |
| [次梯度法与投影梯度法](gradient-accelerated-subgradient.md) | 次梯度与次微分、次梯度的存在性与最优性条件、次梯度法的 $O(1/\sqrt{k})$、投影的非扩张性、投影梯度法的收敛与常用投影公式 |
| [邻近算子与近似点梯度法](gradient-accelerated-proximal.md) | 邻近算子的良定义与变分刻画、$\ell_1$ 与核范数的软阈值、复合问题与 ISTA、一次迭代的二次模型解释、$O(1/k)$ 收敛与步长选择 |
| [重球法与 Nesterov 加速](gradient-accelerated-momentum.md) | 动量与阻尼系统、二次问题的谱半径、Nesterov 的 $O(1/k^2)$ 与最优性下界、连续极限与 Lyapunov 分析 |
| [牛顿法](newton.md) | 经典牛顿法与局部二次收敛、阻尼牛顿、拟牛顿（BFGS/L-BFGS）、与梯度法的对比 |
| [对偶算法](dual-algorithms.md) | 对偶近似点梯度法、原始–对偶混合梯度算法、收敛性与应用 |
| [增广拉格朗日函数法](alm.md) | 这一组页面的总入口：约束问题的统一记号、增广拉格朗日函数、乘子项的作用、三个子页的导览 |
| [二次罚函数与乘子更新](alm-penalty-multiplier.md) | 罚因子为何必须趋于无穷、增广拉格朗日函数与罚函数/乘子法的关系、乘子更新格式、乘子精确时的严格局部极小性、罚因子的增长节奏 |
| [一般约束与收敛性](alm-general-constraints.md) | 松弛变量与消元、$\max$ 型乘子更新、纯不等式问题的紧凑形式、可检查的不精确条件、Slater 条件下的收敛性 |
| [基追踪与对偶视角](alm-basis-pursuit-dual.md) | 基追踪问题与有限步终止、乘子的次梯度刻画、ALM 与对偶近似点算法的等价、盒投影与软阈值 |
| [交替方向乘子法](admm.md) | ADMM 的推导与迭代格式、常见变形与技巧、收敛性、Douglas–Rachford 分裂 |
| [随机优化算法](sgd.md) | 随机优化的概览：有限和问题、估计/方向/极限三条主线、三页的读法与记号约定 |
| [随机梯度与采样](sgd-sampling.md) | 有限和形式、SGD 格式与无偏性、小批量与随机洗牌、无放回采样降方差、批大小与线性缩放 |
| [动量与自适应步长](sgd-momentum-adaptive.md) | 动量法与指数加权展开、Nesterov 格式的等价改写、AdaGrad、RMSProp、Adam 与偏差修正 |
| [随机梯度的收敛性](sgd-convergence.md) | 强凸固定步长与递减步长的收敛率、凸问题的加权平均、计算量比较、学习率调度 |
| [方差缩减与前沿](variance-reduction.md) | SAG/SAGA、SVRG、非凸降方差方法、优化器与泛化、自动优化器搜索 |
| [凸优化建模](boyd-modeling.md) | Boyd：LP/QP/SOCP/SDP 的建模范式与技巧 |
| [内点法](boyd-interior-point.md) | Boyd：障碍函数、中心路径、原始–对偶内点法 |
| [几何规划与凸松弛](boyd-gp-relaxation.md) | Boyd：几何规划的对数变换、凸松弛与拉格朗日松弛 |

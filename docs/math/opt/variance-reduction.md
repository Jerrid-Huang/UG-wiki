# 方差缩减与前沿

随机梯度法每步只用一个样本估计梯度，估计里带的方差使步长不能放大，收敛最后停在 $O(1/k)$。把方差项从一步递推里拆出来就能看清这件事的来由：收缩项管初值误差的几何衰减，方差项只与当前点有关、不随迭代变小，于是提高渐进速度的唯一出路是减小方差项。本页是这个主题的入口，下面三页分别讲控制变量与 SAG/SAGA、SVRG 的检查点构造，以及非凸与自适应方向上的后续工作。

!!! tip "前置与后续"
    前置：SGD 的迭代格式、$L$-光滑与 $\mu$-强凸假设见[随机优化算法](sgd.md)，误差递推与不消失的邻域项见[随机梯度的收敛性](sgd-convergence.md)；期望、方差与条件期望见[概率论基础](../probability/foundations.md)，范数与利普希茨条件的记号见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。后续：把降方差方法与对偶框架、邻近算子结合时，接[对偶算法](dual-algorithms.md)与[梯度类方法与加速](gradient-accelerated.md)。

## 三条主线

一页拆成三页，是因为三种降方差手段各自回答不同的问题：

- **参照量怎么选**：控制变量把随机梯度与一个均值可精确计算的量相减，用系数 $\gamma$ 在偏差与方差之间换位置；SAG、SAGA 选历史梯度作参照量，把偏置压到 $(1-\frac1N)$ 的量级。[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 走这条线。
- **参照量怎么存**：存 $N$ 个梯度向量的代价是 $O(Nd)$ 内存；SVRG 改为周期性算一次检查点处的全梯度，只多存两个 $d$ 维向量，并给出无偏性、方差界与线性收敛率。[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 走这条线。
- **假设失效之后**：非凸时收敛指标换成 $\epsilon$-稳定点，SARAH 用递归的梯度估计应对；收敛到哪一类极小点（锐度）与优化器本身的设计又各自成为独立的问题。[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 收这两条线。

三页共用「随机量减去参照量」这一个形状，区别只在参照量是被估计的（SAG、SAGA）还是被精确算出的（SVRG、SARAH）。

## 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) | 一步方差分解、控制变量的偏差与方差、SAG 的梯度表与有偏方向、SAGA 的差分修正、两者的线性收敛与内存代价 |
| [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) | 检查点与 epoch 的代价、方向的无偏性、方差随到最优点距离衰减、线性收敛率与计算量对照 |
| [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) | $\epsilon$-稳定点、SARAH 的递归梯度与偏差结构、非凸计算量对照、锐度与 SAM、符号动量 LION |

按上表顺序读最省力：先把控制变量的偏差–方差权衡弄懂，再看不存表的 SVRG 怎样拿到同样的线性收敛，最后读非凸与自适应那页，才知道前面的强凸假设各自换掉了什么。

## 三种方法的成本对照

| 方法 | 额外内存 | 目标类型 | 每步代价 |
| :--- | :--- | :--- | :--- |
| SAG、SAGA | $O(Nd)$ 的梯度表 | 强凸且光滑 | 一个小梯度 |
| SVRG | $O(d)$：一个检查点与它的全梯度 | 强凸且光滑 | 一个小梯度；每个 epoch 再加一次全梯度 |
| SARAH | $O(d)$：递归的梯度估计 | 非凸光滑 | 两个小梯度；每 $m$ 步一次全梯度 |
| SAM | 多存一份参数 | 非凸 | 升、降各一次随机梯度 |
| LION | $d$ 维动量 | 非凸 | 一个小批量梯度 |

后两行不追求更快的速率，它们回答的是另外两个问题：训练损失收敛到哪一类极小点，以及优化器的状态要占多少显存。

## 方差项为什么是主要矛盾

取 $\alpha=\mu/L^2$ 时，一步递推的收缩因子是 $1-\mu^2/L^2<1$，梯度下降因此线性收敛；方差项 $B=\mathbb{E}\|\nabla f_{s_k}(x_k)-\nabla f(x_k)\|^2$ 却只与当前点有关，不随 $\Delta_k$ 变小。于是步长必须按 $\alpha_k\sim1/k$ 收缩才能压住它，这正是随机梯度法只能到 $O(1/k)$ 的原因。

许多机器学习任务前期 $B\ll A$，看上去像 $Q$-线性收敛，迭代久了方差占优便退回 $O(1/k)$。下面这个例子把「转变点」算出来。

## 例题

!!! example "例 1.1（方差项什么时候开始占优）"
    设 $f$ 是 $L$-光滑、$\mu$-强凸的，取 $\alpha=\mu/L^2$、$\kappa=L/\mu=100$、$\Delta_0=1$，并设方差项 $\alpha^{2}B=10^{-4}$ 为常数。问收缩项降到与方差项同量级需要多少步，此后为什么步长必须减小。

??? note "解答"
    收缩因子是 $1-2\alpha\mu+\alpha^{2}L^{2}=1-\frac{2}{\kappa^{2}}+\frac{1}{\kappa^{2}}=1-\frac{1}{\kappa^{2}}=1-10^{-4}$，故收缩项按 $(1-10^{-4})^{k}$ 衰减；由 $(1-10^{-4})^{k}=10^{-4}$ 解得 $k\approx\frac{\ln10^{4}}{10^{-4}}\approx9.2\times10^{4}$。
    
    此后方差项占优，固定步长只能停在一个半径正比于步长的邻域里（见[随机梯度的收敛性](sgd-convergence.md)定理 2.1）；要让右边的常数项也随迭代消失，必须取 $\alpha_k\sim1/k$，代价是几何衰减退化成 $O(1/k)$。$\square$

## 推荐路线

- 只想知道 SAG 与 SAGA 为什么一个无偏、一个有偏：读[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)的第 3、4 节，那里把两者的方向逐项算过一遍。
- 要读懂线性收敛的证明或比较计算量：前两页按顺序读，重点是 SVRG 那页命题 4.1 与定理 5.1 的推导。
- 关心训练损失的几何形状、或优化器状态占多少显存：直接读[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)，前两页只作背景。

## 记号

三页共用一套记号：$f=\frac1N\sum_{i=1}^{N}f_i$ 是有限和问题，$L$ 与 $\mu$ 分别是光滑常数与强凸参数，$\Delta_k=\|x_k-x^*\|$；方差项一律记 $B$，控制变量里的参照量记 $Y$、混合系数记 $\gamma$，SAG 与 SAGA 的梯度表记 $g_i^k$，SVRG 的检查点记 $\tilde x_j$。非凸那页把 $f$ 换成 $F$，收敛指标改为 $\|\nabla F(x)\|$。

## 相关页面

- 分页：[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)、[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md)、[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)
- 先修：[随机优化算法](sgd.md)、[随机梯度的收敛性](sgd-convergence.md)、[凸函数](convex-functions.md)
- 记号：[概率论基础](../probability/foundations.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[对偶算法](dual-algorithms.md)、[梯度类方法与加速](gradient-accelerated.md)
- 相关：[鞅与停时](../probability/martingale.md)、[算法的渐近分析](../../cs/algo/asymptotics.md)
- 同栏目：[最优化](index.md)

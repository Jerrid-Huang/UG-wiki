# 方差缩减与前沿

随机梯度法每步只用一个样本的梯度，方差使步长无法放大：固定步长时函数值误差里会留下一个与步长成正比、不随迭代消失的项，递减步长时函数值误差也只能压到 $1/k$ 的量级。

本页是方差缩减（variance reduction）这一组的入口：统一记号、对照各类降方差方法的假设与代价、给出阅读路线；具体的方差分解、检查点构造与非凸推广落在下面三页。

!!! tip "前置与后续"
    前置：随机梯度的迭代格式与 $L$-光滑、$\mu$-强凸假设见[随机优化算法](sgd.md)，误差递推与不消失的邻域项见[随机梯度的收敛性](sgd-convergence.md)；期望与条件期望见[概率论基础](../probability/foundations.md)，范数与利普希茨条件的记号见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。后续：把降方差的估计放进对偶框架与邻近算子见[对偶算法](dual-algorithms.md)与[梯度类方法与加速](gradient-accelerated.md)。

## 记号与问题设定

设样本数为 $N$、参数维数为 $d$，本组讨论的有限和问题（finite-sum problem）与抽样方式为

$$\min_{x\in\mathbb{R}^d} f(x)=\frac1N\sum_{i=1}^{N}f_i(x),\qquad s_k\sim\mathrm{Unif}\{1,\dots,N\}.$$

其中 $s_k$ 在第 $k$ 步均匀抽取且与历史独立，$f_i$ 是第 $i$ 个样本的损失。下文按顺序把三个子页称为第 1、2、3 页（见「本页内容」）；其余记号如下，同名符号在不同页含义不同处已注明。

| 记号 | 含义 |
| :--- | :--- |
| $x_k,\ x_t$ | 迭代点；第 1、2 页写 $x_k$，第 3 页在 epoch（一轮）内写 $x_t$，$t$ 为 epoch 内的步号 |
| $x^*,\ f^*,\ \Delta_k$ | 极小点、最优值 $f^*=f(x^*)$ 与 $\Delta_k=\|x_k-x^*\|_2$（第 1、2 页） |
| $L,\ \mu,\ \kappa$ | 光滑常数、强凸参数与条件数 $\kappa=L/\mu$ |
| $\alpha_k,\ \eta$ | 步长；第 1、2 页写 $\alpha_k$ 或 $\alpha$，第 3 页的 SARAH（stochastic recursive gradient）写 $\eta$、LION（evolved sign momentum）写 $\alpha_k$，含义相同 |
| $\mathbb{E}[\cdot]$ | 对抽样与历史的期望（条件期望写 $\mathbb{E}[\cdot\mid\cdot]$） |
| $B$ | 方差项 $\mathbb{E}\|\nabla f_{s_k}(x_k)-\nabla f(x_k)\|_2^2$ |
| $Y,\ \gamma,\ \theta_\gamma$ | 第 1 页**控制变量**（control variate）的参照量、混合系数与估计器 |
| $g_i^k,\ g_t$ | $g_i^k$ 是第 1 页随机平均梯度法（stochastic average gradient，SAG）与 SAGA 的梯度表（gradient table）条目，$g_t$ 是第 3 页 SARAH 的递归估计 |
| $v_k,\ i_t,\ \mathcal{F}_t$ | 第 2 页随机方差缩减梯度法（stochastic variance reduced gradient，SVRG）的方向，第 3 页 SARAH 在 epoch 内抽到的样本编号与到第 $t$ 步为止的信息 |
| $\tilde x_j,\ m,\ \rho$ | 第 2 页的检查点（checkpoint）、epoch 步数与压缩因子；$\rho<1$ 时线性收敛 |
| $F,\ \epsilon$ | 第 3 页的非凸目标与 $\epsilon$-稳定点阈值 $\|\nabla F(x)\|_2\le\epsilon$ |
| $\mathcal{O}(\cdot)$ | 大 $O$ 记号：存在常数使该量不超过该常数倍的所示量 |
| $\operatorname{sgn}$ | 逐分量取 $+1$、$-1$ 或 $0$ 的符号函数（第 3 页） |

SAG、SAGA、SVRG 的更新方向都写成「随机量减去参照量」：第 1 页的参照量来自梯度表、是被估计出来的，第 2 页来自检查点处的全梯度、是被精确算出的；SARAH 在非凸时把这一形状改成递归估计。$\rho$ 在第 2 页是压缩因子、在第 3 页是锐度感知最小化（sharpness-aware minimization，SAM）的扰动半径，同名不同义，读哪页按哪页的约定。

!!! note "注（误差口径与假设）"
    三页的速率都在期望意义下叙述：函数值差写 $f(x_k)-f^*$，迭代距离写 $\mathbb{E}[\Delta_k^2]$，非凸只承诺 $\|\nabla F(x)\|_2\le\epsilon$ 的稳定点。
    比较不同方法的速率前先对齐误差口径；强凸假设只在第 1、2 页使用，第 3 页改用非凸稳定点指标，前两页的线性收敛不能搬到非凸情形。

## 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) | 一步方差分解、控制变量估计的偏差与方差、SAG 的梯度表与有偏方向、SAGA 的差分修正、两者的线性收敛与内存代价 |
| [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) | 检查点与 epoch 的代价、方向的无偏性、方差随到最优点距离衰减、线性收敛率与计算量对照 |
| [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) | $\epsilon$-稳定点、SARAH 的递归梯度与偏差结构、非凸计算量对照、锐度与 SAM、符号动量 LION |

三页不是三个并列话题，而是同一个问题的三种解法：

- **参照量怎么选**：控制变量把随机梯度与一个均值可精确计算的量相减，用 $\gamma$ 在偏差与方差之间换位置；SAG、SAGA 把参照量换成历史梯度，分别得到有偏与无偏的方向。
- **参照量怎么存**：存 $N$ 个梯度向量要 $\mathcal{O}(Nd)$ 内存；SVRG 改为每个 epoch 算一次检查点全梯度，只多存两个 $d$ 维向量。
- **假设失效之后**：非凸时指标换成 $\epsilon$-稳定点，SARAH 用递归估计；SAM 管极小点的锐度，LION 管优化器的状态内存。
- **假设强弱**：第 1、2 页的线性收敛都要强凸；第 3 页把它换成非凸，只承诺 $\epsilon$-稳定点。

## 三页的核心结论

下表把三页最常用的结论集中到一处，便于按需回查；带证明的条目都在对应子页。

| 结论 | 内容 | 出处 |
| :--- | :--- | :--- |
| 一步方差分解 | 取 $\alpha=\mu/L^2$ 时收缩因子是 $1-\mu^2/L^2<1$；方差项 $B$ 不随迭代衰减 | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 命题 1.1 |
| 控制变量 | $\gamma$ 增大时偏差按 $(1-\gamma)$ 缩小、方差按 $\gamma^2$ 放大 | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 命题 2.2 |
| SAG 有偏 | 方向对抽样的条件期望等于 $\frac1N\nabla f(x_k)+\bigl(1-\frac1N\bigr)\cdot\frac1N\sum_{i=1}^{N}g_i^{k-1}$ | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 命题 3.2 |
| SAGA 无偏 | 方向对 $s_k$ 的条件期望恰为 $\nabla f(x_k)$ | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 命题 4.2 |
| SVRG 无偏 | 给定历史后 $\mathbb{E}[v_k\mid s_1,\dots,s_{k-1}]=\nabla f(x_k)$ | [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 命题 3.1 |
| SVRG 方差界 | $\mathbb{E}\|v_k\|^2\le2L^2\bigl(\mathbb{E}[\Delta_k^2]+\mathbb{E}\|\tilde x_j-x^*\|^2\bigr)$ | [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 命题 4.1 |
| SARAH 偏差 | 逐点有偏，但对全部随机性取期望后 $\mathbb{E}[g_t]=\mathbb{E}[\nabla F(x_t)]$ | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 命题 3.1 |
| SAM 扰动方向 | 一阶近似下，球约束内最坏扰动沿梯度方向、幅度为 $\rho$ | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 命题 5.2 |
| LION 状态 | 每步跨迭代保存的状态由 Adam（adaptive moment estimation）的 $2d$ 降到 $d$ | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 命题 6.2 |

## 方法与代价对照

下表把三页的主要方法放进同一组列；速率一栏写各页定理给出的期望形式（SAM 与 LION 没有收敛率结论），假设与步长合并为一列，常数见出处列。

| 方法 | 假设与步长 | 速率 | 额外内存 | 每步代价 | 出处 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SAG | $f$ 强凸、$L$-光滑，$\alpha=1/(16L)$ | 线性：$\mathbb{E}[f(x_k)]-f^*$ 每步乘 $1-\min\{\mu/(16L),1/(8N)\}$ | $\mathcal{O}(Nd)$ 梯度表 | 一个随机梯度 | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 定理 3.3 |
| SAGA | $f$ 强凸，$\alpha=1/(2(\mu N+L))$ | 线性：$\mathbb{E}[\Delta_k^2]$ 每步乘 $1-\mu/(2(\mu N+L))$ | $\mathcal{O}(Nd)$ 梯度表 | 一个随机梯度 | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 定理 4.3 |
| SVRG | 每个 $f_i$ 的梯度 $L$-利普希茨，$f$ 强凸；$\alpha\in(0,1/(2L)]$，$m$ 使 $\rho<1$ | 线性：$\mathbb{E}[f(\tilde x_j)]-f^*$ 每 epoch 乘 $\rho$ | $\mathcal{O}(d)$：一个检查点与它的全梯度 | 两个随机梯度；每 $m$ 步一次全梯度 | [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 定理 5.1 |
| SARAH | 每个 $f_i$ 是 $L$-光滑的，$\eta\le1/(L\sqrt m)$，非凸 | 到 $\epsilon$-稳定点需 $\mathcal{O}(N+L\sqrt N/\epsilon^2)$ 次梯度 | $\mathcal{O}(d)$ 递归估计 | 两个随机梯度；每 $m$ 步一次全梯度 | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 定理 4.1 |
| SAM | 非凸；不要求凸性 | —（目标为极小点的锐度） | 多存一份参数 | 升、降各一个随机梯度 | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 定义 5.1 及其后说明 |
| LION | 非凸；不要求凸性 | —（目标为状态内存） | $d$ 维动量 | 一个小批量梯度 | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 定义 6.1 与命题 6.2 |

读表时抓两条线：SAG、SAGA、SVRG 三行靠降低方差换线性收敛，其中 SAG、SAGA 付 $\mathcal{O}(Nd)$ 内存、SVRG 只付 $\mathcal{O}(d)$；SARAH 与 SAM、LION 两行回到非凸，SARAH 仍给稳定点复杂度的最优量级，SAM 与 LION 不追求更快的速率，它们分别回答极小点的泛化与状态占多少显存。

SAM 与 LION 不与前四行比速度：SAM 用扰动点上的梯度换更平坦的极小点，LION 用符号动量把状态压到 $d$ 维；显存紧时看 LION，关心泛化时看 SAM，而不是按收敛因子选。

## 方差项为什么是主要矛盾

由[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 的命题 1.1，一步递推含一个收缩项与一个方差项：取 $\alpha=\mu/L^2$ 时收缩因子是 $1-\mu^2/L^2<1$，梯度下降因此线性收敛。方差项 $B$ 却只与当前点有关、不随 $\Delta_k$ 变小，所以固定步长时函数值误差中会留下一个与步长成正比的常数项（[随机梯度的收敛性](sgd-convergence.md) 的定理 2.1）；要让 $B$ 的贡献随迭代消失，只能让步长按 $\alpha_k\sim1/k$ 收缩，速率随之退到 $\mathcal{O}(1/k)$。

因此降方差不是调步长，而是改估计，把方差项的贡献压低：SAG/SAGA 用梯度表改写方向，SVRG 用检查点的全梯度把参照量的均值精确算出并给出随距离衰减的方差界，SARAH 把这个形状搬到非凸。三页的差别都落在这件事上。

## 阅读路线

三页按「参照量怎么选 → 怎么存 → 假设失效」的顺序读，前一页的结论是后一页的起点：

1. 先读[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)：它把方差项从递推里拆出，比较控制变量、SAG 与 SAGA 的偏差与方差，并给出两者的线性收敛率。
2. 再读[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md)：它把参照量换成检查点处的全梯度，证明方向无偏、方差随到最优点距离衰减，并算出线性收敛的迭代因子。
3. 最后读[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)：它改用 $\epsilon$-稳定点，讲 SARAH 的递归估计、锐度与 SAM、以及符号动量 LION。

跳读入口：

- 只想知道 SAG 与 SAGA 为什么一个无偏、一个有偏：读第一页第 3、4 节，那里把两者的方向逐项算过一遍。
- 要比较线性收敛与计算量：前两页按顺序读，重点是 SVRG 页命题 4.1 的方差界与定理 5.1 的迭代因子。
- 关心训练损失的几何形状、或优化器状态占多少显存：直接读[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 第 5、6 节，前两页只作背景。

## 例题

!!! example "例 1（三种参照量各算一步）"
    设 $N=3$、$d=1$，$f_i(x)=\frac12(x-a_i)^2$，$a=(-1,1,3)$（$a_i$ 为 $a$ 的第 $i$ 个分量），于是 $x^*=1$、$L=\mu=1$、$\kappa=1$。取 $x_0=2$，梯度表 $g_1^0=g_2^0=g_3^0=0$，第一步抽到 $s_1=1$。分别求 SAG 与 SAGA 的第一步方向及其条件期望；再取检查点 $\tilde x=1$，求 SVRG 的方向与方差。最后说明若目标换成非凸的有限和 $F$，收敛指标改用什么。

??? note "解答"
    **解**：

    **第一步（SAG 与 SAGA；[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 的定义 3.1、定义 4.1 与命题 3.2、命题 4.2）**：$\nabla f(x)=x-1$，故 $\nabla f(2)=1$，且 $\nabla f_1(2)=3$、$\nabla f_2(2)=1$、$\nabla f_3(2)=-1$。SAG 把 $g_1^1=3$ 写入表，方向是 $(g_1^1+g_2^0+g_3^0)/3=1$，它对 $s_1$ 的条件期望是 $\mathbb{E}[\nabla f_{s_1}(x_0)]/3=1/3$，不等于 $\nabla f(2)$，有偏；SAGA 的方向是 $\nabla f_1(2)-g_1^0+(g_1^0+g_2^0+g_3^0)/3=3$，条件期望为 $\frac13(3+1-1)=1$，恰为 $\nabla f(2)$。

    **第二步（SVRG；[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 的定义 2.1）**：检查点取在 $x^*$ 上，$\nabla f(1)=0$，故 $v_k=\nabla f_{s_k}(2)-(\nabla f_{s_k}(1)-\nabla f(1))=2-a_{s_k}-(1-a_{s_k})=1$，与样本无关，方差为 $0$，而它恰等于 $\nabla f(2)$。

    **第三步（非凸）**：若 $f$ 换成非凸的有限和 $F$，线性收敛不再成立，指标改为寻找 $\epsilon$-稳定点 $\|\nabla F(x)\|_2\le\epsilon$（[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 第 1 节）；SARAH 用每步两个随机梯度、每 $m$ 步一次全梯度的递归估计达到 $\mathcal{O}(N+L\sqrt N/\epsilon^2)$（该页定理 4.1）。

    三步分别对应三页的核心构造：梯度表的偏差、检查点全梯度对偏差的消除、以及非凸时保证的降级。$\square$

## 术语速查

下表统一本组用到的译名与英文拼写，并标出每个术语第一次严格定义或使用的位置。

| 术语 | 英文 | 定义或位置 |
| :--- | :--- | :--- |
| **有限和问题** | finite-sum problem | 本页「记号与问题设定」 |
| **方差项** | variance term | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 命题 1.1 |
| **收缩项** | contraction term | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 命题 1.1 |
| **控制变量** | control variate | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 的定义 2.1 |
| **梯度表** | gradient table | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 的定义 3.1 |
| **随机平均梯度法** | stochastic average gradient，SAG | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 的定义 3.1 |
| **SAGA** | SAGA | [方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md) 的定义 4.1 |
| **随机方差缩减梯度法** | stochastic variance reduced gradient，SVRG | [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 第 2 节 |
| **检查点** | checkpoint | [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 的定义 2.1 |
| **全梯度** | full gradient | [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 定义 2.1 |
| **epoch** | epoch | [SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 的定义 2.1 |
| **SARAH** | stochastic recursive gradient | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 的定义 2.1 |
| **$\epsilon$-稳定点** | $\epsilon$-stationary point | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 第 1 节 |
| **锐度** | sharpness | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 的定义 5.1 |
| **锐度感知最小化** | sharpness-aware minimization，SAM | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 的定义 5.1 |
| **符号动量** | evolved sign momentum，LION | [非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md) 的定义 6.1 |
| **Adam** | adaptive moment estimation，Adam | [动量与自适应步长](sgd-momentum-adaptive.md) 定义 4.1 |

## 小结

- 降方差的对象是方差项 $B$；调小步长只能压住邻域，要摆脱 $\mathcal{O}(1/k)$ 的速率必须减小 $B$。
- 第 1 页用梯度表选参照量：SAG 取整表平均、有偏，SAGA 用单个样本的差分修正、无偏；两者都要 $\mathcal{O}(Nd)$ 内存。
- 第 2 页用检查点全梯度作参照量：方向无偏，方差由 $\|x_k-x^*\|_2$ 与 $\|\tilde x_j-x^*\|_2$ 同时控制，每 epoch 计算 $2m+N$ 个小梯度，内存 $\mathcal{O}(d)$。
- 第 3 页放松强凸：SARAH 达到 $\mathcal{O}(N+L\sqrt N/\epsilon^2)$ 的 $\epsilon$-稳定点复杂度；SAM 改极小点锐度，LION 把状态内存降到 $d$ 维。
- 比较方法前先对齐假设与误差口径：强凸下比线性因子，非凸下比达到 $\epsilon$-稳定点的梯度次数；内存从 $\mathcal{O}(Nd)$ 降到 $\mathcal{O}(d)$ 的代价是每 epoch 要算一次全梯度。
- 本页只做对照，不重复推导；引用某条结论时写「页面标题 的定理 X.Y」，细节与适用条件见对应子页。

## 相关页面

- 子页：[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)、[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md)、[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)
- 先修：[随机优化算法](sgd.md)、[随机梯度的收敛性](sgd-convergence.md)、[凸函数](convex-functions.md)
- 记号：[概率论基础](../probability/foundations.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[对偶算法](dual-algorithms.md)、[梯度类方法与加速](gradient-accelerated.md)
- 相关：[鞅过程](../probability/martingale.md)、[渐进记号与算法分析](../../cs/algo/asymptotics.md)
- 同栏目：[最优化](index.md)

# 非凸降方差与自适应优化器

深度学习的目标一般非凸，强凸性下的线性收敛结论不再成立，收敛指标要换成寻找 $\epsilon$-稳定点。本页先讲 SARAH 的递归梯度估计与非凸计算量，再讨论训练损失收敛到哪类极小点（锐度与 SAM），最后介绍把优化器本身当作搜索问题得到的符号动量方法 LION。

!!! tip "前置与后续"
    前置：有限和问题与无偏性见[随机优化算法](sgd.md)；控制变量的偏差–方差权衡见[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)；检查点、方差界与线性收敛率见[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md)。
    后续：把方向嵌入对偶框架与邻近算子见[对偶算法](dual-algorithms.md)、[梯度类方法与加速](gradient-accelerated.md)；非凸下降到稳定点的一般讨论见[结构性条件与非凸收敛](gradient-descent-nonconvex.md)。

## 1. 非凸的收敛指标

记 $F(\boldsymbol{x})=\frac{1}{N}\sum_{i=1}^{N}f_i(\boldsymbol{x})$ 为训练损失，其中 $\boldsymbol{x}\in\mathbb{R}^d$。$F$ 非凸时，强凸性下的线性收敛结论不再适用，一阶方法只能以梯度范数小作为终点。

!!! abstract "定义 1.1（$\epsilon$-稳定点）"
    设 $\epsilon>0$。若 $\boldsymbol{x}$ 满足 $\|\nabla F(\boldsymbol{x})\|_2\le\epsilon$，则称它为 $F$ 的**$\epsilon$-稳定点**（$\epsilon$-stationary point）。非凸问题的一阶收敛指标就是找到这样的点。

这里只用一阶信息，不区分局部极小点与鞍点；后面所有算法都以这个指标为收敛目标。

## 2. SARAH 的递归梯度估计

全梯度法每步要算 $N$ 个梯度；**随机方差缩减梯度法**（stochastic variance reduced gradient，SVRG）的线性收敛依赖强凸性，非凸时不能直接套用。**SARAH**（stochastic recursive gradient）改用相邻两点的随机梯度差递推估计梯度，不需要固定检查点。

!!! abstract "定义 2.1（SARAH 的递归梯度估计）"
    设周期长度 $m\ge1$、步长 $\eta>0$。第 $s$ 个周期从 $\boldsymbol{x}_0^s$ 开始（$s=1$ 时取给定初始点），先算全梯度 $\boldsymbol{g}_0^s=\nabla F(\boldsymbol{x}_0^s)$，并令 $\boldsymbol{x}_1^s=\boldsymbol{x}_0^s-\eta\boldsymbol{g}_0^s$。对 $t=1,\dots,m$，独立均匀抽取 $i_t^s\in\{1,\dots,N\}$，按

    $$\boldsymbol{g}_t^s=\nabla f_{i_t^s}(\boldsymbol{x}_t^s)-\nabla f_{i_t^s}(\boldsymbol{x}_{t-1}^s)+\boldsymbol{g}_{t-1}^s,\qquad \boldsymbol{x}_{t+1}^s=\boldsymbol{x}_t^s-\eta\boldsymbol{g}_t^s$$

    递推。周期结束时令 $\boldsymbol{x}_0^{s+1}=\boldsymbol{x}_{m+1}^s$。每个随机步要算 $2$ 个随机梯度，每个周期另算一次全梯度。

每 $m$ 步用全梯度重置 $\boldsymbol{g}_0$，误差就不会跨周期累积；代价是每周期付出一次 $N$ 个梯度的开销。下面先看清这个估计的偏差。

## 3. 偏差结构

以下固定一个周期，省略上标 $s$。SARAH 的估计不是 $\nabla F(\boldsymbol{x}_t)$ 的无偏估计，但偏差有明确的形式，而且不会留在无条件期望里。

!!! abstract "命题 3.1（SARAH 的偏差结构）"
    对 $t\ge1$，记 $\mathcal{F}_t$ 为到 $\boldsymbol{x}_t$ 为止（含 $\boldsymbol{x}_t$ 与 $\boldsymbol{g}_{t-1}$）的全部信息，则

    $$\mathbb{E}[\boldsymbol{g}_t\mid\mathcal{F}_t]=\nabla F(\boldsymbol{x}_t)-\nabla F(\boldsymbol{x}_{t-1})+\boldsymbol{g}_{t-1},$$

    即 $\boldsymbol{g}_t$ 相对 $\nabla F(\boldsymbol{x}_t)$ 的条件偏差是 $\boldsymbol{g}_{t-1}-\nabla F(\boldsymbol{x}_{t-1})$。但对全部随机性取期望，

    $$\mathbb{E}[\boldsymbol{g}_t]=\mathbb{E}[\nabla F(\boldsymbol{x}_t)].$$

??? note "证明"
    **要证**：对 $t\ge1$ 的条件期望式成立，且 $\mathbb{E}[\boldsymbol{g}_t]=\mathbb{E}[\nabla F(\boldsymbol{x}_t)]$ 对所有 $t$ 成立。

    **已知**：定义 2.1 的递推与初值 $\boldsymbol{g}_0=\nabla F(\boldsymbol{x}_0)$；$\mathcal{F}_t$ 含 $\boldsymbol{x}_t,\boldsymbol{x}_{t-1},\boldsymbol{g}_{t-1}$ 与 $i_1,\dots,i_{t-1}$；$i_t$ 均匀抽取且与 $\mathcal{F}_t$ 独立，故 $\mathbb{E}[\nabla f_{i_t}(\boldsymbol{u})\mid\mathcal{F}_t]=\nabla F(\boldsymbol{u})$ 对 $\mathcal{F}_t$ 可测的 $\boldsymbol{u}$ 成立。

    **第一步（取条件期望）**：$\boldsymbol{x}_t,\boldsymbol{x}_{t-1},\boldsymbol{g}_{t-1}$ 都是 $\mathcal{F}_t$ 可测的，只有 $i_t$ 随机，故两个随机梯度都换成全梯度：

    $$\mathbb{E}[\boldsymbol{g}_t\mid\mathcal{F}_t]=\nabla F(\boldsymbol{x}_t)-\nabla F(\boldsymbol{x}_{t-1})+\boldsymbol{g}_{t-1}.$$

    与 $\nabla F(\boldsymbol{x}_t)$ 相减，条件偏差是 $\boldsymbol{g}_{t-1}-\nabla F(\boldsymbol{x}_{t-1})$，故逐点有偏。

    **第二步（对 $t$ 归纳）**：$t=0$ 时 $\boldsymbol{g}_0=\nabla F(\boldsymbol{x}_0)$ 是确定量。设 $\mathbb{E}[\boldsymbol{g}_{t-1}]=\mathbb{E}[\nabla F(\boldsymbol{x}_{t-1})]$，对第一步的式子取期望：

    $$\mathbb{E}[\boldsymbol{g}_t]=\mathbb{E}[\nabla F(\boldsymbol{x}_t)]-\mathbb{E}[\nabla F(\boldsymbol{x}_{t-1})]+\mathbb{E}[\boldsymbol{g}_{t-1}]=\mathbb{E}[\nabla F(\boldsymbol{x}_t)],$$

    中间两项由归纳假设抵消。

    **结论**：无条件期望下 $\boldsymbol{g}_t$ 无偏，但条件偏差 $\boldsymbol{g}_{t-1}-\nabla F(\boldsymbol{x}_{t-1})$ 会逐步累积；正因如此，每个周期都要用全梯度重置。$\square$

这个条件偏差是分析中要控制的核心量：重置间隔 $m$ 过长，偏差会抵消递推带来的方差缩减收益。

## 4. 非凸收敛与计算量对照

在 $L$-光滑假设下，SARAH 的递推结构给出下面的非凸收敛定理。

!!! abstract "定理 4.1（SARAH 的非凸收敛）"
    设每个 $f_i$ 是 $L$-光滑的，即 $\|\nabla f_i(\boldsymbol{x})-\nabla f_i(\boldsymbol{y})\|_2\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2$ 对一切 $\boldsymbol{x},\boldsymbol{y}$ 成立，于是 $F$ 也 $L$-光滑；设 $F$ 有下界，记 $F^*=\inf_{\boldsymbol{x}}F(\boldsymbol{x})$。若步长与周期长度满足

    $$\eta\le\frac{2}{L(\sqrt{1+4m}+1)},$$

    则对任意周期数 $S\ge1$，下式成立（期望对全部随机性取）：

    $$\frac{1}{(m+1)S}\sum_{s=1}^{S}\sum_{t=0}^{m}\mathbb{E}\bigl[\|\nabla F(\boldsymbol{x}_t^s)\|_2^2\bigr]\le\frac{2\bigl[F(\boldsymbol{x}_0^1)-F^*\bigr]}{\eta(m+1)S}.$$

??? note "证明"
    **要证**：在上述条件下，$S$ 个周期的平均平方梯度满足上式。

    **已知**：
    - 定义 2.1 的迭代（证明中省略周期上标 $s$）与 $\boldsymbol{g}_0=\nabla F(\boldsymbol{x}_0)$；
    - $F$ 的 $L$-光滑性给出二次上界 $F(\boldsymbol{y})\le F(\boldsymbol{x})+\nabla F(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$；
    - 条件期望 $\mathbb{E}[\nabla f_{i_t}(\boldsymbol{u})\mid\mathcal{F}_t]=\nabla F(\boldsymbol{u})$，以及 $\mathbb{E}\|\boldsymbol{\xi}-\mathbb{E}\boldsymbol{\xi}\|_2^2\le\mathbb{E}\|\boldsymbol{\xi}\|_2^2$（对任意随机向量）；
    - 恒等式 $2\langle\boldsymbol{a},\boldsymbol{b}\rangle=\|\boldsymbol{a}\|_2^2+\|\boldsymbol{b}\|_2^2-\|\boldsymbol{a}-\boldsymbol{b}\|_2^2$，其中 $\langle\cdot,\cdot\rangle$ 是欧氏内积。

    **第一步（一步下降）**：在二次上界中取 $\boldsymbol{y}=\boldsymbol{x}_t-\eta\boldsymbol{g}_t=\boldsymbol{x}_{t+1}$ 并取期望，再用恒等式，得

    $$\mathbb{E}[F(\boldsymbol{x}_{t+1})]\le\mathbb{E}[F(\boldsymbol{x}_t)]-\frac{\eta}{2}\mathbb{E}\|\nabla F(\boldsymbol{x}_t)\|_2^2+\frac{\eta}{2}\mathbb{E}\|\nabla F(\boldsymbol{x}_t)-\boldsymbol{g}_t\|_2^2-\frac{\eta}{2}(1-L\eta)\mathbb{E}\|\boldsymbol{g}_t\|_2^2.$$

    **第二步（偏差递推）**：记 $\boldsymbol{\xi}_t=\boldsymbol{g}_t-\boldsymbol{g}_{t-1}$。给定 $\mathcal{F}_t$，$\boldsymbol{\xi}_t-[\nabla F(\boldsymbol{x}_t)-\nabla F(\boldsymbol{x}_{t-1})]$ 的条件期望为零，且 $\boldsymbol{g}_t-\nabla F(\boldsymbol{x}_t)=(\boldsymbol{g}_{t-1}-\nabla F(\boldsymbol{x}_{t-1}))+(\boldsymbol{\xi}_t-[\nabla F(\boldsymbol{x}_t)-\nabla F(\boldsymbol{x}_{t-1})])$，故交叉项消失；又 $\mathbb{E}\|\boldsymbol{\xi}_t-(\nabla F(\boldsymbol{x}_t)-\nabla F(\boldsymbol{x}_{t-1}))\|_2^2\le\mathbb{E}\|\boldsymbol{\xi}_t\|_2^2\le L^2\eta^2\mathbb{E}\|\boldsymbol{g}_{t-1}\|_2^2$。由 $\boldsymbol{g}_0=\nabla F(\boldsymbol{x}_0)$ 归纳得

    $$\mathbb{E}\|\nabla F(\boldsymbol{x}_t)-\boldsymbol{g}_t\|_2^2\le L^2\eta^2\sum_{k=0}^{t-1}\mathbb{E}\|\boldsymbol{g}_k\|_2^2.$$

    **第三步（求和）**：对 $t=0,\dots,m$ 求和，交换求和次序并用 $m-k\le m$，得

    $$\sum_{t=0}^{m}\mathbb{E}\|\nabla F(\boldsymbol{x}_t)-\boldsymbol{g}_t\|_2^2\le L^2\eta^2m\sum_{t=0}^{m}\mathbb{E}\|\boldsymbol{g}_t\|_2^2.$$

    **第四步（合并与望远镜）**：把第一步对 $t$ 求和，再用第三步，得

    $$\sum_{t=0}^{m}\mathbb{E}\|\nabla F(\boldsymbol{x}_t)\|_2^2\le\frac{2}{\eta}\mathbb{E}\bigl[F(\boldsymbol{x}_0)-F(\boldsymbol{x}_{m+1})\bigr]+\bigl[L^2\eta^2m-(1-L\eta)\bigr]\sum_{t=0}^{m}\mathbb{E}\|\boldsymbol{g}_t\|_2^2.$$

    步长条件等价于 $L^2\eta^2m+L\eta\le1$，故方括号非正。对每个周期用此式并把 $\boldsymbol{x}_0^{s+1}=\boldsymbol{x}_{m+1}^s$ 代入，对 $s=1,\dots,S$ 相加相消，最后用 $F(\boldsymbol{x}_0^{S+1})\ge F^*$，得

    $$\sum_{s=1}^{S}\sum_{t=0}^{m}\mathbb{E}\|\nabla F(\boldsymbol{x}_t^s)\|_2^2\le\frac{2}{\eta}\bigl[F(\boldsymbol{x}_0^1)-F^*\bigr].$$

    **结论**：两边除以 $(m+1)S$ 即得所证平均界；当右端不超过 $\epsilon^2$ 时，平均平方梯度不超过 $\epsilon^2$，故存在某个 $(s,t)$ 满足 $\|\nabla F(\boldsymbol{x}_t^s)\|_2\le\epsilon$。$\square$

这个界只保证平均平方梯度小，因此终点是 $\epsilon$-稳定点，而不是某个最优解。把 $\eta$ 取到条件允许的上界、$m\approx N$，达到 $\epsilon$-稳定点需要

$$\mathcal{O}\!\left(N+\frac{L\sqrt{N}}{\epsilon^2}\right)$$

次梯度计算。与同类方法对照：

| 方法 | 每步或每周期代价 | 达到 $\epsilon$-稳定点的梯度计算量 |
| :--- | :--- | :--- |
| 随机梯度法 | $1$ 个随机梯度 | $\mathcal{O}(1/\epsilon^4)$ |
| 全梯度法 | $N$ 个梯度 | $\mathcal{O}(N/\epsilon^2)$ |
| SVRG | 每周期一次全梯度与 $2m$ 个随机梯度 | $\mathcal{O}(N+N^{2/3}/\epsilon^2)$ |
| SARAH | 每周期一次全梯度与 $2m$ 个随机梯度 | $\mathcal{O}(N+\sqrt{N}/\epsilon^2)$ |

与 SVRG 将参考点固定在检查点不同，SARAH 的参考点是上一次迭代点；与存梯度表的方差缩减方法相比，它不存梯度表，偏差只在平均掉全部随机性后消失。SARAH 那一行的量级是把定理 4.1 的界取 $m\approx N$ 得到的，$L$ 与 $F(\boldsymbol{x}_0^1)-F^*$ 只影响常数因子。

## 5. 锐度、SAM 与泛化

前面的指标都只刻画收敛速度。训练损失收敛到哪个极小点也影响测试表现：同样低的训练损失，有的极小点附近损失上升很快（**尖锐**），有的很平缓（**平坦**）。经验规律是平坦极小点的泛化更好，因为它对参数扰动与分布漂移不敏感。

!!! abstract "定义 5.1（锐度与 SAM）"
    设 $\rho>0$。称 $\max_{\|\boldsymbol{\delta}\|_2\le\rho}\bigl[F(\boldsymbol{x}+\boldsymbol{\delta})-F(\boldsymbol{x})\bigr]$ 为 $F$ 在 $\boldsymbol{x}$ 处的**锐度**（sharpness），$\rho$ 是允许的扰动半径。**锐度感知最小化**（sharpness-aware minimization，SAM）求解

    $$\min_{\boldsymbol{x}}\ \max_{\|\boldsymbol{\delta}\|_2\le\rho}F(\boldsymbol{x}+\boldsymbol{\delta}),$$

    即在 $\boldsymbol{x}$ 附近最坏的扰动点上也要求损失小，而不只是 $\boldsymbol{x}$ 一点上损失小。

!!! abstract "命题 5.2（球约束下扰动的线性化最优解）"
    设 $\nabla F(\boldsymbol{x})\ne\boldsymbol{0}$，则 $\max_{\|\boldsymbol{\delta}\|_2\le\rho}\boldsymbol{\delta}^{\top}\nabla F(\boldsymbol{x})=\rho\|\nabla F(\boldsymbol{x})\|_2$，最大值在 $\hat{\boldsymbol{\delta}}=\rho\frac{\nabla F(\boldsymbol{x})}{\|\nabla F(\boldsymbol{x})\|_2}$ 处取到。

??? note "证明"
    **要证**：最大值是 $\rho\|\nabla F(\boldsymbol{x})\|_2$，且 $\hat{\boldsymbol{\delta}}$ 取到最大值。

    **已知**：$\boldsymbol{\delta}\in\mathbb{R}^d$，$\|\cdot\|_2$ 为欧氏范数，$\nabla F(\boldsymbol{x})\ne\boldsymbol{0}$；Cauchy–Schwarz 不等式 $\boldsymbol{u}^{\top}\boldsymbol{w}\le\|\boldsymbol{u}\|_2\|\boldsymbol{w}\|_2$，等号成立当且仅当 $\boldsymbol{u},\boldsymbol{w}$ 同向。

    **第一步（上界）**：由 Cauchy–Schwarz 与约束 $\|\boldsymbol{\delta}\|_2\le\rho$，

    $$\boldsymbol{\delta}^{\top}\nabla F(\boldsymbol{x})\le\|\boldsymbol{\delta}\|_2\|\nabla F(\boldsymbol{x})\|_2\le\rho\|\nabla F(\boldsymbol{x})\|_2.$$

    **第二步（取到上界）**：取 $\hat{\boldsymbol{\delta}}=\rho\nabla F(\boldsymbol{x})/\|\nabla F(\boldsymbol{x})\|_2$，则 $\|\hat{\boldsymbol{\delta}}\|_2=\rho$ 且与梯度同向，故

    $$\hat{\boldsymbol{\delta}}^{\top}\nabla F(\boldsymbol{x})=\rho\frac{\nabla F(\boldsymbol{x})^{\top}\nabla F(\boldsymbol{x})}{\|\nabla F(\boldsymbol{x})\|_2}=\rho\|\nabla F(\boldsymbol{x})\|_2.$$

    **结论**：最大值为 $\rho\|\nabla F(\boldsymbol{x})\|_2$，在 $\hat{\boldsymbol{\delta}}$ 处取到，故内层上升步沿梯度方向走。$\square$

把定义 5.1 的内层最大化在 $\boldsymbol{x}$ 处作一阶展开，再用命题 5.2，得 $\max_{\|\boldsymbol{\delta}\|_2\le\rho}F(\boldsymbol{x}+\boldsymbol{\delta})\approx F(\boldsymbol{x})+\rho\|\nabla F(\boldsymbol{x})\|_2$。SAM 因此分两步更新：先算 $\hat{\boldsymbol{\delta}}$、把参数推到 $\boldsymbol{x}+\hat{\boldsymbol{\delta}}$，在该点求随机梯度，再用它更新原来的参数。每步仍是常数个随机梯度，代价是多存一份参数。

## 6. 符号动量：LION

把设计优化器本身当成搜索问题，可以在稀疏的更新规则空间里用进化算法找出新方法，代表是 **演化符号动量**（evolved sign momentum，LION）。它只用一阶动量的符号作更新方向。

!!! abstract "定义 6.1（符号动量更新）"
    设参数维度为 $d$、$\beta\in[0,1)$、步长 $\alpha_k>0$。第 $k$ 步的随机梯度记为 $\boldsymbol{g}_k$，维护动量 $\boldsymbol{m}_k=\beta\boldsymbol{m}_{k-1}+(1-\beta)\boldsymbol{g}_k\in\mathbb{R}^d$，并用它的符号作更新方向：

    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha_k\operatorname{sgn}(\boldsymbol{m}_k).$$

    每个分量按符号取 $\pm\alpha_k$ 或 $0$，与自适应方法按一阶矩、二阶矩的逐坐标比值缩放不同。

!!! abstract "命题 6.2（符号动量与 Adam 的状态内存）"
    参数维度为 $d$ 时，**Adam**（adaptive moment estimation）每步要保存一阶矩与二阶矩两组 $d$ 维向量，共 $2d$ 个浮点数；LION 只保存动量 $\boldsymbol{m}_k$，共 $d$ 个浮点数，$\operatorname{sgn}(\boldsymbol{m}_k)$ 每步即时计算、无需存储。故状态内存由 $2d$ 降到 $d$，约为原来的一半。

??? note "证明"
    **要证**：Adam 每步需要 $2d$ 个浮点状态，LION 只需要 $d$ 个，状态内存之比为 $1:2$。

    **已知**：Adam 的逐坐标更新依赖一阶矩与二阶矩，两者都要跨迭代保存（见[动量与自适应步长](sgd-momentum-adaptive.md)）；定义 6.1 的 LION 更新只依赖 $\boldsymbol{m}_k$；参数维度为 $d$。

    **第一步（数 Adam 的状态）**：第 $k+1$ 步要用一阶矩给方向、二阶矩给逐坐标缩放，两者都由第 $k$ 步决定，故都必须保存，各 $d$ 个浮点数，合计 $2d$。

    **第二步（数 LION 的状态）**：更新式只依赖 $\boldsymbol{m}_k$，没有二阶矩，故只保存 $d$ 个浮点数；$\operatorname{sgn}(\boldsymbol{m}_k)$ 由 $\boldsymbol{m}_k$ 即时算出，不必保存。

    **结论**：LION 每步的额外状态内存约为 Adam 的一半，代价是失去逐坐标的自适应步长。$\square$

实验上 LION 在图像分类、扩散模型与语言建模中报告了有竞争力的表现，在视觉任务上准确率提高约 $2\%$，某些情形下训练计算量降到原来的 $1/5$；只跟踪动量并用符号运算，使它在所有维度上给出一致更新幅度。

## 例题

!!! example "例 1（SAM 的一步扰动有多大）"
    设 $F(\boldsymbol{x})=\frac{1}{2}\|\boldsymbol{x}\|_2^2$，当前点 $\boldsymbol{x}_0=(3,4)$，扰动半径 $\rho=0.1$。用命题 5.2 求最坏扰动点 $\hat{\boldsymbol{\delta}}$ 与一阶近似下的损失增量，再与精确增量比较。

??? note "解答"
    $\nabla F(\boldsymbol{x}_0)=\boldsymbol{x}_0=(3,4)$，$\|\nabla F(\boldsymbol{x}_0)\|_2=5$，由命题 5.2 得 $\hat{\boldsymbol{\delta}}=0.1\cdot\frac{(3,4)}{5}=(0.06,0.08)$，一阶近似给出的损失增量是 $\rho\|\nabla F(\boldsymbol{x}_0)\|_2=0.5$。

    精确增量可直接算：$F(\boldsymbol{x}_0+\hat{\boldsymbol{\delta}})-F(\boldsymbol{x}_0)=\frac{1}{2}\bigl[(3.06)^2+(4.08)^2\bigr]-\frac{1}{2}(9+16)=13.005-12.5=0.505$，比一阶近似多出的 $0.005$ 正是 $\frac{1}{2}\rho^2$，即一阶展开丢掉的高阶项。$\square$

!!! example "例 2（SARAH 偏差的逐点与平均）"
    取 $d=1$、$N=2$，$f_1(x)=\frac{1}{2}x^2$，$f_2(x)=x^2$，于是 $F(x)=\frac{3}{4}x^2$。按定义 2.1 取 $x_0=2$、$\eta=\frac{1}{3}$、$m\ge2$。分别就 $i_1=1$ 与 $i_1=2$ 计算 $\mathbb{E}[g_2\mid\mathcal{F}_2]$（对 $i_2$ 平均），再对 $i_1$ 平均，验证命题 3.1。

??? note "解答"
    $g_0=\nabla F(2)=3$，$x_1=2-\frac{1}{3}\cdot3=1$。若 $i_1=1$，则 $g_1=1-2+3=2$、$x_2=1-\frac{1}{3}\cdot2=\frac{1}{3}$；若 $i_1=2$，则 $g_1=2-4+3=1$、$x_2=1-\frac{1}{3}\cdot1=\frac{2}{3}$。

    对 $i_2$ 平均：$i_1=1$ 时 $\mathbb{E}[g_2\mid\mathcal{F}_2]=0.5-1.5+2=1$，$i_1=2$ 时为 $1-1.5+1=0.5$；两者对应的 $\nabla F(x_2)$ 分别是 $0.5$ 与 $1$，条件偏差为 $0.5$ 与 $-0.5$，故逐点有偏。

    对 $i_1$ 再平均得 $\mathbb{E}[g_2]=0.5\cdot1+0.5\cdot0.5=0.75$，而 $\mathbb{E}[\nabla F(x_2)]=0.5\cdot0.5+0.5\cdot1=0.75$，二者相等，验证了命题 3.1 的无条件无偏性。$\square$

## 习题

1. 取 $N=10^4$、$L=1$、$\epsilon=10^{-2}$，用定理 4.1 后的量级估算 SARAH 达到 $\epsilon$-稳定点所需的梯度计算次数，并与随机梯度法的 $\mathcal{O}(1/\epsilon^4)$、全梯度法的 $\mathcal{O}(N/\epsilon^2)$ 比较数量级。
2. 参数维度 $d=10^8$、单精度（$4$ 字节）。按命题 6.2 估算 Adam 与 LION 各自每步必须跨迭代保存的状态内存，并指出省下的那一半来自哪一组张量。

??? note "习题答案"
    **1.** 量级是 $\mathcal{O}\bigl(N+L\sqrt{N}/\epsilon^2\bigr)$，代入得 $10^4+10^2/10^{-4}=10^4+10^6\approx1.0\times10^6$；随机梯度法为 $10^8$，全梯度法为 $N/\epsilon^2=10^8$，SARAH 比两者少两个数量级。

    **2.** Adam 存一阶矩与二阶矩两组 $d$ 维向量，共 $2\times10^8$ 个浮点数，即 $8\times10^8$ 字节，约 $0.8$ GB；LION 只存动量，共 $10^8$ 个浮点数，即 $4\times10^8$ 字节，约 $0.4$ GB。省掉的是二阶矩那一组，$\operatorname{sgn}(\boldsymbol{m}_k)$ 每步即时算出、不必保存。

## 相关页面

- 概览：[方差缩减与前沿](variance-reduction.md)
- 先修：[随机梯度的收敛性](sgd-convergence.md)
- 对照：[动量与自适应步长](sgd-momentum-adaptive.md)
- 同栏目：[最优化](index.md)

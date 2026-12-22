# 非凸降方差与自适应优化器

深度学习的目标一般非凸，收敛指标要换成 $\epsilon$-稳定点，SARAH 用递归更新的梯度估计处理这一情形。本页还讨论训练损失收敛到哪一类极小点对测试表现的影响（锐度与 SAM），以及把优化器本身当作搜索问题得到的符号动量方法 LION。

!!! tip "前置与后续"
    前置：有限和问题与无偏性见[随机优化算法](sgd.md)；控制变量的偏差–方差权衡见[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)；检查点、方差界与线性收敛率见[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md)。后续：把这里的方向嵌入对偶框架与邻近算子见[对偶算法](dual-algorithms.md)、[梯度类方法与加速](gradient-accelerated.md)；非凸下降到稳定点的一般讨论见[结构性条件与非凸收敛](gradient-descent-nonconvex.md)。

## 1. 非凸的收敛指标

深度学习的目标一般非凸，收敛指标换成**$\epsilon$-稳定点**：找到 $x$ 使 $\|\nabla F(x)\|\le\epsilon$。此时每步算 $N$ 个梯度太贵，而 SVRG 的线性收敛依赖强凸性。**SARAH**（stochastic recursive gradient）改用递归更新的梯度估计来处理这一情形。

## 2. SARAH 的递归梯度估计

!!! abstract "定义 2.1（SARAH 的递归梯度估计）"
    在每个周期开头以已有迭代点为 $x_0$、计算全梯度 $g_0=\nabla F(x_0)$，然后对 $t=1,2,\dots,m$ 均匀抽取 $i_t$ 并递推
    
    $$g_t=\nabla f_{i_t}(x_t)-\nabla f_{i_t}(x_{t-1})+g_{t-1},\qquad x_{t+1}=x_t-\eta g_t.$$
    
    每步要算 $2$ 个随机梯度；每 $m$ 步用一次全梯度重置 $g_t$，以免估计偏离真实梯度。

## 3. 偏差结构

!!! abstract "命题 3.1（SARAH 的偏差结构）"
    记 $\mathcal{F}_t$ 为到 $x_t$ 为止的全部信息，则
    
    $$\mathbb{E}[g_t\mid\mathcal{F}_t]=\nabla F(x_t)-\nabla F(x_{t-1})+g_{t-1},$$
    
    但 $\mathbb{E}[g_t]=\mathbb{E}[\nabla F(x_t)]$：$g_t$ 逐点**有偏**，对所有随机性取期望后无偏。

??? note "推导"
    **目标**：说明 $g_t$ **逐点**不是 $\nabla F(x_t)$ 的无偏估计，但它的无条件期望等于 $\mathbb{E}[\nabla F(x_t)]$。
    
    **已知**：定义 2.1 的递推 $g_t=\nabla f_{i_t}(x_t)-\nabla f_{i_t}(x_{t-1})+g_{t-1}$ 与初值 $g_0=\nabla F(x_0)$；$\mathcal{F}_t$ 是到 $x_t$ 为止的全部信息（含 $g_{t-1}$、$x_{t-1}$、$i_1,\dots,i_{t-1}$）；$i_t$ 均匀抽取且与 $\mathcal{F}_t$ 独立，故 $\mathbb{E}[\nabla f_{i_t}(u)\mid\mathcal{F}_t]=\nabla F(u)$ 对 $\mathcal{F}_t$ 可测的 $u$ 成立。
    
    **第一步：取条件期望，逐项用均匀性。** $x_t,x_{t-1}$ 与 $g_{t-1}$ 都是 $\mathcal{F}_t$ 可测的，只有 $i_t$ 随机，故两个随机梯度都可换成全梯度：
    
    $$\mathbb{E}[g_t\mid\mathcal{F}_t]=\nabla F(x_t)-\nabla F(x_{t-1})+g_{t-1}.$$
    
    **第二步：把上式与 $\nabla F(x_t)$ 相减，读出逐点偏差。** 偏差是 $g_{t-1}-\nabla F(x_{t-1})$：它没有被消掉，只是从第 $t$ 步「挪」到了第 $t-1$ 步，故 $g_t$ 逐点有偏。
    
    **第三步：对 $t$ 归纳，证明无条件下无偏。** $t=0$ 时 $g_0=\nabla F(x_0)$ 是确定量，成立；设 $\mathbb{E}[g_{t-1}]=\mathbb{E}[\nabla F(x_{t-1})]$，对第一步的式子取期望：
    
    $$\mathbb{E}[g_t]=\mathbb{E}[\nabla F(x_t)]-\mathbb{E}[\nabla F(x_{t-1})]+\mathbb{E}[g_{t-1}]=\mathbb{E}[\nabla F(x_t)],$$
    
    中间两项由归纳假设抵消。
    
    **结论**：$\mathbb{E}[g_t]=\mathbb{E}[\nabla F(x_t)]$，但逐点条件期望带偏差 $g_{t-1}-\nabla F(x_{t-1})$；偏差随迭代累积，故 $g_t$ 必须周期性重置。$\square$

## 4. 非凸收敛与计算量对照

!!! abstract "定理 4.1（SARAH 的非凸收敛）"
    设每个 $f_i$ 是 $L$-光滑的。若 $\eta\le\frac{1}{L\sqrt{m}}$，则 SARAH 满足
    
    $$\frac{1}{(m+1)S}\sum_{s=1}^{S}\sum_{t=0}^{m}\mathbb{E}\left[\|\nabla F(x_t^s)\|^2\right]\le\frac{2\left[F(x_0^0)-F(x^*)\right]}{\eta(m+1)S},$$
    
    其中 $S$ 为周期数。取 $m\approx N$、$\eta\approx\frac{1}{L\sqrt{m}}$ 时，达到 $\epsilon$-稳定点需 $O\left(N+\frac{L\sqrt{N}}{\epsilon^2}\right)$ 次梯度计算。

这个量级在有限和形式的非凸情形下是最优的。作为对照：随机梯度法要 $O(\frac{1}{\epsilon^4})$、全梯度法要 $O(\frac{N}{\epsilon^2})$、SVRG 要 $O(N+\frac{N^{2/3}}{\epsilon^2})$，而 SARAH 的 $O(N+\frac{\sqrt N}{\epsilon^2})$ 把两种极端折中起来；Spider 与 SpiderBoost 给出同类结论。SARAH 与 SVRG 的区别在于参考点是上一次迭代点而非固定检查点；与 SAG、SAGA 的区别在于它不存梯度表，偏差只在平均掉全部随机性后才消失。

## 5. 锐度、SAM 与泛化

前面的指标都是收敛速度，但训练损失收敛到哪个极小点决定了测试表现：同样低的训练损失，有的极小点周围损失上升很快（**尖锐**），有的很平缓（**平坦**）。经验规律是平坦极小点的泛化更好，因为它对参数扰动与分布漂移不敏感。

!!! abstract "定义 5.1（锐度与 SAM）"
    设 $\rho>0$，称 $x$ 处的量 $\max_{\|\epsilon\|\le\rho}\left[f(x+\epsilon)-f(x)\right]$ 为**锐度**（sharpness），$\rho$ 是允许的扰动半径。**锐度感知最小化**（sharpness-aware minimization，SAM）求解
    
    $$\min_x\ \max_{\|\epsilon\|\le\rho}f(x+\epsilon),$$
    
    即要求在 $x$ 附近**最坏**的扰动点上损失都小，而不只是 $x$ 一点上损失小。

!!! abstract "命题 5.2（球约束下扰动的线性化最优解）"
    设 $\nabla f(x)\ne\mathbf{0}$，则 $\max_{\|\epsilon\|\le\rho}\epsilon^{\top}\nabla f(x)=\rho\|\nabla f(x)\|$，最大值在 $\hat\epsilon=\rho\frac{\nabla f(x)}{\|\nabla f(x)\|}$ 处取到。

??? note "推导"
    **目标**：证明 $\max_{\|\epsilon\|\le\rho}\epsilon^{\top}\nabla f(x)=\rho\|\nabla f(x)\|$，并说明取到最大值的扰动方向正是梯度方向。
    
    **已知**：$\epsilon\in\mathbb{R}^{d}$，$\|\cdot\|$ 为欧氏范数；$\nabla f(x)\ne\mathbf{0}$；Cauchy–Schwarz 不等式 $u^{\top}w\le\|u\|\,\|w\|$，且等号成立当且仅当 $u$ 与 $w$ 同向。
    
    **第一步：给出上界。** 这一步说明任何可行扰动都给不出更大的内积：由 Cauchy–Schwarz 与约束 $\|\epsilon\|\le\rho$，
    
    $$\epsilon^{\top}\nabla f(x)\le\|\epsilon\|\,\|\nabla f(x)\|\le\rho\|\nabla f(x)\|.$$
    
    **第二步：验证上界可以被取到。** 取 $\hat\epsilon=\rho\frac{\nabla f(x)}{\|\nabla f(x)\|}$（分母非零故有意义），则 $\|\hat\epsilon\|=\rho$ 且与 $\nabla f(x)$ 同向，Cauchy–Schwarz 取等号：
    
    $$\hat\epsilon^{\top}\nabla f(x)=\rho\,\frac{\nabla f(x)^{\top}\nabla f(x)}{\|\nabla f(x)\|}=\rho\|\nabla f(x)\|.$$
    
    **第三步：把结论翻译成 SAM 的一阶近似。** 由上界与取到性，$\max_{\|\epsilon\|\le\rho}f(x+\epsilon)\approx f(x)+\rho\|\nabla f(x)\|$；注意这里的「$\approx$」来自 $f$ 的一阶展开，而不是上面那个恒等式。
    
    **结论**：最大值是 $\rho\|\nabla f(x)\|$，在 $\hat\epsilon=\rho\nabla f(x)/\|\nabla f(x)\|$ 处取到，故 SAM 的 ascent 步沿梯度方向走。$\square$

本节只给出“锐度高则泛化差”这一判断；把锐度写成上式、再用球约束下的一阶扰动估计最坏点，就得到 SAM 的两步更新：先算 $\hat\epsilon$、把参数推到 $x+\hat\epsilon$，在该点求随机梯度后回到原参数更新。它不改变每步的渐近代价（仍是常数个随机梯度），代价是显存里多存一份参数。

## 6. 符号动量：LION

更前沿的想法是把“设计优化器”本身当成搜索问题：在既无限又稀疏的程序空间里，用进化算法配合热启动与重启，自动找出比 Adam 等手工优化器更好的更新规则。搜出来的代表是 **LION**（evolved sign momentum，演化符号动量）。

!!! abstract "定义 6.1（符号动量更新）"
    维护动量 $m_k=\beta m_{k-1}+(1-\beta)g_k\in\mathbb{R}^d$，用它的符号作更新方向：
    
    $$x_{k+1}=x_k-\alpha_k\operatorname{sgn}(m_k),$$
    
    各坐标的更新幅度同为 $\alpha_k$，与自适应方法按 $m_k/\sqrt{v_k}$ 逐坐标缩放的做法不同。

!!! abstract "命题 6.2（符号动量与 Adam 的状态内存）"
    参数维度为 $d$ 时，Adam 每步要保存一阶矩与二阶矩两组 $d$ 维向量（$2d$ 个浮点数）；LION 只保存动量 $m_k$（$d$ 个浮点数），$\operatorname{sgn}(m_k)$ 每步即时计算、无需存储。故状态内存由 $2d$ 降到 $d$，约为原来的一半。

??? note "推导"
    **目标**：清点两种优化器每步必须跨迭代保存的张量，得到 $d$ 与 $2d$ 之比。
    
    **已知**：Adam 的状态（sgd-momentum-adaptive.md 定义 4.1）$m_k=\beta_1m_{k-1}+(1-\beta_1)g_k$ 与 $v_k=\beta_2v_{k-1}+(1-\beta_2)g_k\odot g_k$；LION 的状态（定义 6.1）$m_k=\beta m_{k-1}+(1-\beta)g_k$ 与更新 $x_{k+1}=x_k-\alpha_k\operatorname{sgn}(m_k)$；参数维度为 $d$。
    
    **第一步：数 Adam 的状态。** 第 $k+1$ 步的更新要用到 $m_k$ 与 $v_k$：前者给方向，后者给逐坐标缩放 $\hat m_k/\sqrt{\hat v_k}$，两者都由第 $k$ 步的值决定第 $k+1$ 步，所以都必须跨迭代保存，各 $d$ 个浮点数，合计 $2d$。
    
    **第二步：数 LION 的状态。** 更新式只依赖 $m_k$，没有二阶矩，故只需保存 $m_k$ 共 $d$ 个浮点数；$\operatorname{sgn}(m_k)$ 每步由 $m_k$ 即时算出、不必保存（即使显式存下，每个分量也只占一个符号位）。
    
    **第三步：作比。** 状态内存之比为 $d:2d=1:2$。
    
    **结论**：LION 每步的额外状态内存约为 Adam 的一半，代价是失去逐坐标的自适应步长。$\square$

实验结论：LION 在图像分类、扩散模型与语言建模上表现更好，视觉任务（如 ImageNet 分类）准确率提高约 $2\%$，某些情形下训练计算量减少到原来的 $1/5$。只跟踪动量并用符号运算，使它在所有维度上给出一致的更新幅度，这是省内存与抗数值噪声的来源。

## 例题

!!! example "例 1.1（SAM 的一步扰动有多大）"
    设 $f(x)=\frac12\|x\|^{2}$，当前点 $x_0=(3,4)$，扰动半径 $\rho=0.1$。用命题 5.2 求最坏扰动点 $\hat\epsilon$ 与一阶近似下的损失增量，再与精确增量比较。

??? note "解答"
    $\nabla f(x_0)=x_0=(3,4)$，$\|\nabla f(x_0)\|=5$，由命题 5.2 得 $\hat\epsilon=0.1\cdot\frac{(3,4)}{5}=(0.06,0.08)$，一阶近似给出的损失增量是 $\rho\|\nabla f(x_0)\|=0.5$。
    
    精确增量可以直接算：$f(x_0+\hat\epsilon)-f(x_0)=\frac12\big[(3.06)^2+(4.08)^2\big]-\frac12(9+16)=13.005-12.5=0.505$，比一阶近似多出的 $0.005$ 正是 $\frac{\rho^{2}}{2}$，即一阶展开丢掉的高阶项。$\square$

## 习题

1. 取 $N=10^{4}$、$L=1$、$\epsilon=10^{-2}$（梯度范数精度），用定理 4.1 后给出的量级估算 SARAH 达到 $\epsilon$-稳定点所需的梯度计算次数，并与随机梯度法的 $O(1/\epsilon^{4})$、全梯度法的 $O(N/\epsilon^{2})$ 比较数量级。
2. 参数维度 $d=10^{8}$、单精度（$4$ 字节）。按命题 6.2 估算 Adam 与 LION 各自每步必须跨迭代保存的状态内存，并指出省下的那一半来自哪一组张量。

??? note "习题答案"
    **1.** 定理 4.1 的量级是 $O\left(N+\frac{L\sqrt N}{\epsilon^{2}}\right)$，代入得 $10^{4}+\frac{1\cdot10^{2}}{10^{-4}}=10^{4}+10^{6}\approx1.0\times10^{6}$；随机梯度法 $O(1/\epsilon^{4})=10^{8}$，全梯度法 $O(N/\epsilon^{2})=10^{4}\times10^{4}=10^{8}$，SARAH 比两者都少两个数量级。
    
    **2.** Adam 存一阶矩 $m_k$ 与二阶矩 $v_k$ 两组 $d$ 维向量，共 $2\times10^{8}$ 个浮点数，即 $8\times10^{8}$ 字节，约 $0.8$ GB；LION 只存动量 $m_k$，共 $10^{8}$ 个浮点数，即 $4\times10^{8}$ 字节，约 $0.4$ GB。省掉的是二阶矩那一组，$\operatorname{sgn}(m_k)$ 每步即时算出、不必保存。

## 相关页面

- 概览：[方差缩减与前沿](variance-reduction.md)
- 分页：[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)、[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md)
- 先修：[随机优化算法](sgd.md)、[随机梯度的收敛性](sgd-convergence.md)
- 相关：[结构性条件与非凸收敛](gradient-descent-nonconvex.md)、[动量与自适应步长](sgd-momentum-adaptive.md)
- 后续：[对偶算法](dual-algorithms.md)、[梯度类方法与加速](gradient-accelerated.md)
- 同栏目：[最优化](index.md)

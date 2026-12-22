# SVRG：检查点与全梯度控制变量

SVRG 不存梯度表，而是周期性地算一次全梯度，把它当作控制变量里的 $\mathbb{E}Y$。本页给出检查点与 epoch 的代价，证明更新方向无偏、方差随到最优点的距离衰减，最后得到线性收敛率与计算量对照。

!!! tip "前置与后续"
    前置：控制变量的偏差–方差权衡与 SAG、SAGA 的梯度表见[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)；无偏性 $\mathbb{E}[\nabla f_{s_k}(x)]=\nabla f(x)$ 见[随机优化算法](sgd.md)，$Q$-线性收敛与不消失的邻域项见[随机梯度的收敛性](sgd-convergence.md)。后续：非凸情形不能直接照搬本页的强凸假设，接[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)；把降方差方向嵌入对偶与邻近框架见[对偶算法](dual-algorithms.md)。

## 1. 动机：去掉那张梯度表

**随机方差缩减梯度法**（stochastic variance reduced gradient，SVRG）不存梯度表，而是周期性地算一次全梯度，把它当作控制变量里的 $\mathbb{E}Y$。

SAG 与 SAGA 的代价是 $O(Nd)$ 的内存——要存整张梯度表。SVRG 把参照量换成检查点处的全梯度，只多存两个 $d$ 维向量，这是它相对两者的第一个优势。

换掉的是「参照量存在哪里」，不是「用不用参照量」：方向仍然是控制变量 $\theta_\gamma$ 那种「随机量减去参照量」的形状，只是参照量的均值改为用一次全梯度精确算出，而不是从历史梯度里估出来。

## 2. 检查点与更新方向

!!! abstract "定义 2.1（检查点与 SVRG 更新方向）"
    每经过 $m$ 步迭代设一个**检查点** $\tilde x_j$，计算全梯度 $\nabla f(\tilde x_j)=\frac1N\sum_{i=1}^{N}\nabla f_i(\tilde x_j)$；随后 $m$ 步用
    
    $$v_k=\nabla f_{s_k}(x_k)-\left(\nabla f_{s_k}(\tilde x_j)-\nabla f(\tilde x_j)\right),\qquad x_{k+1}=x_k-\alpha v_k$$
    
    作更新方向。含 $m$ 步内循环的一轮称为一个 **epoch**，每个 epoch 共需计算 $2m+N$ 个小梯度。

epoch 的划分把「一步全梯度」摊到 $m$ 步随机迭代里：$m$ 越大，全梯度的开销摊得越薄；但检查点 $\tilde x_j$ 与当前点 $x_k$ 隔得越远，命题 4.1 里由 $\|y-x^*\|$ 控制的那一项就越大。

## 3. 方向的无偏性

!!! abstract "命题 3.1（SVRG 方向的无偏性）"
    设 $s_k$ 均匀抽取且与历史独立，则 $\mathbb{E}[v_k\mid s_1,\dots,s_{k-1}]=\nabla f(x_k)$。

这条无偏性与 SAG 的有偏方向正好相反：SAGA 靠单个样本的旧梯度对齐表均值来消掉 $(1-\frac1N)$ 的偏置，SVRG 靠检查点处的全梯度抵消同一个量，两者的共同前提都是参照量的均值可以精确计算。

??? note "证明"
    **要证**：给定前 $k-1$ 次抽样后，$v_k$ 对 $s_k$ 的条件期望等于 $\nabla f(x_k)$。
    
    **已知**：定义 2.1 的 $v_k=\nabla f_{s_k}(x_k)-\big(\nabla f_{s_k}(\tilde x_j)-\nabla f(\tilde x_j)\big)$；$s_k$ 均匀且与历史独立；$\mathbb{E}[\nabla f_{s_k}(x_k)\mid s_1,\dots,s_{k-1}]=\nabla f(x_k)$（sgd-sampling.md 命题 1.1）。
    
    **第一步：确认 $x_k$ 与 $\tilde x_j$ 在给定历史后是非随机的。** $x_k$ 由 $s_1,\dots,s_{k-1}$ 与步长完全决定，$\tilde x_j$ 是上一轮开始时的检查点，故两者在条件期望里都可当常数处理，只有 $s_k$ 随机。
    
    **第二步：对两项分别取条件期望。** 第一项得 $\nabla f(x_k)$；第二项里 $\tilde x_j$ 固定，$s_k$ 均匀给出 $\mathbb{E}[\nabla f_{s_k}(\tilde x_j)]=\frac1N\sum_i\nabla f_i(\tilde x_j)=\nabla f(\tilde x_j)$，故 $\mathbb{E}[\nabla f_{s_k}(\tilde x_j)-\nabla f(\tilde x_j)]=\mathbf{0}$——这正是控制变量要求的「$Y$ 的均值可以精确计算」。
    
    **结论**：条件期望为 $\nabla f(x_k)-\mathbf{0}=\nabla f(x_k)$，即 $v_k$ 是 $\nabla f(x_k)$ 的无偏估计。$\square$

无偏性本身不带来速度：单步只用了两个样本的梯度，方差并没有自动变小。它买到的是下一节的方差界——那个界说明方差随到最优点的距离一起衰减，所以固定步长也能线性收敛。

## 4. 方差界

!!! abstract "命题 4.1（SVRG 的方差界）"
    设每个 $f_i$ 的梯度 $L$-利普希茨连续，即 $\|\nabla f_i(x)-\nabla f_i(y)\|\le L\|x-y\|$，记 $\Delta_k=\|x_k-x^*\|$、$y=\tilde x_j$，则
    
    $$\mathbb{E}\|v_k\|^2\le2L^2\,\mathbb{E}[\Delta_k^2]+2L^2\,\mathbb{E}\|y-x^*\|^2.$$
    
    即梯度估计的方差被“当前点到最优点”与“检查点到最优点”的距离同时控制。

界里的两项各管一件事：第一项随当前点靠近最优点而变小，第二项随检查点更新而变小。两项同时趋零时 $v_k$ 的方差才消失，这也说明检查点为什么必须周期性地重置，而不能一直用同一个。

??? note "推导"
    **目标**：证明 $\mathbb{E}\|v_k\|^2\le2L^2\mathbb{E}[\Delta_k^2]+2L^2\mathbb{E}\|y-x^*\|^2$，即梯度估计的方差在最优点附近趋于零。
    
    **已知**：$v_k=\nabla f_{s_k}(x_k)-\big(\nabla f_{s_k}(y)-\nabla f(y)\big)$，其中 $y=\tilde x_j$；每个 $f_i$ 的梯度 $L$-利普希茨连续，即 $\|\nabla f_i(u)-\nabla f_i(w)\|\le L\|u-w\|$；$s_k$ 均匀抽取且与历史独立；$\Delta_k=\|x_k-x^*\|$、$\nabla f(x^*)=\mathbf{0}$。
    
    **第一步：把 $v_k$ 写成「两个到最优点的差」之和。** 这一步的目的是让每一项都只含形如 $\nabla f_s(\cdot)-\nabla f_s(x^*)$ 的差，这样才能用 $L$-利普希茨。在 $v_k$ 中加、减 $\nabla f_{s_k}(x^*)$ 并重新分组：
    
    $$v_k=\underbrace{\nabla f_{s_k}(x_k)-\nabla f_{s_k}(x^*)}_{a}-\underbrace{\big(\nabla f_{s_k}(y)-\nabla f(y)-\nabla f_{s_k}(x^*)\big)}_{b},$$
    
    再用 $\|a-b\|^2\le2\|a\|^2+2\|b\|^2$ 把两项分开：
    
    $$\mathbb{E}\|v_k\|^2\le2\,\mathbb{E}\|\nabla f_{s_k}(x_k)-\nabla f_{s_k}(x^*)\|^2+2\,\mathbb{E}\|\nabla f_{s_k}(y)-\nabla f(y)-\nabla f_{s_k}(x^*)\|^2.$$
    
    **第二步：估第一项。** 对每个 $s_k$ 用利普希茨不等式，得 $\|\nabla f_{s_k}(x_k)-\nabla f_{s_k}(x^*)\|\le L\|x_k-x^*\|=L\Delta_k$，取期望即第一项 $\le2L^2\mathbb{E}[\Delta_k^2]$。
    
    **第三步：估第二项。** 记 $\xi=\nabla f_{s_k}(y)-\nabla f_{s_k}(x^*)$，则 $\mathbb{E}\xi=\nabla f(y)-\nabla f(x^*)=\nabla f(y)$，故 $b=-(\xi-\mathbb{E}\xi)$；由 $\mathbb{E}\|\xi-\mathbb{E}\xi\|^2\le\mathbb{E}\|\xi\|^2$ 去掉中心化，再用利普希茨 $\|\xi\|\le L\|y-x^*\|$，得第二项 $\le2L^2\mathbb{E}\|y-x^*\|^2$。
    
    **结论**：$\mathbb{E}\|v_k\|^2\le2L^2\mathbb{E}[\Delta_k^2]+2L^2\mathbb{E}\|\tilde x_j-x^*\|^2$，两项都随到最优点的距离平方衰减，故 $x_k\to x^*$ 且 $\tilde x_j\to x^*$ 时 $v_k$ 的方差趋于零。$\square$

## 5. 线性收敛

!!! abstract "定理 5.1（SVRG 的线性收敛）"
    设每个 $f_i$ 可微、梯度 $L$-利普希茨连续，$f$ 为 $\mu$-强凸。取步长 $\alpha\in(0,\frac{1}{2L}]$，并取 $m$ 充分大使得
    
    $$\rho=\frac{1}{\mu\alpha(1-2L\alpha)m}+\frac{2L\alpha}{1-2L\alpha}<1,$$
    
    则对参考点序列 $\{\tilde x_j\}$ 有 $\mathbb{E}f(\tilde x_j)-f(x^*)\le\rho\,\mathbb{E}\left[f(\tilde x_{j-1})-f(x^*)\right]$。

定理把 $m$ 与步长的分工写在了 $\rho$ 里：$m$ 只出现在第一项的分母上，故 $m$ 越大第一项越小；步长必须满足 $\alpha\le\frac{1}{2L}$，否则 $1-2L\alpha$ 为负，第二项失去意义。

## 6. 计算量对照

若 $m\gtrsim\kappa=L/\mu$ 且取 $\alpha=O(1/L)$，则 $\rho<1/2$，把函数值精度做到 $\epsilon$ 需要 $O((\kappa+N)\log\frac1\epsilon)$ 的计算量；全梯度法要 $O(N\kappa\log\frac1\epsilon)$，$N$ 很大时 SVRG 明显占优。它也不必存表，这是相对 SAG、SAGA 的第二个优势。

两个优势要分开记：内存上每步只多两个 $d$ 维向量，$N$ 再大也不受影响；计算量上省下的是因子 $\kappa$，$\kappa$ 很小而 $N$ 很大时收益最明显。

## 例题

!!! example "例 1.1（SVRG 在二次函数上方差消失）"
    设 $f_i(x)=\frac12(x-a_i)^2$，$a=(0,2,4)$，$N=3$。取检查点 $\tilde x=2$、当前点 $x_k=2.1$，求 SVRG 的方向 $v_k$ 与它的方差，并与 SGD 比较。

??? note "解答"
    此时 $f(x)=\frac16\sum_i(x-a_i)^2$，$\nabla f(x)=x-2$，故 $x^*=2$、$\nabla f(2.1)=0.1$。对任意样本 $s$，
    
    $$v_k=\nabla f_s(2.1)-\left(\nabla f_s(2)-\nabla f(2)\right)=(2.1-a_s)-(2-a_s)+0=0.1,$$
    
    它与 $s$ 无关，方差为零，且恰等于 $\nabla f(2.1)$。原因是二次函数的差分 $\nabla f_s(x)-\nabla f_s(y)$ 与 $s$ 无关，命题 4.1 的上界也因此可以取到 $0$。相比之下，SGD 的方向 $\nabla f_s(2.1)$ 在 $2.1,0.1,-1.9$ 之间跳动，方差很大。$\square$

!!! example "例 1.2（一个 epoch 的代价）"
    设 $N=10^{4}$、$m=100$。求一个 epoch 需要计算多少个小梯度，并与「每步都算全梯度」的做法比较：达到同样的 $m$ 步要多少个小梯度？

??? note "解答"
    按定义 2.1，每个 epoch 共需 $2m+N=200+10^{4}=10200$ 个小梯度。若每步都算全梯度，$100$ 步要 $mN=10^{6}$ 个小梯度，是前者的约 $98$ 倍。
    
    这个比值随 $m$ 增大而继续拉大，但 $m$ 不是越大越好：$m$ 太大时检查点离当前点太远，命题 4.1 中由 $\|y-x^*\|$ 控制的那一项随之变大，$\rho$ 反而可能不满足小于 $1$ 的要求。$\square$

## 习题

1. 设 $f_i(x)=\frac12(x-a_i)^2$，$N=4$，$a=(-1,0,2,3)$。取 $\tilde x=x^*$ 与任意 $x_k$，写出 SVRG 的方向 $v_k$，并证明它与样本无关。
2. 取 $N=10^6$、$\kappa=L/\mu=10^4$、$\epsilon=10^{-6}$（函数值精度），估算全梯度法与 SVRG 的梯度计算量，并把随机梯度法的 $O(1/\epsilon^2)$ 一并比较量级。

??? note "习题答案"
    **1.** $\nabla f(x)=\frac14\sum_i(x-a_i)=x-1$，故 $x^*=1$；此时 $\nabla f(\tilde x)=0$，$v_k=(x_k-a_s)-(1-a_s)+0=x_k-1$，与 $s$ 无关，方差为零。
    
    **2.** $\ln(1/\epsilon)\approx13.8$：全梯度法约 $N\kappa\ln\frac1\epsilon\approx1.4\times10^{11}$ 个小梯度，SVRG 约 $(\kappa+N)\ln\frac1\epsilon\approx1.4\times10^{7}$，相差四个数量级；随机梯度法的 $O(1/\epsilon^2)=10^{12}$ 比 SVRG 差五个数量级。

## 相关页面

- 概览：[方差缩减与前沿](variance-reduction.md)
- 分页：[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)、[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)
- 先修：[随机优化算法](sgd.md)、[随机梯度的收敛性](sgd-convergence.md)
- 记号：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[概率论基础](../probability/foundations.md)
- 后续：[对偶算法](dual-algorithms.md)、[梯度类方法与加速](gradient-accelerated.md)
- 同栏目：[最优化](index.md)、[鞅与停时](../probability/martingale.md)

# 点估计

样本只给出有限个数字，总体却是一个含未知参数的分布族——点估计（point estimation）就是在两者之间架一座桥，给出参数的单个数值猜测。这一页先讲两类找估计量的方法：把样本矩对上总体矩的矩估计，以及让已观测数据最可能出现的最大似然估计；再讲 EM、偏差与均方误差、Cramér–Rao 下界、充分性与最佳无偏、Bayes 估计这些评价与修正手段。

!!! tip "前置与后续"
    前置：统计量、无偏与相合的基本语言见[统计推断](../probability/statistical-inference.md)，随机变量、期望与条件期望见[概率论基础](../probability/foundations.md)。
    后续：充分统计量与 Cramér–Rao 下界的系统处理见[充分性与 Cramér–Rao 下界](sufficiency-crlb.md)，区间与检验见[区间估计](interval-estimation.md)、[假设检验](hypothesis-testing.md)。

## 1. 点估计与矩估计

知道参数 $\theta$ 就确定了整个总体，所以拿到样本后很自然会问：能否把 $\theta$ 压成一个数？点估计量的定义故意很宽，任何样本函数都算，这样才不会在开始阶段就排除好估计。

!!! abstract "定义 1.1（点估计量与估计值）"
    设 $X_1,\dots,X_n$ 是来自分布族 $\{f(x\mid\theta):\theta\in\Theta\}$ 的样本。样本的任一函数 $W(X_1,\dots,X_n)$ 称为 $\theta$ 的**点估计量**（point estimator），也就是一个统计量；它是随机变量，代入观测值后得到的数 $W(x_1,\dots,x_n)$ 称为**估计值**（estimate）。定义并不要求 $\mathbb E_\theta W=\theta$，也不要求 $W$ 的值域落在 $\Theta$ 内。

!!! abstract "定义 1.2（矩估计）"
    设参数 $\theta=(\theta_1,\dots,\theta_k)$，第 $j$ 阶总体矩为 $\mu_j'(\theta)=\mathbb E_\theta X^j$，样本矩为 $m_j=\frac1n\sum_{i=1}^n X_i^j$。方程组 $m_j=\mu_j'(\theta_1,\dots,\theta_k)$（$j=1,\dots,k$）的任一解 $\hat\theta$ 称为 $\theta$ 的**矩估计量**（method of moments estimator）。

矩估计的动机是大数律：$m_j$ 依概率收敛到 $\mu_j'(\theta)$，样本足够多时两者应当接近，于是把「接近」直接写成等式。它只用到各阶矩的表达式而不必写出密度，计算简单、通常相合，但可能不存在（如柯西分布没有一阶矩）、可能不唯一，也可能解出参数空间之外的值。

例如二项分布 $\mathrm{Binomial}(k,p)$ 两个参数都未知时，$\tilde k=\bar X^2\big/\big(\bar X-\frac1n\sum_i(X_i-\bar X)^2\big)$、$\tilde p=\bar X/\tilde k$；当样本均值小于样本方差时分母为负，$k,p$ 的估计都可能为负。矩估计更适合当候选或初值，其质量最终仍要按后文准则评价。

## 2. 极大似然估计：方程、边界与不变性

极大似然换一个提问方式：把已看到的观测当作固定事实，问参数取什么值时这份数据出现的概率最大。它把「合理」全部押在模型给出的概率上，所以比矩估计更依赖模型是否正确。

!!! abstract "定义 2.1（似然函数与最大似然估计）"
    设 $X_1,\dots,X_n$ 独立同分布，密度或质量函数为 $f(x\mid\theta)$，观测为 $x_1,\dots,x_n$。把联合密度看成 $\theta$ 的函数，

    $$L(\theta\mid x)=\prod_{i=1}^n f(x_i\mid\theta),\qquad \ell(\theta)=\log L(\theta\mid x),$$

    分别称为**似然函数**与**对数似然**。使 $L(\theta\mid x)$ 在参数空间 $\Theta$ 上取最大值的 $\hat\theta$ 称为**最大似然估计值**，$\hat\theta(X)$ 称为**最大似然估计量**（MLE）。最大值可在边界取得，参数空间必须把候选值包含在内。

!!! abstract "命题 2.1（内点极值的必要条件）"
    设 $\hat\theta$ 是 $\Theta$ 的内点，且似然在 $\hat\theta$ 附近对 $\theta$ 可微，则 $\hat\theta$ 满足似然方程

    $$\frac{\partial}{\partial\theta_i}L(\theta\mid x)=0,\qquad i=1,\dots,k.$$

    反过来，方程的解未必是最大值点：它可能是极小点或鞍点，也可能只是局部极大；还需比较边界与无穷远处的似然值。

??? note "证明"
    **要证**：内点最大值点 $\hat\theta$ 的每个一阶偏导数为零。

    **已知**：（1）存在 $\varepsilon>0$ 使 $(\hat\theta-\varepsilon,\hat\theta+\varepsilon)\subset\Theta$；（2）$L$ 在 $\hat\theta$ 附近可微；（3）对一切可行 $\theta$ 有 $L(\theta\mid x)\le L(\hat\theta\mid x)$。

    **第一步**（化为一元）：固定其余分量，令 $\varphi(h)=L(\hat\theta+h e_i\mid x)$，$|h|<\varepsilon$。则 $\varphi$ 在 $h=0$ 取最大值，且 $\varphi'(0)$ 就是第 $i$ 个偏导数。

    **第二步**（左右差商夹出零）：$h>0$ 时 $\frac{\varphi(h)-\varphi(0)}h\le0$，令 $h\downarrow0$ 得 $\varphi'(0)\le0$；$h<0$ 时差商 $\ge0$，令 $h\uparrow0$ 得 $\varphi'(0)\ge0$。

    **结论**：两端夹得 $\varphi'(0)=0$，对每个 $i$ 成立，故似然方程成立。$\square$

!!! abstract "定理 2.1（极大似然估计的不变性）"
    设 $\hat\theta$ 是 $\theta$ 的 MLE，$\tau=\tau(\theta)$ 为任意函数。定义诱导似然

    $$L^*(\eta\mid x)=\sup_{\theta:\tau(\theta)=\eta}L(\theta\mid x),\qquad \eta\in\tau(\Theta).$$

    则 $\eta$ 的 MLE 是 $\hat\eta=\tau(\hat\theta)$；等价地，$L^*(\eta\mid x)$ 在 $\eta=\tau(\hat\theta)$ 处取最大值。

??? note "证明"
    **要证**：对一切 $\eta\in\tau(\Theta)$ 有 $L^*(\eta\mid x)\le L^*(\tau(\hat\theta)\mid x)$。

    **已知**：（1）$\hat\theta$ 最大化 $L(\theta\mid x)$，即 $\sup_\theta L(\theta\mid x)=L(\hat\theta\mid x)$；（2）$L^*$ 的定义是先在 $\tau(\theta)=\eta$ 的纤维上取上确界。

    **第一步**（先对 $\eta$ 取上确界）：$\sup_\eta L^*(\eta\mid x)=\sup_\eta\sup_{\theta:\tau(\theta)=\eta}L(\theta\mid x)=\sup_\theta L(\theta\mid x)=L(\hat\theta\mid x)$，因为按 $\eta=\tau(\theta)$ 分组再取上确界等于对全体 $\theta$ 取上确界。

    **第二步**（在 $\eta=\tau(\hat\theta)$ 处取到）：$\theta=\hat\theta$ 属于集合 $\{\theta:\tau(\theta)=\tau(\hat\theta)\}$，故 $L^*(\tau(\hat\theta)\mid x)\ge L(\hat\theta\mid x)$；又 $L^*$ 是 $L$ 的上确界，故 $L^*(\tau(\hat\theta)\mid x)\le\sup_\theta L(\theta\mid x)=L(\hat\theta\mid x)$。

    **结论**：$L^*(\tau(\hat\theta)\mid x)$ 达到上确界，所以 $\tau(\hat\theta)$ 是 $\tau(\theta)$ 的 MLE。$\square$

正态总体 $\mathcal N(\mu,\sigma^2)$ 的 MLE 为 $\hat\mu=\bar X$、$\hat\sigma^2=\frac1n\sum_i(X_i-\bar X)^2$；伯努利总体的 MLE 为 $\hat p=\bar X$。均匀分布 $U(0,\theta)$ 的似然是 $L(\theta\mid x)=\theta^{-n}\mathbf 1\{\theta\ge\max_i x_i\}$，在边界 $\hat\theta=\max_i x_i$ 处取最大，似然方程在可行域内无根。这说明为什么命题 2.1 只给必要条件，以及为什么必须单独检查边界。

极大似然也有数值代价：当似然在最大值附近很平坦时，数据的微小变动可使 MLE 大幅移动。二项分布 $\mathrm{Binomial}(k,p)$ 中 $p$ 已知而 $k$ 未知时，观测 $(16,18,22,25,27)$ 给出 $\hat k=99$，把 $27$ 改为 $28$ 却给出 $\hat k=190$；此时须先分析似然形状，再做数值优化。

## 3. EM 算法：用完全数据替不完全数据

有些模型含看不见的潜变量：完全数据的对数似然是一串简单求和，但观测数据的似然要先把潜变量积分掉，对数里出现「积分再取对数」，求导会把参数耦合。EM 不硬啃这个 $\log\int$，而是固定当前参数猜一次潜变量分布，把期望当作已知做一次简单最大似然，再更新猜测。

!!! abstract "定义 3.1（EM 算法）"
    设观测数据为 $y$，缺失数据为 $x$，完全数据 $(y,x)$ 的联合密度（或质量函数）为 $f(y,x\mid\theta)$，观测数据的密度为 $g(y\mid\theta)=\int f(y,x\mid\theta)\,\mathrm dx$，并记 $k(x\mid\theta,y)=f(y,x\mid\theta)/g(y\mid\theta)$。令

    $$Q(\theta\mid\theta')=\mathbb E_{\theta'}\big[\log f(y,X\mid\theta)\mid y\big].$$

    从初值 $\theta^{(0)}$ 出发，反复执行 E 步（求 $Q$）与 M 步

    $$\theta^{(r+1)}=\arg\max_\theta Q(\theta\mid\theta^{(r)}),$$

    直到观测对数似然 $\log g(y\mid\theta)$ 的变化小于阈值。

!!! abstract "定理 3.1（EM 序列单调不减）"
    由定义 3.1 产生的序列 $\{\theta^{(r)}\}$ 满足

    $$\log g(y\mid\theta^{(r+1)})\ge \log g(y\mid\theta^{(r)}),\qquad r=0,1,2,\dots.$$

    等号成立当且仅当上一轮 $Q$ 的增量与缺失数据条件分布的 KL 项同时为零。

??? note "证明"
    **要证**：观测对数似然每步不下降。

    **已知**：（1）$\theta^{(r+1)}$ 最大化 $Q(\theta\mid\theta^{(r)})$；（2）$g(y\mid\theta)=\int f(y,x\mid\theta)\,\mathrm dx$ 且 $k(x\mid\theta,y)=f/g$；（3）记 $\ell(\theta)=\log g(y\mid\theta)$、$H(\theta\mid\theta')=\mathbb E_{\theta'}\big[\log k(X\mid\theta,y)\mid y\big]$。

    **第一步**（分解恒等式）：由 $\log g=\log f-\log k$ 在 $\theta'$、$y$ 下取期望，得

    $$\ell(\theta)=Q(\theta\mid\theta')-H(\theta\mid\theta').$$

    **第二步**（两项分别同号）：利用 $\theta^{(r+1)}$ 的最大性，$Q(\theta^{(r+1)}\mid\theta^{(r)})\ge Q(\theta^{(r)}\mid\theta^{(r)})$；另一方面

    $$H(\theta^{(r)}\mid\theta^{(r)})-H(\theta^{(r+1)}\mid\theta^{(r)})=\mathbb E_{\theta^{(r)}}\Big[\log\frac{k(X\mid\theta^{(r)},y)}{k(X\mid\theta^{(r+1)},y)}\Big]\ge0,$$

    这是两密度之间的 Gibbs（KL）不等式。

    **结论**：两式相减得 $\ell(\theta^{(r+1)})-\ell(\theta^{(r)})\ge0$；等号要求两处增量都为零。$\square$

!!! abstract "定理 3.2（EM 的极限点）"
    若 $Q(\theta\mid\theta')$ 关于 $\theta$ 与 $\theta'$ 连续，则 EM 序列的每个极限点都是观测似然 $L(\theta\mid y)=g(y\mid\theta)$ 的稳定点（局部极大或鞍点），且 $L(\theta^{(r)}\mid y)$ 单调收敛到该稳定点处的似然值。

EM 的极限点依赖初值，可能停在局部极大甚至鞍点；单调性本身也不给出收敛速度。在指数族中 $Q$ 对缺失数据是线性的，E 步只需计算条件充分统计量的期望，这是 EM 在混合模型与缺失数据问题中好用的原因。

## 4. 评价估计量：MSE、无偏与下界

找到估计量还不够，还要比较谁更接近真值。均方误差把「离得远」按平方计分，并恰好能拆成方差与偏差两块；无偏性把偏差压成零，再把问题化为方差比较。

!!! abstract "定义 4.1（均方误差与偏差）"
    对参数 $\theta$ 的估计量 $W=W(X_1,\dots,X_n)$，$\operatorname{MSE}_\theta(W)=\mathbb E_\theta(W-\theta)^2$ 称为**均方误差**，$\operatorname{bias}_\theta(W)=\mathbb E_\theta W-\theta$ 称为**偏差**（bias）；若对一切 $\theta$ 有 $\operatorname{bias}_\theta(W)=0$，则称 $W$ **无偏**（unbiased）。

!!! abstract "定理 4.1（MSE 分解）"
    若 $\mathbb E_\theta W^2<\infty$，则 $\operatorname{MSE}_\theta(W)=\operatorname{Var}_\theta(W)+(\operatorname{bias}_\theta W)^2$。

??? note "证明"
    **要证**：$\mathbb E_\theta(W-\theta)^2=\operatorname{Var}_\theta W+(\mathbb E_\theta W-\theta)^2$。

    **已知**：（1）$W$ 的二阶矩有限，方差与偏差均有定义；（2）$\operatorname{Var}_\theta W=\mathbb E_\theta(W-\mathbb E_\theta W)^2$。

    **第一步**（中心化）：记 $m=\mathbb E_\theta W$，则 $W-\theta=(W-m)+(m-\theta)$，平方取期望得

    $$\mathbb E_\theta(W-\theta)^2=\mathbb E_\theta(W-m)^2+2(m-\theta)\mathbb E_\theta(W-m)+(m-\theta)^2.$$

    **第二步**（中间项消失）：$\mathbb E_\theta(W-m)=0$，故交叉项为零；第一项是方差，第三项是偏差平方。

    **结论**：$\operatorname{MSE}_\theta W=\operatorname{Var}_\theta W+\operatorname{bias}_\theta(W)^2$。$\square$

正态总体中 $S^2$ 无偏而 $\hat\sigma^2=\frac{n-1}{n}S^2$ 有偏：$\operatorname{MSE}_\theta(\hat\sigma^2)=\frac{2n-1}{n^2}\sigma^4<\frac{2}{n-1}\sigma^4=\operatorname{MSE}_\theta(S^2)$。反之，在 $U(0,\theta)$ 中 MLE $m=\max_iX_i$ 的 MSE 是 $\frac{2}{(n+1)(n+2)}\theta^2$，缩放无偏估计 $\frac{n+1}{n}m$ 的是 $\frac{1}{n(n+2)}\theta^2$，当 $n\ge2$ 时后者更小。无偏与 MSE 最小不必同时成立。

!!! abstract "定义 4.2（最佳无偏估计量 / UMVUE）"
    若 $W^*$ 对所有 $\theta$ 满足 $\mathbb E_\theta W^*=\tau(\theta)$，且对任一满足 $\mathbb E_\theta W=\tau(\theta)$ 的估计量 $W$ 都有

    $$\operatorname{Var}_\theta W^*\le \operatorname{Var}_\theta W\quad\text{对所有 }\theta,$$

    则称 $W^*$ 为 $\tau(\theta)$ 的**最佳无偏估计量**（best unbiased estimator），也称一致最小方差无偏估计量（UMVUE）。

!!! abstract "定理 4.2（Cramér–Rao 不等式）"
    设 $X=(X_1,\dots,X_n)$ 有联合密度（或质量函数）$f(x\mid\theta)$，$W(X)$ 是 $\tau(\theta)$ 的无偏估计量且方差有限。若求导与积分可交换，即

    $$\frac{\mathrm d}{\mathrm d\theta}\mathbb E_\theta W(X)=\int \frac{\partial}{\partial\theta}\big[W(x)f(x\mid\theta)\big]\,\mathrm dx,$$

    则

    $$\operatorname{Var}_\theta W(X)\ge \frac{\big(\tau'(\theta)\big)^2}{\mathbb E_\theta\Big[\big(\frac{\partial}{\partial\theta}\log f(X\mid\theta)\big)^2\Big]}.$$

    分母记为 $I(\theta)$，即样本的 Fisher 信息量；若 $X_i$ 独立同分布，则 $I(\theta)=nI_1(\theta)$，其中 $I_1(\theta)=\mathbb E_\theta[(\partial_\theta\log f(X_1\mid\theta))^2]$。

??? note "证明"
    **要证**：$\operatorname{Var}_\theta W(X)\ge(\tau'(\theta))^2/I(\theta)$。

    **已知**：（1）$\mathbb E_\theta W=\tau(\theta)$，且方差有限；（2）积分号下可求导，因而 $\frac{\mathrm d}{\mathrm d\theta}\mathbb E_\theta W=\mathbb E_\theta[W(X)U_\theta(X)]$，其中 $U_\theta(X)=\partial_\theta\log f(X\mid\theta)$；（3）$\mathbb E_\theta U_\theta=0$（取 $W\equiv1$ 用同一交换条件）；（4）Cauchy–Schwarz 不等式。

    **第一步**（协方差）：$\operatorname{Cov}_\theta(W,U_\theta)=\mathbb E_\theta[WU_\theta]-\mathbb E_\theta W\mathbb E_\theta U_\theta=\tau'(\theta)$。

    **第二步**（得分函数的方差）：因为 $\mathbb E_\theta U_\theta=0$，$\operatorname{Var}_\theta U_\theta=\mathbb E_\theta U_\theta^2=I(\theta)$。

    **第三步**（Cauchy–Schwarz）：$[\operatorname{Cov}_\theta(W,U_\theta)]^2\le\operatorname{Var}_\theta W\operatorname{Var}_\theta U_\theta$，即 $(\tau'(\theta))^2\le\operatorname{Var}_\theta W\cdot I(\theta)$。

    **结论**：整理即得所证不等式；等号条件将于下文说明。$\square$

Cauchy–Schwarz 等号条件给出：无偏的 $W$ 达到下界，当且仅当存在函数 $a(\theta)$ 使

$$a(\theta)\big(W(x)-\tau(\theta)\big)=\frac{\partial}{\partial\theta}\log L(\theta\mid x),\qquad \forall x.$$

这一判据在指数族中常直接定位到最佳无偏估计量。下界也有失效的时候：若支撑集随 $\theta$ 变化（如 $U(0,\theta)$），求导与积分不能交换，下界不成立；即使成立，下界也可能严格小于任何无偏估计的方差，此时不能据此断言不存在 UMVUE。

大样本下，在正则条件下 MLE 相合且

$$\sqrt n\,(\hat\theta-\theta)\xrightarrow{\ d\ }\mathcal N\!\big(0,I_1(\theta)^{-1}\big),$$

渐近方差恰好是单样本 Fisher 信息的倒数；这使 MLE 在渐近意义下达到 Cramér–Rao 下界，详见[大样本理论](asymptotic-theory.md)。

## 5. 充分性与最佳无偏估计

Cramér–Rao 下界要求正则条件且常不可达，所以还需要另一条路：先用充分性把估计量压缩到充分统计量上，再用完备性锁定唯一的最优者。充分性的定义与因子分解定理见[充分性与 Cramér–Rao 下界](sufficiency-crlb.md)；简言之，给定充分统计量 $T$ 后样本的条件分布不含 $\theta$。

!!! abstract "定义 5.1（完备性）"
    设统计量 $T$ 的分布族为 $\{f_T(t\mid\theta):\theta\in\Theta\}$。若对任意函数 $g$ 有

    $$\mathbb E_\theta g(T)=0\quad\text{对所有 }\theta\in\Theta,$$

    蕴含 $\mathbb P_\theta(g(T)=0)=1$ 对所有 $\theta$ 成立，则称该分布族（或统计量 $T$）**完备**（complete）。

!!! abstract "定理 5.1（Rao–Blackwell）"
    设 $W$ 是 $\tau(\theta)$ 的无偏估计量，$T$ 是 $\theta$ 的充分统计量，令 $\phi(T)=\mathbb E[W\mid T]$。则 $\mathbb E_\theta\phi(T)=\tau(\theta)$，且

    $$\operatorname{Var}_\theta\phi(T)\le\operatorname{Var}_\theta W\quad\text{对所有 }\theta.$$

    因此只用充分统计量的函数就足以找最佳无偏估计。

??? note "证明"
    **要证**：$\phi(T)$ 仍无偏，且方差不超过 $W$。

    **已知**：（1）$\mathbb E_\theta W=\tau(\theta)$ 对所有 $\theta$；（2）$T$ 充分，故给定 $T$ 后 $W$ 的条件分布不含 $\theta$，$\phi(T)$ 是统计量；（3）全期望与全方差公式。

    **第一步**（无偏性）：$\mathbb E_\theta\phi(T)=\mathbb E_\theta[\mathbb E(W\mid T)]=\mathbb E_\theta W=\tau(\theta)$。

    **第二步**（方差下降）：$\operatorname{Var}_\theta W=\operatorname{Var}_\theta[\mathbb E(W\mid T)]+\mathbb E_\theta[\operatorname{Var}(W\mid T)]=\operatorname{Var}_\theta\phi(T)+\mathbb E_\theta[\operatorname{Var}(W\mid T)]\ge\operatorname{Var}_\theta\phi(T)$。

    **结论**：$\phi(T)$ 一致不劣于 $W$；等号成立当且仅当 $W=\phi(T)$ 几乎处处。$\square$

!!! abstract "定理 5.2（Lehmann–Scheffé）"
    设 $T$ 是参数 $\theta$ 的完全充分统计量，$\phi(T)$ 是只依赖 $T$ 的估计量。则 $\phi(T)$ 是其期望值 $\tau(\theta)=\mathbb E_\theta\phi(T)$ 的唯一最佳无偏估计量。

??? note "证明"
    **要证**：对任意满足 $\mathbb E_\theta W=\tau(\theta)$ 的 $W$，有 $\operatorname{Var}_\theta\phi(T)\le\operatorname{Var}_\theta W$，且达到最优的估计量唯一。

    **已知**：（1）$T$ 完全且充分；（2）$\phi(T)$ 只依赖 $T$，$\mathbb E_\theta\phi(T)=\tau(\theta)$；（3）$W$ 是任一 $\tau(\theta)$ 的无偏估计量。

    **第一步**（用充分性压到 $T$ 上）：由 Rao–Blackwell 定理，$\phi'(T)=\mathbb E(W\mid T)$ 无偏且 $\operatorname{Var}_\theta\phi'(T)\le\operatorname{Var}_\theta W$。

    **第二步**（用完备性对齐）：$\mathbb E_\theta[\phi(T)-\phi'(T)]=\tau(\theta)-\tau(\theta)=0$ 对所有 $\theta$ 成立，故由 $T$ 的完备性得 $\phi(T)=\phi'(T)$ 几乎处处；于是 $\operatorname{Var}_\theta\phi(T)\le\operatorname{Var}_\theta W$。

    **结论**：$\phi(T)$ 是最佳无偏估计量。若 $W'$ 也是最佳无偏，则方差分解的等号条件给出 $W'=\mathbb E(W'\mid T)$ 几乎处处，再用完备性比较 $\mathbb E_\theta[\phi(T)-\mathbb E(W'\mid T)]=0$，得 $W'=\phi(T)$，故唯一。$\square$

最佳无偏的另一个判别法是：$W$ 为 $\tau(\theta)$ 的最佳无偏估计量，当且仅当它与所有满足 $\mathbb E_\theta U=0$ 的「零无偏估计量」$U$ 不相关（对所有 $\theta$）。例如 $X_i\sim U(0,\theta)$ 时 $Y=\max_iX_i$ 是完备充分统计量，$\frac{n+1}{n}Y$ 为 UMVUE，其方差 $\frac{\theta^2}{n(n+2)}$ 小于形式上的 Cramér–Rao 下界 $\frac{\theta^2}{n}$；正因为支撑集依赖 $\theta$，该下界的前提不成立。另外，最佳无偏估计量若存在必唯一：两个最优者的平均仍最优，而 Cauchy–Schwarz 的等号条件强迫二者相同。

## 6. Bayes 估计与损失

Bayes 学派把 $\theta$ 看成有先验分布的随机变量：看到数据后用 Bayes 法则把先验修正为后验。评价标准也从频率风险换成 Bayes 风险，而最优估计恰是逐点最小化后验期望损失。

!!! abstract "定义 6.1（先验、后验与共轭族）"
    设样本密度为 $f(x\mid\theta)$，参数 $\theta$ 的先验分布为 $\pi(\theta)$，边缘密度为 $m(x)=\int f(x\mid\theta)\pi(\theta)\,\mathrm d\theta$。后验分布为

    $$\pi(\theta\mid x)=\frac{f(x\mid\theta)\pi(\theta)}{m(x)}.$$

    若分布族 $\Pi$ 满足：对分布族 $\{f(x\mid\theta)\}$ 中任一元、$\Pi$ 中任一先验与任一观测 $x$，后验仍在 $\Pi$ 中，则称 $\Pi$ 为**共轭族**（conjugate family）。

!!! abstract "定义 6.2（风险函数与 Bayes 估计）"
    给定损失函数 $L(\theta,a)$，估计量 $\delta=\delta(X)$ 的风险函数为 $R(\theta,\delta)=\mathbb E_\theta L(\theta,\delta(X))$；关于先验 $\pi$ 的 Bayes 风险是 $\int R(\theta,\delta)\pi(\theta)\,\mathrm d\theta$。使 Bayes 风险最小的 $\delta^\pi$ 称为 **Bayes 法则**，也称为 $\theta$ 的 Bayes 估计。交换积分次序可见，等价地可在每个 $x$ 处最小化后验期望损失 $\int L(\theta,\delta(x))\pi(\theta\mid x)\,\mathrm d\theta$。

!!! abstract "命题 6.1（平方损失下的 Bayes 估计）"
    对平方误差损失 $L(\theta,a)=(\theta-a)^2$，若后验二阶矩有限，则对每个观测 $x$，后验期望损失 $\mathbb E[(\theta-a)^2\mid x]$ 在 $a=\mathbb E(\theta\mid x)$ 处取最小值。因此平方损失下的 Bayes 估计是后验均值。

??? note "推导"
    **要证**：$a\mapsto\mathbb E[(\theta-a)^2\mid x]$ 的最小值点是 $a=\mathbb E(\theta\mid x)$。

    **已知**：（1）给定 $x$ 后 $\theta$ 的后验分布为 $\pi(\theta\mid x)$；（2）$\mathbb E(\theta^2\mid x)<\infty$，故后验均值与方差存在；（3）平方展开恒等式。

    **第一步**（配方）：记 $m=\mathbb E(\theta\mid x)$，则

    $$\mathbb E[(\theta-a)^2\mid x]=\mathbb E[(\theta-m)^2\mid x]+(m-a)^2.$$

    **第二步**（比较）：第一项与 $a$ 无关且非负，第二项非负且仅在 $a=m$ 时为零。

    **结论**：$a=m$ 唯一最小化后验期望损失。$\square$

共轭先验把计算留在同一分布族内。伯努利样本 $y=\sum_i x_i$ 配 Beta 先验 $\mathrm{Beta}(\alpha,\beta)$ 时，后验为 $\mathrm{Beta}(y+\alpha,n-y+\beta)$，平方损失下有

$$\hat p_B=\frac{y+\alpha}{\alpha+\beta+n}=\frac{n}{\alpha+\beta+n}\bar x+\frac{\alpha+\beta}{\alpha+\beta+n}\cdot\frac{\alpha}{\alpha+\beta}.$$

正态均值配共轭先验 $\theta\sim\mathcal N(\mu,\tau^2)$ 时，后验均值也是样本均值与先验均值的加权平均；即使样本很大，先验权重也不会精确为零。不过绝对误差损失下的 Bayes 估计改为后验中位数，不再是后验均值。另需注意：当模型满足 $\mathbb E_\theta X=\theta$ 时，后验均值除退化的平凡情形外不是无偏估计量。

## 例题

!!! example "例 1.1（几何分布：两种方法重合）"
    每次试验成功的概率为 $p$，独立重复直到首次成功，记录首次成功前的失败次数。五次观测为 $3,1,0,2,4$。求 $p$ 的矩估计与最大似然估计。

??? note "解答"
    记 $X$ 为失败次数，则 $\mathbb P(X=k)=(1-p)^kp$（$k=0,1,2,\dots$），$\mathbb E X=\frac{1-p}{p}$。

    **矩估计**：令 $\frac{1-p}{p}=\bar x=\frac{3+1+0+2+4}{5}=2$，得 $\hat p=\frac13$。

    **MLE**：$\ell(p)=5\log p+10\log(1-p)$，$\ell'(p)=\frac5p-\frac{10}{1-p}=0$ 给出 $p=\frac13$。

    两者重合并非巧合：$\mathbb E X$ 是 $p$ 的一一函数，而似然只通过 $Y=\sum_iX_i=10$ 依赖数据；同一个一维方程被两种方法解出。$\square$

!!! example "例 2.1（均匀分布：不可行矩估计与边界 MLE）"
    $n=4$ 的观测为 $0.2,0.7,0.5,0.9$，来自 $U(0,\theta)$。分别求矩估计、MLE 与无偏修正 $\frac{n+1}{n}m$；若观测换成 $0.1,0.2,0.3,0.95$，结论有何变化？

??? note "解答"
    记 $m=\max_i x_i$。第一组 $\bar x=0.575$、$m=0.9$：矩估计 $2\bar x=1.15$，MLE 为 $m=0.9$，无偏修正为 $\frac54(0.9)=1.125$。

    第二组 $\bar x=0.3875$、$m=0.95$：矩估计 $2\bar x=0.775<m=0.95$，这个值连全部观测都覆盖不了，$U(0,0.775)$ 根本生不出 $0.95$，因而是**不可行**的；MLE 仍为 $0.95$。可见边界解用上了「$\theta\ge m$」这条硬约束，而矩估计只用均值信息，可能落到参数空间之外。$\square$

!!! example "例 4.1（Poisson 的 Cramér–Rao 下界）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $\mathrm{Poisson}(\lambda)$。验证 $\bar X$ 达到 $\lambda$ 的 Cramér–Rao 下界，从而说明它是最佳无偏估计量。

??? note "解答"
    $f(x\mid\lambda)=\mathrm e^{-\lambda}\lambda^x/x!$，所以 $\log f=-\lambda+x\log\lambda-\log x!$，$\partial_\lambda\log f=-1+x/\lambda$，$\partial_\lambda^2\log f=-x/\lambda^2$。

    由 $\mathbb E_\lambda X=\lambda$，用信息等式 $\mathbb E[(\partial_\lambda\log f)^2]=-\mathbb E[\partial_\lambda^2\log f]$ 得 $I_1(\lambda)=\lambda/\lambda^2=1/\lambda$，故 $n$ 个样本的信息量为 $n/\lambda$。

    对 $\tau(\lambda)=\lambda$ 有 $\tau'(\lambda)=1$，Cramér–Rao 下界为 $\frac{1}{n/\lambda}=\frac{\lambda}{n}$。而 $\operatorname{Var}_\lambda\bar X=\frac{\lambda}{n}$，恰好达到下界；$\bar X$ 无偏且方差一致最小，所以是 $\lambda$ 的 UMVUE。$\square$

## 习题

1. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathrm{Exp}(\lambda)$，密度 $\lambda\mathrm e^{-\lambda x}$（$x>0$）。求 $\lambda$ 的矩估计与 MLE，并求 $\lambda^2$ 的 MLE。
2. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal N(\mu,\sigma^2)$，$n=5$、$\sum_i x_i=10$、$\sum_i x_i^2=40$。求 $\hat\mu$、$\hat\sigma^2$ 与 $\mu^2$ 的 MLE。
3. 两个估计量估 $\theta$：$\hat\theta_1$ 无偏且 $\operatorname{Var}\hat\theta_1=\theta^2/n$；$\hat\theta_2$ 有偏，偏差 $\theta/n$，方差 $\theta^2/n^2$。哪个的 MSE 更小？

??? note "习题答案"
    **1.** $\mathbb E X=1/\lambda$，故矩估计为 $1/\bar X$；$\ell(\lambda)=n\log\lambda-\lambda\sum_i x_i$，得分 $n/\lambda-\sum_i x_i=0$ 得 $\hat\lambda=n/\sum_i x_i=1/\bar X$；由不变性，$\lambda^2$ 的 MLE 为 $1/\bar X^2$。

    **2.** $\bar x=2$，$\hat\mu=2$；$\hat\sigma^2=\frac1n\sum_ix_i^2-\bar x^2=\frac{40}{5}-4=4$；由不变性，$\mu^2$ 的 MLE 为 $\hat\mu^2=4$。

    **3.** $\operatorname{MSE}(\hat\theta_1)=\theta^2/n$，$\operatorname{MSE}(\hat\theta_2)=\theta^2/n^2+(\theta/n)^2=2\theta^2/n^2$。当 $n>2$ 时有偏的 $\hat\theta_2$ 更小，$n=2$ 时相等，$n=1$ 时无偏的 $\hat\theta_1$ 更小。

## 相关页面

- 先修：[概率论基础](../probability/foundations.md)（期望、方差与条件期望）、[统计推断](../probability/statistical-inference.md)（统计量、无偏与相合）。
- 后续：[充分性与 Cramér–Rao 下界](sufficiency-crlb.md)（充分统计量、Fisher 信息与 UMVUE 的完整判据）、[区间估计](interval-estimation.md)、[大样本理论](asymptotic-theory.md)（MLE 的相合性与渐近正态）。
- 工具：[非线性方程求根](../numerical-analysis/nonlinear-equations.md)（似然方程无闭式解时找驻点）、[最小二乘问题](../numerical-linear-algebra/least-squares.md)（高斯误差下最小二乘即正态均值的 MLE）、[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)（矩估计相合性的大数律依据）。
- 延伸：[密度估计与 EM 算法](../../ml/density-estimation.md)（EM 在混合模型上的完整展开）。

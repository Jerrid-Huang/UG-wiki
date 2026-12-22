# 点估计

样本只给出有限个数字，总体却是含未知参数的分布族；点估计（point estimation）用样本的函数给参数一个数值猜测。本页先讲矩估计与极大似然估计（含 EM），再讲偏差、均方误差、Cramér–Rao 下界、充分性与最佳无偏、Bayes 估计。

!!! tip "前置与后续"
    前置：[统计推断](statistical-inference.md)（统计量、无偏与相合）、[概率论基础](../probability/foundations.md)（期望与条件期望）、[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)（充分性与完备性）。
    后续：[区间估计](interval-estimation.md)、[假设检验](hypothesis-testing.md)、[大样本理论](asymptotic-theory.md)。

## 1. 点估计与矩估计

知道 $\theta$ 就确定了整个总体，样本到手后最直接的问题是：能否把 $\theta$ 压成一个数？点估计量允许任何样本函数。

!!! abstract "定义 1.1（点估计量与估计值）"
    设 $X_1,\dots,X_n$ 来自分布族 $\{f(x\mid\theta):\theta\in\Theta\}$。任一函数 $W(X_1,\dots,X_n)$ 称为 $\theta$ 的**点估计量**（point estimator）；代入观测值后的数称为**估计值**（estimate）。定义不要求 $\mathbb E_\theta W=\theta$，也不要求 $W$ 的值域落在 $\Theta$ 内。

!!! abstract "定义 1.2（矩估计）"
    设 $\theta=(\theta_1,\dots,\theta_k)$，总体矩 $\mu_j'(\theta)=\mathbb E_\theta X^j$，样本矩 $m_j=\frac1n\sum_{i=1}^n X_i^j$。方程组 $m_j=\mu_j'(\theta)$（$j=1,\dots,k$）的任一解 $\hat\theta$ 称为 $\theta$ 的**矩估计量**（method of moments estimator）。

!!! abstract "命题 1.1（样本矩的相合性）"
    设 $X_1,\dots,X_n$ 独立同分布且 $\mathbb E_\theta|X|^{2j}<\infty$，则 $m_j\xrightarrow{P}\mu_j'(\theta)$。

??? note "证明"
    **要证**：对每个 $\varepsilon>0$，$P_\theta(|m_j-\mu_j'(\theta)|\ge\varepsilon)\to0$。

    **已知**：$\mathbb E_\theta m_j=\mu_j'(\theta)$，$\operatorname{Var}_\theta(m_j)\le\mathbb E_\theta|X|^{2j}/n$；Chebyshev 不等式。

    **第一步**：$P_\theta(|m_j-\mu_j'(\theta)|\ge\varepsilon)\le\operatorname{Var}_\theta(m_j)/\varepsilon^2\le\mathbb E_\theta|X|^{2j}/(n\varepsilon^2)$。

    **结论**：右端趋于 $0$，故 $m_j\xrightarrow{P}\mu_j'(\theta)$。$\square$

矩估计把「样本矩接近总体矩」直接写成等式：样本足够多时二者接近。它只用各阶矩的表达式而无需密度，计算简单、通常相合；但可能不存在（如柯西分布没有一阶矩）、不唯一，或解出参数空间之外。

例如二项分布 $\mathrm{Binomial}(k,p)$ 两参数未知时，$\tilde k=\bar X^2\big/\big(\bar X-\frac1n\sum_i(X_i-\bar X)^2\big)$、$\tilde p=\bar X/\tilde k$；当样本均值小于样本方差时分母为负，两个估计都可能为负。矩估计更适合当候选或初值。

## 2. 极大似然估计：方程、边界与不变性

极大似然换一个提问方式：把观测当作固定事实，问参数取什么值时这份数据出现的概率最大。它把「合理」全部押在模型上，因而比矩估计更依赖模型是否正确。

!!! abstract "定义 2.1（似然函数与极大似然估计）"
    设 $X_1,\dots,X_n$ 独立同分布，密度或质量函数为 $f(x\mid\theta)$，观测为 $x_1,\dots,x_n$。把联合密度看成 $\theta$ 的函数，

    $$L(\theta\mid x)=\prod_{i=1}^n f(x_i\mid\theta),\qquad \ell(\theta)=\log L(\theta\mid x),$$

    分别称为**似然函数**与**对数似然**。使 $L$ 在 $\Theta$ 上取最大值的 $\hat\theta$ 称为**极大似然估计值**，$\hat\theta(X)$ 称为**极大似然估计量**（MLE）。

!!! abstract "命题 2.1（内点极值的必要条件）"
    设 $\hat\theta$ 是 $\Theta$ 的内点且似然在它附近可微，则 $\hat\theta$ 满足似然方程

    $$\frac{\partial}{\partial\theta_i}L(\theta\mid x)=0,\qquad i=1,\dots,k.$$

??? note "证明"
    **要证**：内点最大值点 $\hat\theta$ 的每个一阶偏导数为零。

    **已知**：$\hat\theta$ 是内点，$L$ 在它附近可微，且在此取最大值。

    **第一步**：固定其余分量，令 $\varphi(h)=L(\hat\theta+h e_i\mid x)$；$\varphi$ 在 $0$ 取最大，$\varphi'(0)$ 是第 $i$ 个偏导数。

    **结论**：$h>0$ 时差商 $\le0$ 得 $\varphi'(0)\le0$，$h<0$ 时差商 $\ge0$ 得 $\varphi'(0)\ge0$，故 $\varphi'(0)=0$ 对每个 $i$ 成立。$\square$

方程的解未必是最大值点：它可能是极小点或鞍点，也可能只是局部极大；还须比较边界与无穷远处。

正态总体 $\mathcal N(\mu,\sigma^2)$ 的 MLE 为 $\hat\mu=\bar X$、$\hat\sigma^2=\frac1n\sum_i(X_i-\bar X)^2$；伯努利总体为 $\hat p=\bar X$。均匀分布 $U(0,\theta)$ 的似然 $L(\theta\mid x)=\theta^{-n}\mathbf 1\{\theta\ge\max_i x_i\}$ 在边界 $\hat\theta=\max_i x_i$ 取最大，似然方程无根，故命题 2.1 只是必要条件，边界必须单独检查。

!!! abstract "定理 2.1（极大似然估计的不变性）"
    设 $\hat\theta$ 是 $\theta$ 的 MLE，$\tau=\tau(\theta)$。定义诱导似然

    $$L^*(\eta\mid x)=\sup_{\theta:\tau(\theta)=\eta}L(\theta\mid x),\qquad \eta\in\tau(\Theta).$$

    则 $\eta$ 的 MLE 是 $\hat\eta=\tau(\hat\theta)$。

??? note "证明"
    **要证**：对一切 $\eta\in\tau(\Theta)$ 有 $L^*(\eta\mid x)\le L^*(\tau(\hat\theta)\mid x)$。

    **已知**：$\hat\theta$ 最大化 $L$；$L^*(\eta\mid x)=\sup_{\tau(\theta)=\eta}L(\theta\mid x)$。

    **第一步**：$\sup_\eta L^*(\eta\mid x)=\sup_\eta\sup_{\tau(\theta)=\eta}L(\theta\mid x)=\sup_\theta L(\theta\mid x)=L(\hat\theta\mid x)$。

    **第二步**：$\tau(\hat\theta)$ 的纤维含 $\hat\theta$，故 $L^*(\tau(\hat\theta)\mid x)\ge L(\hat\theta\mid x)$；由第一步它也 $\le L(\hat\theta\mid x)$，故取等。

    **结论**：$\tau(\hat\theta)$ 是 $\tau(\theta)$ 的 MLE。$\square$

极大似然有数值代价：似然在最大值附近平坦时，数据的微小变动可使 MLE 大幅移动。二项分布 $\mathrm{Binomial}(k,p)$ 中 $p$ 已知而 $k$ 未知时，观测 $(16,18,22,25,27)$ 给出 $\hat k=99$，把 $27$ 改为 $28$ 却给出 $\hat k=190$。

## 3. EM 算法：用完全数据替不完全数据

有些模型含潜变量：完全数据的对数似然是简单求和，观测数据的似然却要先对潜变量积分，出现「积分再取对数」。EM 不硬啃这个 $\log\int$，而是固定当前参数猜一次潜变量分布，把期望当作已知做一次极大似然，再更新猜测。

!!! abstract "定义 3.1（EM 算法）"
    设观测数据为 $y$、缺失数据为 $x$，完全数据密度 $f(y,x\mid\theta)$，观测密度 $g(y\mid\theta)=\int f(y,x\mid\theta)\,\mathrm dx$，$k(x\mid\theta,y)=f(y,x\mid\theta)/g(y\mid\theta)$，并记 $k_\theta=k(\cdot\mid\theta,y)$。令

    $$Q(\theta\mid\theta')=\mathbb E_{\theta'}\big[\log f(y,X\mid\theta)\mid y\big].$$

    从 $\theta^{(0)}$ 出发，反复执行 E 步（求 $Q$）与 M 步

    $$\theta^{(r+1)}=\arg\max_\theta Q(\theta\mid\theta^{(r)}),$$

    直到 $\log g(y\mid\theta)$ 的变化小于阈值。

!!! abstract "定理 3.1（EM 序列单调不减）"
    由定义 3.1 产生的序列 $\{\theta^{(r)}\}$ 满足

    $$\log g(y\mid\theta^{(r+1)})\ge\log g(y\mid\theta^{(r)}),\qquad r=0,1,2,\dots.$$

    等号成立当且仅当上一轮的 $Q$ 增量与 KL 项都为零。

??? note "证明"
    **要证**：观测对数似然每步不下降。

    **已知**：$\theta^{(r+1)}$ 最大化 $Q(\cdot\mid\theta^{(r)})$；$\ell=Q-H$，其中 $\ell=\log g(y\mid\theta)$、$H(\theta\mid\theta')=\mathbb E_{\theta'}[\log k(X\mid\theta,y)\mid y]$。

    **第一步**：$Q(\theta^{(r+1)}\mid\theta^{(r)})\ge Q(\theta^{(r)}\mid\theta^{(r)})$。

    **第二步**：$H(\theta^{(r)}\mid\theta^{(r)})-H(\theta^{(r+1)}\mid\theta^{(r)})=\operatorname{KL}(k_{\theta^{(r)}}\Vert k_{\theta^{(r+1)}})\ge0$（Gibbs 不等式）。

    **结论**：两式合并得 $\ell(\theta^{(r+1)})-\ell(\theta^{(r)})\ge0$；等号要求两项都为零。$\square$

!!! abstract "定理 3.2（EM 的极限点）"
    设 $Q$ 关于 $\theta,\theta'$ 连续、关于 $\theta$ 可微，$\ell$ 可微且有上界，$\theta\mapsto k_\theta$ 可微，EM 序列有界（或 $\Theta$ 紧）。则 $\ell(\theta^{(r)})$ 单调收敛，且每个内点极限点 $\theta^*$ 都是 $\ell$ 的驻点，极限值等于 $\ell(\theta^*)$。

??? note "证明"
    **要证**：$\ell(\theta^{(r)})\to\ell(\theta^*)$，且内点极限点 $\theta^*$ 是 $\ell$ 的驻点。

    **已知**：定理 3.1；$\ell(\theta)=Q(\theta\mid\theta')+h(\theta')+\operatorname{KL}(k_{\theta'}\Vert k_\theta)$，$h(\theta')=\ell(\theta')-Q(\theta'\mid\theta')$；$Q,\ell$ 连续。

    **第一步**：$\ell(\theta^{(r)})$ 单调不减且上方有界，趋于 $L$。

    **第二步**：取子列 $\theta^{(r_k)}\to\theta^*$、$\theta^{(r_k+1)}\to\theta^{**}$。在恒等式中取 $(\theta,\theta')=(\theta^{**},\theta^*)$，由 $\ell(\theta^{**})=\ell(\theta^*)=L$ 得 $0=Q(\theta^{**}\mid\theta^*)-Q(\theta^*\mid\theta^*)+\operatorname{KL}(k_{\theta^*}\Vert k_{\theta^{**}})$；由 M 步极限，差项非负，故两项都为零。

    **第三步**：由 M 步极限，$Q(\theta\mid\theta^*)\le Q(\theta^*\mid\theta^*)$ 对一切 $\theta$，故 $\nabla_\theta Q(\theta^*\mid\theta^*)=0$；由恒等式求导（KL 项在 $\theta^*$ 取最小值）得 $\nabla_\theta\ell(\theta^*)=0$。

    **结论**：$\ell(\theta^{(r)})\to\ell(\theta^*)$，且 $\theta^*$ 是驻点。$\square$

EM 的极限点依赖初值，可能停在局部极大甚至鞍点；单调性不给出收敛速度。指数族中 $Q$ 对缺失数据线性，E 步只需算条件充分统计量的期望。

## 4. 评价估计量：MSE、无偏与下界

找到估计量还不够，还要比较谁更接近真值。均方误差把「离得远」按平方计分，并恰好拆成方差与偏差两块；无偏性把偏差压成零，再把问题化为方差比较。

!!! abstract "定义 4.1（均方误差与偏差）"
    对参数 $\theta$ 的估计量 $W=W(X_1,\dots,X_n)$，$\operatorname{MSE}_\theta(W)=\mathbb E_\theta(W-\theta)^2$ 称为**均方误差**，$\operatorname{bias}_\theta(W)=\mathbb E_\theta W-\theta$ 称为**偏差**（bias）；若 $\operatorname{bias}_\theta(W)=0$ 对一切 $\theta$ 成立，则 $W$ **无偏**（unbiased）。

!!! abstract "定理 4.1（MSE 分解）"
    若 $\mathbb E_\theta W^2<\infty$，则 $\operatorname{MSE}_\theta(W)=\operatorname{Var}_\theta(W)+(\operatorname{bias}_\theta W)^2$。

??? note "证明"
    **要证**：$\mathbb E_\theta(W-\theta)^2=\operatorname{Var}_\theta W+(\mathbb E_\theta W-\theta)^2$。

    **已知**：$W$ 的二阶矩有限。

    **第一步**：记 $m=\mathbb E_\theta W$，由 $W-\theta=(W-m)+(m-\theta)$ 得 $\mathbb E_\theta(W-\theta)^2=\mathbb E_\theta(W-m)^2+2(m-\theta)\mathbb E_\theta(W-m)+(m-\theta)^2$。

    **结论**：由 $\mathbb E_\theta(W-m)=0$ 得 $\mathbb E_\theta(W-\theta)^2=\operatorname{Var}_\theta W+(\operatorname{bias}_\theta W)^2$，即所证。$\square$

正态总体中 $S^2$ 无偏而 $\hat\sigma^2=\frac{n-1}{n}S^2$ 有偏，且 $\operatorname{MSE}_\theta(\hat\sigma^2)=\frac{2n-1}{n^2}\sigma^4<\frac{2}{n-1}\sigma^4=\operatorname{MSE}_\theta(S^2)$；$U(0,\theta)$ 中 MLE $m=\max_iX_i$ 的 MSE 为 $\frac{2\theta^2}{(n+1)(n+2)}$，$\frac{n+1}{n}m$ 的为 $\frac{\theta^2}{n(n+2)}$，$n\ge2$ 时后者更小。无偏与 MSE 最小不必同时成立。

!!! abstract "定义 4.2（最佳无偏估计量 / UMVUE）"
    若 $W^*$ 满足 $\mathbb E_\theta W^*=\tau(\theta)$（对一切 $\theta$），且对任一满足 $\mathbb E_\theta W=\tau(\theta)$ 的 $W$ 有 $\operatorname{Var}_\theta W^*\le\operatorname{Var}_\theta W$（对一切 $\theta$），则称 $W^*$ 为 $\tau(\theta)$ 的**最佳无偏估计量**（best unbiased estimator），也称一致最小方差无偏估计量（UMVUE）。

!!! abstract "定理 4.2（Cramér–Rao 不等式）"
    设 $X=(X_1,\dots,X_n)$ 的联合密度（或质量函数）为 $f(x\mid\theta)$，$W(X)$ 是 $\tau(\theta)$ 的无偏估计且方差有限。若可交换求导与积分（离散时把 $\int$ 换成 $\sum$），即

    $$\frac{\mathrm d}{\mathrm d\theta}\mathbb E_\theta W(X)=\int\frac{\partial}{\partial\theta}\big[W(x)f(x\mid\theta)\big]\,\mathrm dx,$$

    则

    $$\operatorname{Var}_\theta W(X)\ge\frac{(\tau'(\theta))^2}{I(\theta)},\qquad I(\theta)=\mathbb E_\theta\Big[\big(\frac{\partial}{\partial\theta}\log f(X\mid\theta)\big)^2\Big].$$

    $I(\theta)$ 为样本 Fisher 信息量。

??? note "证明"
    **要证**：$\operatorname{Var}_\theta W(X)\ge(\tau'(\theta))^2/I(\theta)$。

    **已知**：$\mathbb E_\theta W=\tau(\theta)$；由可交换求导，对 $U_\theta=\partial_\theta\log f(X\mid\theta)$ 有 $\mathbb E_\theta U_\theta=0$、$\mathbb E_\theta[WU_\theta]=\tau'(\theta)$。

    **第一步**：$\operatorname{Cov}_\theta(W,U_\theta)=\tau'(\theta)$，$\operatorname{Var}_\theta U_\theta=\mathbb E_\theta U_\theta^2=I(\theta)$。

    **结论**：由 Cauchy–Schwarz，$(\tau'(\theta))^2\le\operatorname{Var}_\theta W\cdot I(\theta)$，整理即得。$\square$

等号成立当且仅当存在函数 $a(\theta)$ 使

$$a(\theta)\big(W(x)-\tau(\theta)\big)=\frac{\partial}{\partial\theta}\log L(\theta\mid x),\qquad \forall x.$$

指数族中这一判据常直接定位到最佳无偏估计量。下界也可能失效：支撑集随 $\theta$ 变化（如 $U(0,\theta)$）时不可交换求导与积分；即使成立，下界也可能严格小于无偏估计的方差，此时不能断言不存在 UMVUE。

## 5. 充分性与最佳无偏估计

Cramér–Rao 下界常不可达，还需另一条路：先用充分性把估计量压到充分统计量上，再用完备性锁定最优者。充分性的定义与因子分解定理见[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)；只需：给定充分统计量 $T$ 后条件分布不含 $\theta$。

!!! abstract "定义 5.1（完备性）"
    设 $T$ 的分布族为 $\{f_T(t\mid\theta):\theta\in\Theta\}$。若对任意 $g$，$\mathbb E_\theta g(T)=0$ 对一切 $\theta$ 成立蕴含 $P_\theta(g(T)=0)=1$ 对一切 $\theta$ 成立，则称该分布族（或 $T$）**完备**（complete）；完备性是整族性质。

!!! abstract "定理 5.1（Rao–Blackwell）"
    设 $W$ 是 $\tau(\theta)$ 的无偏估计量，$T$ 是 $\theta$ 的充分统计量，$\phi(T)=\mathbb E[W\mid T]$。则 $\mathbb E_\theta\phi(T)=\tau(\theta)$，且

    $$\operatorname{Var}_\theta\phi(T)\le\operatorname{Var}_\theta W\quad\text{对所有 }\theta.$$

??? note "证明"
    **要证**：$\phi(T)$ 仍无偏，且方差不超过 $W$。

    **已知**：$\mathbb E_\theta W=\tau(\theta)$；$T$ 充分，故 $\phi(T)=\mathbb E(W\mid T)$ 是统计量；全期望与全方差公式。

    **第一步**：$\mathbb E_\theta\phi(T)=\mathbb E_\theta W=\tau(\theta)$。

    **第二步**：$\operatorname{Var}_\theta W=\operatorname{Var}_\theta\phi(T)+\mathbb E_\theta[\operatorname{Var}(W\mid T)]\ge\operatorname{Var}_\theta\phi(T)$。

    **结论**：$\phi(T)$ 一致不劣于 $W$。$\square$

!!! abstract "定理 5.2（Lehmann–Scheffé）"
    设 $T$ 是 $\theta$ 的完全充分统计量，$\phi(T)$ 只依赖 $T$。则 $\phi(T)$ 是其期望 $\tau(\theta)=\mathbb E_\theta\phi(T)$ 的唯一最佳无偏估计量。

??? note "证明"
    **要证**：对任一满足 $\mathbb E_\theta W=\tau(\theta)$ 的 $W$，$\operatorname{Var}_\theta\phi(T)\le\operatorname{Var}_\theta W$，且最优者唯一。

    **已知**：$T$ 完全充分；$\phi(T)$ 只依赖 $T$，$\mathbb E_\theta\phi(T)=\tau(\theta)$；$W$ 任一 $\tau(\theta)$ 的无偏估计。

    **第一步**：由定理 5.1，$\phi'(T)=\mathbb E(W\mid T)$ 无偏且 $\operatorname{Var}_\theta\phi'(T)\le\operatorname{Var}_\theta W$。

    **第二步**：$\mathbb E_\theta[\phi(T)-\phi'(T)]=0$ 对一切 $\theta$ 成立，由完备性得 $\phi(T)=\phi'(T)$ 几乎处处，故 $\operatorname{Var}_\theta\phi(T)\le\operatorname{Var}_\theta W$。

    **结论**：$\phi(T)$ 是最佳无偏；若 $W'$ 同为最佳，则方差分解的等号条件与完备性给出 $W'=\phi(T)$，故唯一。$\square$

最佳无偏的另一判别法：$W$ 无偏且与所有满足 $\mathbb E_\theta U=0$ 的零无偏估计 $U$ 不相关。例如 $X_i\sim U(0,\theta)$ 时 $Y=\max_iX_i$ 完备充分，$\frac{n+1}{n}Y$ 为 UMVUE，方差 $\frac{\theta^2}{n(n+2)}$ 小于形式上的 Cramér–Rao 下界 $\frac{\theta^2}{n}$——支撑集依赖 $\theta$ 时该下界前提不成立。最佳无偏若存在必唯一。

## 6. Bayes 估计与损失

Bayes 学派把 $\theta$ 看成有先验分布的随机变量：看到数据后用 Bayes 法则把先验修正为后验。评价标准从频率风险换成 Bayes 风险，最优估计是逐点最小化后验期望损失。

!!! abstract "定义 6.1（先验、后验与共轭族）"
    设样本密度为 $f(x\mid\theta)$，先验为 $\pi(\theta)$，边缘密度 $m(x)=\int f(x\mid\theta)\pi(\theta)\,\mathrm d\theta$，后验为

    $$\pi(\theta\mid x)=\frac{f(x\mid\theta)\pi(\theta)}{m(x)}.$$

    若分布族 $\Pi$ 满足：对任一 $f$、任一先验与任一观测 $x$，后验仍在 $\Pi$ 中，则称 $\Pi$ 为**共轭族**（conjugate family）。

!!! abstract "定义 6.2（风险函数与 Bayes 估计）"
    给定损失 $L(\theta,a)$，估计量 $\delta$ 的风险 $R(\theta,\delta)=\mathbb E_\theta L(\theta,\delta(X))$；关于先验 $\pi$ 的 Bayes 风险为 $\int R(\theta,\delta)\pi(\theta)\,\mathrm d\theta$。使风险最小的 $\delta^\pi$ 称为 **Bayes 法则**（$\theta$ 的 Bayes 估计）；交换积分次序可见，等价于逐点最小化后验期望损失 $\int L(\theta,\delta(x))\pi(\theta\mid x)\,\mathrm d\theta$。

!!! abstract "命题 6.1（平方损失下的 Bayes 估计）"
    对平方损失 $L(\theta,a)=(\theta-a)^2$，若后验二阶矩有限，则 $\mathbb E[(\theta-a)^2\mid x]$ 在 $a=\mathbb E(\theta\mid x)$ 处取最小；因此平方损失下的 Bayes 估计是后验均值。

??? note "推导"
    **要证**：$a\mapsto\mathbb E[(\theta-a)^2\mid x]$ 的最小值点是 $a=\mathbb E(\theta\mid x)$。

    **已知**：后验为 $\pi(\theta\mid x)$；$\mathbb E(\theta^2\mid x)<\infty$。

    **第一步**：记 $m=\mathbb E(\theta\mid x)$，配方得 $\mathbb E[(\theta-a)^2\mid x]=\mathbb E[(\theta-m)^2\mid x]+(m-a)^2$。

    **结论**：第一项与 $a$ 无关且非负，第二项非负且仅在 $a=m$ 时为零，故 $a=m$ 唯一最小化后验期望损失。$\square$

共轭先验把计算留在同一分布族内。伯努利样本 $y=\sum_i x_i$ 配 $\mathrm{Beta}(\alpha,\beta)$ 先验时，后验为 $\mathrm{Beta}(y+\alpha,n-y+\beta)$，平方损失下

$$\hat p_B=\frac{y+\alpha}{\alpha+\beta+n}=\frac{n}{\alpha+\beta+n}\bar x+\frac{\alpha+\beta}{\alpha+\beta+n}\cdot\frac{\alpha}{\alpha+\beta}.$$

正态均值配共轭先验 $\theta\sim\mathcal N(\mu,\tau^2)$ 时，后验均值也是样本均值与先验均值的加权平均，先验权重不会精确为零。绝对误差损失下 Bayes 估计改为后验中位数；当 $\mathbb E_\theta X=\theta$ 时，后验均值除退化情形外不是无偏估计量。

## 例题

!!! example "例 1.1（几何分布：两种方法重合）"
    每次试验成功的概率为 $p$，独立重复直到首次成功，记录首次成功前的失败次数。五次观测为 $3,1,0,2,4$。求 $p$ 的矩估计与极大似然估计。

??? note "解答"
    记 $X$ 为失败次数，则 $P(X=k)=(1-p)^kp$（$k=0,1,2,\dots$），$\mathbb E X=\frac{1-p}{p}$。

    **矩估计**：令 $\frac{1-p}{p}=\bar x=\frac{3+1+0+2+4}{5}=2$，得 $\hat p=\frac13$。

    **MLE**：$\ell(p)=5\log p+10\log(1-p)$，$\ell'(p)=\frac5p-\frac{10}{1-p}=0$ 给出 $p=\frac13$。

    两者重合：$\mathbb E X$ 是 $p$ 的一一函数，似然只通过 $\sum_iX_i=10$ 依赖数据。$\square$

!!! example "例 2.1（均匀分布：不可行矩估计与边界 MLE）"
    $n=4$ 的观测为 $0.2,0.7,0.5,0.9$，来自 $U(0,\theta)$。分别求矩估计、MLE 与无偏修正 $\frac{n+1}{n}m$；若观测换成 $0.1,0.2,0.3,0.95$，结论有何变化？

??? note "解答"
    记 $m=\max_i x_i$。第一组 $\bar x=0.575$、$m=0.9$：矩估计 $2\bar x=1.15$，MLE 为 $m=0.9$，无偏修正为 $\frac54(0.9)=1.125$。

    第二组 $\bar x=0.3875$、$m=0.95$：矩估计 $2\bar x=0.775<m=0.95$，它连观测 $0.95$ 都覆盖不了，因而是**不可行**的；MLE 仍为 $0.95$。边界解用了「$\theta\ge m$」这条硬约束，而矩估计只用均值信息。$\square$

!!! example "例 4.1（Poisson 的 Cramér–Rao 下界）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $\mathrm{Poisson}(\lambda)$。验证 $\bar X$ 达到 $\lambda$ 的 Cramér–Rao 下界，从而说明它是最佳无偏估计量。

??? note "解答"
    $f(x\mid\lambda)=\mathrm e^{-\lambda}\lambda^x/x!$，所以 $\partial_\lambda\log f=-1+x/\lambda$，$\partial_\lambda^2\log f=-x/\lambda^2$。

    由 $\mathbb E_\lambda X=\lambda$ 与信息等式 $\mathbb E[(\partial_\lambda\log f)^2]=-\mathbb E[\partial_\lambda^2\log f]$ 得单观测信息量为 $1/\lambda$，故 $I(\lambda)=n/\lambda$。

    对 $\tau(\lambda)=\lambda$ 有 $\tau'(\lambda)=1$，Cramér–Rao 下界为 $\frac{1}{n/\lambda}=\frac{\lambda}{n}$。而 $\operatorname{Var}_\lambda\bar X=\frac{\lambda}{n}$ 达到下界，且 $\bar X$ 无偏，故它是 $\lambda$ 的 UMVUE。$\square$

## 习题

1. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathrm{Exp}(\lambda)$，密度 $\lambda\mathrm e^{-\lambda x}$（$x>0$）。求 $\lambda$ 的矩估计与 MLE，并求 $\lambda^2$ 的 MLE。
2. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal N(\mu,\sigma^2)$，$n=5$、$\sum_i x_i=10$、$\sum_i x_i^2=40$。求 $\hat\mu$、$\hat\sigma^2$ 与 $\mu^2$ 的 MLE。
3. 两个估计量估 $\theta$：$\hat\theta_1$ 无偏且 $\operatorname{Var}\hat\theta_1=\theta^2/n$；$\hat\theta_2$ 有偏，偏差 $\theta/n$，方差 $\theta^2/n^2$。哪个的 MSE 更小？

??? note "习题答案"
    **1.** $\mathbb E X=1/\lambda$，故矩估计为 $1/\bar X$；$\ell(\lambda)=n\log\lambda-\lambda\sum_i x_i$ 的零点给出 $\hat\lambda=1/\bar X$；由不变性，$\lambda^2$ 的 MLE 为 $1/\bar X^2$。

    **2.** $\bar x=2$，$\hat\mu=2$；$\hat\sigma^2=\frac1n\sum_ix_i^2-\bar x^2=\frac{40}{5}-4=4$；由不变性，$\mu^2$ 的 MLE 为 $\hat\mu^2=4$。

    **3.** $\operatorname{MSE}(\hat\theta_1)=\theta^2/n$，$\operatorname{MSE}(\hat\theta_2)=2\theta^2/n^2$。$n>2$ 时有偏的 $\hat\theta_2$ 更小，$n=2$ 时相等，$n=1$ 时无偏的 $\hat\theta_1$ 更小。

## 相关页面

- 先修：[概率论基础](../probability/foundations.md)、[随机样本的性质](random-sample.md)、[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)（充分性与完备性）、[统计推断](statistical-inference.md)。
- 后续：[假设检验](hypothesis-testing.md)、[区间估计](interval-estimation.md)、[大样本理论](asymptotic-theory.md)。
- 工具：[非线性方程求根](../numerical-analysis/nonlinear-equations.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)（高斯误差下的 MLE）、[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)（矩估计的相合依据）。
- 延伸：[密度估计与 EM 算法](../../cs/ml/density-estimation.md)（EM 在混合模型中的应用）。

# 统计推断

概率论从分布出发算事件的概率；统计推断反过来——**只看到样本，反推分布**。这一页是全课程的一页速览，给出三件工具：点估计、区间估计、假设检验，以及它们的共同判据（无偏性、方差、置信水平、显著性水平）；各专题的系统讲解见[数理统计](index.md)列出的页面。

!!! tip "前置与后续"
    前置：概率空间、随机变量与期望方差（[概率论基础](../probability/foundations.md)）；样本均值与极限定理（[母函数、特征函数与极限定理](../probability/generating-functions.md)）。
    后续：线性模型的数值实现见[最小二乘问题](../numerical-linear-algebra/least-squares.md)，重抽样方法见[蒙特卡罗方法与马尔可夫链采样](../../cs/ml/monte-carlo.md)。

## 1. 总体、样本与统计量

!!! abstract "定义 1.1（样本与统计量）"
    设总体 $X$ 的分布含未知参数 $\theta$。独立同分布地抽取 $X_1,\dots,X_n$，称为容量 $n$ 的**样本**；不含未知参数的样本函数 $T(X_1,\dots,X_n)$ 称为**统计量**。常用的有样本均值 $\bar X$、样本方差 $S^2=\frac{1}{n-1}\sum(X_i-\bar X)^2$、样本极值与次序统计量。

分母取 $n-1$ 的理由：$\mathbb{E}S^2=\sigma^2$（无偏），而除以 $n$ 会低估方差。这一条可以直接由 $\sum(X_i-\bar X)^2=\sum(X_i-\mu)^2-n(\bar X-\mu)^2$ 取期望得到。

## 2. 点估计

!!! abstract "定义 2.1（矩估计与极大似然估计）"
    **矩估计**：令样本矩等于总体矩（$\frac1n\sum X_i^k=\mathbb{E}_\theta X^k$），解出 $\hat\theta$。**极大似然估计（MLE）**：$\hat\theta=\arg\max_\theta L(\theta)$，$L(\theta)=\prod_i f(X_i;\theta)$；等价于最大化对数似然 $\ell(\theta)=\sum_i\log f(X_i;\theta)$。

!!! abstract "命题 2.1（MLE 的不变性）"
    若 $\hat\theta$ 是 $\theta$ 的 MLE，$g$ 为任意函数，则 $g(\hat\theta)$ 是 $g(\theta)$ 的 MLE。

??? note "证明"
    **要证**：$g(\hat\theta)$ 最大化 $g(\theta)$ 的似然。
    
    **已知**：$\hat\theta$ 使 $L(\theta)$ 在参数空间上取最大；似然只通过 $\theta$ 依赖数据。
    
    **第一步**（重参数化）：把似然写成 $\eta=g(\theta)$ 的函数 $L^*(\eta)=L(g^{-1}(\eta))$（$g$ 一一时；多值时取使得最大的原像）。
    
    **第二步**（最大值点搬家）：$L^*(\eta)$ 在 $\eta=g(\hat\theta)$ 处等于 $L(\hat\theta)$，是全体 $\eta$ 上的最大值，故 $g(\hat\theta)$ 为 $g(\theta)$ 的 MLE。
    
    **结论**：不变性成立。$\square$

常见例：正态 $\mathcal N(\mu,\sigma^2)$ 的 MLE 为 $\hat\mu=\bar X$、$\hat\sigma^2=\frac1n\sum(X_i-\bar X)^2$（有偏，但相合）；指数分布 $\hat\lambda=1/\bar X$；伯努利 $\hat p=\bar X$。

## 3. 估计的评价

!!! abstract "定义 3.1（无偏、有效、相合）"
    若 $\mathbb{E}_\theta\hat\theta=\theta$ 对一切 $\theta$ 成立，称 $\hat\theta$ **无偏**；无偏估计中方差更小者更**有效**；若 $\hat\theta\xrightarrow{P}\theta$，称**相合**。均方误差分解为 $\mathbb{E}(\hat\theta-\theta)^2=\operatorname{Var}\hat\theta+\operatorname{bias}^2$。

Cramér–Rao 下界：在正则条件下，任何无偏估计的方差不小于 Fisher 信息的倒数 $1/(nI(\theta))$，$I(\theta)=\mathbb{E}[(\partial_\theta\log f)^2]$。达到下界的估计称为有效估计（如正态均值、伯努利参数）。

## 4. 区间估计

!!! abstract "定义 4.1（置信区间）"
    若对一切 $\theta$ 有 $P_\theta(\theta\in[\hat\theta_L,\hat\theta_U])\ge1-\alpha$，称该区间为置信水平 $1-\alpha$ 的**置信区间**。注意概率描述的是区间的随机性，不是参数本身。

正态均值区间：$\sigma$ 已知时 $\bar X\pm z_{1-\alpha/2}\dfrac{\sigma}{\sqrt n}$；$\sigma$ 未知时用 $S$ 替换并改用 $t_{n-1}$ 分位数。比例的区间用 $\hat p\pm z\sqrt{\hat p(1-\hat p)/n}$（$n$ 大时）。

??? note "推导（枢轴量法）"
    **要证**：$\sigma$ 已知时上述区间覆盖概率为 $1-\alpha$。
    
    **已知**：$\bar X\sim\mathcal N(\mu,\sigma^2/n)$（正态总体或 $n$ 大时的 CLT）。
    
    **第一步**（构造枢轴量）：$Z=\dfrac{\bar X-\mu}{\sigma/\sqrt n}\sim\mathcal N(0,1)$，其分布不含未知参数。
    
    **第二步**（反解不等式）：$P(-z_{1-\alpha/2}\le Z\le z_{1-\alpha/2})=1-\alpha$，把不等式对 $\mu$ 反解，得 $\bar X\pm z_{1-\alpha/2}\sigma/\sqrt n$。
    
    **结论**：覆盖概率为 $1-\alpha$。$\square$

## 5. 假设检验

!!! abstract "定义 5.1（原假设、备择与两类错误）"
    检验 $H_0:\theta\in\Theta_0$ 对 $H_1:\theta\in\Theta_1$，由拒绝域 $W$ 决定：样本落入 $W$ 时拒绝 $H_0$。**第一类错误**（弃真）概率 $\alpha=\sup_{\theta\in\Theta_0}P_\theta(W)$，**第二类错误**（取伪）概率 $\beta$；功效为 $1-\beta$。$p$ 值是在 $H_0$ 下出现「不亚于观测」结果的概率。

$t$ 检验：$\sigma$ 未知时用 $T=\dfrac{\bar X-\mu_0}{S/\sqrt n}\sim t_{n-1}$，$|T|>t_{n-1,1-\alpha/2}$ 时拒绝。$\chi^2$ 拟合优度：$\sum\dfrac{(O_i-E_i)^2}{E_i}\sim\chi^2_{k-1}$（估计了 $m$ 个参数则自由度为 $k-1-m$）。

!!! abstract "命题 5.1（$p$ 值与拒绝域等价）"
    对给定的显著性水平 $\alpha$，$p\le\alpha$ 当且仅当样本落入水平 $\alpha$ 的拒绝域。

??? note "证明"
    **要证**：$p\le\alpha\Leftrightarrow$ 拒绝 $H_0$。
    
    **已知**：拒绝域取为「检验统计量落在 $H_0$ 下的尾部区域」，$p$ 值为该尾部的概率。
    
    **第一步**（$\Rightarrow$）：若 $p\le\alpha$，说明观测点落入了尾部概率不超过 $\alpha$ 的区域，即落入了水平 $\alpha$ 的拒绝域。
    
    **第二步**（$\Leftarrow$）：反之若落入拒绝域，尾部从观测点算起的概率不超过该拒绝域的总概率 $\alpha$，故 $p\le\alpha$。
    
    **结论**：两种表述等价。$\square$

## 6. 贝叶斯视角

!!! abstract "定义 6.1（先验、后验与共轭）"
    把参数 $\theta$ 看作随机变量，给定先验 $\pi(\theta)$，观测 $x$ 后的**后验**为 $\pi(\theta\mid x)=\dfrac{L(\theta)\pi(\theta)}{\int L(\theta')\pi(\theta')\,\mathrm{d}\theta'}$。若后验与先验同族，称该先验为**共轭先验**（如 Beta–Bernoulli、Normal–Normal、Gamma–Poisson）。

!!! abstract "命题 6.1（后验均值使平方损失最小）"
    在平方损失 $L(\theta,a)=(\theta-a)^2$ 下，使后验期望损失最小的估计是后验均值 $a^*=\mathbb{E}[\theta\mid x]$。

??? note "证明"
    **要证**：$\mathbb{E}[(\theta-a)^2\mid x]$ 在 $a=\mathbb{E}[\theta\mid x]$ 处取最小。
    
    **已知**：条件期望的线性性与 $\mathbb{E}[\theta-\mathbb{E}(\theta\mid x)\mid x]=0$。
    
    **第一步**（配方）：$\mathbb{E}[(\theta-a)^2\mid x]=\mathbb{E}[(\theta-\bar\theta)^2\mid x]+(\bar\theta-a)^2$，其中 $\bar\theta=\mathbb{E}[\theta\mid x]$，交叉项因条件期望为零而消失。
    
    **第二步**（取最小）：右端第一项与 $a$ 无关，第二项非负且仅在 $a=\bar\theta$ 时为零。
    
    **结论**：$a^*=\bar\theta$。$\square$

共轭的用处：Beta$(a,b)$ 先验配 Bernoulli 似然，观测到 $k$ 次成功后后验为 Beta$(a+k,b+n-k)$，均值 $\dfrac{a+k}{a+b+n}$ 是先验均值与样本均值的加权平均——数据越多，先验越被冲淡。这正是「频率派看 $\bar X$、贝叶斯派看后验」的定量差别。

## 例题

!!! example "例 2.1（指数分布的 MLE 与无偏性）"
    样本 $x_1,\dots,x_n$ 来自参数 $\lambda$ 的指数分布，求 $\lambda$ 的 MLE，并判断 $1/\bar X$ 是否无偏。

??? note "解答"
    对数似然 $\ell(\lambda)=n\log\lambda-\lambda\sum x_i$，令导数为零得 $\hat\lambda=n/\sum x_i=1/\bar X$。
    
    无偏性：$\sum X_i\sim\Gamma(n,\lambda)$，$\mathbb{E}[1/\bar X]=n\,\mathbb{E}[1/\sum X_i]=n\cdot\dfrac{\lambda}{n-1}\ne\lambda$（$n>1$），故有偏；但 $\tilde\lambda=(n-1)/\sum X_i$ 无偏，且 $\hat\lambda\xrightarrow{P}\lambda$ 相合。

!!! example "例 4.1（正态均值的 95% 区间）"
    $n=25$、$\bar x=12.4$、$s=2.0$，求 $\mu$ 的 95% 置信区间（$t_{24,0.975}=2.064$）。

??? note "解答"
    区间为 $\bar x\pm t_{24,0.975}\dfrac{s}{\sqrt n}=12.4\pm2.064\times\dfrac{2.0}{5}=12.4\pm0.826$，即 $[11.57,13.23]$。
    
    若误用 $z_{0.975}=1.96$，区间为 $12.4\pm0.784$，偏窄 5%——小样本必须用 $t$。

## 习题

1. 均匀分布 $U(0,\theta)$ 的 MLE 与矩估计分别是什么？哪个更有效？
2. 抛硬币 100 次得 58 次正面，检验 $p=0.5$（$\alpha=0.05$，$z_{0.975}=1.96$），给出 $p$ 值结论。
3. 两个独立正态样本 $n_1=n_2=10$，$\bar x_1-\bar x_2=1.2$，合并标准差 $s_p=1.5$，检验均值差是否为 0（$t_{18,0.975}=2.101$）。

??? note "习题答案"
    1. MLE 为 $\max X_i$（似然在 $\theta\ge\max X_i$ 时最大），矩估计为 $2\bar X$；前者方差 $\theta^2/[n(n+2)]$ 远小于后者 $\theta^2/(3n)$，更有效但 MLE 有偏（乘以 $(n+1)/n$ 后无偏）。
    2. $z=(0.58-0.5)/\sqrt{0.25/100}=1.6<1.96$，不拒绝；$p\approx0.11$。
    3. $t=\dfrac{1.2}{1.5\sqrt{2/10}}=1.79<2.101$，不拒绝。

## 相关页面

- [数理统计](index.md)：本课程的页面地图与阅读顺序。
- [概率论基础](../probability/foundations.md)：分布、期望与极限定理。
- [母函数、特征函数与极限定理](../probability/generating-functions.md)：CLT 与收敛方式。
- [最小二乘问题](../numerical-linear-algebra/least-squares.md)：线性模型的正规方程与条件数。
- [蒙特卡罗方法与马尔可夫链采样](../../cs/ml/monte-carlo.md)：用重抽样估计统计量。

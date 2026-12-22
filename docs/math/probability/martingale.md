# 鞅过程

鞅（martingale）描述“公平游戏”：在已知当前信息的条件下，下一时刻的期望值等于当前值。它把条件期望、停时与可选抽样定理组织成一套强有力的工具，可用于计算吸收概率、证明收敛性，并解释分支过程的灭绝现象。

!!! tip "前置与后续"
    前置：[随机过程引论](basics.md)的条件期望；[随机游走与分支过程](random-walk.md)的常返性与灭绝概率。后续：[Brown 运动](brownian.md)的鞅性；[Poisson 过程](poisson.md)的补偿过程。对照：[Markov 链](markov-chain.md)的吸收概率与状态分类；[平稳过程](stationary.md)的时间相依结构。

## 1. 条件期望与信息流

**分工**：条件期望的初等定义与全期望公式见[随机过程引论](basics.md)第 4 节；这里改用信息流语言重述，并补充投影与最佳预报的解释。

!!! abstract "定义 1.1（给定信息流的条件期望）"
    设 $X$ 可积，$\mathcal{F}$ 为概率空间上的一个 $\sigma$ 域（代表“已知信息”）。称可积随机变量 $Y$ 为 $X$ 在给定 $\mathcal{F}$ 下的**条件期望**，记 $Y=\mathbb{E}(X\mid\mathcal{F})$，若

    (i) $Y$ 关于 $\mathcal{F}$ 可测；

    (ii) 对任意 $A\in\mathcal{F}$，$\mathbb{E}[Y\mathbf{1}_A]=\mathbb{E}[X\mathbf{1}_A]$。

    这样的 $Y$ 几乎必然唯一。若 $\mathcal{F}=\sigma(Y_1,\dots,Y_n)$，也记 $\mathbb{E}(X\mid Y_1,\dots,Y_n)$。

条件期望的基本性质包括：线性性；若 $X$ 与 $\mathcal{F}$ 独立则 $\mathbb{E}(X\mid\mathcal{F})=\mathbb{E}X$；塔性质 $\mathbb{E}[\mathbb{E}(X\mid\mathcal{F})\mid\mathcal{G}]=\mathbb{E}(X\mid\mathcal{G})$（$\mathcal{G}\subseteq\mathcal{F}$）；以及“取出已知因子”：若 $Z$ 关于 $\mathcal{F}$ 可测且有界，则 $\mathbb{E}(ZX\mid\mathcal{F})=Z\mathbb{E}(X\mid\mathcal{F})$。

称一列 $\sigma$ 域 $\{\mathcal{F}_n,n\ge0\}$ 为**信息流**（filtration），若 $\mathcal{F}_0\subseteq\mathcal{F}_1\subseteq\cdots$。给定随机序列 $\{X_n\}$，其自然信息流为 $\mathcal{F}_n=\sigma(X_0,\dots,X_n)$。若 $X_n$ 关于 $\mathcal{F}_n$ 可测，称 $\{X_n\}$ 适应于 $\{\mathcal{F}_n\}$。

从 Hilbert 空间的角度看，$\mathbb{E}(X\mid\mathcal{F})$ 就是 $X$ 在“$\mathcal{F}$ 可测的平方可积随机变量”所成子空间上的正交投影。这一几何解释说明条件期望是均方意义下的最佳逼近，也解释了为什么塔性质与正交投影的嵌套性质完全平行。

条件期望还有一个“最佳预报”的解释：在所有 $\mathcal{F}$ 可测的平方可积函数中，$\mathbb{E}(X\mid\mathcal{F})$ 使 $\mathbb{E}(X-Z)^2$ 最小。因此它不仅是平均，更是在已知信息下的最优估计。

## 2. 鞅、下鞅与上鞅

!!! abstract "定义 2.1（鞅、下鞅、上鞅）"
    设 $\{M_n,n\ge0\}$ 适应于信息流 $\{\mathcal{F}_n\}$，且 $\mathbb{E}|M_n|<\infty$。若

    $$\mathbb{E}(M_{n+1}\mid\mathcal{F}_n)=M_n,$$

    则称 $\{M_n\}$ 为**鞅**（martingale）；若把等号改为 $\ge$，称为**下鞅**（submartingale）；改为 $\le$，称为**上鞅**（supermartingale）。

    称 $Z_n=M_n-M_{n-1}$（$n\ge1$）为**鞅差**（martingale difference），它满足 $\mathbb{E}(Z_n\mid\mathcal{F}_{n-1})=0$。

鞅的典型例子包括：

- 公平赌博中赌徒的赌本；
- 零均值独立同分布序列的部分和 $M_n=\sum_{i=1}^nX_i$；
- 平方和补偿 $M_n=(\sum_{i=1}^nX_i)^2-n\sigma^2$（$\mathbb{E}X_i=0$，$\operatorname{Var}X_i=\sigma^2$）；
- Doob 鞅 $M_n=\mathbb{E}(Y\mid\mathcal{F}_n)$ 与分支过程的 $\mu^{-n}X_n$；
- Poisson 补偿 $N(t)-\lambda t$ 与 Brown 运动 $W(t)$。


鞅的期望恒定：$\mathbb{E}M_n=\mathbb{E}M_0$，只需在 $\mathbb{E}(M_{n+1}\mid\mathcal{F}_n)=M_n$ 两边取期望。方差与鞅差的性质如下。

!!! abstract "命题 2.1（方差的单调性与鞅差的不相关性）"
    设 $\{M_n\}$ 是关于信息流 $\{\mathcal{F}_n\}$ 的鞅，$Z_n=M_n-M_{n-1}$（$n\ge1$）为其鞅差。则 $\{\operatorname{Var}M_n\}$ 单调不减，且当 $i<j$ 时 $\mathbb{E}(Z_iZ_j)=0$；从而

    $$\operatorname{Var}M_n=\sum_{i=1}^{n}\mathbb{E}Z_i^2.$$

??? note "推导"
    **目标**：证明 $\operatorname{Var}M_{n+1}\ge\operatorname{Var}M_n$，鞅差当 $i<j$ 时满足 $\mathbb{E}(Z_iZ_j)=0$，并由此得到 $\operatorname{Var}M_n=\sum_{i=1}^{n}\mathbb{E}Z_i^2$。

    由条件 Jensen 不等式，

    $$\mathbb{E}(M_{n+1}^2\mid\mathcal{F}_n)\ge[\mathbb{E}(M_{n+1}\mid\mathcal{F}_n)]^2=M_n^2,$$

    两边取期望得 $\mathbb{E}M_{n+1}^2\ge\mathbb{E}M_n^2$，故 $\operatorname{Var}M_n$ 随 $n$ 单调不减。对鞅差 $Z_i$，当 $i<j$ 时

    $$\mathbb{E}(Z_iZ_j)=\mathbb{E}\big[Z_i\mathbb{E}(Z_j\mid\mathcal{F}_{j-1})\big]=0\qquad(i<j),$$

    故 $\operatorname{Var}M_n=\sum_{i=1}^n\mathbb{E}Z_i^2$。$\square$

!!! example "例 2.1（公平赌博）"
    甲乙每局输赢 $1$ 元，概率各 $1/2$。甲在第 $n$ 局下注 $a_n$，$a_n$ 只依赖前 $n-1$ 局的结果。证明甲的赌本 $M_n$ 是鞅。

??? note "解答"
    设 $X_n=\pm1$ 表示第 $n$ 局甲赢或输，$a_n=a_n(X_1,\dots,X_{n-1})$。则 $M_n=M_0+\sum_{i=1}^na_iX_i$。由 $\mathbb{E}(X_n\mid X_1,\dots,X_{n-1})=0$ 与“取出已知因子”，

    $$\mathbb{E}(M_n\mid\mathcal{F}_{n-1})=M_{n-1}+a_n\mathbb{E}(X_n\mid\mathcal{F}_{n-1})=M_{n-1}.$$

    故赌本序列是鞅，平均赌本恒为初始赌本。$\square$

下鞅与上鞅可以相互转化：若 $\{M_n\}$ 为上鞅，则 $\{-M_n\}$ 为下鞅；若 $\{M_n\}$ 为鞅，则 $\{|M_n|\}$ 与 $\{M_n^2\}$ 都是下鞅（条件 Jensen 不等式）。因此研究下鞅的收敛性就同时覆盖了鞅与上鞅。

## 3. 停时与可选抽样定理

!!! abstract "定义 3.1（停时）"
    设 $\{\mathcal{F}_n\}$ 为信息流，$T$ 为取值于 $\{0,1,2,\dots\}\cup\{\infty\}$ 的随机变量。若对每个 $n\ge0$，事件 $\{T\le n\}\in\mathcal{F}_n$，则称 $T$ 为关于 $\{\mathcal{F}_n\}$ 的**停时**（stopping time）。等价地，$\{T=n\}\in\mathcal{F}_n$。

    直观上，$T$ 是“只依据已发生的信息就能判断是否已经发生”的随机时刻。例如首次进入某状态集合的时间 $T_B=\inf\{n:X_n\in B\}$ 是停时；而“过程最后一次访问某状态的时间”一般不是停时。

首达时间是最典型的停时：$\{T_B\le n\}=\{\exists k\le n:X_k\in B\}$ 只依赖到 $n$ 时刻为止的信息。相反，若 $T$ 表示“过程最后一次处于某状态的时间”，则判断 $\{T\le n\}$ 需要知道未来的全部轨道，故一般不是停时。

!!! abstract "定理 3.1（可选抽样定理，有界停时）"
    设 $\{M_n\}$ 为鞅，$T$ 为有界停时（存在 $N$ 使 $T\le N$），则 $\mathbb{E}M_T=\mathbb{E}M_0$。若 $\{M_n\}$ 为下鞅，则 $\mathbb{E}M_T\ge\mathbb{E}M_0$。

??? note "证明"
    **要证**：设 $\{M_n\}$ 为鞅，$T$ 为满足 $T\le N$ 的停时，则 $\mathbb{E}M_T=\mathbb{E}M_0$；若 $\{M_n\}$ 为下鞅，则 $\mathbb{E}M_T\ge\mathbb{E}M_0$。

    由 $M_T=M_0+\sum_{n=1}^{T}(M_n-M_{n-1})=\sum_{n=1}^{N}(M_n-M_{n-1})\mathbf{1}_{\{T\ge n\}}+M_0$。由于 $\{T\ge n\}=\{T\le n-1\}^c\in\mathcal{F}_{n-1}$，且 $M_n-M_{n-1}$ 与 $\mathcal{F}_{n-1}$ 的条件期望为零，故

    $$\mathbb{E}[(M_n-M_{n-1})\mathbf{1}_{\{T\ge n\}}]=\mathbb{E}\big[\mathbf{1}_{\{T\ge n\}}\mathbb{E}(M_n-M_{n-1}\mid\mathcal{F}_{n-1})\big]=0.$$

    对 $n$ 求和得 $\mathbb{E}M_T=\mathbb{E}M_0$。下鞅情形把等号换成不等号即可。$\square$

!!! abstract "定理 3.2（Wald 等式）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mathbb{E}|X_1|<\infty$，$T$ 为关于自然信息流的停时且 $\mathbb{E}T<\infty$。则

    $$\mathbb{E}\Big[\sum_{n=1}^{T}X_n\Big]=\mathbb{E}T\cdot\mathbb{E}X_1.$$

??? note "证明"
    **要证**：在 $X_1,X_2,\dots$ 独立同分布、$\mathbb{E}|X_1|<\infty$、$T$ 为自然信息流停时且 $\mathbb{E}T<\infty$ 时，$\mathbb{E}\big[\sum_{n=1}^{T}X_n\big]=\mathbb{E}T\cdot\mathbb{E}X_1$。

    记 $S_T=\sum_{n=1}^TX_n=\sum_{n=1}^\infty X_n\mathbf{1}_{\{T\ge n\}}$。事件 $\{T\ge n\}=\{T\le n-1\}^c\in\mathcal{F}_{n-1}$，故它与 $X_n$ 独立。于是

    $$\mathbb{E}|S_T|\le\sum_{n=1}^\infty\mathbb{E}|X_n|\Pr\{T\ge n\}=\mathbb{E}|X_1|\sum_{n=1}^\infty\Pr\{T\ge n\}=\mathbb{E}|X_1|\,\mathbb{E}T<\infty,$$

    故可交换期望与求和。再由 $\mathbb{E}[X_n\mathbf{1}_{\{T\ge n\}}]=\mathbb{E}X_1\Pr\{T\ge n\}$，求和得 $\mathbb{E}S_T=\mathbb{E}X_1\cdot\mathbb{E}T$。$\square$

!!! example "例 3.1（赌徒输光的期望时长）"
    设简单对称随机游走 $S_n=\sum_{i=1}^nX_i$，$X_i=\pm1$ 等概率，$S_0=0$。令 $T=\inf\{n:S_n=a\text{ 或 }S_n=-b\}$，$a,b>0$。求 $\mathbb{E}T$。

??? note "解答"
    由 $\mathbb{E}(S_{n+1}^2-S_n^2\mid\mathcal{F}_n)=1$ 知 $S_n^2-n$ 是鞅。$T$ 几乎必然有限且可验证可选抽样条件，故 $\mathbb{E}S_T^2=\mathbb{E}T$。而 $S_T$ 以概率 $b/(a+b)$ 取 $a$、以概率 $a/(a+b)$ 取 $-b$，故

    $$\mathbb{E}S_T^2=\frac{b}{a+b}a^2+\frac{a}{a+b}b^2=ab,\qquad\text{即}\quad\mathbb{E}T=ab.$$

    这符合直觉：离出发点越远，平均所需时间越长，且呈乘积增长。$\square$

使用可选抽样定理时必须注意停时的可积性或有界性。若 $T$ 无界，即使 $T<\infty$ 几乎必然，$\mathbb{E}M_T=\mathbb{E}M_0$ 也可能失效；常见的替代条件是 $\{M_{T\wedge n}\}$ 一致可积，或者 $T$ 有界。

## 4. 鞅收敛定理

!!! abstract "定理 4.1（鞅收敛定理）"
    设 $\{X_n\}$ 为下鞅，且 $\sup_n\mathbb{E}|X_n|\le K<\infty$，则存在可积随机变量 $X$，使 $X_n\to X$ 几乎必然，且 $\mathbb{E}|X|\le K$。特别地，非负鞅几乎必然收敛。

??? note "证明（思路）"
    **要证**：若 $\{X_n\}$ 为下鞅且 $\sup_n\mathbb{E}|X_n|\le K<\infty$，则 $X_n$ 几乎必然收敛到某个可积随机变量 $X$，且 $\mathbb{E}|X|\le K$。

    对任意 $a<b$，记 $N_n$ 为 $X_1,\dots,X_n$ 上穿区间 $[a,b]$ 的次数。**上穿不等式**给出 $\mathbb{E}N_n\le\frac{\mathbb{E}|X_n|+|a|}{b-a}\le\frac{K+|a|}{b-a}$。

    故 $\mathbb{E}N_\infty<\infty$，从而 $N_\infty<\infty$ 几乎必然。

    若 $X_n$ 不收敛，则存在 $a<b$ 使序列上穿 $[a,b]$ 无穷多次，这与 $N_\infty<\infty$ 矛盾。故 $X_n$ 几乎必然收敛到某个 $X$；由 Fatou 引理，$\mathbb{E}|X|\le\liminf\mathbb{E}|X_n|\le K$。$\square$

鞅收敛定理是概率论中许多极限定理的统一来源。对于非负鞅，极限 $X$ 自然非负；若还满足 $\sup_n\mathbb{E}M_n^p<\infty$（$p>1$），则可进一步得到 $L^p$ 收敛。分支过程、金融资产定价与统计中的似然比鞅都依赖这一定理。

上穿不等式是鞅收敛定理的核心：它把“振荡次数”的期望控制在一阶矩之内。只要 $\mathbb{E}|X_n|$ 有界，区间 $[a,b]$ 上的上穿次数就几乎必然有限；对所有有理端点取并，即得几乎必然收敛。

鞅收敛定理有两个常用推论：

- 非负鞅几乎必然收敛到某个非负可积随机变量；
- 若 $\sup_n\mathbb{E}M_n^2<\infty$，则收敛还在 $L^2$ 中成立。

## 5. 应用：分支过程

**分工**：分支过程的路径计数、母函数迭代与最小根判别在[随机游走与分支过程](random-walk.md)第 4–5 节有完整展开；本节作为鞅论的应用重述同一结论，详细推导以该页为准。

!!! abstract "定义 5.1（Galton–Watson 分支过程）"
    设 $Z_{n,i}$（$n\ge0$，$i\ge1$）独立同分布、取非负整数值，$X_0=1$，并递归定义

    $$X_{n+1}=\sum_{i=1}^{X_n}Z_{n,i}.$$

    则称 $\{X_n\}$ 为**分支过程**（branching process），$X_n$ 为第 $n$ 代个体数，$Z_{n,i}$ 为第 $n$ 代第 $i$ 个个体产生的后代数。记 $\mu=\mathbb{E}Z_{1,1}$，$\varphi(s)=\mathbb{E}s^{Z_{1,1}}$ 为后代分布的概率母函数。

    由随机和公式，$\mathbb{E}X_{n+1}=\mu\mathbb{E}X_n$，故 $\mathbb{E}X_n=\mu^n$；且 $M_n=\mu^{-n}X_n$ 是鞅（$\mu>0$ 时）。

!!! abstract "定理 5.1（灭绝概率）"
    设 $0<p_0=\Pr\{Z=0\}<1$，$\mu=\mathbb{E}Z$。灭绝概率 $q=\lim_{n\to\infty}\Pr\{X_n=0\}$ 是方程 $\varphi(s)=s$ 在 $[0,1]$ 上的最小非负根；并且 $q=1$ 当且仅当 $\mu\le1$。

??? note "证明"
    **要证**：$q=\lim_{n\to\infty}\Pr\{X_n=0\}$ 是方程 $\varphi(s)=s$ 在 $[0,1]$ 上的最小非负根，且 $q=1$ 当且仅当 $\mu\le1$。

    记 $q_n=\Pr\{X_n=0\}$。由 $X_n$ 的概率母函数 $\varphi_n=\varphi\circ\varphi_{n-1}$ 得 $q_n=\varphi(q_{n-1})$，且 $q_n$ 单调递增（因 $\varphi$ 在 $[0,1]$ 上递增、$\varphi(0)=p_0>0$）。故 $q=\lim q_n$ 存在且 $q=\varphi(q)$。

    设 $x$ 为方程任一非负根。由 $q_1=\varphi(0)<\varphi(x)=x$ 及 $\varphi$ 的单调性，归纳得 $q_n<x$，故 $q\le x$，即 $q$ 是最小根。

    若 $\mu\le1$，$\varphi$ 在 $1$ 处的导数 $\varphi'(1)=\mu\le1$，凸函数 $\varphi(s)$ 在 $[0,1]$ 上位于直线 $y=s$ 上方或与之相切，故除 $s=1$ 外无交点，$q=1$。

    若 $\mu>1$，$\varphi'(1)>1$，由凸性，$\varphi(s)=s$ 在 $(0,1)$ 内有解，最小根 $q<1$。$\square$

!!! example "例 5.1（Poisson 后代分布）"
    设每个个体产生的后代数服从参数 $\lambda=2$ 的 Poisson 分布。求灭绝概率。

??? note "解答"
    $\varphi(s)=e^{2(s-1)}$。方程 $s=e^{2(s-1)}$ 在 $[0,1]$ 上有根 $s=1$ 与 $s\approx0.203$。由 $\mu=2>1$，最小根为灭绝概率，故 $q\approx0.203$；群体以约 $79.7\%$ 的概率增长到无穷。$\square$

对分支过程，$\operatorname{Var}X_{n+1}=\mu^2\operatorname{Var}X_n+\sigma^2\mu^n$（$\sigma^2=\operatorname{Var}Z$），迭代可得 $\operatorname{Var}X_n=\sigma^2\mu^{n-1}(1+\mu+\dots+\mu^{n-1})$。当 $\mu<1$ 时 $\operatorname{Var}X_n=\sigma^2\mu^{n-1}(1-\mu^n)/(1-\mu)\to0$，群体规模最终为 $0$；当 $\mu>1$ 时方差随 $\mu^{2n}$ 爆发，灭绝与小概率爆发并存。

$\mu=1$ 称为**临界分支过程**：此时 $\mathbb{E}X_n=1$ 对一切 $n$ 成立，但 $X_n$ 仍以概率 $1$ 灭绝，灭绝时间有限而期望为无穷；平均规模被极少数“爆发”的轨道拉高。这再次说明“期望收敛”与“几乎必然收敛”是两种不同的收敛。

## 6. 补偿与分解

许多过程减去其“可预测的累积强度”后成为鞅，这一操作称为**补偿**（compensation）。Poisson 过程 $N(t)$ 的补偿是 $N(t)-\lambda t$；Brown 运动本身是鞅，而 $W^2(t)-t$ 也是鞅。对一般下鞅，Doob 分解把它写成鞅与可预测增过程之和。

补偿思想在保险与金融中尤其重要：把平均增长剥离后，剩下的才是不可预测的随机波动，也就是真正的“公平游戏”。这也解释了为什么鞅定价要求贴现后的价格过程为鞅。

补偿的常见例子有：

- Poisson 补偿：$N(t)-\lambda t$ 是鞅；
- 方差补偿：$W^2(t)-t$ 与 $(\sum_{i=1}^nX_i)^2-n\sigma^2$ 都是鞅。

## 例题

!!! example "例 7.1（Doob 鞅）"
    设 $Y$ 可积，$\{\mathcal{F}_n\}$ 为信息流，$M_n=\mathbb{E}(Y\mid\mathcal{F}_n)$。证明 $\{M_n\}$ 是鞅，并说明其极限。

??? note "解答"
    由塔性质，对 $n\ge0$，

    $$\mathbb{E}(M_{n+1}\mid\mathcal{F}_n)=\mathbb{E}[\mathbb{E}(Y\mid\mathcal{F}_{n+1})\mid\mathcal{F}_n]=\mathbb{E}(Y\mid\mathcal{F}_n)=M_n,$$

    故 $\{M_n\}$ 是鞅。它是非负鞅（若 $Y\ge0$）或可积鞅，由鞅收敛定理与 Lévy 上扬定理，几乎必然且 $L^1$ 收敛到 $\mathbb{E}(Y\mid\mathcal{F}_\infty)$，其中 $\mathcal{F}_\infty=\sigma(\bigcup_n\mathcal{F}_n)$。$\square$

## 习题

1. 设 $\{M_n\}$ 为鞅，$T$ 为有界停时。证明 $\mathbb{E}M_T=\mathbb{E}M_0$。
2. 设 $X_1,X_2,\dots$ 独立同分布，$\mathbb{E}X_1=1$，$T$ 为停时且 $\mathbb{E}T<\infty$。利用 Wald 等式求 $\mathbb{E}\sum_{n=1}^T X_n$。
3. 设 $\{X_n\}$ 为 Galton–Watson 分支过程，$\mu=\mathbb{E}Z<1$。证明 $\mathbb{E}X_n\to0$，并由此说明灭绝概率为 $1$。
4. 举例说明：停时 $T$ 无界时，$\mathbb{E}M_T=\mathbb{E}M_0$ 可能不成立。

??? note "习题答案"
    **1.** 由定理 3.1 直接得到。

    **2.** $\mathbb{E}\sum_{n=1}^T X_n=\mathbb{E}T\cdot\mathbb{E}X_1=\mathbb{E}T$。

    **3.** $\mathbb{E}X_n=\mu^n\to0$，故 $\Pr\{X_n\ge1\}\le\mathbb{E}X_n\to0$，于是 $\Pr\{X_n=0\}\to1$，灭绝概率为 $1$，与定理 5.1 中 $\mu\le1$ 的结论一致。

    **4.** 设 $M_n$ 为从 $0$ 出发的对称随机游走，$T=\inf\{n:M_n=1\}$。则 $T<\infty$ a.s.，但 $\mathbb{E}T=\infty$，且 $M_T=1\ne M_0=0$，故无界停时下等式失效。

## 相关页面

- 先修：[随机过程引论](basics.md)、[随机游走与分支过程](random-walk.md)
- 后续：[Brown 运动](brownian.md)的鞅性、[Poisson 过程](poisson.md)的补偿过程
- 对照：[Markov 链](markov-chain.md)的吸收概率、[平稳过程](stationary.md)、[连续时间 Markov 链与生灭过程](continuous-markov.md)

# 鞅过程

鞅（martingale）把“公平游戏”形式化为条件期望的不变性：在已知当前信息的条件下，下一时刻的期望等于当前值。本页从信息流与条件期望出发，定义鞅与停时，给出可选抽样定理（optional sampling theorem）、Wald 等式和鞅收敛定理，并把它们用于分支过程。

!!! tip "前置与后续"
    前置：[随机过程引论](basics.md)第 4 节的条件期望；[随机游走与分支过程](random-walk.md)第 4–5 节的分支过程。
    后续：[Brown 运动](brownian.md)的鞅性；[Poisson 过程](poisson.md)的补偿过程。
    对照：[Markov 链](markov-chain.md)的吸收概率；[平稳过程](stationary.md)的时间相依结构。

## 1. 信息流与条件期望

**分工**：条件期望的定义与塔性质见[随机过程引论](basics.md)第 4 节；这里只用信息流语言重述其运算性质，并约定 $\mathbf{1}_A$ 表示事件 $A$ 的指示函数。

!!! abstract "定义 1.1（信息流与适应过程）"
    设 $(\Omega,\mathcal{F},P)$ 为概率空间，$\{\mathcal{F}_n,n\ge0\}$ 为 $\mathcal{F}$ 的一列子 $\sigma$ 域。若

    (i) $\mathcal{F}_0\subseteq\mathcal{F}_1\subseteq\cdots$，

    则称 $\{\mathcal{F}_n\}$ 为**信息流**（filtration）。若随机序列 $\{X_n,n\ge0\}$ 满足 $X_n$ 关于 $\mathcal{F}_n$ 可测（$n\ge0$），则称 $\{X_n\}$ **适应**（adapted）于 $\{\mathcal{F}_n\}$。

    给定 $\{X_n\}$，其**自然信息流**为 $\mathcal{F}_n=\sigma(X_0,\dots,X_n)$。

信息流记录时刻 $n$ 已知的信息，自然信息流对应只观测到 $X_0,\dots,X_n$ 的决策者；鞅与停时均相对指定的信息流而言。当 $X$ 平方可积时，$\mathbb{E}(X\mid\mathcal{G})$ 是 $X$ 在 $\mathcal{G}$ 可测平方可积变量所成子空间上的正交投影，也是均方意义下的最佳预报。

!!! abstract "命题 1.1（条件期望的运算性质）"
    设 $X,Y$ 可积，$\mathcal{G}\subseteq\mathcal{F}$ 为 $\sigma$ 域。则

    (i) 线性：对 $a,b\in\mathbb{R}$，$\mathbb{E}(aX+bY\mid\mathcal{G})=a\mathbb{E}(X\mid\mathcal{G})+b\mathbb{E}(Y\mid\mathcal{G})$；

    (ii) 若 $X$ 与 $\mathcal{G}$ 独立，则 $\mathbb{E}(X\mid\mathcal{G})=\mathbb{E}X$；

    (iii) 若 $Z$ 关于 $\mathcal{G}$ 可测且有界，则 $\mathbb{E}(ZX\mid\mathcal{G})=Z\mathbb{E}(X\mid\mathcal{G})$。

??? note "推导"
    **目标**：验证 (i)–(iii) 满足条件期望的定义：关于 $\mathcal{G}$ 可测，且在 $\mathcal{G}$ 的每个事件上与相应随机变量有相同积分。

    **第一步**（线性）：$a\mathbb{E}(X\mid\mathcal{G})+b\mathbb{E}(Y\mid\mathcal{G})$ 关于 $\mathcal{G}$ 可测且可积；对 $A\in\mathcal{G}$，由条件期望的定义，

    $$\mathbb{E}\big[(a\mathbb{E}(X\mid\mathcal{G})+b\mathbb{E}(Y\mid\mathcal{G}))\mathbf{1}_A\big]=a\mathbb{E}[X\mathbf{1}_A]+b\mathbb{E}[Y\mathbf{1}_A]=\mathbb{E}[(aX+bY)\mathbf{1}_A].$$

    **第二步**（独立性）：常数 $\mathbb{E}X$ 关于 $\mathcal{G}$ 可测；由 $X$ 与 $\mathcal{G}$ 独立，

    $$\mathbb{E}[X\mathbf{1}_A]=\mathbb{E}X\,P(A)=\mathbb{E}\big[(\mathbb{E}X)\mathbf{1}_A\big]\qquad(A\in\mathcal{G}).$$

    **第三步**（取出已知因子）：先设 $Z=\mathbf{1}_B$（$B\in\mathcal{G}$）。对 $A\in\mathcal{G}$，

    $$\mathbb{E}\big[Z\,\mathbb{E}(X\mid\mathcal{G})\mathbf{1}_A\big]=\mathbb{E}[X\mathbf{1}_{A\cap B}]=\mathbb{E}[ZX\mathbf{1}_A].$$

    对 $\mathcal{G}$ 可测的简单函数 $Z$ 线性叠加；对一般有界 $Z$ 用简单函数一致逼近并取极限。

    **结论**：三条性质均成立。$\square$

## 2. 鞅、下鞅与上鞅

!!! abstract "定义 2.1（鞅、下鞅与上鞅）"
    设 $\{M_n,n\ge0\}$ 适应于信息流 $\{\mathcal{F}_n\}$，且 $M_n$ 可积（$\mathbb{E}|M_n|<\infty$，$n\ge0$）。若对一切 $n\ge0$，

    $$\mathbb{E}(M_{n+1}\mid\mathcal{F}_n)=M_n,$$

    则称 $\{M_n\}$ 为**鞅**（martingale）；把等号改为 $\ge$ 或 $\le$，分别称为**下鞅**（submartingale）与**上鞅**（supermartingale）。

    对 $n\ge1$，称 $Z_n=M_n-M_{n-1}$ 为**鞅差**（martingale difference），它满足 $\mathbb{E}(Z_n\mid\mathcal{F}_{n-1})=0$。

鞅是“公平游戏”的数学表述：已知到 $n$ 时刻的信息，下一时刻的期望仍等于当前值。取期望得 $\mathbb{E}M_n=\mathbb{E}M_0$；零均值独立同分布部分和与条件期望 $\mathbb{E}(Y\mid\mathcal{F}_n)$（$Y$ 可积，Doob 鞅）都是典型例子。

!!! abstract "命题 2.1（鞅差的方差分解）"
    设 $\{M_n\}$ 为鞅，$\mathbb{E}M_n^2<\infty$（$n\ge0$），令 $Z_n=M_n-M_{n-1}$。则 $\mathbb{E}M_n=\mathbb{E}M_0$，当 $i<j$ 时 $\mathbb{E}(Z_iZ_j)=0$，且

    $$\operatorname{Var}M_n=\operatorname{Var}M_0+\sum_{i=1}^{n}\mathbb{E}Z_i^2;$$

    特别地，$\{\operatorname{Var}M_n\}$ 单调不减。

??? note "推导"
    **目标**：证明鞅差的正交性、方差公式与方差的单调性。

    **已知**：$\mathbb{E}(Z_n\mid\mathcal{F}_{n-1})=0$，$Z_n$ 关于 $\mathcal{F}_n$ 可测且平方可积；$M_n=M_0+\sum_{i=1}^{n}Z_i$。

    **第一步**（均值与正交性）：由 $\mathbb{E}Z_i=0$ 得 $\mathbb{E}M_n=\mathbb{E}M_0$。当 $i<j$ 时，$Z_i$ 关于 $\mathcal{F}_i\subseteq\mathcal{F}_{j-1}$ 可测；对它的有界截断用“取出已知因子”（命题 1.1(iii)），再由 $\mathbb{E}|Z_iZ_j|<\infty$（Cauchy–Schwarz）与控制收敛得

    $$\mathbb{E}(Z_iZ_j)=\mathbb{E}\big[Z_i\mathbb{E}(Z_j\mid\mathcal{F}_{j-1})\big]=0.$$

    同理 $\mathbb{E}[(M_0-\mathbb{E}M_0)Z_i]=0$（$M_0$ 关于 $\mathcal{F}_0$ 可测）。

    **第二步**（方差分解）：展开 $(M_n-\mathbb{E}M_0)^2$，所有交叉项的期望为 $0$，故

    $$\operatorname{Var}M_n=\mathbb{E}(M_n-\mathbb{E}M_0)^2=\operatorname{Var}M_0+\sum_{i=1}^{n}\mathbb{E}Z_i^2.$$

    **第三步**（单调性）：上式右端随 $n$ 增加而增加，故 $\operatorname{Var}M_n$ 单调不减。

    **结论**：正交性与方差公式成立。$\square$

## 3. 停时与可选抽样定理

!!! abstract "定义 3.1（停时）"
    设 $\{\mathcal{F}_n\}$ 为信息流，$T$ 为取值于 $\{0,1,2,\dots\}\cup\{\infty\}$ 的随机变量。若对每个 $n\ge0$，

    $$\{T\le n\}\in\mathcal{F}_n,$$

    则称 $T$ 为关于 $\{\mathcal{F}_n\}$ 的**停时**（stopping time）；等价地，$\{T=n\}\in\mathcal{F}_n$。

停时是只依据已发生的信息就能判断是否已经发生的时刻。对任一适应序列 $\{X_n\}$ 与状态集合 $B$，首达时间（hitting time）$T_B=\inf\{n:X_n\in B\}$ 满足 $\{T_B\le n\}=\{\exists k\le n:X_k\in B\}\in\mathcal{F}_n$，故是停时；末次访问时间需要未来轨道，一般不是停时。

!!! abstract "定理 3.1（可选抽样定理，有界停时）"
    设 $\{M_n\}$ 为鞅，$T$ 为关于同一信息流的停时且存在常数 $N$ 使 $T\le N$，则

    $$\mathbb{E}M_T=\mathbb{E}M_0.$$

    若 $\{M_n\}$ 为下鞅，则 $\mathbb{E}M_T\ge\mathbb{E}M_0$。

??? note "证明"
    **要证**：在 $T\le N$ 下 $\mathbb{E}M_T=\mathbb{E}M_0$；下鞅情形成立相应的不等式。

    **已知**：$\{T\ge n\}=\{T\le n-1\}^c\in\mathcal{F}_{n-1}$，对鞅 $\mathbb{E}(M_n-M_{n-1}\mid\mathcal{F}_{n-1})=0$，对下鞅该条件期望非负。

    **第一步**（分解）：由 $T\le N$，

    $$M_T=M_0+\sum_{n=1}^{T}(M_n-M_{n-1})=M_0+\sum_{n=1}^{N}(M_n-M_{n-1})\mathbf{1}_{\{T\ge n\}}.$$

    **第二步**（逐项取期望）：由命题 1.1(iii) 与鞅差条件，

    $$\mathbb{E}\big[(M_n-M_{n-1})\mathbf{1}_{\{T\ge n\}}\big]=\mathbb{E}\big[\mathbf{1}_{\{T\ge n\}}\mathbb{E}(M_n-M_{n-1}\mid\mathcal{F}_{n-1})\big]=0.$$

    下鞅时右端逐项非负。对 $n$ 求和并取期望，鞅情形得 $\mathbb{E}M_T=\mathbb{E}M_0$，下鞅情形得 $\mathbb{E}M_T\ge\mathbb{E}M_0$。

    **结论**：定理成立。$\square$

若 $T$ 无界，则上述等式需额外控制（如 $\{M_n\}$ 有界且 $T<\infty$ 几乎必然）；仅有 $T<\infty$ 几乎必然不足以保证 $\mathbb{E}M_T=\mathbb{E}M_0$。

!!! abstract "定理 3.2（Wald 等式）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mathbb{E}|X_1|<\infty$，$T$ 为关于自然信息流的停时且 $\mathbb{E}T<\infty$。则

    $$\mathbb{E}\Big[\sum_{n=1}^{T}X_n\Big]=\mathbb{E}T\cdot\mathbb{E}X_1.$$

??? note "证明"
    **要证**：在所述条件下，$\mathbb{E}\big[\sum_{n=1}^{T}X_n\big]=\mathbb{E}T\cdot\mathbb{E}X_1$。

    **已知**：$\{T\ge n\}\in\mathcal{F}_{n-1}$ 且与 $X_n$ 独立；$\sum_{n=1}^{\infty}\Pr\{T\ge n\}=\mathbb{E}T$；$\mathbb{E}|X_1|<\infty$，$\mathbb{E}T<\infty$。

    **第一步**（可积性）：记 $S_T=\sum_{n=1}^{T}X_n=\sum_{n=1}^{\infty}X_n\mathbf{1}_{\{T\ge n\}}$。由独立性，

    $$\mathbb{E}|S_T|\le\sum_{n=1}^{\infty}\mathbb{E}|X_n|\Pr\{T\ge n\}=\mathbb{E}|X_1|\sum_{n=1}^{\infty}\Pr\{T\ge n\}=\mathbb{E}|X_1|\mathbb{E}T<\infty.$$

    **第二步**（交换求和）：由上式可交换期望与无穷和，又 $\mathbb{E}[X_n\mathbf{1}_{\{T\ge n\}}]=\mathbb{E}X_1\Pr\{T\ge n\}$，故

    $$\mathbb{E}S_T=\mathbb{E}X_1\sum_{n=1}^{\infty}\Pr\{T\ge n\}=\mathbb{E}T\cdot\mathbb{E}X_1.$$

    **结论**：Wald 等式成立。$\square$

## 4. 鞅收敛定理

!!! abstract "定理 4.1（鞅收敛定理）"
    设 $\{X_n\}$ 为下鞅且 $\sup_n\mathbb{E}|X_n|\le K<\infty$。则存在可积随机变量 $X$，使 $X_n\to X$ 几乎必然，且 $\mathbb{E}|X|\le K$。特别地，非负鞅几乎必然收敛。

??? note "证明（思路）"
    **要证**：在 $\sup_n\mathbb{E}|X_n|\le K$ 下，下鞅 $\{X_n\}$ 几乎必然收敛到可积的 $X$，且 $\mathbb{E}|X|\le K$。

    **已知**：对 $a<b$，记 $N_n$ 为 $X_1,\dots,X_n$ 从区间 $[a,b]$ 下方穿到上方的次数；上穿不等式给出 $\mathbb{E}N_n\le(\mathbb{E}|X_n|+|a|)/(b-a)$。

    **第一步**（上穿次数有限）：由 $\mathbb{E}|X_n|\le K$ 得 $\mathbb{E}N_n\le(K+|a|)/(b-a)$，对 $n$ 一致有界。令 $n\to\infty$，由单调收敛得 $\mathbb{E}N_\infty<\infty$，故 $N_\infty<\infty$ 几乎必然。

    **第二步**（几乎必然收敛）：若 $X_n$ 不收敛，则存在有理数 $a<b$ 使上穿 $[a,b]$ 无穷多次，与 $N_\infty<\infty$ 几乎必然矛盾，故 $X_n$ 几乎必然收敛到某极限 $X$。

    **第三步**（可积性）：由 Fatou 引理，$\mathbb{E}|X|\le\liminf_n\mathbb{E}|X_n|\le K$，故 $X$ 可积且有限。

    **结论**：定理成立。$\square$

非负鞅自动满足定理条件：$\mathbb{E}|X_n|=\mathbb{E}X_0$；此时极限 $X\ge0$，由证明中的 Fatou 步骤有 $\mathbb{E}X\le\mathbb{E}X_0$。

## 5. 应用：分支过程

**分工**：Galton–Watson 过程的母函数迭代与灭绝概率的最小根判别见[随机游走与分支过程](random-walk.md)第 4–5 节；本节只补充均值过程 $M_n=\mu^{-n}Z_n$ 的鞅结构与次临界灭绝。

!!! abstract "定义 5.1（Galton–Watson 分支过程）"
    设 $\{X_{n,i}:n\ge0,i\ge1\}$ 独立同分布、取非负整数值，记 $\mu=\mathbb{E}X_{1,1}$。令 $Z_0=1$，递归定义

    $$Z_{n+1}=\sum_{i=1}^{Z_n}X_{n,i}.$$

    则称 $\{Z_n,n\ge0\}$ 为**Galton–Watson 分支过程**（branching process），$Z_n$ 为第 $n$ 代个体数，$X_{n,i}$ 为第 $n$ 代第 $i$ 个个体产生的后代数。

后代繁衍在各代、各个体间独立同分布，因此给定 $Z_n$ 后，$Z_{n+1}$ 只是 $Z_n$ 个独立副本之和。

!!! abstract "定理 5.1（均值的鞅结构与次临界灭绝）"
    在定义 5.1 下设 $0<\mu<\infty$，记 $\mathcal{F}_n=\sigma(Z_0,\dots,Z_n)$。则

    (i) $\mathbb{E}Z_n=\mu^n$；

    (ii) $M_n=\mu^{-n}Z_n$ 是关于 $\{\mathcal{F}_n\}$ 的非负鞅；

    (iii) 若 $\mu<1$，则 $\Pr\{\exists\,n:Z_n=0\}=1$。

??? note "证明"
    **要证**：在 $0<\mu<\infty$ 下，(i)–(iii) 成立。

    **已知**：给定 $Z_n$ 后 $Z_{n+1}$ 是 $Z_n$ 个独立同分布后代之和；后代与 $\mathcal{F}_n$ 独立。

    **第一步**（条件期望）：由后代与 $\mathcal{F}_n$ 独立，$\mathbb{E}(Z_{n+1}\mid\mathcal{F}_n)=\mathbb{E}(Z_{n+1}\mid Z_n)=Z_n\mu$，故 $\mathbb{E}Z_n=\mu^n$。

    **第二步**（鞅性）：于是

    $$\mathbb{E}(M_{n+1}\mid\mathcal{F}_n)=\mu^{-(n+1)}\mathbb{E}(Z_{n+1}\mid\mathcal{F}_n)=\mu^{-(n+1)}\mu Z_n=M_n,$$

    且 $M_n\ge0$，故 $\{M_n\}$ 为非负鞅。

    **第三步**（次临界灭绝）：若 $\mu<1$，由 Markov 不等式 $\Pr\{Z_n\ge1\}\le\mathbb{E}Z_n=\mu^n\to0$。事件 $\{Z_n=0\}$ 随 $n$ 递增，其并即 $\{\exists n:Z_n=0\}$，故灭绝概率为 $1$。

    **结论**：定理成立。$\square$

临界 $\mu=1$ 时 $\mathbb{E}Z_n\equiv1$ 而 $Z_n\to0$ 几乎必然，超临界 $\mu>1$ 时灭绝概率为小于 $1$ 的最小根（见[随机游走与分支过程](random-walk.md)第 5 节）；这正是期望与几乎必然收敛的差别。

## 例题

!!! example "例 6.1（赌徒输光的期望时长）"
    设 $\xi_1,\xi_2,\dots$ 独立同分布，$\Pr\{\xi_i=1\}=\Pr\{\xi_i=-1\}=\frac12$，$S_n=\sum_{i=1}^n\xi_i$，$S_0=0$。令 $T=\inf\{n:S_n=2\text{ 或 }S_n=-3\}$，并记 $T\wedge n=\min(T,n)$。求 $\mathbb{E}T$。

??? note "解答"
    由一维对称随机游走的常返性（见[随机游走与分支过程](random-walk.md)第 3 节），$T<\infty$ 几乎必然。关于自然信息流 $\mathcal{F}_n=\sigma(\xi_1,\dots,\xi_n)$，$S_n$ 与 $S_n^2-n$ 都是鞅：后者满足

    $$\mathbb{E}(S_{n+1}^2-S_n^2\mid\mathcal{F}_n)=\mathbb{E}(\xi_{n+1}^2+2S_n\xi_{n+1}\mid\mathcal{F}_n)=1.$$

    对每个 $n$，$T\wedge n$ 是有界停时；由定理 3.1 应用于 $S_n$ 与 $S_n^2-n$，

    $$\mathbb{E}S_{T\wedge n}=0,\qquad \mathbb{E}S_{T\wedge n}^2=\mathbb{E}(T\wedge n).$$

    因为 $|S_{T\wedge n}|\le3$，由控制收敛得 $\mathbb{E}S_T=0$；而 $S_T$ 只取 $2$ 与 $-3$，故 $2p-3(1-p)=0$，即 $p=\Pr\{S_T=2\}=\frac35$。

    令 $n\to\infty$，左边由单调收敛、右边由控制收敛，得

    $$\mathbb{E}T=\lim_{n\to\infty}\mathbb{E}(T\wedge n)=\lim_{n\to\infty}\mathbb{E}S_{T\wedge n}^2=\mathbb{E}S_T^2=\frac35\cdot4+\frac25\cdot9=6.$$

    无界停时通过有界截断 $T\wedge n$ 处理，关键是 $S_{T\wedge n}$ 对所有 $n$ 有界。$\square$

!!! example "例 6.2（次临界 Poisson 分支过程）"
    设分支过程的后代数 $X_{n,i}\sim\mathrm{Poisson}(\frac12)$，$Z_0=1$。求 $\mathbb{E}Z_n$、灭绝概率，并估计 $\Pr\{Z_n\ge1\}$。

??? note "解答"
    $\mu=\frac12$。由定理 5.1(i)、(iii)，$\mathbb{E}Z_n=2^{-n}$，灭绝概率为 $1$。由 Markov 不等式，

    $$\Pr\{Z_n\ge1\}\le\mathbb{E}Z_n=2^{-n}.$$

    于是 $M_n=2^nZ_n$ 的期望恒为 $1$，但由灭绝概率为 $1$ 可知 $M_n\to0$ 几乎必然；期望序列不反映灭绝，原因是被稀有的大值轨道拉高。$\square$

## 习题

1. 设 $\{M_n\}$ 为非负鞅，$M_0=1$，$T=\inf\{n:M_n\ge2\}$。证明对每个 $n$，$\Pr\{T\le n\}\le\frac12$，并由此说明 $\Pr\{T<\infty\}\le\frac12$。
2. 设 $S_n$ 为从 $0$ 出发的对称随机游走，$T=\inf\{n:S_n=1\}$。验证 $T$ 是停时；证明 $T<\infty$ 几乎必然且 $\mathbb{E}T=\infty$，并指出 $\mathbb{E}S_T\ne\mathbb{E}S_0$。

??? note "习题答案"
    **1.** 对每个 $n$，$T\wedge n$ 是有界停时，由定理 3.1 得 $\mathbb{E}M_{T\wedge n}=1$。在 $\{T\le n\}$ 上 $M_{T\wedge n}=M_T\ge2$，在其余事件上 $M_{T\wedge n}\ge0$，故 $1\ge2\Pr\{T\le n\}$，即 $\Pr\{T\le n\}\le\frac12$。令 $n\to\infty$，事件 $\{T\le n\}$ 递增到 $\{T<\infty\}$，故其概率不超过 $\frac12$。

    **2.** $T$ 是首达时间，故为停时。由[随机游走与分支过程](random-walk.md)第 2–3 节，对称随机游走常返，$T<\infty$ 几乎必然；若 $\mathbb{E}T<\infty$，由 Wald 等式（定理 3.2）得 $\mathbb{E}S_T=\mathbb{E}T\cdot\mathbb{E}\xi_1=0$，与 $S_T=1$ 矛盾，故 $\mathbb{E}T=\infty$。此时 $T$ 无界，$\mathbb{E}S_T=1\ne0=\mathbb{E}S_0$。

## 相关页面

- 先修：[随机游走与分支过程](random-walk.md)（分支过程的完整推导）。
- 后续：[Brown 运动](brownian.md)（鞅性）。
- 对照：[连续时间 Markov 链与生灭过程](continuous-markov.md)（连续时间对照）。

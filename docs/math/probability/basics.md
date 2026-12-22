# 随机过程引论

随机过程研究一族随时间演变的随机变量。本页建立全区的共同语言：随机过程与有限维分布、均值与协方差函数、独立增量过程、Gauss 过程以及条件期望；后续的 Poisson 过程、Markov 链与 Brown 运动都在这一框架下展开。

!!! tip "前置与后续"
    前置：随机变量、分布与矩见[概率论基础](foundations.md)。
    后续：先读[Poisson 过程](poisson.md)、[Markov 链](markov-chain.md)与[Brown 运动](brownian.md)，再对照[平稳过程](stationary.md)与[鞅过程](martingale.md)。

## 1. 随机过程与有限维分布

!!! abstract "定义 1.1（随机过程）"
    设 $T$ 为非空参数集（index set），$(\Omega,\mathcal{F},P)$ 为概率空间，$S$ 为状态空间（state space）。对每个 $t\in T$，在 $(\Omega,\mathcal{F},P)$ 上给定取值于 $S$ 的随机变量 $X(t)$，称 $\{X(t),t\in T\}$ 为**随机过程**（stochastic process）。当 $T=\{0,1,2,\dots\}$ 时记 $\{X_n,n\ge0\}$，称为离散参数过程；当 $T$ 为区间时记 $\{X(t),t\ge0\}$，称为连续参数过程。固定 $\omega\in\Omega$，映射 $t\mapsto X(t,\omega)$ 称为**样本轨道**（sample path）。

$S$ 可数时称为离散状态过程，否则为连续状态过程。固定 $t$ 看随机变量 $X(t)$ 的分布、固定 $\omega$ 看一条轨道，是研究过程的两个互补视角；过程的特征在于不同时刻随机变量之间的相依结构。

!!! abstract "定义 1.2（有限维分布族）"
    对任意 $n\ge1$ 与 $t_1,\dots,t_n\in T$，称

    $$F_{t_1,\dots,t_n}(x_1,\dots,x_n)=\Pr\{X(t_1)\le x_1,\dots,X(t_n)\le x_n\}$$

    为过程的 $n$ 维分布；全体 $\{F_{t_1,\dots,t_n}\}$ 称为**有限维分布族**（family of finite-dimensional distributions）。

有限维分布族记录任意有限个时刻的联合概率规律；一维分布的全体不能确定不同时刻之间的相依关系。

!!! abstract "定理 1.1（有限维分布族的对称性与相容性）"
    设 $\{F_{t_1,\dots,t_n}\}$ 为过程 $\{X(t),t\in T\}$ 的有限维分布族。则

    (i) **对称性**：对 $\{1,\dots,n\}$ 的任一置换 $(i_1,\dots,i_n)$，

    $$F_{t_{i_1},\dots,t_{i_n}}(x_{i_1},\dots,x_{i_n})=F_{t_1,\dots,t_n}(x_1,\dots,x_n);$$

    (ii) **相容性**：当 $m<n$ 时，令后 $n-m$ 个坐标 $x_{m+1},\dots,x_n\to+\infty$，则 $F_{t_1,\dots,t_n}$ 的极限等于 $F_{t_1,\dots,t_m}(x_1,\dots,x_m)$。

??? note "证明"
    **要证**：有限维分布族满足 (i) 对称性与 (ii) 相容性。

    **第一步**（对称性）：置换只改变事件 $\{X(t_{i_1})\le x_{i_1},\dots,X(t_{i_n})\le x_{i_n}\}$ 中条件的书写顺序，事件本身不变，故二者概率相等。

    **第二步**（相容性）：对每个 $k>m$，$X(t_k)$ 取实数值，故 $\Pr\{X(t_k)\le x_k\}\to1$（$x_k\to+\infty$）。固定前 $m$ 个坐标，逐个令 $x_{m+1},\dots,x_n\to+\infty$，由概率的单调连续性，联合概率退化为前 $m$ 个事件同时发生的概率，即 $F_{t_1,\dots,t_m}(x_1,\dots,x_m)$。

    **结论**：有限维分布族满足对称性与相容性。$\square$

Kolmogorov 相容性定理断言，任意满足这两条的分布族都存在一个随机过程与之对应；因此研究过程可以先研究其有限维分布族。

!!! abstract "定义 1.3（均值、方差、自相关与协方差函数）"
    设 $\{X(t),t\in T\}$ 满足 $\mathbb{E}|X(t)|^2<\infty$ 对一切 $t\in T$ 成立（二阶矩过程）。定义

    $$\mu_X(t)=\mathbb{E}X(t),\qquad \sigma_X^2(t)=\operatorname{Var}X(t),$$

    $$r_X(s,t)=\mathbb{E}[X(s)X(t)],\qquad R_X(s,t)=\operatorname{Cov}(X(s),X(t)),$$

    分别称为过程的**均值函数**（mean function）、**方差函数**、**自相关函数**（autocorrelation function）与**协方差函数**（covariance function）。

由定义直接得到 $R_X(s,t)=r_X(s,t)-\mu_X(s)\mu_X(t)$ 与 $R_X(t,t)=\sigma_X^2(t)$。均值函数刻画过程的中心趋势，协方差函数刻画两个时刻取值的线性相依强度；一维分布不足以提供这一信息。

!!! abstract "定理 1.2（协方差函数的性质）"
    对二阶矩过程 $\{X(t),t\in T\}$，其协方差函数 $R_X$ 满足：

    (i) **对称性**：$R_X(s,t)=R_X(t,s)$；

    (ii) **有界性**：$|R_X(s,t)|\le\sqrt{R_X(s,s)R_X(t,t)}$；

    (iii) **非负定性**：对任意 $t_1,\dots,t_n\in T$ 与 $b_1,\dots,b_n\in\mathbb{R}$，有 $\sum_{i=1}^n\sum_{j=1}^n b_ib_jR_X(t_i,t_j)\ge0$。

??? note "证明"
    **要证**：协方差函数满足 (i) 对称性、(ii) 有界性与 (iii) 非负定性。

    **第一步**（对称性）：协方差满足 $\operatorname{Cov}(X(s),X(t))=\operatorname{Cov}(X(t),X(s))$，故 $R_X(s,t)=R_X(t,s)$。

    **第二步**（有界性）：对 $X(s)-\mu_X(s)$ 与 $X(t)-\mu_X(t)$ 用 Cauchy–Schwarz 不等式，得

    $$|R_X(s,t)|^2\le\mathbb{E}(X(s)-\mu_X(s))^2\,\mathbb{E}(X(t)-\mu_X(t))^2=R_X(s,s)R_X(t,t).$$

    **第三步**（非负定性）：令 $Z=\sum_{i=1}^n b_i(X(t_i)-\mu_X(t_i))$，则

    $$0\le\operatorname{Var}Z=\sum_{i=1}^n\sum_{j=1}^n b_ib_jR_X(t_i,t_j).$$

    **结论**：$R_X$ 满足对称性、有界性与非负定性。$\square$

由定理 1.2(iii)，矩阵 $\Sigma=(R_X(t_i,t_j))_{n\times n}$ 对称半正定，称为过程的**协方差矩阵**（covariance matrix）。

## 2. 独立增量过程

!!! abstract "定义 2.1（独立增量与平稳增量）"
    设 $\{X(t),t\ge0\}$ 是状态空间为 $\mathbb{R}$、初值 $X(0)=0$ 的随机过程。若对任意 $0\le t_1<t_2<\cdots<t_n$，增量

    $$X(t_2)-X(t_1),\ X(t_3)-X(t_2),\ \dots,\ X(t_n)-X(t_{n-1})$$

    相互独立，则称 $\{X(t)\}$ 为**独立增量过程**（independent increment process）；若另外对任意 $t_1,t_2\ge0$ 与 $h>0$，$X(t_1+h)-X(t_1)$ 与 $X(t_2+h)-X(t_2)$ 同分布，则称过程有**平稳增量**（stationary increments）。

独立增量刻画不交时间区间上变化的相互独立性，平稳增量刻画增量分布对时间平移的不变性，两者互不蕴含，需分别验证。Markov 性（见[Markov 链](markov-chain.md)）只要求给定现在状态后未来与过去条件独立，也不等于增量独立。

!!! abstract "命题 2.1（平稳增量过程的均值函数）"
    设 $\{X(t),t\ge0\}$ 是二阶矩存在、具有平稳增量的随机过程，记 $\mu_X(t)=\mathbb{E}X(t)$，$g(t)=\mu_X(t)-\mu_X(0)$。若 $g$ 可测，则存在常数 $c$，使对一切 $t\ge0$ 有 $\mu_X(t)=\mu_X(0)+ct$。

??? note "推导"
    **目标**：证明 $\mu_X(t)=\mu_X(0)+ct$，即均值函数是 $t$ 的线性函数。

    **第一步**（化归加性方程）：对 $s,t\ge0$，由平稳增量，$X(s+t)-X(s)$ 与 $X(t)-X(0)$ 同分布，取期望得

    $$\mu_X(s+t)-\mu_X(s)=\mu_X(t)-\mu_X(0),$$

    即 $g(s+t)=g(s)+g(t)$。

    **第二步**（解方程）：$g$ 可测且满足 Cauchy 加性函数方程；由可测加性函数必为线性的标准结论，$g(t)=ct$，其中 $c=g(1)=\mu_X(1)-\mu_X(0)$。

    **结论**：$\mu_X(t)=\mu_X(0)+ct$。$\square$

这说明平稳增量将均值随时间的变化限制为匀速漂移。

!!! abstract "命题 2.2（独立增量过程的协方差函数）"
    设 $\{X(t),t\ge0\}$ 是 $X(0)=0$、二阶矩存在的独立增量过程，$R_X(s,t)=\operatorname{Cov}(X(s),X(t))$ 为其协方差函数。则对任意 $s,t\ge0$，

    $$R_X(s,t)=\operatorname{Var}X(\min\{s,t\}).$$

??? note "推导"
    **目标**：证明 $R_X(s,t)=\operatorname{Var}X(\min\{s,t\})$。

    **第一步**（$s\le t$）：由 $X(t)=X(s)+[X(t)-X(s)]$ 与独立增量性，$X(t)-X(s)$ 与 $X(s)=X(s)-X(0)$ 独立，故

    $$R_X(s,t)=\operatorname{Cov}(X(s),X(s))+\operatorname{Cov}(X(s),X(t)-X(s))=\operatorname{Var}X(s).$$

    **第二步**（$s>t$）：由对称性 $R_X(s,t)=R_X(t,s)$ 并用第一步，得 $R_X(s,t)=\operatorname{Var}X(t)$。

    **结论**：合并两种情形即得 $R_X(s,t)=\operatorname{Var}X(\min\{s,t\})$。$\square$

因此独立增量过程的协方差只由较早时刻的方差决定，后续 Poisson 过程与 Brown 运动的协方差函数都由此计算。

## 3. Gauss 过程

!!! abstract "定义 3.1（Gauss 过程）"
    设 $\{X(t),t\ge0\}$ 为状态空间为 $\mathbb{R}$ 的随机过程。若对任意 $n\ge1$ 与 $t_1,\dots,t_n\ge0$，随机向量 $(X(t_1),\dots,X(t_n))$ 服从 $n$ 维正态分布，则称 $\{X(t)\}$ 为**Gauss 过程**（Gaussian process）。

因此每个 $X(t)$ 服从一维正态分布，而有限维向量由多元正态分布描述。后续的 Brown 运动就是重要的 Gauss 过程，见[Brown 运动](brownian.md)。

!!! abstract "定理 3.1（Gauss 过程由均值与协方差决定）"
    设 $\{X(t),t\ge0\}$ 为 Gauss 过程，均值函数为 $\mu_X(t)$，协方差函数为 $R_X(s,t)$。则对任意 $n\ge1$ 与 $t_1,\dots,t_n\ge0$，向量 $\mathbf{X}=(X(t_1),\dots,X(t_n))^T$ 的分布由

    $$\boldsymbol{\mu}=(\mu_X(t_1),\dots,\mu_X(t_n))^T,\qquad \Sigma=(R_X(t_i,t_j))_{n\times n}$$

    唯一确定。

??? note "证明"
    **要证**：$\mathbf{X}$ 的 $n$ 维正态分布只依赖均值向量 $\boldsymbol{\mu}$ 与协方差矩阵 $\Sigma$。

    **第一步**（非退化情形）：若 $\Sigma$ 正定，则 $\mathbf{X}$ 的密度为

    $$f(\mathbf{x})=(2\pi)^{-n/2}(\det\Sigma)^{-1/2}\exp\Big\{-\frac12(\mathbf{x}-\boldsymbol{\mu})^T\Sigma^{-1}(\mathbf{x}-\boldsymbol{\mu})\Big\},$$

    其中只出现 $\boldsymbol{\mu}$ 与 $\Sigma$，故分布由它们确定。

    **第二步**（退化情形）：若 $\Sigma$ 奇异，在 $\Sigma$ 的零特征值方向上 $\mathbf{X}-\boldsymbol{\mu}$ 几乎必然为零，过程退化到 $\Sigma$ 的列空间上的低维正态分布，其密度仍只由 $\boldsymbol{\mu}$ 与 $\Sigma$ 决定。

    **结论**：无论 $\Sigma$ 是否奇异，$\mathbf{X}$ 的分布都由 $\boldsymbol{\mu}$ 与 $\Sigma$ 唯一确定。$\square$

于是两个 Gauss 过程只要均值函数与协方差函数相同，其任意有限维分布就相同；Gauss 过程的全部有限维分布都由这两个函数决定。

## 4. 条件期望

!!! abstract "定义 4.1（条件期望）"
    设 $(\Omega,\mathcal{F},P)$ 为概率空间，$X$ 为其上可积随机变量，$\mathcal{G}\subseteq\mathcal{F}$ 为 $\sigma$ 域。称满足以下两条的可积随机变量 $Z$ 为 $X$ 给定 $\mathcal{G}$ 的**条件期望**（conditional expectation），记 $\mathbb{E}(X\mid\mathcal{G})$：

    (i) $Z$ 关于 $\mathcal{G}$ 可测；

    (ii) 对任意 $A\in\mathcal{G}$，$\mathbb{E}[Z\mathbf{1}_A]=\mathbb{E}[X\mathbf{1}_A]$。

    这样的 $Z$ 几乎必然唯一。对随机变量 $Y$，定义 $\mathbb{E}(X\mid Y)=\mathbb{E}(X\mid\sigma(Y))$，其中 $\sigma(Y)$ 为由 $Y$ 生成的 $\sigma$ 域。

条件期望是在已知信息 $\mathcal{G}$ 下对 $X$ 的平均；在平方可积情形它是 $\mathcal{G}$ 可测变量空间上的正交投影，因而是最佳均方预报，投影解释见[鞅过程](martingale.md)第 1 节。

!!! abstract "定理 4.1（全期望公式与塔性质）"
    设 $X$ 可积，$\mathcal{G}\subseteq\mathcal{H}\subseteq\mathcal{F}$ 为 $\sigma$ 域。则

    $$\mathbb{E}\big[\mathbb{E}(X\mid\mathcal{H})\mid\mathcal{G}\big]=\mathbb{E}(X\mid\mathcal{G}),\qquad \mathbb{E}\big[\mathbb{E}(X\mid\mathcal{H})\big]=\mathbb{E}X.$$

    前者称为塔性质（tower property），后者是全期望公式。

??? note "证明"
    **要证**：对 $\mathcal{G}\subseteq\mathcal{H}\subseteq\mathcal{F}$，$\mathbb{E}[\mathbb{E}(X\mid\mathcal{H})\mid\mathcal{G}]=\mathbb{E}(X\mid\mathcal{G})$，且 $\mathbb{E}[\mathbb{E}(X\mid\mathcal{H})]=\mathbb{E}X$。

    **第一步**（可积性与可测性）：令 $Y=\mathbb{E}(X\mid\mathcal{H})$，$Z=\mathbb{E}(X\mid\mathcal{G})$。由定义 4.1，$Y,Z$ 可积，$Z$ 关于 $\mathcal{G}$ 可测。

    **第二步**（积分等式）：对任意 $A\in\mathcal{G}\subseteq\mathcal{H}$，由定义 4.1(ii) 得 $\mathbb{E}[Y\mathbf{1}_A]=\mathbb{E}[X\mathbf{1}_A]$；再由 $Y$ 的条件期望定义得 $\mathbb{E}[\mathbb{E}(Y\mid\mathcal{G})\mathbf{1}_A]=\mathbb{E}[Y\mathbf{1}_A]$。所以 $\mathbb{E}(Y\mid\mathcal{G})$ 与 $Z$ 在 $\mathcal{G}$ 上满足同一组刻画条件，由几乎必然唯一性得 $\mathbb{E}(Y\mid\mathcal{G})=Z$。

    **第三步**（全期望公式）：在定义 4.1(ii) 中取 $A=\Omega$，得 $\mathbb{E}[\mathbb{E}(X\mid\mathcal{H})]=\mathbb{E}X$。

    **结论**：塔性质与全期望公式成立。$\square$

全期望公式把“先求条件期望再平均”化为“直接求期望”，是计算随机和的常用工具。

## 例题

!!! example "例 5.1（随机和的期望与方差）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mathbb{E}X_1=\mu$，$\operatorname{Var}X_1=\sigma^2$；$N$ 是与 $\{X_i\}$ 独立的非负整值随机变量，$Y=\sum_{i=1}^N X_i$（约定 $N=0$ 时 $Y=0$）。求 $\mathbb{E}Y$ 与 $\operatorname{Var}Y$，并代入 $\mu=2,\sigma^2=3$ 与 $\Pr\{N=0\}=\Pr\{N=2\}=\frac12$ 计算数值。

??? note "解答"
    由全期望公式与条件期望的线性性，

    $$\mathbb{E}(Y\mid N=n)=n\mu,\qquad \mathbb{E}Y=\mu\mathbb{E}N.$$

    再算二阶矩：$\mathbb{E}(Y^2\mid N=n)=n\sigma^2+n^2\mu^2$，故

    $$\mathbb{E}Y^2=\sigma^2\mathbb{E}N+\mu^2\mathbb{E}N^2,\qquad \operatorname{Var}Y=\sigma^2\mathbb{E}N+\mu^2\operatorname{Var}N.$$

    在给定数值下 $\mathbb{E}N=1$、$\mathbb{E}N^2=2$，故 $\mathbb{E}Y=2$，$\operatorname{Var}Y=3\cdot1+4\cdot(2-1)=7$。$\square$

## 习题

1. 设 $Z_1,Z_2$ 独立同分布 $N(0,\sigma^2)$，$\lambda\in\mathbb{R}$，令 $X(t)=Z_1\cos\lambda t+Z_2\sin\lambda t$（$t\ge0$）。求 $\mu_X(t)$ 与 $R_X(s,t)$，并说明 $\{X(t)\}$ 是 Gauss 过程。
2. 设 $X,Y$ 独立同分布，取非负整数值。对使 $\Pr\{X+Y=z\}>0$ 的 $z$，证明 $\mathbb{E}(X\mid X+Y=z)=\mathbb{E}(Y\mid X+Y=z)=\frac z2$。

??? note "习题答案"
    **1.** $\mu_X(t)=0$，$R_X(s,t)=\sigma^2\cos\lambda(t-s)$。对任意有限个时刻，向量 $(X(t_1),\dots,X(t_n))$ 是独立正态向量 $(Z_1,Z_2)$ 的线性变换，故服从多元正态分布，$\{X(t)\}$ 是 Gauss 过程。

    **2.** 给定 $X+Y=z$ 时交换 $X,Y$ 不改变事件与联合分布，故二者的条件分布相同、条件期望相等；由条件期望的线性性，它们之和为 $\mathbb{E}(X+Y\mid X+Y=z)=z$，故各为 $\frac z2$。

## 相关页面

- 先修：[概率论基础](foundations.md)、[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)
- 后续：[Poisson 过程](poisson.md)、[Markov 链](markov-chain.md)、[Brown 运动](brownian.md)
- 对照：[平稳过程](stationary.md)、[鞅过程](martingale.md)
- 工具：[母函数、特征函数与极限定理](generating-functions.md)、[随机游走与分支过程](random-walk.md)

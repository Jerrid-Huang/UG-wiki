# 随机过程引论

随机过程研究一族随时间演变的随机变量。本页建立全书共同的语言：随机过程与有限维分布、均值与协方差函数、独立增量过程、Gauss 过程，以及贯穿后续各章的条件期望工具。掌握这些概念，才能把 Poisson 过程、Markov 链、Brown 运动等具体模型放在同一框架下比较。

!!! tip "前置与后续"
    前置：概率论中的随机变量、联合分布、条件分布与矩母函数；记号可查[符号表](../../appendix/notation.md)。后续：[Poisson 过程](poisson.md)、[Brown 运动](brownian.md)、[鞅过程](martingale.md)，平稳性理论见[平稳过程](stationary.md)。

## 1. 随机过程与有限维分布

### 1.1 随机过程的定义

!!! abstract "定义 1.1（随机过程）"
    设 $T$ 为**参数集**（index set）。若对每个 $t\in T$ 都指定了同一个概率空间上的随机变量 $X(t)$，则称随机变量族 $\{X(t),t\in T\}$ 为**随机过程**（stochastic process）。$T$ 为有限集或可数集时称为**离散参数过程**（随机序列），否则称为**连续参数过程**。
    
    固定样本点 $\omega$，函数 $t\mapsto X(t,\omega)$ 称为一条**样本轨道**（sample path）；固定 $t$，$X(t)$ 的取值称为过程在时刻 $t$ 的**状态**（state），状态全体称为**状态空间**（state space）。

随机过程可以同时从两个角度看：横向固定 $\omega$ 得到一条可观测的轨道，纵向固定 $t$ 得到一个随机变量。后续讨论的 Markov 性、鞅性都是对“不同时刻的随机变量之间如何相依”的刻画。Brown 运动、随机游动、Poisson 计数过程都是典型例子。

按参数集与状态空间可以把过程分成四类：离散参数、离散状态（随机游动、Markov 链）；离散参数、连续状态（ARMA 时间序列）；连续参数、离散状态（Poisson 过程）；连续参数、连续状态（Brown 运动）。这种分类只是描述性的，同一个过程可以同时属于多种类型。

!!! abstract "定义 1.2（有限维分布族）"
    对任意 $n\ge1$ 与 $t_1,\dots,t_n\in T$，称
    
    $$F_{t_1,\dots,t_n}(x_1,\dots,x_n)=\Pr\{X(t_1)\le x_1,\dots,X(t_n)\le x_n\}$$
    
    为过程的 **$n$ 维分布**。全体有限维分布 $\{F_{t_1,\dots,t_n}\}$ 称为**有限维分布族**（family of finite-dimensional distributions）。它满足**对称性**：对 $\{1,\dots,n\}$ 的任一置换 $(i_1,\dots,i_n)$，
    
    $$F_{t_{i_1},\dots,t_{i_n}}(x_{i_1},\dots,x_{i_n})=F_{t_1,\dots,t_n}(x_1,\dots,x_n),$$
    
    以及**相容性**：当 $m<n$ 时，令后 $n-m$ 个坐标趋于 $+\infty$，$n$ 维分布退化为前 $m$ 维分布。

Kolmogorov 相容性定理指出：任意一族满足对称性与相容性的分布函数，必存在一个随机过程以它为有限维分布族。因此“构造过程”与“构造相容的有限维分布族”是等价的。这也说明有限维分布族完全决定了过程的全部概率结构。

!!! example "例 1.1（独立掷骰子）"
    设 $X_n$ 为第 $n$ 次独立掷一枚均匀六面骰子的点数，$n\ge1$。求 $\{X_n\}$ 的均值函数、方差函数与协方差函数。

??? note "解答"
    每次试验的分布相同，故 $\mathbb{E}X_n=3.5$，$\operatorname{Var}X_n=\frac{35}{12}$。不同次的试验相互独立，故当 $m\ne n$ 时
    
    $$R_X(m,n)=\operatorname{Cov}(X_m,X_n)=0,\qquad R_X(n,n)=\frac{35}{12}.$$
    
    有限维分布是各一维分布的乘积。$\square$

### 1.2 均值函数与协方差函数

!!! abstract "定义 1.3（均值、方差、自相关与协方差函数）"
    设 $\mathbb{E}|X(t)|^2<\infty$ 对一切 $t\in T$ 成立。称
    
    $$\mu_X(t)=\mathbb{E}X(t),\qquad \sigma_X^2(t)=\operatorname{Var}X(t),$$
    
    $$r_X(s,t)=\mathbb{E}[X(s)X(t)],\qquad R_X(s,t)=\operatorname{Cov}(X(s),X(t))$$
    
    分别为过程的**均值函数**（mean function）、**方差函数**、**自相关函数**（autocorrelation function）与**协方差函数**（covariance function）。由定义直接得到 $R_X(s,t)=r_X(s,t)-\mu_X(s)\mu_X(t)$，且 $R_X(t,t)=\sigma_X^2(t)$。

均值函数描述过程的“中心位置”随时间的漂移，协方差函数描述两个时刻取值的线性关联强度。只掌握一维分布不足以描述过程，因为一维分布不包含不同时刻之间的相依信息；协方差函数正是最常用的二阶相依度量。

!!! abstract "定理 1.1（协方差函数的性质）"
    对二阶矩过程 $\{X(t)\}$，其协方差函数 $R_X$ 满足：
    
    (i) **对称性**：$R_X(s,t)=R_X(t,s)$；
    
    (ii) **有界性**：$|R_X(s,t)|\le\sqrt{R_X(s,s)R_X(t,t)}$；
    
    (iii) **非负定性**：对任意 $t_1,\dots,t_n\in T$ 与实数 $b_1,\dots,b_n$，有 $\sum_{i=1}^n\sum_{j=1}^n b_ib_jR_X(t_i,t_j)\ge0$。

??? note "证明"
    **要证**：对任意 $s,t\in T$，(i) $R_X(s,t)=R_X(t,s)$；(ii) $|R_X(s,t)|\le\sqrt{R_X(s,s)R_X(t,t)}$；(iii) 对任意 $t_1,\dots,t_n\in T$ 与实数 $b_1,\dots,b_n$，有 $\sum_{i=1}^n\sum_{j=1}^n b_ib_jR_X(t_i,t_j)\ge0$。
    
    (i) 由协方差的对称性直接得到。
    
    (ii) 对随机变量 $X(s)-\mu_X(s)$ 与 $X(t)-\mu_X(t)$ 用 Cauchy–Schwarz 不等式：
    
    $$|R_X(s,t)|^2\le\mathbb{E}(X(s)-\mu_X(s))^2\cdot\mathbb{E}(X(t)-\mu_X(t))^2=R_X(s,s)R_X(t,t).$$
    
    (iii) 对任意实数 $b_1,\dots,b_n$，随机变量 $\sum_{i=1}^n b_i(X(t_i)-\mu_X(t_i))$ 的方差非负，即
    
    $$0\le\operatorname{Var}\Big(\sum_{i=1}^n b_i\big(X(t_i)-\mu_X(t_i)\big)\Big)=\sum_{i=1}^n\sum_{j=1}^n b_ib_jR_X(t_i,t_j).$$
    
    这正是非负定性。$\square$

非负定性是协方差函数的“身份证明”：一个二元函数若不对称或不非负定，就不可能成为某个二阶矩过程的协方差函数。平稳过程的相关函数还要满足更强的谱条件，见[平稳过程](stationary.md)。

对有限个时刻，协方差函数排成的矩阵 $\Sigma=(R_X(t_i,t_j))_{n\times n}$ 称为过程的**协方差矩阵**。由定理 1.1 它是对称半正定矩阵；反之，任意对称半正定矩阵都可作为某个正态随机向量的协方差矩阵。这一矩阵观点是把过程问题化为线性代数问题的重要桥梁。

## 2. 独立增量过程

!!! abstract "定义 2.1（独立增量过程与平稳增量）"
    若对任意 $t_1<t_2<\dots<t_n$，增量
    
    $$X(t_2)-X(t_1),\ X(t_3)-X(t_2),\ \dots,\ X(t_n)-X(t_{n-1})$$
    
    相互独立，则称 $\{X(t)\}$ 为**独立增量过程**（independent increment process）。若进一步对任意 $t_1,t_2$ 与 $h>0$，有 $X(t_1+h)-X(t_1)\stackrel{d}{=}X(t_2+h)-X(t_2)$，则称过程有**平稳增量**。

独立增量过程把“相依”压缩到最短的时间尺度：不相交区间上的变化互不影响。Poisson 过程与 Brown 运动都是独立增量过程，这也是它们成为随机过程两大基石的原因。

!!! abstract "命题 2.1（平稳增量过程的均值函数）"
    设 $\{X(t),t\ge0\}$ 是二阶矩存在、具有平稳增量的随机过程，记 $\mu_X(t)=\mathbb{E}X(t)$，$g(t)=\mu_X(t)-\mu_X(0)$。若 $g$ 可测，则存在常数 $c$，使对一切 $t\ge0$ 有
    
    $$\mu_X(t)=\mu_X(0)+ct,$$
    
    即均值函数是 $t$ 的线性函数。

??? note "推导"
    **目标**：证明 $\mu_X(t)=\mu_X(0)+ct$，即均值函数是 $t$ 的线性函数。
    
    对 $s<t$，由平稳增量可写
    
    $$\mathbb{E}X(t)-\mathbb{E}X(s)=\mathbb{E}X(t-s)-\mathbb{E}X(0).$$
    
    令 $g(t)=\mathbb{E}X(t)-\mathbb{E}X(0)$，则上式化为 $g(s+t)=g(s)+g(t)$。
    
    在 $g$ 可测的条件下，这个 Cauchy 型函数方程只有线性解 $g(t)=ct$，其中 $c=g(1)=\mathbb{E}X(1)-\mathbb{E}X(0)$。
    
    **结论**：$\mu_X(t)=\mu_X(0)+ct$，即均值函数是 $t$ 的线性函数。$\square$

对独立增量过程，任意有限维分布都可由各增量的分布唯一确定：把 $X(t_k)-X(t_1)$ 写成不相交区间增量之和，再由独立性，联合特征函数等于各增量特征函数之积。因此独立增量过程的研究重点是增量分布。

!!! abstract "命题 2.2（独立增量过程的协方差函数）"
    设 $\{X(t),t\ge0\}$ 是 $X(0)=0$、二阶矩存在的独立增量过程，$R_X(s,t)=\operatorname{Cov}(X(s),X(t))$ 为其协方差函数。则对任意 $s,t\ge0$，
    
    $$R_X(s,t)=\operatorname{Var}X(\min(s,t)).$$
    
    特别地 $R_X(t,t)=\operatorname{Var}X(t)$。

??? note "推导"
    **目标**：证明 $R_X(s,t)=\operatorname{Var}X(\min(s,t))$，即协方差只依赖两个时刻中较早的那一个。
    
    设 $X(0)=0$，二阶矩存在。对 $s<t$，把 $X(t)$ 分解为 $X(s)+[X(t)-X(s)]$。由独立增量性，$X(s)$ 与 $X(t)-X(s)$ 独立，故
    
    $$R_X(s,t)=\operatorname{Cov}(X(s),X(s))+\operatorname{Cov}(X(s),X(t)-X(s))=\operatorname{Var}X(s).$$
    
    对分割 $0=t_0<t_1<\dots<t_n=t$，令 $\Delta_i=X(t_i)-X(t_{i-1})$，则 $X(t)=\sum_i\Delta_i$，且各 $\Delta_i$ 两两不相关，于是
    
    $$\operatorname{Var}X(t)=\sum_{i=1}^n\operatorname{Var}\Delta_i=\sum_{i=1}^n\big[R_X(t_i,t_i)-2R_X(t_{i-1},t_i)+R_X(t_{i-1},t_{i-1})\big].$$
    
    **结论**：对 $s\le t$ 有 $R_X(s,t)=\operatorname{Var}X(s)$，由对称性即得 $R_X(s,t)=\operatorname{Var}X(\min(s,t))$；并且对任意分割 $0=t_0<t_1<\dots<t_n=t$，方差可写成 $\operatorname{Var}X(t)=\sum_{i=1}^n\big[R_X(t_i,t_i)-2R_X(t_{i-1},t_i)+R_X(t_{i-1},t_{i-1})\big]$。$\square$

!!! example "例 2.1（Poisson 过程的均值与协方差）"
    设 $\{N(t),t\ge0\}$ 是强度为 $\lambda$ 的 Poisson 过程：$N(0)=0$，有独立平稳增量，且 $N(t)\sim\mathrm{Poisson}(\lambda t)$。求 $\mu_N(t)$ 与 $R_N(s,t)$。

??? note "解答"
    由 Poisson 分布的性质，$\mathbb{E}N(t)=\operatorname{Var}N(t)=\lambda t$。对 $s\le t$，由命题 2.2 得 $R_N(s,t)=\operatorname{Var}N(s)=\lambda s$，故 $R_N(s,t)=\lambda\min(s,t)$。
    
    特别地 $R_N(t,t)=\lambda t$ 随 $t$ 增大，所以 Poisson 过程不是宽平稳过程。$\square$

## 3. Gauss 过程

!!! abstract "定义 3.1（Gauss 过程）"
    若随机过程 $\{X(t),t\in T\}$ 的任意有限维分布都是多元正态分布，即对任意 $n$ 与 $t_1,\dots,t_n$，向量 $(X(t_1),\dots,X(t_n))$ 服从 $n$ 维正态分布，则称其为 **Gauss 过程**（Gaussian process）。
    
    多元正态分布由均值向量与协方差矩阵唯一确定，因此 Gauss 过程的全部有限维分布由均值函数 $\mu_X(t)$ 与协方差函数 $R_X(s,t)$ 唯一确定。

Gauss 过程的重要性在于：二阶矩信息足以决定全部概率规律。许多常见的极限过程（Brown 运动、Brown 桥、平稳正态噪声）都是 Gauss 过程，因此对它们只需计算均值和协方差即可。

对 Gauss 过程，宽平稳与严平稳是等价的。事实上，若均值函数为常数、协方差函数只依赖于时间差，则任意有限维向量的均值向量与协方差矩阵在时间平移下不变，而多元正态分布由这两者唯一确定，故有限维分布平移不变。这条等价性使平稳性验证大为简化。

例如，标准 Brown 运动是 Gauss 过程，其均值函数为零、协方差函数为 $R_W(s,t)=\min(s,t)$；这一计算将在[Brown 运动](brownian.md)中反复使用。更一般地，Gauss 过程经过线性变换（如积分、线性滤波，以及在均方意义下存在的求导）后仍是 Gauss 过程，这使它在应用中特别便于处理。

## 4. 条件期望

!!! abstract "定义 4.1（条件期望）"
    设 $X$ 可积，$Y$ 为随机变量（或随机向量）。给定 $Y=y$ 时 $X$ 的**条件期望**（conditional expectation）定义为
    
    $$\mathbb{E}(X\mid Y=y)=\int x\,dF(x\mid y),$$
    
    其中 $F(x\mid y)$ 为条件分布函数；离散情形即为 $\sum_x x\Pr(X=x\mid Y=y)$。不固定 $y$ 时，$\mathbb{E}(X\mid Y)$ 是随机变量 $g(Y)$。
    
    更一般地，给定信息 $\sigma$ 域 $\mathcal{F}$，$\mathbb{E}(X\mid\mathcal{F})$ 是满足以下两条的几乎必然唯一的可积随机变量：它关于 $\mathcal{F}$ 可测，且对任意 $A\in\mathcal{F}$ 有 $\mathbb{E}[\mathbb{E}(X\mid\mathcal{F})\mathbf{1}_A]=\mathbb{E}[X\mathbf{1}_A]$。

条件期望是“在已知信息下对未知量作最佳平均”的数学表达。它的基本性质包括：线性性、$X$ 与 $\mathcal{F}$ 独立时 $\mathbb{E}(X\mid\mathcal{F})=\mathbb{E}X$、塔性质（平滑性）以及“取出已知因子”。这些性质是[鞅过程](martingale.md)全部理论的出发点。

条件期望还有一条重要的最优化含义：在所有关于 $Y$ 可测的平方可积函数 $\varphi(Y)$ 中，$\varphi(Y)=\mathbb{E}(X\mid Y)$ 使均方误差 $\mathbb{E}[X-\varphi(Y)]^2$ 达到最小。因此条件期望就是基于信息 $Y$ 对 $X$ 的**最佳均方预报**，这是回归分析与滤波理论的起点。

!!! abstract "定理 4.1（全期望公式）"
    设 $X$ 可积，$Y$ 为随机变量，则
    
    $$\mathbb{E}X=\mathbb{E}[\mathbb{E}(X\mid Y)].$$
    
    更一般地，若 $\mathcal{G}\subseteq\mathcal{F}$ 为两个信息集，则 $\mathbb{E}[\mathbb{E}(X\mid\mathcal{F})\mid\mathcal{G}]=\mathbb{E}(X\mid\mathcal{G})$。

??? note "证明"
    **要证**：$\mathbb{E}X=\mathbb{E}[\mathbb{E}(X\mid Y)]$；先对离散型 $X,Y$ 证明，一般情形由条件期望的定义（可测性与积分等式）得到。
    
    仅证离散情形。设 $Y$ 的取值为 $y_1,y_2,\dots$，则
    
    $$\mathbb{E}[\mathbb{E}(X\mid Y)]=\sum_k\mathbb{E}(X\mid Y=y_k)\Pr(Y=y_k)=\sum_k\sum_j x_j\Pr(X=x_j\mid Y=y_k)\Pr(Y=y_k).$$
    
    利用 $\Pr(X=x_j\mid Y=y_k)\Pr(Y=y_k)=\Pr(X=x_j,Y=y_k)$，先对 $k$ 求和得 $\sum_j x_j\Pr(X=x_j)=\mathbb{E}X$。一般情形由定义中的可测性与积分等式推出。$\square$

!!! example "例 4.1（条件分布是均匀分布）"
    独立重复投一枚正面概率为 $p$ 的硬币 $n$ 次。设 $S$ 为正面总次数，$T$ 为首次出现正面的试验序号。求 $\Pr(T=k\mid S=1)$。

??? note "解答"
    事件 $\{T=k,S=1\}$ 只含一个序列：前 $k-1$ 次均为反面、第 $k$ 次正面、其后全为反面，故概率为 $p(1-p)^{n-1}$。而 $\Pr(S=1)=np(1-p)^{n-1}$。因此
    
    $$\Pr(T=k\mid S=1)=\frac{p(1-p)^{n-1}}{np(1-p)^{n-1}}=\frac1n,\qquad k=1,\dots,n.$$
    
    即给定仅出现一次正面时，首次正面的位置在 $\{1,\dots,n\}$ 上均匀分布。$\square$

## 例题

!!! example "例 5.1（随机和的期望与方差）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mathbb{E}X_1=\mu$，$\operatorname{Var}X_1=\sigma^2$。设 $N$ 为非负整值随机变量，与 $\{X_i\}$ 独立，$Y=\sum_{i=1}^N X_i$（约定 $N=0$ 时 $Y=0$）。求 $\mathbb{E}Y$ 与 $\operatorname{Var}Y$。

??? note "解答"
    由全期望公式与条件期望的线性性，
    
    $$\mathbb{E}(Y\mid N=n)=n\mu,\qquad \mathbb{E}Y=\mathbb{E}[N\mu]=\mu\mathbb{E}N.$$
    
    再算二阶矩：$\mathbb{E}(Y^2\mid N=n)=n\sigma^2+n^2\mu^2$，故
    
    $$\mathbb{E}Y^2=\sigma^2\mathbb{E}N+\mu^2\mathbb{E}N^2,$$
    
    于是 $\operatorname{Var}Y=\sigma^2\mathbb{E}N+\mu^2\operatorname{Var}N$。$\square$

## 习题

1. 设 $Z_1,Z_2$ 独立，均服从 $N(0,\sigma^2)$，$\lambda$ 为实数，定义 $X(t)=Z_1\cos\lambda t+Z_2\sin\lambda t$。求均值函数与协方差函数，并判断它是否宽平稳。
2. 设 $\{X(t)\}$ 是二阶矩过程。证明：$\{X(t)\}$ 宽平稳当且仅当 $\mathbb{E}X(t)$ 与 $\mathbb{E}[X(t)X(t+h)]$ 都不依赖于 $t$。
3. 设 $X,Y$ 独立同分布且二阶矩有限。证明 $\mathbb{E}(X\mid X+Y=z)=\mathbb{E}(Y\mid X+Y=z)=z/2$。
4. 设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程，令 $Y(t)=N(t+1)-N(t)$。求 $\mathbb{E}Y(t)$ 与 $R_Y(s,t)$，并判断 $\{Y(t)\}$ 是否宽平稳。

??? note "习题答案"
    **1.** $\mathbb{E}X(t)=0$，$R_X(s,t)=\sigma^2\cos\lambda(t-s)$，只依赖 $t-s$，故宽平稳。
    
    **2.** 必要性由宽平稳定义直接得到。充分性：若均值为常数、$\mathbb{E}[X(t)X(t+h)]$ 与 $t$ 无关，则 $R_X(t,t+h)=\mathbb{E}[X(t)X(t+h)]-m^2$ 只依赖 $h$，按定义即宽平稳。
    
    **3.** 由对称性，给定 $X+Y=z$ 时 $X$ 与 $Y$ 的条件分布相同，故条件期望相等；又两者之和为 $z$，故各为 $z/2$。
    
    **4.** $\mathbb{E}Y(t)=\lambda$。对 $s\le t$，$Y(s)$ 与 $Y(t)$ 涉及区间 $[s,s+1]$ 与 $[t,t+1]$：当 $t-s\ge1$ 时不相交，协方差为 $0$；当 $0\le t-s<1$ 时公共区间长度为 $1-(t-s)$，故 $R_Y(s,t)=\lambda[1-(t-s)]$；$s>t$ 时对称。$R_Y$ 只依赖 $t-s$ 且均值为常数，故 $\{Y(t)\}$ 宽平稳。

## 相关页面

- 先修：[符号表](../../appendix/notation.md)、[集合与映射](../logic/preliminaries.md)
- 后续：[Poisson 过程](poisson.md)、[Markov 链](markov-chain.md)、[Brown 运动](brownian.md)
- 专题：[平稳过程](stationary.md)、[鞅过程](martingale.md)

## 教材出处

教材：*随机过程*（第三版），第 1 章“引论”，PDF p.13–24。

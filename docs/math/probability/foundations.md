# 概率论基础

概率论把「重复观察中稳定出现的比例」变成可计算的对象。本组三页按「公理 → 随机变量 → 极限」递进，依次说明概率如何定义、事件如何变成实数、以及怎样用几个数概括分布并取极限。本页是全组入口，给出阅读顺序、结构关系、易错点与常用结论速查。

!!! tip "前置与后续"
    前置：集合运算与映射（[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)）；级数收敛与求和（[无穷级数与傅里叶展开](../calculus/series.md)）；定积分与重积分（[重积分与场论公式](../calculus/multiple-integrals.md)）。
    后续：随机过程的语言见[随机过程引论](basics.md)；母函数与特征函数的完整理论见[母函数、特征函数与极限定理](generating-functions.md)；具体模型见 [Poisson 过程](poisson.md) 与 [Markov 链](markov-chain.md)。

## 本页内容

| 页面 | 一句话内容 |
| :--- | :--- |
| [概率空间与条件概率](foundations-axioms.md) | 样本空间、事件域与概率公理；概率的基本性质与连续性；古典概型、几何概型与容斥公式；条件概率、全概率公式、Bayes 公式与独立性 |
| [随机变量与常见分布](foundations-random-variables.md) | 随机变量与分布函数；离散型、连续型与密度；单调变换的密度公式；二项、泊松、均匀、指数、正态五个分布；二项到泊松与正态标准化 |
| [矩、大数律与中心极限定理](foundations-moments-limits.md) | 期望与 LOTUS；方差、协方差与相关系数；Chebyshev 不等式；弱大数律；中心极限定理 |

## 三层结构

三页的依赖是紧的：第二页的分布函数以第一页的事件概率为定义，第三页的 Chebyshev 不等式只用到第二页定义的方差，所以只能按此顺序读。

- **第一层：把可能性写成集合。** 样本空间与事件域把「或、且、非」翻译成集合运算，三条公理把事件映成 $[0,1]$ 中的数，记作 $P$；条件概率按已知信息缩小样本空间，Bayes 公式是同一个联合概率的两种写法。
- **第二层：把事件写成不等式。** 随机变量让 $X\le x$ 成为事件，概率由此变成分布函数 $F_X(x)=P(X\le x)$；离散与连续分别用分布列与密度计算，五个常用分布覆盖主要模型。
- **第三层：用几个数概括分布，再取极限。** 期望与方差刻画中心与散布，二阶矩已足以推出 Chebyshev 不等式与弱大数律；标准化和的分布收敛到正态，即中心极限定理。

## 四个易错点

以下四条是组内反复出现的陷阱，每条都配反例或定量对照。

- 概率为零的事件未必是不可能事件：在正方形内均匀投一点，落在给定直线上的概率为 $0$，而该事件非空；只有有限等可能情形下「概率为零」才等价于「不可能」。
- 两两独立不推出相互独立：掷两枚均匀硬币，记 $A$、$B$ 分别为第一、二枚正面，$C$ 为两枚同面（$AB$ 表示 $A\cap B$），则 $P(A)=P(B)=P(C)=1/2$，且 $P(AB)=P(AC)=P(BC)=1/4$，但 $P(ABC)=1/4\ne1/8=P(A)P(B)P(C)$。
- 不相关不推出独立：取 $X\sim U(-1,1)$（$(-1,1)$ 上的均匀分布）、$Y=X^2$，由于 $X$ 的期望与 $X^3$ 的期望都为 $0$，$X$ 与 $Y$ 的协方差为 $0$，故相关系数为 $0$；但 $P(Y\le1/4\mid|X|>1/2)=0$，而 $P(Y\le1/4)=1/2$。
- Chebyshev 上界必然保守：投掷均匀硬币 $n$ 次，要求正面频率与 $1/2$ 的误差不超过 $0.01$ 且概率至少 $0.95$，Chebyshev 给出 $n\ge50000$，用中心极限定理估得约 $n\ge9604$，相差约 $5.2$ 倍；它只用二阶矩、不问分布形状。

## 常用结论速查

下表汇总三层中最常用的结论；记 $\mathbb{E}$、$\operatorname{Var}$ 分别为期望与方差，其中 $X$ 为相应随机变量，$\mu=\mathbb{E}X$、$\sigma^2=\operatorname{Var}X$，$\bar X_n=\frac1n\sum_{i=1}^nX_i$，$\to$ 与 $\Rightarrow$ 分别表示依概率收敛与依分布收敛，$N(0,1)$ 为标准正态分布，$B(n,p)$ 为 $n$ 次独立重复试验、单次成功概率为 $p$ 的二项分布；弱大数律与中心极限定理两行设 $X_1,X_2,\dots$ 独立同分布且 $0<\sigma^2<\infty$。

| 工具 | 表达式 | 详见 |
| :--- | :--- | :--- |
| 条件概率与独立性 | $P(A\mid B)=P(AB)/P(B)$（$P(B)>0$，$AB=A\cap B$）；$P(AB)=P(A)P(B)$ 时称 $A$ 与 $B$ 独立 | [概率空间与条件概率](foundations-axioms.md) |
| 全概率公式 | $P(A)=\sum_iP(B_i)P(A\mid B_i)$，$\{B_i\}$ 为样本空间的一个划分且各 $P(B_i)>0$ | [概率空间与条件概率](foundations-axioms.md) |
| Bayes 公式 | $P(B_j\mid A)=\dfrac{P(B_j)P(A\mid B_j)}{\sum_iP(B_i)P(A\mid B_i)}$（沿用上行的划分，$P(A)>0$） | [概率空间与条件概率](foundations-axioms.md) |
| 二项分布的矩 | $X\sim B(n,p)$ 时 $\mathbb{E}X=np$、$\operatorname{Var}X=np(1-p)$ | [随机变量与常见分布](foundations-random-variables.md) |
| Chebyshev 不等式 | $P(\lvert X-\mu\rvert\ge\varepsilon)\le\sigma^2/\varepsilon^2$（$\varepsilon>0$，$\sigma^2<\infty$） | [矩、大数律与中心极限定理](foundations-moments-limits.md) |
| 弱大数律 | $P(\lvert\bar X_n-\mu\rvert\ge\varepsilon)\le\sigma^2/(n\varepsilon^2)\to0$（$\varepsilon>0$），故 $\bar X_n\to\mu$ | [矩、大数律与中心极限定理](foundations-moments-limits.md) |
| 中心极限定理 | $\dfrac{\sum_{i=1}^nX_i-n\mu}{\sigma\sqrt n}\Rightarrow N(0,1)$ | [矩、大数律与中心极限定理](foundations-moments-limits.md) |

## 例题

!!! example "例 1.1（三层结构各取一步）"
    某射手每次射击命中率为 $0.3$，各次射击相互独立，共射击 $10$ 次，记 $X$ 为命中次数。(1) 已知前 $2$ 次至少命中 $1$ 次，求这 $2$ 次都命中的条件概率；(2) 求 $P(X=2)$；(3) 求 $\mathbb{E}X$ 与 $\operatorname{Var}X$，并用 Chebyshev 不等式给出 $P(\lvert X-3\rvert\ge2)$ 的上界，与真实值比较。

??? note "解答"
    (1) 记 $A=\{\text{前 }2\text{ 次至少命中 }1\text{ 次}\}$、$C=\{\text{前 }2\text{ 次都命中}\}$。由独立性，$P(C)=0.3^2=0.09$，$P(A)=1-(1-0.3)^2=0.51$；又 $C\subset A$，故 $P(C\mid A)=P(C)/P(A)=0.09/0.51\approx0.1765$。
    
    (2) 由 $X\sim B(10,0.3)$，$P(X=2)=\binom{10}{2}(0.3)^2(0.7)^8=45\times0.09\times0.057648\approx0.2335$。
    
    (3) 二项分布的期望与方差为 $\mathbb{E}X=np=3$、$\operatorname{Var}X=np(1-p)=2.1$。由 Chebyshev，$P(\lvert X-3\rvert\ge2)\le2.1/4=0.525$；真实值为 $1-P(X=2)-P(X=3)-P(X=4)\approx1-0.2335-0.2668-0.2001=0.2996$，上界约为真实值的 $1.75$ 倍，Chebyshev 上界确实保守。

## 相关页面

- 先修：[测度与积分](../real-analysis/measure-integral.md)：把「概率 = 测度」讲清楚的严格框架。
- 后续：[随机过程引论](basics.md)：随机变量族、均值与协方差函数、条件期望。
- 后续：[母函数、特征函数与极限定理](generating-functions.md)：特征函数的一般理论、四种收敛与极限定理的完整证明。
- 后续：[Poisson 过程](poisson.md)：泊松分布在随机点过程上的展开。
- 后续：[Markov 链](markov-chain.md)：从独立同分布走向有记忆的相依结构。

# 概率论基础

概率论处理的是「在重复观察中稳定出现的比例」。要把它变成一门可计算的学科，只需要三样东西：一个装下所有可能结果的集合、一族可以谈论概率的事件、以及三条把事件与数值绑在一起的公理。此后的一切——条件概率、随机变量、常见分布、期望方差、极限定理——都是这三条规则加上微积分的推论。

!!! tip "前置与后续"
    前置：集合运算与映射（[集合与映射](../logic/preliminaries.md)）；级数收敛与求和（[数项级数](../calculus/series.md)）；定积分与重积分（[重积分](../calculus/multiple-integrals.md)）。
    后续：随机过程的语言见[随机过程引论](basics.md)；母函数与特征函数的完整理论见[母函数、特征函数与极限定理](generating-functions.md)；具体模型见 [Poisson 过程](poisson.md) 与 [Markov 链](markov-chain.md)。

## 1. 样本空间与概率公理

把「可能性」组织成集合，是为了能用集合运算表达「或」「且」「非」：$A\cup B$ 表示至少一个发生，$AB$（即 $A\cap B$）表示同时发生，$A^c$ 表示不发生。有了这套翻译，概率就只是一个从事件到 $[0,1]$ 的函数。

!!! abstract "定义 1.1（样本空间、事件域与概率）"
    一次试验全部可能结果的集合 $\Omega$ 称为**样本空间**，元素 $\omega$ 称为**样本点**。$\Omega$ 的一族子集 $\mathcal{F}$ 若包含 $\Omega$、对取补封闭、对可列并封闭，则称为**事件域**（$\sigma$ 代数），其中的集合称为**事件**。定义在 $\mathcal{F}$ 上的集函数 $P$ 若满足

    (i) 非负性 $P(A)\ge0$；(ii) 规范性 $P(\Omega)=1$；(iii) 可列可加性：当 $A_1,A_2,\dots$ 两两不交时 $P\big(\bigcup_{i\ge1}A_i\big)=\sum_{i\ge1}P(A_i)$，

    则称 $P$ 为**概率**，三元组 $(\Omega,\mathcal{F},P)$ 称为**概率空间**。

要求对**可列**并封闭，是为了让「极限事件」（如 $\limsup A_n$）也有概率，这正是大数律与连续性的技术前提。

!!! abstract "定理 1.1（概率的基本性质）"
    设 $P$ 为概率，则 (i) $P(\varnothing)=0$；(ii) 有限可加性：$A_1,\dots,A_n$ 两两不交时 $P(\bigsqcup_{i\le n}A_i)=\sum_{i\le n}P(A_i)$；(iii) $P(A^c)=1-P(A)$；(iv) $A\subset B$ 时 $P(B\setminus A)=P(B)-P(A)$，特别 $P(A)\le P(B)$；(v) $P(A\cup B)=P(A)+P(B)-P(AB)$。

??? note "证明"
    **要证**：对任意事件 $A,B$，(i)–(v) 成立。

    **已知**：(1) 定义 1.1 的 (i)(ii)(iii)；(2) 当 $A\subset B$ 时 $B=A\sqcup(B\setminus A)$，其中 $B\setminus A=B\cap A^c$。

    **第一步**（算 $P(\varnothing)$）：把 $\Omega$ 写成不交并 $\Omega=\Omega\sqcup\varnothing\sqcup\varnothing\sqcup\cdots$，用可列可加性得 $1=P(\Omega)=P(\Omega)+\sum_{i\ge1}P(\varnothing)$。右端是一个有限数加上若干非负数之和，故 $P(\varnothing)=0$。

    **第二步**（有限可加）：把 $A_1,\dots,A_n$ 后面补上可列多个 $\varnothing$，得到的族仍两两不交且并为 $\bigsqcup_{i\le n}A_i$，用可列可加性与第一步：$P(\bigsqcup_{i\le n}A_i)=\sum_{i\le n}P(A_i)+\sum_{i>n}P(\varnothing)=\sum_{i\le n}P(A_i)$，这就是 (ii)。

    **第三步**（补与差）：由 $\Omega=A\sqcup A^c$ 与 (ii) 得 $1=P(A)+P(A^c)$，即 (iii)；再由 (2) 与 (ii) 得 $P(B)=P(A)+P(B\setminus A)$，移项即 (iv)，非负性给 $P(A)\le P(B)$。

    **第四步**（加法公式）：把 $A\cup B$ 拆成不交并 $A\sqcup(B\setminus A)$，用 (ii) 与第三步的 (iv)：$P(A\cup B)=P(A)+P(B)-P(AB)$。

    **结论**：(i)–(v) 成立。$\square$

可列可加性的另一件礼物是**连续性**：若 $A_1\subset A_2\subset\cdots$ 且 $\bigcup_n A_n=A$，令 $B_n=A_n\setminus A_{n-1}$（$A_0=\varnothing$），则各 $B_n$ 不交、$A=\bigsqcup_nB_n$，于是 $P(A)=\sum_nP(B_n)=\lim_nP(A_n)$；递减列取补（$P(A_n^c)\to P(A^c)$）给出上连续。第 3 节分布函数的右连续性就靠它。

落到具体模型上，最常用的两条路是数个数与量面积。**古典概型**假定样本点有限且等可能，于是 $P(A)=|A|/|\Omega|$；**几何概型**假定 $\Omega$ 是 $\mathbb{R}^d$ 中测度有限的区域、样本点等可能地落在任何位置，于是

$$P(A)=\frac{m(A)}{m(\Omega)},\qquad m\ \text{为 Lebesgue 测度}.$$

两者都是合法概率：前者的公理性就是求和的分配律与交换律，后者的公理性直接是测度的可列可加性（测度论的基础见[测度与积分](../real-analysis/measure-integral.md)）。注意几何概型中概率为零的事件不必是空集——在正方形内投一点，落在一条给定直线上的概率为 $0$，而该事件非空；「零概率」与「不可能」只在有限等可能情形下才重合。

数个数时最常用的工具是容斥：

$$P\Big(\bigcup_{i=1}^{n}A_i\Big)=\sum_iP(A_i)-\sum_{i<j}P(A_iA_j)+\cdots+(-1)^{n-1}P(A_1\cdots A_n).$$

把它用在「第 $i$ 个人取回自己的帽子」这 $n$ 个事件上：指定 $k$ 个人都取对的概率是 $(n-k)!/n!$，代入容斥得「无人取对」的概率 $\sum_{k=0}^{n}(-1)^k/k!$，随 $n\to\infty$ 趋于 $e^{-1}$（级数写法见[数项级数](../calculus/series.md)）。

## 2. 条件概率、全概率公式与 Bayes 公式
**动机**：一旦知道 $B$ 已经发生，样本空间的有效范围就从 $\Omega$ 缩小到 $B$，概率必须在这块缩小后的范围上重新归一化。

!!! abstract "定义 2.1（条件概率）"
    设 $P(B)>0$，对任意事件 $A$ 称

    $$P(A\mid B)=\frac{P(AB)}{P(B)}$$

    为 $B$ 发生条件下 $A$ 的**条件概率**。固定 $B$ 后 $P(\cdot\mid B)$ 仍是概率：三条公理逐条成立，其中可列可加性只需把每个 $P$ 换成 $P(\cdot\mid B)$，公分母 $P(B)>0$ 可以整体提出，非负性与规范性分别来自 $P(AB)\ge0$ 与 $P(\Omega B)/P(B)=1$。

!!! abstract "定理 2.1（乘法公式与全概率公式）"
    设 $P(A)>0$，则 (i) $P(AB)=P(A)P(B\mid A)$；(ii) 若 $B_1,B_2,\dots$ 两两不交、$\bigcup_iB_i=\Omega$ 且各 $P(B_i)>0$，则 $P(A)=\sum_iP(B_i)P(A\mid B_i)$。

??? note "证明"
    **要证**：乘法公式 (i) 与全概率公式 (ii)。

    **已知**：(1) 定义 2.1；(2) 定理 1.1 的有限与可列可加性；(3) $B_i$ 两两不交、并为 $\Omega$，且各 $P(B_i)>0$。

    **第一步**（乘法公式）：$P(\cdot\mid A)$ 的定义式是 $P(B\mid A)=P(AB)/P(A)$，两边同乘正数 $P(A)$ 得 $P(AB)=P(A)P(B\mid A)$。

    **第二步**（按划分拆开 $A$）：$A=A\cap\Omega=A\cap\bigcup_iB_i=\bigsqcup_i(A\cap B_i)$，交集保持不交，故由可列可加性 $P(A)=\sum_iP(AB_i)$。

    **第三步**（换成乘法公式）：对每一项以 $B_i$ 为主事件使用第一步：$P(AB_i)=P(B_i)P(A\mid B_i)$，这里要求 $P(B_i)>0$，正对应 (3) 中列出的假设。

    **结论**：$P(A)=\sum_iP(B_i)P(A\mid B_i)$。$\square$

!!! abstract "定理 2.2（Bayes 公式）"
    在定理 2.1 (ii) 的条件下，若 $P(A)>0$，则对每个 $j\ge1$

    $$P(B_j\mid A)=\frac{P(B_j)P(A\mid B_j)}{\sum_iP(B_i)P(A\mid B_i)}.$$
    

??? note "证明"
    **要证**：后验概率的上述表达式。

    **已知**：定义 2.1；定理 2.1 的乘法公式与全概率公式；$P(A)>0$ 与各 $P(B_i)>0$。

    **第一步**（写分子）：由定义 2.1，$P(B_j\mid A)=P(AB_j)/P(A)$，再用乘法公式把分子换成 $P(B_j)P(A\mid B_j)$。

    **第二步**（写分母）：分母 $P(A)$ 与下标 $j$ 无关，用全概率公式展开为 $\sum_iP(B_i)P(A\mid B_i)$。

    **结论**：分子除以分母，与 $j$ 无关的公共因子约去，得到所需公式。$\square$

分母是**证据**的边缘概率，分子是「先验 $\times$ 似然」，所以 Bayes 公式不是新原理，只是把同一个联合概率 $P(AB_j)$ 沿两条不同的链式路径写出来。它的实际价值在于：$P(A\mid B_j)$（从原因推结果）通常可以直接建模或测量，而我们想要的 $P(B_j\mid A)$ 是反方向。

!!! abstract "定义 2.2（独立性）"
    若 $P(AB)=P(A)P(B)$，称事件 $A$ 与 $B$ **相互独立**。称 $A_1,\dots,A_n$ **相互独立**，若对任意 $k\ge2$ 与任意 $1\le i_1<\cdots<i_k\le n$ 都有 $P(A_{i_1}\cdots A_{i_k})=P(A_{i_1})\cdots P(A_{i_k})$；只对 $k=2$ 成立时称**两两独立**。

!!! abstract "定理 2.3（独立性对补运算封闭）"
    若 $A$ 与 $B$ 独立，则 $A$ 与 $B^c$ 独立，进而 $A^c$ 与 $B^c$ 独立。

??? note "证明"
    **要证**：$P(AB^c)=P(A)P(B^c)$ 与 $P(A^cB^c)=P(A^c)P(B^c)$。

    **已知**：(1) 定义 2.2 的 $P(AB)=P(A)P(B)$；(2) 定理 1.1 (iii)(iv) 的补与差性质；(3) $B^c=\Omega\setminus B$。

    **第一步**（拆 $A$）：$A=(A\cap B)\sqcup(A\cap B^c)$ 是不交并，由定理 1.1 (ii) 得 $P(AB^c)=P(A)-P(AB)$。

    **第二步**（代入独立性）：$P(AB^c)=P(A)-P(A)P(B)=P(A)\big(1-P(B)\big)=P(A)P(B^c)$，第一段成立。

    **第三步**（换角色再用一次）：上式说明 $B^c$ 与 $A$ 也独立，把第一步到第二步用于事件对 $(B^c,A)$，得到 $P(B^cA^c)=P(B^c)P(A^c)$。

    **结论**：两段结论都成立，故独立性在取补下封闭。$\square$

独立严格强于两两独立：掷两枚均匀硬币，取 $A=\{\text{第一枚正面}\}$、$B=\{\text{第二枚正面}\}$、$C=\{\text{两枚同面}\}$，则 $P(A)=P(B)=P(C)=1/2$，且 $P(AB)=P(AC)=P(BC)=1/4$ 三对都满足乘法式，但 $P(ABC)=1/4$ 而 $P(A)P(B)P(C)=1/8$，故三者只是两两独立。

## 3. 随机变量与分布函数
**动机**：事件是关于样本点的陈述，把它翻译成「$X\le x$」这类关于实数的陈述，就可以动用积分、求导与线性代数。

!!! abstract "定义 3.1（随机变量与分布函数）"
    定义在 $\Omega$ 上、取值于 $\mathbb{R}$ 且使每个 $\{X\le x\}\in\mathcal{F}$ 的函数 $X$ 称为**随机变量**；$F(x)=P(X\le x)$ 称为 $X$ 的**分布函数**。分布函数决定全部分布：$P(a<X\le b)=F(b)-F(a)$，而形如 $(a,b]$ 的区间生成的 $\sigma$ 代数正是 Borel 集全体，故 $X$ 落在任意 Borel 集内的概率都可由 $F$ 算出。

!!! abstract "定理 3.1（分布函数的性质）"
    设 $F$ 为某随机变量的分布函数，则 (i) $F$ 单调不减；(ii) $F$ 右连续，即 $F(x+0)=F(x)$；(iii) $\lim_{x\to-\infty}F(x)=0$，$\lim_{x\to+\infty}F(x)=1$。

??? note "证明"
    **要证**：(i) 单调、(ii) 右连续、(iii) 两端极限。

    **已知**：(1) $F(x)=P(X\le x)$ 与定理 1.1 的单调性；(2) 可列可加性；(3) 单调列 $A_n\uparrow A$ 时 $P(A_n)\to P(A)$，对递减列取补得同样结论；非负项级数的尾和趋于 $0$。

    **第一步**（单调性）：$x_1<x_2$ 时 $\{X\le x_1\}\subset\{X\le x_2\}$，由定理 1.1 (iv) 得 $F(x_1)\le F(x_2)$。

    **第二步**（右连续）：对 $h>0$ 有 $F(x+h)-F(x)=P(x<X\le x+h)$，故只需证 $h\downarrow0$ 时它趋于 $0$。把大区间拆成不交小段：$\{x<X\le x+1\}=\bigsqcup_{n\ge1}\{x+\frac1{n+1}<X\le x+\frac1n\}$，由可列可加性 $P(x<X\le x+1)=\sum_{n\ge1}P\big(x+\frac1{n+1}<X\le x+\frac1n\big)$ 收敛，其尾和恰为 $P(x<X\le x+\frac1N)$，随 $N\to\infty$ 趋于 $0$，而这正是 $h\downarrow0$ 时的值。

    **第三步**（两端极限）：$\{X\le-n\}\downarrow\varnothing$，由 (3) 得 $F(-n)\to P(\varnothing)=0$；$\{X\le n\}\uparrow\Omega$，由 (3) 得 $F(n)\to P(\Omega)=1$，再配合单调性得两侧极限。

    **结论**：(i)(ii)(iii) 成立。$\square$

!!! abstract "定义 3.2（离散型、连续型与密度）"
    若 $X$ 只取有限或可列个值 $x_1,x_2,\dots$，称 $X$ **离散型**，$p_k=P(X=x_k)$ 称为**分布列**，满足 $\sum_kp_k=1$，此时 $F$ 是阶梯函数。若存在非负可积函数 $f$ 使 $F(x)=\int_{-\infty}^{x}f(t)\,\mathrm{d}t$ 对一切 $x$ 成立，称 $X$ **连续型**，$f$ 为**概率密度**，此时 $P(a<X\le b)=\int_a^bf(t)\,\mathrm{d}t$。

密度不是概率：$f(x)$ 可以大于 $1$（如 $U(0,\tfrac12)$ 的密度恒为 $2$），而连续型随机变量取任何单点的概率都是 $P(X=x)=F(x)-F(x-0)=0$。所以「密度值大」只表示该点附近的质量密集，不表示该点本身有多少概率。

!!! abstract "定理 3.2（单调变换的密度公式）"
    设 $X$ 有密度 $f_X$，$g$ 在 $X$ 的取值范围内严格单调且可微、$g'\ne0$，令 $Y=g(X)$，则 $Y$ 有密度 $f_Y(y)=f_X\big(g^{-1}(y)\big)\big|(g^{-1})'(y)\big|$。

??? note "推导"
    **要证**：$f_Y$ 的上述表达式。

    **已知**：定义 3.2 的密度定义；反函数求导法则 $(g^{-1})'(y)=1/g'\big(g^{-1}(y)\big)$；微积分基本定理。

    **第一步**（先写 $F_Y$）：$g$ 递增时 $\{g(X)\le y\}=\{X\le g^{-1}(y)\}$，故 $F_Y(y)=F_X\big(g^{-1}(y)\big)$；$g$ 递减时 $\{g(X)\le y\}=\{X\ge g^{-1}(y)\}$，故 $F_Y(y)=1-F_X\big(g^{-1}(y)\big)$。

    **第二步**（对 $y$ 求导）：递增时 $f_Y(y)=f_X\big(g^{-1}(y)\big)(g^{-1})'(y)$；递减时求导多出一个负号，与 $1-F_X$ 的负号相消，两种情形合并为带绝对值的 $f_Y(y)=f_X\big(g^{-1}(y)\big)\big|(g^{-1})'(y)\big|$。

    **结论**：变换后的密度公式成立，且 $\int f_Y=\int f_X=1$ 自动保持。$\square$

## 4. 常见分布

五个分布覆盖了入门阶段的绝大多数模型：二项数「$n$ 次独立试验成功几次」，泊松数「大量稀有事件中发生几次」，均匀描述「完全无知」，指数描述「无记忆的等待」，正态则是「大量独立小扰动之和」的极限（第 6 节将证明这一点）。

| 分布 | 记号 | 概率函数 | 期望 | 方差 |
| :--- | :--- | :--- | :--- | :--- |
| 二项 | $B(n,p)$ | $p_k=\binom{n}{k}p^k(1-p)^{n-k}$，$k=0,\dots,n$ | $np$ | $np(1-p)$ |
| 泊松 | $P(\lambda)$ | $p_k=e^{-\lambda}\lambda^k/k!$，$k\ge0$ | $\lambda$ | $\lambda$ |
| 均匀 | $U(a,b)$ | $f(x)=1/(b-a)$，$a<x<b$ | $(a+b)/2$ | $(b-a)^2/12$ |
| 指数 | $E(\lambda)$ | $f(x)=\lambda e^{-\lambda x}$，$x>0$ | $1/\lambda$ | $1/\lambda^2$ |
| 正态 | $N(\mu,\sigma^2)$ | $f(x)=\frac{1}{\sqrt{2\pi}\sigma}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$ | $\mu$ | $\sigma^2$ |

指数分布的无记忆性 $P(X>s+t\mid X>s)=P(X>t)$ 可以从尾概率直接读出：$P(X>x)=e^{-\lambda x}$，条件概率的分子是 $e^{-\lambda(s+t)}$、分母是 $e^{-\lambda s}$，相除只剩 $e^{-\lambda t}$。反过来把 $P(X>s+t)=P(X>s)P(X>t)$ 当作对一切 $s,t$ 成立的函数方程，可解出 $P(X>x)=e^{-\lambda x}$，故连续型中只有指数分布无记忆（离散型的对应物是几何分布）。

!!! abstract "定理 4.1（二项分布到泊松分布）"
    设 $n\to\infty$ 时 $p_n\to0$ 而 $np_n\to\lambda>0$，则对每个固定的 $k\ge0$ 有 $\binom{n}{k}p_n^k(1-p_n)^{n-k}\to e^{-\lambda}\lambda^k/k!$。

??? note "推导"
    **要证**：对固定 $k$ 的上述极限式。

    **已知**：二项概率的初等表达式；$\mathrm{e}^x$ 的级数定义给出 $\lim_n(1-\lambda/n)^n=e^{-\lambda}$；$p_n=\lambda/n+o(1/n)$。

    **第一步**（拆成三块）：$\binom{n}{k}p_n^k=\Big[\frac{n(n-1)\cdots(n-k+1)}{n^k}\Big]\cdot\frac{(np_n)^k}{k!}$。方括号是 $k$ 个因子 $(1-j/n)$ 之积，对固定 $k$ 趋于 $1$；由 $np_n\to\lambda$，第二个因子趋于 $\lambda^k/k!$。

    **第二步**（指数部分取对数）：$\ln\big[(1-p_n)^{n-k}\big]=(n-k)\ln(1-p_n)$，而 $\ln(1-p_n)=-p_n+O(p_n^2)$，故 $(n-k)\ln(1-p_n)=-np_n+o(1)\to-\lambda$，于是 $(1-p_n)^{n-k}\to e^{-\lambda}$。

    **结论**：两块相乘得 $\binom{n}{k}p_n^k(1-p_n)^{n-k}\to e^{-\lambda}\lambda^k/k!$，即稀有事件计数可用泊松分布近似。$\square$

!!! abstract "定理 4.2（正态分布的标准化）"
    若 $X\sim N(\mu,\sigma^2)$，则 $Z=(X-\mu)/\sigma\sim N(0,1)$；更一般地对 $a\ne0$ 有 $aX+b\sim N(a\mu+b,a^2\sigma^2)$。

??? note "推导"
    **要证**：$Z$ 的密度是 $\varphi(z)=e^{-z^2/2}/\sqrt{2\pi}$。

    **已知**：定义 3.2 的密度；定理 3.2 的变换公式，此处 $g(x)=(x-\mu)/\sigma$ 严格递增且 $g'(x)=1/\sigma$，$g^{-1}(z)=\mu+\sigma z$，$(g^{-1})'(z)=\sigma$。

    **第一步**（代入变换公式）：$f_Z(z)=f_X\big(g^{-1}(z)\big)\big|(g^{-1})'(z)\big|=f_X(\mu+\sigma z)\cdot\sigma$。

    **第二步**（化到标准形状）：把 $x=\mu+\sigma z$ 代入 $f_X$，指数上的 $(x-\mu)^2/(2\sigma^2)=z^2/2$，外面的 $\sigma$ 与 $1/(\sqrt{2\pi}\sigma)$ 相消，得 $f_Z(z)=e^{-z^2/2}/\sqrt{2\pi}$。

    **结论**：$Z\sim N(0,1)$；对一般的 $a$，把 $g$ 换成 $x\mapsto ax+b$ 再代入定理 3.2 的公式，得到 $aX+b\sim N(a\mu+b,a^2\sigma^2)$。$\square$

标准化把一切正态问题变成查 $\Phi(z)=\frac1{\sqrt{2\pi}}\int_{-\infty}^{z}e^{-t^2/2}\,\mathrm{d}t$：$\Phi(1)=0.8413$、$\Phi(1.96)=0.9750$、$\Phi(1.645)=0.9500$，并由对称性 $\Phi(-z)=1-\Phi(z)$。数值计算见[数值积分](../numerical-analysis/numerical-integration.md)。

## 5. 期望、方差与矩

**动机**：分布包含全部信息，但通常只需要几个数概括「中心在哪」与「散得多开」，这就是矩的作用。

!!! abstract "定义 5.1（期望）"
    对离散型 $X$ 定义 $\mathbb{E}X=\sum_kx_kp_k$，对连续型 $X$ 定义 $\mathbb{E}X=\int_{-\infty}^{\infty}xf(x)\,\mathrm{d}x$；两者都以 $\mathbb{E}|X|<\infty$ 为存在条件，否则和式或积分可能按不同方式发散。期望就是按概率加权的平均。

!!! abstract "定理 5.1（线性性与 LOTUS）"
    设 $\mathbb{E}|X|,\mathbb{E}|Y|<\infty$，则对常数 $a,b$ 有 $\mathbb{E}(aX+bY)=a\mathbb{E}X+b\mathbb{E}Y$，且不需要 $X,Y$ 独立；又对可测函数 $g$ 有 $\mathbb{E}g(X)=\sum_kg(x_k)p_k$（连续型换成 $\int g(x)f(x)\,\mathrm{d}x$），称为 **LOTUS**。

??? note "证明"
    **要证**：线性性与 LOTUS（离散情形）。

    **已知**：定义 5.1；联合分布列 $p_{ij}=P(X=x_i,Y=y_j)$ 及其边缘 $P(X=x_i)=\sum_jp_{ij}$；绝对收敛级数可重排。

    **第一步**（线性性）：按联合分布列求和，$\mathbb{E}(X+Y)=\sum_{i,j}(x_i+y_j)p_{ij}$；把和拆成两项，$\sum_{i,j}x_ip_{ij}=\sum_ix_i\big(\sum_jp_{ij}\big)=\sum_ix_iP(X=x_i)=\mathbb{E}X$，另一项同理为 $\mathbb{E}Y$。系数 $a,b$ 随求和提出。

    **第二步**（LOTUS）：按 $X$ 的取值把样本点分组，$g(X)$ 在 $\{X=x_k\}$ 上取常值 $g(x_k)$，故 $\mathbb{E}g(X)=\sum_kg(x_k)P(X=x_k)=\sum_kg(x_k)p_k$。

    **结论**：线性性与 LOTUS 成立，且线性性对任意（不必独立的）随机变量都有效。$\square$

!!! abstract "定义 5.2（方差、矩与矩母函数）"
    $\operatorname{Var}X=\mathbb{E}(X-\mathbb{E}X)^2=\mathbb{E}X^2-(\mathbb{E}X)^2$ 称为**方差**，其算术平方根称标准差；$\mathbb{E}X^k$ 与 $\mathbb{E}(X-\mathbb{E}X)^k$ 分别为 $k$ 阶原点矩与中心矩；$M(t)=\mathbb{E}e^{tX}$ 称**矩母函数**，在 $0$ 的邻域内存在时 $\mathbb{E}X^k=M^{(k)}(0)$。

!!! abstract "定理 5.2（方差的可加性与协方差）"
    $\operatorname{Var}(aX+b)=a^2\operatorname{Var}X$；$\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y+2\operatorname{Cov}(X,Y)$；$X,Y$ 独立时交叉项为零，故方差可加。

??? note "证明"
    **要证**：三个等式。

    **已知**：定义 5.2；定理 5.1 的线性性与 LOTUS；独立时 $\mathbb{E}(XY)=\mathbb{E}X\cdot\mathbb{E}Y$。

    **第一步**（仿射）：$\mathbb{E}(aX+b)=a\mathbb{E}X+b$，故 $aX+b-\mathbb{E}(aX+b)=a(X-\mathbb{E}X)$，平方取期望得 $a^2\operatorname{Var}X$。

    **第二步**（两项）：记 $\tilde X=X-\mathbb{E}X$，则 $\operatorname{Var}(X+Y)=\mathbb{E}(\tilde X+\tilde Y)^2=\mathbb{E}\tilde X^2+\mathbb{E}\tilde Y^2+2\mathbb{E}\tilde X\tilde Y$，最后一项正是 $2\operatorname{Cov}(X,Y)$。

    **第三步**（独立情形）：独立时联合分布是边缘之积，$\mathbb{E}\tilde X\tilde Y=\mathbb{E}\tilde X\cdot\mathbb{E}\tilde Y=0$，于是 $\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y$。

    **结论**：三个式子成立；「独立则方差可加」的实质是交叉项为零。$\square$

!!! abstract "定义 5.3（协方差与相关系数）"
    $\operatorname{Cov}(X,Y)=\mathbb{E}\big[(X-\mathbb{E}X)(Y-\mathbb{E}Y)\big]=\mathbb{E}(XY)-\mathbb{E}X\,\mathbb{E}Y$ 度量 $X,Y$ 的**线性**关联；$\rho_{XY}=\operatorname{Cov}(X,Y)/(\sigma_X\sigma_Y)$ 称**相关系数**，它无量纲，消除了量纲与平移的影响。

!!! abstract "定理 5.3（相关系数的界）"
    设 $X,Y$ 的二阶矩存在且方差为正，则 $|\rho_{XY}|\le1$；且 $|\rho_{XY}|=1$ 当且仅当存在常数 $a\ne0,b$ 使 $Y=aX+b$ 几乎必然成立。

??? note "证明"
    **要证**：$|\rho|\le1$，以及等号与线性关系的等价性。

    **已知**：定义 5.2、5.3；定理 5.2 的方差展开；方差恒非负且 $\operatorname{Var}Z=0$ 时 $Z$ 几乎必然为常数。

    **第一步**（造二次函数）：对任意实数 $t$，$0\le\operatorname{Var}(Y-tX)=\sigma_Y^2-2t\operatorname{Cov}(X,Y)+t^2\sigma_X^2$；右端是 $t$ 的非负二次式，判别式 $4\operatorname{Cov}^2-4\sigma_X^2\sigma_Y^2\le0$，即 $\rho^2\le1$。

    **第二步**（读等号条件）：判别式为零时有 $t=a$ 使右端为 $0$，于是 $\operatorname{Var}(Y-aX)=0$，即 $Y=aX+b$ 几乎必然成立；反之把 $Y=aX+b$ 代入定义 5.3 直接算出 $\rho^2=1$。

    **结论**：$|\rho|\le1$，且等号严格对应线性关系。$\square$

「不相关」远比「独立」弱：$X\sim U(-1,1)$、$Y=X^2$ 时 $\mathbb{E}X=\mathbb{E}X^3=0$，故 $\rho_{XY}=0$，然而 $Y$ 完全由 $X$ 决定：$Y\le0.25$ 等价于 $X\in[-0.5,0.5]$，在该条件下 $X$ 均匀分布于此区间，故 $P\big(X\in(0,0.5)\mid Y\le0.25\big)=0.5$，而不加条件时只有 $P\big(X\in(0,0.5)\big)=0.25$，二者不独立。相关系数只能抓线性关联，抓不到 $Y=X^2$ 这种对称的弯曲关系。

## 6. 大数律与中心极限定理

**动机**：单个随机变量难以预测，但大量独立同分布的随机变量之和却几乎确定地落在期望附近（大数律），其涨落还服从同一个钟形分布（中心极限定理）——这两条是「频率稳定」与「正态无处不在」的根源。

!!! abstract "引理 6.1（Chebyshev 不等式）"
    设 $\mathbb{E}X^2<\infty$，$\mu=\mathbb{E}X$，$\sigma^2=\operatorname{Var}X$，则对任意 $\varepsilon>0$ 有 $P(|X-\mu|\ge\varepsilon)\le\sigma^2/\varepsilon^2$。

??? note "证明"
    **要证**：$P(|X-\mu|\ge\varepsilon)\le\sigma^2/\varepsilon^2$。

    **已知**：定义 5.2 的方差；期望保序，即 $g\ge0$ 时 $\mathbb{E}g(X)\ge0$。

    **第一步**（逐点放大）：在事件 $E=\{|X-\mu|\ge\varepsilon\}$ 上 $(X-\mu)^2\ge\varepsilon^2$，在 $E$ 外 $(X-\mu)^2\ge0$，故处处有 $(X-\mu)^2\ge\varepsilon^2\mathbf{1}_E$。

    **第二步**（取期望）：两边取期望得 $\sigma^2\ge\varepsilon^2P(E)$，除以 $\varepsilon^2>0$ 得到 $P(E)\le\sigma^2/\varepsilon^2$。

    **结论**：不等式成立；它只用到二阶矩，故对任何方差有限的随机变量都可用。$\square$

!!! abstract "定理 6.1（弱大数律）"
    设 $X_1,\dots,X_n$ 独立同分布，$\mathbb{E}X_1=\mu$、$\operatorname{Var}X_1=\sigma^2<\infty$，记 $\bar X_n=\frac1n\sum_{i=1}^{n}X_i$，则对任意 $\varepsilon>0$ 有 $P(|\bar X_n-\mu|\ge\varepsilon)\le\frac{\sigma^2}{n\varepsilon^2}\to0$，即 $\bar X_n$ 依概率收敛于 $\mu$。

??? note "证明"
    **要证**：估计式 $P(|\bar X_n-\mu|\ge\varepsilon)\le\sigma^2/(n\varepsilon^2)$。

    **已知**：(1) 引理 6.1；(2) 定理 5.1 的线性性给出 $\mathbb{E}\bar X_n=\mu$；(3) 定理 5.2 的方差可加性给出 $\operatorname{Var}\bar X_n=\frac{1}{n^2}\sum_i\operatorname{Var}X_i=\sigma^2/n$。

    **第一步**（算中心与方差）：由 (2)(3)，$\bar X_n$ 的期望是 $\mu$、方差是 $\sigma^2/n$，两个量都与 $n$ 一起按 $1/n$ 收缩——这正是平均能压制噪声的原因。

    **第二步**（套 Chebyshev）：把引理 6.1 用于 $\bar X_n$，得 $P(|\bar X_n-\mu|\ge\varepsilon)\le(\sigma^2/n)/\varepsilon^2$。

    **结论**：右端随 $n\to\infty$ 趋于 $0$，故 $\bar X_n\to\mu$ 依概率成立；把 $X_i$ 取成「第 $i$ 次试验中事件 $A$ 是否发生」的示性函数，则 $\bar X_n$ 恰是频率，频率因而稳定于概率。$\square$

!!! abstract "定理 6.2（中心极限定理，独立同分布情形）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mathbb{E}X_1=\mu$，$\operatorname{Var}X_1=\sigma^2\in(0,\infty)$，则标准化和

    $$Z_n=\frac{\sum_{i=1}^{n}X_i-n\mu}{\sigma\sqrt n}$$

    的分布函数对每个 $x$ 收敛于标准正态分布函数：$P(Z_n\le x)\to\Phi(x)$。

??? note "证明（特征函数法）"
    **要证**：$P(Z_n\le x)\to\Phi(x)$ 对每个 $x$ 成立。

    **已知**：(1) $Y_i=(X_i-\mu)/\sigma$ 期望为 $0$、方差为 $1$，且 $Z_n=\frac1{\sqrt n}\sum_iY_i$；(2) 二阶矩有限时特征函数在 $0$ 处可展为 $\varphi_Y(t)=1-\frac{t^2}{2}+o(t^2)$；(3) 连续性定理：特征函数逐点收敛到某个在 $0$ 处连续的函数，则分布弱收敛到以它为特征函数的分布，而 $e^{-t^2/2}$ 正是 $N(0,1)$ 的特征函数。

    **第一步**（相乘）：由 $Y_i$ 独立，和的特征函数是各特征函数之积，故 $\varphi_{Z_n}(t)=\big[\varphi_Y(t/\sqrt n)\big]^n$。

    **第二步**（展开取对数）：代入 (2) 得 $\varphi_{Z_n}(t)=\big[1-\frac{t^2}{2n}+o(1/n)\big]^n$；取对数用 $\ln(1-u)=-u+O(u^2)$，得 $n\ln\varphi_{Z_n}(t)=n\big[-\frac{t^2}{2n}+o(1/n)\big]\to-\frac{t^2}{2}$。

    **第三步**（识别极限）：于是 $\varphi_{Z_n}(t)\to e^{-t^2/2}$，由 (3) 得 $Z_n$ 的分布弱收敛于 $N(0,1)$；因极限分布函数 $\Phi$ 连续，弱收敛在此可提升为逐点（事实上一致）收敛。

    **结论**：无论 $X_i$ 原来服从什么分布，只要方差有限，标准化和的分布都趋于正态——这是正态分布普适性的来源。$\square$

中心极限定理与弱大数律描述的是同一件事的两面：前者说 $\bar X_n$ 的**涨落**量级是 $\sigma/\sqrt n$ 且形状趋正态，后者说 $\bar X_n$ **本身**趋于 $\mu$。因此 $n$ 越大，用 $\bar X_n$ 估计 $\mu$ 的误差越小，且误差可用 $\Phi$ 定量。

## 例题

!!! example "例 7.1（Bayes 公式与基础率谬误）"
    某地区某病的患病率为 $0.5\%$。检测的灵敏度为 $99\%$（有病者检出阳性），特异度为 $97\%$（无病者检出阴性）。求：(1) 一次检测阳性者真正患病的概率；(2) 若独立复检仍为阳性，患病概率变为多少。

??? note "解答"
    取 $D=\{\text{患病}\}$、$+=\{\text{检测阳性}\}$，则 $P(D)=0.005$，$P(+\mid D)=0.99$，$P(+\mid D^c)=0.03$。由定理 2.1 的全概率公式，$P(+)=0.005\times0.99+0.995\times0.03=0.00495+0.02985=0.0348$。

    (1) 由定理 2.2，$P(D\mid +)=0.00495/0.0348\approx0.142$。阳性者中真正患病的不足一成半——因为健康人占绝大多数，$3\%$ 的假阳性率放大出了 $0.02985$ 的绝对质量。

    (2) 把第一次的结果当新先验 $P(D)=0.142$，再套一次 Bayes 公式：分子 $0.142\times0.99\approx0.141$，分母 $0.141+0.858\times0.03\approx0.167$，故 $P(D\mid ++)\approx0.85$。两次独立证据把后验从 $14\%$ 抬到 $85\%$，这正是「先验被数据逐步修正」的典型图像。

!!! example "例 7.2（正态分布的概率与分位数）"
    某考试成绩 $X\sim N(72,12^2)$。求：(1) $P(60<X<90)$；(2) 排名前 $15\%$ 的分数线。

??? note "解答"
    由定理 4.2 标准化 $Z=(X-72)/12\sim N(0,1)$，查表值 $\Phi(1)=0.8413$、$\Phi(1.5)=0.9332$、$\Phi(1.036)\approx0.85$。

    (1) $P(60<X<90)=P(-1<Z<1.5)=\Phi(1.5)-\Phi(-1)=0.9332-(1-0.8413)=0.7745$，约 $77\%$。

    (2) 设分数线为 $c$，要求 $P(X\ge c)=0.15$，即 $\Phi\big((c-72)/12\big)=0.85$。由 $\Phi(1.036)\approx0.85$ 得 $c=72+12\times1.036\approx84.4$。注意 $P(X\ge c)=0.15$ 与 $P(X>c)=0.15$ 给出同一个 $c$：连续型分布满足 $P(X=c)=0$，端点是否取到不影响概率。

!!! example "例 7.3（用中心极限定理做近似）"
    一道工序含 $100$ 个独立同分布的步骤，每步耗时均值 $10\ \mathrm{s}$、标准差 $2\ \mathrm{s}$。求：(1) 总耗时超过 $1040\ \mathrm{s}$ 的概率；(2) 有 $95\%$ 把握按时完成时，应预留多少时间。

??? note "解答"
    设总耗时 $S=\sum_{i=1}^{100}T_i$，则 $\mathbb{E}S=100\times10=1000$，由独立性 $\operatorname{Var}S=100\times4=400$，故 $\sigma_S=20$。由定理 6.2，$Z=(S-1000)/20$ 近似服从 $N(0,1)$。

    (1) $P(S>1040)=P(Z>2)=1-\Phi(2)=1-0.9772=0.0228$，约 $2.3\%$。

    (2) 要求 $P(S\le t)=0.95$，即 $\Phi\big((t-1000)/20\big)=0.95$；由 $\Phi(1.645)=0.95$ 得 $t=1000+1.645\times20\approx1032.9\ \mathrm{s}$。可见 $1040\ \mathrm{s}$ 已高于 $95\%$ 分位，恰好对应 (1) 中不足 $5\%$ 的超时概率。

## 习题

1. 一年按 $365$ 天计，$40$ 人的生日相互独立且每天等可能。求至少两人生日相同的概率（用补事件写出表达式，并估算数值）。
2. 设 $X\sim E(\lambda)$。证明 $P(X>s+t\mid X>s)=P(X>t)$（$s,t>0$），并求 $\mathbb{E}X$ 与 $\operatorname{Var}X$。
3. 投掷一枚均匀硬币 $n$ 次，$f_n$ 为正面频率。要求 $P(|f_n-1/2|\le0.01)\ge0.95$：(1) 用 Chebyshev 不等式给出 $n$ 的充分条件；(2) 用中心极限定理估计实际所需的 $n$，并解释两者差距。

??? note "习题答案"
    1. 设 $A=\{\text{至少两人同生日}\}$，补事件是 $40$ 人的生日两两不同，按乘法公式逐个相乘：$P(A^c)=\frac{365\cdot364\cdots326}{365^{40}}$，故 $P(A)=1-P(A^c)\approx0.891$。直觉上 $\binom{40}{2}=780$ 对比较，每对相同的概率是 $1/365$，故 $P(A)\approx1-e^{-780/365}\approx0.88$。

    2. $P(X>x)=e^{-\lambda x}$，故条件概率的分子 $P(X>s+t)=e^{-\lambda(s+t)}$、分母 $P(X>s)=e^{-\lambda s}$，相除得 $e^{-\lambda t}=P(X>t)$。期望用分部积分：$\mathbb{E}X=\int_0^{\infty}x\lambda e^{-\lambda x}\,\mathrm{d}x=\frac1\lambda$；再由 $\mathbb{E}X^2=\int_0^{\infty}x^2\lambda e^{-\lambda x}\,\mathrm{d}x=\frac{2}{\lambda^2}$ 得 $\operatorname{Var}X=\frac{2}{\lambda^2}-\frac{1}{\lambda^2}=\frac{1}{\lambda^2}$。

    3. $\mathbb{E}f_n=1/2$、$\operatorname{Var}f_n=\frac{1}{4n}$。(1) 由引理 6.1，$P(|f_n-\tfrac12|\ge\varepsilon)\le\frac{1}{4n\varepsilon^2}$，取 $\varepsilon=0.01$、右端 $\le0.05$，得 $n\ge\frac{1}{4\times10^{-4}\times0.05}=50000$。(2) 由定理 6.2，$f_n$ 近似正态、标准差 $1/(2\sqrt n)$，要求 $1.96/(2\sqrt n)\le0.01$，得 $n\ge(1.96/0.02)^2\approx9604$。Chebyshev 只用二阶矩、不依赖形状，故必然保守，约相差五倍。

## 相关页面

- [随机过程引论](basics.md)：随机变量族、均值与协方差函数、条件期望。
- [母函数、特征函数与极限定理](generating-functions.md)：特征函数的一般理论、四种收敛与极限定理的完整证明。
- [Poisson 过程](poisson.md)：泊松分布在随机点过程上的展开。
- [Markov 链](markov-chain.md)：从独立同分布走向有记忆的相依结构。
- [测度与积分](../real-analysis/measure-integral.md)：把「概率 = 测度」讲清楚的严格框架。
- [符号表](../../appendix/notation.md)：本页记号速查。
# 随机变量与常见分布

事件是「关于样本点的陈述」，一旦把它翻译成「$X\le x$」这样关于实数的陈述，就可以动用积分、求导与查表。这一页给出随机变量与分布函数、离散型与连续型的分野、单调变换的密度公式，并把入门阶段最常用的五个分布摆在一张表里；最后说明二项到泊松、正态标准化这两条最常用的计算路线。

!!! tip "前置与后续"
    前置：事件域、概率公理与条件概率（[概率空间与条件概率](foundations-axioms.md)）；定积分与重积分（[重积分](../calculus/multiple-integrals.md)）。
    后续：期望、方差与极限定理见[矩、大数律与中心极限定理](foundations-moments-limits.md)；母函数与特征函数的完整理论见[母函数、特征函数与极限定理](generating-functions.md)；全组概览见[概率论基础](foundations.md)。

## 1. 随机变量与分布函数

**动机**：事件是关于样本点 $\omega$ 的陈述，把它翻译成「$X\le x$」这类关于实数的陈述以后，概率才成为一元函数，可以求导、积分、比较大小。

!!! abstract "定义 1.1（随机变量与分布函数）"
    定义在 $\Omega$ 上、取值于 $\mathbb{R}$ 且使每个 $\{X\le x\}\in\mathcal{F}$ 的函数 $X$ 称为**随机变量**（random variable）；$F(x)=P(X\le x)$ 称为 $X$ 的**分布函数**（distribution function）。分布函数决定全部分布：$P(a<X\le b)=F(b)-F(a)$，而形如 $(a,b]$ 的区间生成的 $\sigma$ 代数正是 Borel 集全体，故 $X$ 落在任意 Borel 集内的概率都可由 $F$ 算出。

!!! abstract "定理 1.1（分布函数的性质）"
    设 $F$ 为某随机变量的分布函数，则 (i) $F$ 单调不减；(ii) $F$ 右连续，即 $F(x+0)=F(x)$；(iii) $\lim_{x\to-\infty}F(x)=0$，$\lim_{x\to+\infty}F(x)=1$。

??? note "证明"
    **要证**：(i) 单调、(ii) 右连续、(iii) 两端极限。

    **已知**：(1) $F(x)=P(X\le x)$ 与概率的单调性（[概率空间与条件概率](foundations-axioms.md) 定理 2.1 (iv)）；(2) 定义 1.1 处概率的可列可加性；(3) 单调列 $A_n\uparrow A$ 时 $P(A_n)\to P(A)$，对递减列取补得同样结论（[概率空间与条件概率](foundations-axioms.md) 定理 2.2）；非负项级数的尾和趋于 $0$。

    **第一步**（单调性）：$x_1<x_2$ 时 $\{X\le x_1\}\subset\{X\le x_2\}$，由概率的单调性得 $F(x_1)\le F(x_2)$。

    **第二步**（右连续）：对 $h>0$ 有 $F(x+h)-F(x)=P(x<X\le x+h)$，故只需证 $h\downarrow0$ 时它趋于 $0$。把大区间拆成不交小段：$\{x<X\le x+1\}=\bigsqcup_{n\ge1}\big\{x+\frac1{n+1}<X\le x+\frac1n\big\}$，由可列可加性 $P(x<X\le x+1)=\sum_{n\ge1}P\big(x+\frac1{n+1}<X\le x+\frac1n\big)$ 收敛，其尾和恰为 $P\big(x<X\le x+\frac1N\big)$，随 $N\to\infty$ 趋于 $0$，而这正是 $h\downarrow0$ 时的值。

    **第三步**（两端极限）：$\{X\le-n\}\downarrow\varnothing$，由 (3) 得 $F(-n)\to P(\varnothing)=0$；$\{X\le n\}\uparrow\Omega$，由 (3) 得 $F(n)\to P(\Omega)=1$，再配合单调性得两侧极限。

    **结论**：(i)(ii)(iii) 成立。$\square$

## 2. 离散型、连续型与密度

随机变量只有两类可以在初等层面完全算清：质量堆在至多可列个点上，或者质量可以用一个函数积分出来。

!!! abstract "定义 2.1（离散型、连续型与密度）"
    若 $X$ 只取有限或可列个值 $x_1,x_2,\dots$，称 $X$ **离散型**（discrete），$p_k=P(X=x_k)$ 称为**分布列**，满足 $\sum_kp_k=1$，此时 $F$ 是阶梯函数。若存在非负可积函数 $f$ 使 $F(x)=\int_{-\infty}^{x}f(t)\,\mathrm{d}t$ 对一切 $x$ 成立，称 $X$ **连续型**（continuous），$f$ 为**概率密度**（density），此时 $P(a<X\le b)=\int_a^bf(t)\,\mathrm{d}t$。

密度不是概率：$f(x)$ 可以大于 $1$（如 $U(0,\tfrac12)$ 的密度恒为 $2$），而连续型随机变量取任何单点的概率都是 $P(X=x)=F(x)-F(x-0)=0$。所以「密度值大」只表示该点附近的质量密集，不表示该点本身有多少概率。

!!! abstract "定理 2.1（单调变换的密度公式）"
    设 $X$ 有密度 $f_X$，$g$ 在 $X$ 的取值范围内严格单调且可微、$g'\ne0$，令 $Y=g(X)$，则 $Y$ 有密度 $f_Y(y)=f_X\big(g^{-1}(y)\big)\big|(g^{-1})'(y)\big|$。

??? note "推导"
    **要证**：$f_Y$ 的上述表达式。

    **已知**：定义 2.1 的密度定义；反函数求导法则 $(g^{-1})'(y)=1/g'\big(g^{-1}(y)\big)$；微积分基本定理。

    **第一步**（先写 $F_Y$）：$g$ 递增时 $\{g(X)\le y\}=\{X\le g^{-1}(y)\}$，故 $F_Y(y)=F_X\big(g^{-1}(y)\big)$；$g$ 递减时 $\{g(X)\le y\}=\{X\ge g^{-1}(y)\}$，故 $F_Y(y)=1-F_X\big(g^{-1}(y)\big)$。

    **第二步**（对 $y$ 求导）：递增时 $f_Y(y)=f_X\big(g^{-1}(y)\big)(g^{-1})'(y)$；递减时求导多出一个负号，与 $1-F_X$ 的负号相消，两种情形合并为带绝对值的 $f_Y(y)=f_X\big(g^{-1}(y)\big)\big|(g^{-1})'(y)\big|$。

    **结论**：变换后的密度公式成立，且 $\int f_Y=\int f_X=1$ 自动保持。$\square$

## 3. 常见分布

五个分布覆盖了入门阶段的绝大多数模型：二项数「$n$ 次独立试验成功几次」，泊松数「大量稀有事件中发生几次」，均匀描述「完全无知」，指数描述「无记忆的等待」，正态则是「大量独立小扰动之和」的极限（第 4、5 节与[矩、大数律与中心极限定理](foundations-moments-limits.md)分别给出两条路径）。

| 分布 | 记号 | 概率函数 | 期望 | 方差 |
| :--- | :--- | :--- | :--- | :--- |
| 二项 | $B(n,p)$ | $p_k=\binom{n}{k}p^k(1-p)^{n-k}$，$k=0,\dots,n$ | $np$ | $np(1-p)$ |
| 泊松 | $P(\lambda)$ | $p_k=\mathrm{e}^{-\lambda}\lambda^k/k!$，$k\ge0$ | $\lambda$ | $\lambda$ |
| 均匀 | $U(a,b)$ | $f(x)=1/(b-a)$，$a<x<b$ | $(a+b)/2$ | $(b-a)^2/12$ |
| 指数 | $E(\lambda)$ | $f(x)=\lambda\mathrm{e}^{-\lambda x}$，$x>0$ | $1/\lambda$ | $1/\lambda^2$ |
| 正态 | $N(\mu,\sigma^2)$ | $f(x)=\frac{1}{\sqrt{2\pi}\sigma}\mathrm{e}^{-\frac{(x-\mu)^2}{2\sigma^2}}$ | $\mu$ | $\sigma^2$ |

指数分布的无记忆性 $P(X>s+t\mid X>s)=P(X>t)$ 可以从尾概率直接读出：$P(X>x)=\mathrm{e}^{-\lambda x}$，条件概率的分子是 $\mathrm{e}^{-\lambda(s+t)}$、分母是 $\mathrm{e}^{-\lambda s}$，相除只剩 $\mathrm{e}^{-\lambda t}$（条件概率的定义见[概率空间与条件概率](foundations-axioms.md)）。反过来把 $P(X>s+t)=P(X>s)P(X>t)$ 当作对一切 $s,t$ 成立的函数方程，可解出 $P(X>x)=\mathrm{e}^{-\lambda x}$，故连续型中只有指数分布无记忆（离散型的对应物是几何分布）。

## 4. 二项分布到泊松分布

试验次数很多、单次成功概率很小时，逐个算 $\binom{n}{k}p^k(1-p)^{n-k}$ 既不方便也不必要：极限形状只由 $\lambda=np$ 决定。

!!! abstract "定理 4.1（二项分布到泊松分布）"
    设 $n\to\infty$ 时 $p_n\to0$ 而 $np_n\to\lambda>0$，则对每个固定的 $k\ge0$ 有 $\binom{n}{k}p_n^k(1-p_n)^{n-k}\to\mathrm{e}^{-\lambda}\lambda^k/k!$。

??? note "推导"
    **要证**：对固定 $k$ 的上述极限式。

    **已知**：二项概率的初等表达式；$\mathrm{e}^x$ 的级数定义给出 $\lim_n(1-\lambda/n)^n=\mathrm{e}^{-\lambda}$；$p_n=\lambda/n+o(1/n)$。

    **第一步**（拆成三块）：$\binom{n}{k}p_n^k=\Big[\frac{n(n-1)\cdots(n-k+1)}{n^k}\Big]\cdot\frac{(np_n)^k}{k!}$。方括号是 $k$ 个因子 $(1-j/n)$ 之积，对固定 $k$ 趋于 $1$；由 $np_n\to\lambda$，第二个因子趋于 $\lambda^k/k!$。

    **第二步**（指数部分取对数）：$\ln\big[(1-p_n)^{n-k}\big]=(n-k)\ln(1-p_n)$，而 $\ln(1-p_n)=-p_n+O(p_n^2)$，故 $(n-k)\ln(1-p_n)=-np_n+o(1)\to-\lambda$，于是 $(1-p_n)^{n-k}\to\mathrm{e}^{-\lambda}$。

    **结论**：两块相乘得 $\binom{n}{k}p_n^k(1-p_n)^{n-k}\to\mathrm{e}^{-\lambda}\lambda^k/k!$，即稀有事件计数可用泊松分布近似。$\square$

## 5. 正态分布的标准化

正态分布的密度不能逐点积分出初等原函数，所以一切正态问题都归约到一个固定的表函数 $\Phi$。

!!! abstract "定理 5.1（正态分布的标准化）"
    若 $X\sim N(\mu,\sigma^2)$，则 $Z=(X-\mu)/\sigma\sim N(0,1)$；更一般地对 $a\ne0$ 有 $aX+b\sim N(a\mu+b,a^2\sigma^2)$。

??? note "推导"
    **要证**：$Z$ 的密度是 $\varphi(z)=\mathrm{e}^{-z^2/2}/\sqrt{2\pi}$。

    **已知**：定义 2.1 的密度；定理 2.1 的变换公式，此处 $g(x)=(x-\mu)/\sigma$ 严格递增且 $g'(x)=1/\sigma$，$g^{-1}(z)=\mu+\sigma z$，$(g^{-1})'(z)=\sigma$。

    **第一步**（代入变换公式）：$f_Z(z)=f_X\big(g^{-1}(z)\big)\big|(g^{-1})'(z)\big|=f_X(\mu+\sigma z)\cdot\sigma$。

    **第二步**（化到标准形状）：把 $x=\mu+\sigma z$ 代入 $f_X$，指数上的 $(x-\mu)^2/(2\sigma^2)=z^2/2$，外面的 $\sigma$ 与 $1/(\sqrt{2\pi}\sigma)$ 相消，得 $f_Z(z)=\mathrm{e}^{-z^2/2}/\sqrt{2\pi}$。

    **结论**：$Z\sim N(0,1)$；对一般的 $a$，把 $g$ 换成 $x\mapsto ax+b$ 再代入定理 2.1 的公式，按 $a>0$ 与 $a<0$ 分别取绝对值，得到 $aX+b\sim N(a\mu+b,a^2\sigma^2)$。$\square$

标准化把一切正态问题变成查 $\Phi(z)=\frac1{\sqrt{2\pi}}\int_{-\infty}^{z}\mathrm{e}^{-t^2/2}\,\mathrm{d}t$：$\Phi(1)=0.8413$、$\Phi(1.96)=0.9750$、$\Phi(1.645)=0.9500$，并由对称性 $\Phi(-z)=1-\Phi(z)$。数值计算见[数值积分](../numerical-analysis/numerical-integration.md)。

## 例题

!!! example "例 6.1（正态分布的概率与分位数）"
    某考试成绩 $X\sim N(72,12^2)$。求：(1) $P(60<X<90)$；(2) 排名前 $15\%$ 的分数线。

??? note "解答"
    由定理 5.1 标准化 $Z=(X-72)/12\sim N(0,1)$，查表值 $\Phi(1)=0.8413$、$\Phi(1.5)=0.9332$、$\Phi(1.036)\approx0.85$。
    
    (1) $P(60<X<90)=P(-1<Z<1.5)=\Phi(1.5)-\Phi(-1)=0.9332-(1-0.8413)=0.7745$，约 $77\%$。
    
    (2) 设分数线为 $c$，要求 $P(X\ge c)=0.15$，即 $\Phi\big((c-72)/12\big)=0.85$。由 $\Phi(1.036)\approx0.85$ 得 $c=72+12\times1.036\approx84.4$。注意 $P(X\ge c)=0.15$ 与 $P(X>c)=0.15$ 给出同一个 $c$：连续型分布满足 $P(X=c)=0$，端点是否取到不影响概率。

!!! example "例 6.2（用均匀分布造出指数分布）"
    设 $X\sim U(0,1)$、$\lambda>0$，令 $Y=-\frac1\lambda\ln X$。求 $Y$ 的密度，并说明这一步为什么能用来生成指数随机数。

??? note "解答"
    取 $g(x)=-\frac1\lambda\ln x$，它在 $(0,1)$ 上严格递减、$g'(x)=-\frac{1}{\lambda x}\ne0$，反函数 $g^{-1}(y)=\mathrm{e}^{-\lambda y}$，$(g^{-1})'(y)=-\lambda\mathrm{e}^{-\lambda y}$。
    
    由定理 2.1，$y>0$ 时 $f_Y(y)=f_X\big(\mathrm{e}^{-\lambda y}\big)\big|(g^{-1})'(y)\big|=1\cdot\lambda\mathrm{e}^{-\lambda y}$，而 $y\le0$ 时 $f_Y(y)=0$，故 $Y\sim E(\lambda)$。验证归一化：$\int_0^{\infty}\lambda\mathrm{e}^{-\lambda y}\,\mathrm{d}y=1$。
    
    这就是逆变换采样：只要能从均匀分布取数，代进 $-\frac1\lambda\ln X$ 就得到指数分布的样本。

## 习题

1. 设 $X$ 的分布列为 $P(X=-1)=0.2$、$P(X=0)=0.5$、$P(X=1)=0.3$。写出 $F(x)$ 的分段表达式，并求 $P(0<X\le1)$ 与 $P(-1\le X\le0)$。
2. 设 $X\sim U(0,1)$、$Y=X^2$。用定理 2.1 求 $f_Y$，并验证 $\int_{-\infty}^{\infty}f_Y(y)\,\mathrm{d}y=1$。
3. 设 $X\sim B(1000,0.002)$。用定理 4.1 的泊松近似求 $P(X=2)$，并与组合公式给出的精确值比较。

??? note "习题答案"
    1. $F(x)=0$（$x<-1$）、$0.2$（$-1\le x<0$）、$0.7$（$0\le x<1$）、$1$（$x\ge1$）。于是 $P(0<X\le1)=F(1)-F(0)=1-0.7=0.3$；而 $P(-1\le X\le0)=P(X=-1)+P(X=0)=0.7$，它比 $F(0)-F(-1)=0.5$ 多出 $0.2$：离散型的端点若含在内，必须逐点加质量，不能只取两端函数值之差。
    2. $g(x)=x^2$ 在 $(0,1)$ 上严格递增，$g^{-1}(y)=\sqrt y$、$(g^{-1})'(y)=1/(2\sqrt y)$，故 $y\in(0,1)$ 时 $f_Y(y)=1/(2\sqrt y)$，其余为 $0$。验证：$\int_0^1\frac{1}{2\sqrt y}\,\mathrm{d}y=\big[\sqrt y\big]_0^1=1$。
    3. $\lambda=np=1000\times0.002=2$，泊松近似给出 $P(X=2)\approx\mathrm{e}^{-2}2^2/2!=2\mathrm{e}^{-2}\approx0.2707$；精确值 $\binom{1000}{2}(0.002)^2(0.998)^{998}=1.998\times0.998^{998}\approx0.2709$，二者相差不到 $0.1\%$。

## 相关页面

- [概率论基础](foundations.md)：本组三页的概览与阅读顺序。
- [概率空间与条件概率](foundations-axioms.md)：事件域、条件概率与 Bayes 公式。
- [矩、大数律与中心极限定理](foundations-moments-limits.md)：用期望方差概括分布，并把正态作为和分布的极限。
- [母函数、特征函数与极限定理](generating-functions.md)：用母函数与特征函数处理分布的和。
- [数值积分](../numerical-analysis/numerical-integration.md)：$\Phi$ 与分位数的数值计算。
- [符号表](../../appendix/notation.md)：本页记号速查。

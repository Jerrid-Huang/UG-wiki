# 随机变量与常见分布

事件是关于样本点的陈述，把它翻译成「$X\le x$」这类关于实数的陈述以后，概率才成为可以求导、积分与比较的一元函数。这一页给出随机变量与分布函数、离散型与连续型的分野以及单调变换的密度公式，并把入门阶段最常用的五个分布集中列出；最后说明二项到泊松、正态标准化这两条最常用的计算路线。

!!! tip "前置与后续"
    前置：事件域、概率公理与条件概率（[概率空间与条件概率](foundations-axioms.md)）；重积分与变量代换（[重积分与场论公式](../calculus/multiple-integrals.md)）。
    后续：期望、方差与极限定理见[矩、大数律与中心极限定理](foundations-moments-limits.md)；母函数与特征函数见[母函数、特征函数与极限定理](generating-functions.md)。
    概览：本组三页的结构与易错点见[概率论基础](foundations.md)。

## 1. 随机变量与分布函数

**动机**：事件是关于样本点 $\omega$ 的陈述，把它翻译成「$X\le x$」这类关于实数的陈述，概率才成为可比较、可积分的一元函数。

!!! abstract "定义 1.1（随机变量与分布函数）"
    设 $(\Omega,\mathcal{F},P)$ 为概率空间（见[概率空间与条件概率](foundations-axioms.md)）。函数 $X:\Omega\to\mathbb{R}$ 若对每个 $x\in\mathbb{R}$ 都有 $\{X\le x\}\in\mathcal{F}$，则称 $X$ 为**随机变量**（random variable）；称 $F_X(x)=P(X\le x)$ 为 $X$ 的**分布函数**（distribution function）。这里约定 $\{X\le x\}=\{\omega:X(\omega)\le x\}$。

由 $F_X$ 可算出区间概率：对 $a<b$ 有 $P(a<X\le b)=F_X(b)-F_X(a)$，因此 $F_X$ 完整地决定 $X$ 的分布。

!!! abstract "定理 1.1（分布函数的性质）"
    设 $F_X$ 为随机变量 $X$ 的分布函数，则 (i) $F_X$ 单调不减；(ii) $F_X$ 右连续，即 $\lim_{h\downarrow0}F_X(x+h)=F_X(x)$；(iii) $\lim_{x\to-\infty}F_X(x)=0$，$\lim_{x\to+\infty}F_X(x)=1$。

??? note "证明"
    **要证**：$F_X$ 的单调性、右连续性与两端极限。

    **已知**：定义 1.1；概率的单调性与单调列的连续性（见[概率空间与条件概率](foundations-axioms.md)第 2 节）。

    **第一步**（单调性）：若 $x_1<x_2$，则 $\{X\le x_1\}\subset\{X\le x_2\}$，由概率的单调性得 $F_X(x_1)\le F_X(x_2)$。

    **第二步**（右连续）：对 $h>0$ 有 $F_X(x+h)-F_X(x)=P(x<X\le x+h)$。把 $\{x<X\le x+1\}$ 写成不交并 $\bigsqcup_{n\ge1}\big\{x+\frac1{n+1}<X\le x+\frac1n\big\}$，由可列可加性得 $P(x<X\le x+1)=\sum_{n\ge1}P\big(x+\frac1{n+1}<X\le x+\frac1n\big)$；该级数收敛，且从第 $N$ 项起的尾和为 $P\big(x<X\le x+\frac1N\big)$。对 $0<h<\frac1N$，单调性给出 $0\le P(x<X\le x+h)\le P\big(x<X\le x+\frac1N\big)\to0$（$N\to\infty$），故 $\lim_{h\downarrow0}\big[F_X(x+h)-F_X(x)\big]=0$。

    **第三步**（两端极限）：$\{X\le -n\}\downarrow\varnothing$、$\{X\le n\}\uparrow\Omega$，由单调列的连续性得 $F_X(-n)\to P(\varnothing)=0$、$F_X(n)\to P(\Omega)=1$；再用第一步的单调性得 $x\to\pm\infty$ 的极限。

    **结论**：三条性质成立。$\square$

若把定义中的 $\le$ 改为 $<$，所得函数 $x\mapsto P(X<x)$ 左连续但不一定右连续；本页统一采用右连续的 $F_X$。

## 2. 离散型、连续型与密度

初等层面最常处理两类随机变量：质量集中在至多可列个点上，或者质量能由某个非负可积函数积分得到。

!!! abstract "定义 2.1（离散型、连续型与密度）"
    若 $X$ 只取有限或可列个值 $x_1,x_2,\dots$，则称 $X$ 为**离散型**（discrete），称 $p_k=P(X=x_k)$ 为**分布列**，它满足 $\sum_kp_k=1$，此时 $F_X$ 是阶梯函数。若存在非负可积函数 $f_X$ 使 $F_X(x)=\int_{-\infty}^{x}f_X(t)\,\mathrm{d}t$ 对一切 $x$ 成立，则称 $X$ 为**连续型**（continuous），$f_X$ 称为**概率密度**（density）；此时 $P(a<X\le b)=\int_a^bf_X(t)\,\mathrm{d}t$。

密度不是概率：$f_X(x)$ 可以大于 $1$（例如在 $(0,\frac12)$ 上取 $2$、其余点取 $0$ 的密度仍然归一）。连续型随机变量取任一单点的概率为 $0$：对 $a\in\mathbb{R}$ 与 $h>0$ 有 $0\le P(X=a)\le P(a-h<X\le a)=\int_{a-h}^{a}f_X(t)\,\mathrm{d}t\to0$（$h\downarrow0$），令 $h\downarrow0$ 即得。

!!! abstract "定理 2.1（单调变换的密度公式）"
    设 $X$ 的密度 $f_X$ 在区间 $I$ 外为零，$g$ 在 $I$ 上严格单调、可微且 $g'\ne0$，令 $Y=g(X)$。则 $Y$ 有密度

    $$f_Y(y)=f_X\big(g^{-1}(y)\big)\big|(g^{-1})'(y)\big|,\qquad y\in g(I),$$

    而在 $g(I)$ 外 $f_Y(y)=0$。

??? note "推导"
    **目标**：求 $Y=g(X)$ 的密度。

    **已知**：定义 2.1 及其后的说明（连续型变量取单点概率为 $0$）；反函数求导法则 $(g^{-1})'(y)=1/g'(g^{-1}(y))$；微积分基本定理。

    **第一步**（写分布函数）：$g$ 递增时 $\{g(X)\le y\}=\{X\le g^{-1}(y)\}$，故 $F_Y(y)=F_X\big(g^{-1}(y)\big)$；$g$ 递减时 $\{g(X)\le y\}=\{X\ge g^{-1}(y)\}$，故 $F_Y(y)=1-F_X\big(g^{-1}(y)\big)$，这里用了 $P\big(X=g^{-1}(y)\big)=0$。

    **第二步**（求导）：递增时 $f_Y(y)=f_X\big(g^{-1}(y)\big)(g^{-1})'(y)$；递减时对 $1-F_X\big(g^{-1}(y)\big)$ 求导得 $-f_X\big(g^{-1}(y)\big)(g^{-1})'(y)$，而递减时 $(g^{-1})'(y)<0$，因此两种情形可合并为 $f_Y(y)=f_X\big(g^{-1}(y)\big)\big|(g^{-1})'(y)\big|$，$y\in g(I)$。在 $g(I)$ 外 $F_Y$ 为常数，故 $f_Y=0$。

    **结论**：公式成立，且 $\int_{\mathbb{R}}f_Y(y)\,\mathrm{d}y=\int_If_X(x)\,\mathrm{d}x=1$。$\square$

使用公式前必须确认 $g$ 在 $I$ 上严格单调；对非单调变换，需要先把定义域分段，再逐段使用公式。

!!! example "例 2.1（既非离散型也非连续型的随机变量）"
    设 $X$ 的密度为 $f_X(x)=1$（$0<x<1$）、其余点为 $0$，令 $Y=\min\big(X,\frac12\big)$。求 $F_Y$，并判断 $Y$ 是否为离散型或连续型。

??? note "解答"
    当 $0<y<\frac12$ 时 $Y\le y$ 等价于 $X\le y$，故 $F_Y(y)=y$；当 $y\ge\frac12$ 时 $Y\le y$ 必然成立，故 $F_Y(y)=1$；当 $y\le0$ 时 $F_Y(y)=0$。于是

    $$F_Y(y)=\begin{cases}0,&y\le0,\\y,&0<y<\frac12,\\1,&y\ge\frac12.\end{cases}$$

    $P\big(Y=\frac12\big)=P\big(X\ge\frac12\big)=\frac12>0$，所以 $Y$ 不是连续型（连续型随机变量取单点的概率为零）。若 $Y$ 是离散型，其全部质量必须落在至多可列个原子 $\{y:P(Y=y)>0\}$ 上；但除 $y=\frac12$ 外 $P(Y=y)=0$，原子质量之和只有 $\frac12<1$，矛盾。故 $Y$ 既非离散型也非连续型。

## 3. 常见分布

!!! abstract "定义 3.1（五个常用分布）"
    设 $n\ge1$ 为整数、$0<p<1$、$\lambda>0$、$a<b$、$\mu\in\mathbb{R}$、$\sigma>0$。下表给出五个分布的概率函数或密度（未列出的点取 $0$）：

    | 分布 | 记号 | 概率函数或密度 | 范围 |
    | :--- | :--- | :--- | :--- |
    | 二项（binomial） | $B(n,p)$ | $P(X=k)=\binom nk p^k(1-p)^{n-k}$ | $k=0,1,\dots,n$ |
    | 泊松（Poisson） | $\mathrm{Poisson}(\lambda)$ | $P(X=k)=\mathrm{e}^{-\lambda}\lambda^k/k!$ | $k=0,1,\dots$ |
    | 均匀（uniform） | $U(a,b)$ | $f_X(x)=\frac{1}{b-a}$ | $a<x<b$ |
    | 指数（exponential） | $\mathrm{Exp}(\lambda)$ | $f_X(x)=\lambda\mathrm{e}^{-\lambda x}$ | $x>0$ |
    | 正态（normal） | $N(\mu,\sigma^2)$ | $f_X(x)=\frac{1}{\sqrt{2\pi}\sigma}\mathrm{e}^{-\frac{(x-\mu)^2}{2\sigma^2}}$ | $x\in\mathbb{R}$ |

    记号 $X\sim B(n,p)$ 表示 $X$ 服从相应的二项分布，其余记号同此。

二项分布计数 $n$ 次独立重复试验中的成功次数，泊松分布计数大量稀有事件，均匀分布表示区间内等可能，指数分布建模等待时间；正态分布以 $\mu$ 为位置参数、$\sigma$ 为尺度参数。

**分工**：这些分布的期望、方差与矩母函数见[矩、大数律与中心极限定理](foundations-moments-limits.md)，本页只确定它们的概率函数与密度。

!!! abstract "定理 3.1（指数分布的无记忆性）"
    设 $X\sim\mathrm{Exp}(\lambda)$，则对任意 $s,t>0$ 有

    $$P(X>s+t\mid X>s)=P(X>t).$$

??? note "推导"
    **目标**：验证 $P(X>s+t\mid X>s)=P(X>t)$。

    **已知**：定义 3.1 中 $\mathrm{Exp}(\lambda)$ 的密度；条件概率的定义（见[概率空间与条件概率](foundations-axioms.md)第 4 节）；$P(X>s)=\mathrm{e}^{-\lambda s}>0$。

    **第一步**（尾概率）：对 $x>0$ 有 $P(X>x)=\int_x^{\infty}\lambda\mathrm{e}^{-\lambda u}\,\mathrm{d}u=\mathrm{e}^{-\lambda x}$。

    **第二步**（代入条件概率）：$P(X>s+t\mid X>s)=\frac{P(X>s+t)}{P(X>s)}=\frac{\mathrm{e}^{-\lambda(s+t)}}{\mathrm{e}^{-\lambda s}}=\mathrm{e}^{-\lambda t}=P(X>t)$。

    **结论**：等式成立；经过 $s$ 的等待后，剩余等待时间仍服从 $\mathrm{Exp}(\lambda)$。$\square$

!!! example "例 3.1（用均匀分布生成指数分布）"
    设 $X\sim U(0,1)$、$\lambda>0$，令 $Y=-\frac1\lambda\ln X$。求 $Y$ 的密度，并说明这一变换为什么能用来生成指数随机数。

??? note "解答"
    取 $g(x)=-\frac1\lambda\ln x$，它在 $(0,1)$ 上严格递减，$g^{-1}(y)=\mathrm{e}^{-\lambda y}$、$(g^{-1})'(y)=-\lambda\mathrm{e}^{-\lambda y}$。由定理 2.1，$y>0$ 时 $f_Y(y)=1\cdot\lambda\mathrm{e}^{-\lambda y}$，$y\le0$ 时 $f_Y(y)=0$，故 $Y\sim\mathrm{Exp}(\lambda)$。

    这就是逆变换采样：只要能生成 $U(0,1)$ 的样本，代入 $-\frac1\lambda\ln X$ 就得到 $\mathrm{Exp}(\lambda)$ 的样本。

## 4. 二项分布到泊松分布

试验次数很多、单次成功概率很小时，逐个计算二项概率既不方便也不必要：极限形状只由 $\lambda\approx np$ 决定。

!!! abstract "定义 4.1（泊松逼近）"
    设 $X_n\sim B(n,p_n)$、$0<p_n<1$。用 $\mathrm{Poisson}(np_n)$ 近似 $X_n$ 的分布，称为**泊松逼近**（Poisson approximation）；若 $n\to\infty$ 时 $p_n\to0$ 且 $np_n\to\lambda>0$，则称 $(n,p_n)$ 处于**泊松极限条件**。

稀有事件计数是它的典型场景：每次成功概率小、试验次数多时，总成功次数近似服从泊松分布。

!!! abstract "定理 4.1（二项分布到泊松分布）"
    设对每个 $n$ 有 $0<p_n<1$，且 $n\to\infty$ 时 $p_n\to0$、$np_n\to\lambda>0$。则对每个固定的 $k\ge0$ 有

    $$\binom nk p_n^k(1-p_n)^{n-k}\to\mathrm{e}^{-\lambda}\lambda^k/k!.$$

??? note "推导"
    **目标**：求固定 $k\ge0$ 时 $\binom nk p_n^k(1-p_n)^{n-k}$ 的极限。

    **已知**：二项概率的表达式；$np_n\to\lambda$ 与 $p_n\to0$；$\ln(1-u)=-u+O(u^2)$（$u\to0$）；指数函数的连续性。

    **第一步**（拆出 $k$ 个因子）：$\binom nk p_n^k=\frac{n(n-1)\cdots(n-k+1)}{n^k}\cdot\frac{(np_n)^k}{k!}$。第一个因子是 $\prod_{j=0}^{k-1}\big(1-\frac jn\big)$，对固定 $k$ 趋于 $1$；第二个因子由 $np_n\to\lambda$ 趋于 $\lambda^k/k!$。

    **第二步**（指数部分取对数）：$(1-p_n)^{n-k}=\mathrm{e}^{(n-k)\ln(1-p_n)}$，而 $\ln(1-p_n)=-p_n+O(p_n^2)$，故 $(n-k)\ln(1-p_n)=-np_n+O(np_n^2)+kp_n\to-\lambda$，于是 $(1-p_n)^{n-k}\to\mathrm{e}^{-\lambda}$。

    **结论**：两块相乘得 $\binom nk p_n^k(1-p_n)^{n-k}\to\mathrm{e}^{-\lambda}\lambda^k/k!$，泊松逼近由此得到。$\square$

!!! example "例 4.1（泊松逼近与精确二项概率）"
    设 $X\sim B(1000,0.002)$，用定理 4.1 的泊松近似计算 $P(X=2)$，并与二项公式的精确值比较。

??? note "解答"
    $\lambda=np=1000\times0.002=2$，泊松近似给出 $P(X=2)\approx\mathrm{e}^{-2}2^2/2!=2\mathrm{e}^{-2}\approx0.2707$。精确值为 $\binom{1000}{2}(0.002)^2(0.998)^{998}=1.998\times(0.998)^{998}\approx0.2709$，相对误差约 $0.1\%$。这里 $p=0.002$ 很小而 $n$ 很大，近似值与精确值很接近；$p$ 不小时二项与泊松的差异会变大。

## 5. 正态分布的标准化

正态分布的密度没有初等原函数，所以一切正态问题都归约到一个固定的分布函数表。

!!! abstract "定义 5.1（标准正态分布与 $\Phi$）"
    称 $N(0,1)$ 为**标准正态分布**，其密度记为 $\varphi(z)=\frac{1}{\sqrt{2\pi}}\mathrm{e}^{-z^2/2}$，分布函数记为 $\Phi(z)=\int_{-\infty}^{z}\varphi(t)\,\mathrm{d}t$。

由 $\varphi(-t)=\varphi(t)$ 得 $\Phi(-z)=1-\Phi(z)$；$\Phi$ 没有初等表达式，故正态概率通常经标准化后查表得到。

!!! abstract "定理 5.1（正态分布的标准化）"
    若 $X\sim N(\mu,\sigma^2)$，则 $Z=(X-\mu)/\sigma\sim N(0,1)$；更一般地，对 $a\ne0$、$b\in\mathbb{R}$ 有 $aX+b\sim N(a\mu+b,a^2\sigma^2)$。

??? note "推导"
    **目标**：证明 $(X-\mu)/\sigma$ 的密度为 $\varphi$，并求 $aX+b$ 的分布。

    **已知**：定义 2.1 与定理 2.1；$X$ 的密度 $f_X(x)=\frac{1}{\sqrt{2\pi}\sigma}\mathrm{e}^{-(x-\mu)^2/(2\sigma^2)}$；$g(x)=(x-\mu)/\sigma$ 的反函数 $g^{-1}(z)=\mu+\sigma z$。

    **第一步**（标准化）：由定理 2.1，$f_Z(z)=f_X(\mu+\sigma z)\cdot\sigma=\frac{\sigma}{\sqrt{2\pi}\sigma}\mathrm{e}^{-z^2/2}=\varphi(z)$，故 $Z\sim N(0,1)$。

    **第二步**（一般仿射）：对 $g(x)=ax+b$ 有 $g^{-1}(y)=(y-b)/a$、$|(g^{-1})'(y)|=1/|a|$，再由定理 2.1，

    $$f_{aX+b}(y)=\frac{1}{\sqrt{2\pi}|a|\sigma}\mathrm{e}^{-\frac{(y-(a\mu+b))^2}{2a^2\sigma^2}},$$

    这正是 $N(a\mu+b,a^2\sigma^2)$ 的密度。

    **结论**：标准化把任意正态变量化为标准正态；仿射变换保持正态族。$\square$

标准化把正态概率化为 $\Phi$ 的值：$\Phi(1)=0.8413$、$\Phi(1.96)=0.9750$、$\Phi(1.645)=0.9500$；数值计算见[数值积分与数值微分](../numerical-analysis/numerical-integration.md)。

## 例题

!!! example "例 6.1（正态分布的概率与分位数）"
    某考试成绩 $X\sim N(72,12^2)$。求：(1) $P(60<X<90)$；(2) 排名前 $15\%$ 的分数线。

??? note "解答"
    由定理 5.1，$Z=(X-72)/12\sim N(0,1)$；查表值 $\Phi(1)=0.8413$、$\Phi(1.5)=0.9332$、$\Phi(1.036)\approx0.85$。

    (1) $P(60<X<90)=P(-1<Z<1.5)=\Phi(1.5)-\Phi(-1)=0.9332-(1-0.8413)=0.7745$。

    (2) 设分数线为 $c$，则 $P(X\ge c)=0.15$，即 $\Phi\big((c-72)/12\big)=0.85$，故 $c=72+12\times1.036\approx84.4$。因为 $P(X=c)=0$，端点取不取不影响概率。

## 习题

1. 设 $X$ 的分布列为 $P(X=-1)=0.2$、$P(X=0)=0.5$、$P(X=1)=0.3$。写出 $F_X(x)$ 的分段表达式，并求 $P(0<X\le1)$ 与 $P(-1\le X\le0)$。
2. 设 $X\sim U(0,1)$、$Y=X^2$。用定理 2.1 求 $f_Y$，并验证 $\int_{-\infty}^{\infty}f_Y(y)\,\mathrm{d}y=1$。

??? note "习题答案"
    **1.** $F_X(x)=0$（$x<-1$）、$0.2$（$-1\le x<0$）、$0.7$（$0\le x<1$）、$1$（$x\ge1$）。于是 $P(0<X\le1)=F_X(1)-F_X(0)=1-0.7=0.3$；$P(-1\le X\le0)=P(X=-1)+P(X=0)=0.7$，它比 $F_X(0)-F_X(-1)=0.5$ 多出 $0.2$，因为离散型的端点若含在内，必须逐点加质量。
    **2.** $g(x)=x^2$ 在 $(0,1)$ 上严格递增，$g^{-1}(y)=\sqrt y$、$(g^{-1})'(y)=1/(2\sqrt y)$；由定理 2.1，$0<y<1$ 时 $f_Y(y)=1/(2\sqrt y)$，其余为 $0$。验证：$\int_0^1\frac{1}{2\sqrt y}\,\mathrm{d}y=\big[\sqrt y\big]_0^1=1$。

## 相关页面

- 先修：[概率空间与条件概率](foundations-axioms.md)：事件域、概率公理与独立性。
- 后续：[矩、大数律与中心极限定理](foundations-moments-limits.md)：期望、方差与极限定理。
- 延伸：[母函数、特征函数与极限定理](generating-functions.md)：用母函数与特征函数处理分布的和。

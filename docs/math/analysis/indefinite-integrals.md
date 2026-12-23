# 不定积分技巧

求导有固定法则，求原函数却没有通用算法：同一个积分可能因一个恒等变形走向完全不同的换元，也可能根本不能由初等函数表出。本页先回答原函数的存在性与导数的介值性，再按“凑微分—分部—有理化”的路线整理换元、分部、有理函数、三角有理式与根式，最后给出二项式微分的 Chebyshev 判别。

!!! tip "前置与后续"
    前置：链式法则、Lagrange 中值定理与 Fermat 定理见[导数与中值定理](../calculus/single-variable-differential-derivative.md)；基本积分表与简单换元见[一元函数积分学](../calculus/single-variable-integral.md)。

    后续：连续函数原函数的存在性、定积分版本的换元与分部见 [Riemann 积分与重积分](riemann-integral.md)；用 Darboux 和重讲可积性的另一条路线见 [Riemann 积分](../real-analysis/lebl-integral.md)。

## 1. 原函数、导数的介值性与初等表示

求导是局部运算，找原函数却要在整个区间上验证；先要回答原函数是否存在、唯一到什么程度，以及“存在”是否等于“能用初等函数写出”。

!!! abstract "定义 1.1（原函数与不定积分）"
    设 $f$ 定义在区间 $I$ 上。若 $F$ 在 $I$ 上可导且 $F'(x)=f(x)$ 对一切 $x\in I$ 成立，则称 $F$ 为 $f$ 在 $I$ 上的**原函数**。$f$ 的全体原函数记为 $\int f(x)\,\mathrm{d}x=F(x)+C$，其中 $F$ 为任一原函数，$C$ 为任意常数。

这里要求 $I$ 是区间（区间及其完备性见[实数理论](real-numbers.md)）；若定义域是两个不相交区间，原函数之差可在不同分支上取不同常数。

!!! abstract "定理 1.1（原函数相差常数）"
    若 $F,G$ 都是 $f$ 在区间 $I$ 上的原函数，则 $G-F$ 在 $I$ 上恒为常数。

??? note "证明"
    **要证**：$G-F$ 在 $I$ 上恒为常数。

    **已知**：$F'(x)=G'(x)=f(x)$ 对一切 $x\in I$ 成立；$I$ 是区间，任意两点间的闭区间包含于 $I$。

    **第一步**：令 $H=G-F$，则 $H'(x)=0$ 在 $I$ 上处处成立。

    **第二步**：任取 $x_1,x_2\in I$，在 $x_1,x_2$ 之间的闭区间上对 $H$ 用 Lagrange 中值定理，得 $H(x_2)-H(x_1)=H'(\xi)(x_2-x_1)=0$。

    **结论**：$H(x_1)=H(x_2)$，故 $G-F$ 在 $I$ 上取同一常数。$\square$

导数不能任意：它必须具有介值性，这给出原函数存在的一个必要限制。

!!! abstract "定理 1.2（导数的介值性，Darboux）"
    若 $f$ 在 $[a,b]$ 上可导（端点取单侧导数），且 $\lambda$ 严格介于 $f'(a)$ 与 $f'(b)$ 之间，则存在 $c\in(a,b)$ 使 $f'(c)=\lambda$。

??? note "证明"
    **要证**：存在 $c\in(a,b)$ 使 $f'(c)=\lambda$。

    **已知**：$f$ 在 $[a,b]$ 上可导因而连续；不妨设 $f'(a)<\lambda<f'(b)$，相反情形对 $-f$ 同理。

    **第一步**：令 $g(x)=f(x)-\lambda x$，则 $g'(a)<0<g'(b)$。由最值定理，$g$ 在 $[a,b]$ 上取到最小值，设最小点为 $c$。

    **第二步**：若 $c=a$，则 $x>a$ 时 $g(x)\ge g(a)$，从而 $g'(a)=\lim_{x\to a^+}\frac{g(x)-g(a)}{x-a}\ge0$，矛盾；同理 $c\ne b$。故 $c\in(a,b)$。

    **结论**：由 Fermat 定理 $g'(c)=0$，即 $f'(c)=\lambda$。$\square$

所以含跳跃间断点的阶梯函数在含跳跃点的区间上没有原函数。反过来，区间上的连续函数一定有原函数，其构造需要变上限积分，证明见 [Riemann 积分与重积分](riemann-integral.md)。但原函数存在不等于能由初等函数表出：$\int e^{-x^2}\,\mathrm{d}x$、$\int\frac{\sin x}{x}\,\mathrm{d}x$、$\int\sin(x^2)\,\mathrm{d}x$ 的被积函数连续，原函数却不是初等函数。

## 2. 换元法与三角代换

链式法则把复合函数求导变成乘法；反过来读，乘法中若一部分恰是另一部分内层函数的导数，就能凑微分。第二类换元则主动选 $x=\psi(t)$，把难处理的部分换掉。

!!! abstract "定理 2.1（第一换元法）"
    设 $f$ 在区间 $J$ 上有原函数 $F$，$\varphi$ 在区间 $I$ 上可导且 $\varphi(I)\subset J$，则

    $$
    \int f(\varphi(x))\varphi'(x)\,\mathrm{d}x=F(\varphi(x))+C.
    $$

??? note "证明"
    **要证**：$F(\varphi(x))$ 的导数为 $f(\varphi(x))\varphi'(x)$。

    **已知**：$F'(u)=f(u)$ 对 $u\in J$ 成立；$\varphi$ 可导且 $\varphi(I)\subset J$。

    **第一步**：由链式法则，$\frac{\mathrm{d}}{\mathrm{d}x}F(\varphi(x))=F'(\varphi(x))\varphi'(x)$。

    **第二步**：代入 $F'=f$，右端等于被积函数，故 $F(\varphi(x))$ 是原函数。

    **结论**：由定义 1.1，加上任意常数即得公式。$\square$

!!! abstract "定理 2.2（第二换元法）"
    设 $f$ 在区间 $J$ 上连续，$\psi$ 在区间 $I$ 上可导、严格单调且 $\psi'(t)\ne0$，$\psi(I)=J$。若 $G$ 是 $f(\psi(t))\psi'(t)$ 在 $I$ 上的原函数，则 $\int f(x)\,\mathrm{d}x=G(\psi^{-1}(x))+C$，$x\in J$。

??? note "证明"
    **要证**：$G(\psi^{-1}(x))$ 的导数为 $f(x)$。

    **已知**：$G'(t)=f(\psi(t))\psi'(t)$；$\psi$ 的反函数 $\psi^{-1}$ 可导，且 $(\psi^{-1})'(x)=1/\psi'(\psi^{-1}(x))$。

    **第一步**：由链式法则，$\frac{\mathrm{d}}{\mathrm{d}x}G(\psi^{-1}(x))=G'(\psi^{-1}(x))(\psi^{-1})'(x)=f(x)$。

    **结论**：由定义 1.1 得 $\int f(x)\,\mathrm{d}x=G(\psi^{-1}(x))+C$。$\square$

两类换元的区别只在公式的使用方向，最后都要换回原变量。常用配对：去 $\sqrt{a^2-x^2}$ 用 $x=a\sin t$，去 $\sqrt{a^2+x^2}$ 用 $x=a\tan t$，去 $\sqrt{x^2-a^2}$ 用 $x=a\sec t$（相应区间也可用双曲函数）；倒代换 $x=1/t$ 适合处理 $x$ 与二次根式相乘的情形。

## 3. 分部积分与递推公式

当被积函数是“多项式乘指数或三角”或“单独的对数、反三角”时，换元不直接奏效；分部把乘积的导数公式移项，用一次求导换取被积函数的简化。

!!! abstract "定理 3.1（分部积分）"
    设 $u,v$ 在区间 $I$ 上可导，且 $u'v$ 有原函数，则 $\int uv'\,\mathrm{d}x=uv-\int u'v\,\mathrm{d}x$，即 $\int u\,\mathrm{d}v=uv-\int v\,\mathrm{d}u$，其中 $\mathrm{d}u=u'\,\mathrm{d}x$、$\mathrm{d}v=v'\,\mathrm{d}x$。

??? note "证明"
    **要证**：$\int uv'\,\mathrm{d}x=uv-\int u'v\,\mathrm{d}x$。

    **已知**：$u,v$ 可导；$u'v$ 有原函数 $V$。

    **第一步**：由乘积求导法则，$(uv)'=u'v+uv'$。

    **第二步**：取 $uv-V$ 求导，得 $(uv-V)'=uv'$，故 $uv-V$ 是 $uv'$ 的原函数。

    **结论**：由定义 1.1 得 $\int uv'\,\mathrm{d}x=uv-V=uv-\int u'v\,\mathrm{d}x$，微分形式随之成立。$\square$

选取 $u$ 的原则是“求导后更简单”：对多项式 $P$，$P(x)e^{ax}$、$P(x)\sin ax$ 取 $u=P$ 并反复分部；$\ln x$、$\arcsin x$ 与多项式之积取对数或反三角；$a^2+b^2\ne0$ 时，$e^{ax}\cos bx$ 两次分部后出现原积分，移项得

$$
\int e^{ax}\cos bx\,\mathrm{d}x=\frac{e^{ax}(a\cos bx+b\sin bx)}{a^2+b^2}+C.
$$

!!! abstract "命题 3.1（$\cos^n x$ 的递推公式）"
    对 $n\ge2$，

    $$
    \int\cos^n x\,\mathrm{d}x=\frac1n\sin x\cos^{n-1}x+\frac{n-1}{n}\int\cos^{n-2}x\,\mathrm{d}x.
    $$

??? note "推导"
    **要证**：上述递推公式。

    **已知**：$(\sin x)'=\cos x$，$(\cos x)'=-\sin x$；定理 3.1。

    **第一步**：写 $\cos^n x=\cos^{n-1}x(\sin x)'$，由定理 3.1 得 $\int\cos^n x\,\mathrm{d}x=\sin x\cos^{n-1}x+(n-1)\int\sin^2x\cos^{n-2}x\,\mathrm{d}x$。

    **第二步**：用 $\sin^2x=1-\cos^2x$ 拆开，把含 $\int\cos^n x\,\mathrm{d}x$ 的项移项并除以 $n$。

    **结论**：解出上式。取 $n=2$ 得 $\int\cos^2x\,\mathrm{d}x=\frac12(x+\sin x\cos x)+C$。$\square$

## 4. 有理函数的部分分式积分

多项式只有有限项，积分立刻得到；有理函数的分母在实数域上分解后，真分式可拆成基本分式，积分问题化为有限的代数与对数、反正切运算。这给出所有有理函数都可初等积分的完整算法。

!!! abstract "定理（部分分式分解）"
    设有理函数 $R=P/Q$（$P,Q$ 为实系数多项式，$Q\ne0$）是真分式（分子次数小于分母次数）。设分母在实数域上分解为

    $$
    Q(x)=\prod_i(x-a_i)^{\alpha_i}\prod_j(x^2+p_jx+q_j)^{\mu_j},\qquad p_j^2-4q_j<0,
    $$

    其中 $\alpha_i,\mu_j$ 为正整数，$a_i,p_j,q_j\in\mathbb{R}$。则 $R$ 可唯一分解为

    $$
    R(x)=\sum_i\sum_{k=1}^{\alpha_i}\frac{A_{ik}}{(x-a_i)^k}+\sum_j\sum_{k=1}^{\mu_j}\frac{B_{jk}x+C_{jk}}{(x^2+p_jx+q_j)^k},
    $$

    其中 $A_{ik},B_{jk},C_{jk}$ 为实数且唯一；若 $R$ 是假分式（分子次数不小于分母次数），先作多项式除法。存在性与唯一性属多项式代数，本页只用其计算形式。

一次因式的项直接积分：$\int\frac{\mathrm{d}x}{(x-a)^k}=\ln|x-a|+C$（$k=1$）；$\int\frac{\mathrm{d}x}{(x-a)^k}=\frac{(x-a)^{1-k}}{1-k}+C$（$k\ge2$）。对分子为 $Ax+B$（$A,B$ 为常数）的二次因式项，先配方 $x^2+px+q=(x+\frac p2)^2+a^2$（取 $a=\sqrt{q-\frac{p^2}{4}}>0$）；令 $u=x+\frac p2$，则（$k=1$）

$$
\int\frac{Ax+B}{x^2+px+q}\,\mathrm{d}x=\frac A2\ln(u^2+a^2)+\frac{B-\frac{Ap}{2}}{a}\arctan\frac ua+C.
$$

$k>1$ 时，把分子写成 $Au+(B-\frac{Ap}{2})$ 后，$u/(u^2+a^2)^k$ 一次换元即可积出，余下的 $\int (u^2+a^2)^{-k}\,\mathrm{d}u$ 用分部积分降低 $k$，再用 $k=1$ 的情形。

## 5. 三角有理式与根式：万能代换与 Euler 代换

有理函数可积之后，“有理化”成为统一目标：找新变量使被积函数变成它的有理函数。三角有理式和含二次根式的积分都能如此处理，代价是代数运算可能变长。

!!! abstract "定理 5.1（万能代换）"
    在 $|x|<\pi$ 上令 $t=\tan\frac x2$，则

    $$
    \sin x=\frac{2t}{1+t^2},\qquad \cos x=\frac{1-t^2}{1+t^2},\qquad \mathrm{d}x=\frac{2\,\mathrm{d}t}{1+t^2},
    $$

    从而 $\int R(\sin x,\cos x)\,\mathrm{d}x=\int R\!\left(\frac{2t}{1+t^2},\frac{1-t^2}{1+t^2}\right)\frac{2\,\mathrm{d}t}{1+t^2}$ 化为 $t$ 的有理函数积分，其中 $R$ 为二元有理函数。

??? note "证明"
    **要证**：上述三式成立，且代换把三角有理式化为 $t$ 的有理函数。

    **已知**：$\sin x=2\sin\frac x2\cos\frac x2$，$\cos x=\cos^2\frac x2-\sin^2\frac x2$，$t=\tan\frac x2$。

    **第一步**：由 $\sin^2\frac x2+\cos^2\frac x2=1$ 与 $t=\sin\frac x2/\cos\frac x2$ 得 $\sin^2\frac x2=\frac{t^2}{1+t^2}$、$\cos^2\frac x2=\frac{1}{1+t^2}$；在 $|x|<\pi$ 上 $\cos\frac x2>0$，故 $\sin\frac x2=\frac{t}{\sqrt{1+t^2}}$、$\cos\frac x2=\frac{1}{\sqrt{1+t^2}}$，代入二倍角公式得前两式。

    **第二步**：$x=2\arctan t$，求导得 $\mathrm{d}x=\frac{2\,\mathrm{d}t}{1+t^2}$；三式代入即得代换公式。

    **结论**：三角有理式积分化为 $t$ 的有理函数积分。$\square$

万能代换并非总是最短：若 $R(-\sin x,\cos x)=-R(\sin x,\cos x)$，用 $u=\cos x$；若 $R(\sin x,-\cos x)=-R(\sin x,\cos x)$，用 $u=\sin x$；若 $R(-\sin x,-\cos x)=R(\sin x,\cos x)$，用 $u=\tan x$。含根式 $\sqrt[n]{\frac{ax+b}{cx+d}}$ 的积分取 $t^n=\frac{ax+b}{cx+d}$，即 $x=\frac{dt^n-b}{a-ct^n}$，此时 $\mathrm{d}x$ 与根式都是 $t$ 的有理函数。

对 $\int R(x,\sqrt{ax^2+bx+c})\,\mathrm{d}x$，可按二次三项式的形状选 Euler 代换：

- $a>0$：$\sqrt{ax^2+bx+c}=t-\sqrt a\,x$；
- $c>0$：$\sqrt{ax^2+bx+c}=xt-\sqrt c$；
- $ax^2+bx+c=a(x-\lambda)(x-\mu)$：$\sqrt{ax^2+bx+c}=t(x-\lambda)$。

平方后解出 $x$ 为 $t$ 的有理函数，$\mathrm{d}x$ 与根式也随之有理化。

## 6. 二项式微分与 Chebyshev 判别

并非所有根式都能有理化。二项式微分是一类可以完全判定的积分：能否以初等函数表示只取决于三个有理数的整数性，与具体技巧无关。

!!! abstract "定义 6.1（二项式微分）"
    在使被积函数有实意义的区间上，形如 $\int x^\alpha(a+bx^\beta)^\gamma\,\mathrm{d}x$ 的积分，其中 $a,b\in\mathbb{R}$，$\alpha,\beta,\gamma\in\mathbb{Q}$ 且 $\beta\ne0$。

!!! abstract "定理（Chebyshev 判别）"
    设 $a,b\ne0$。在 $x>0$ 的区间上，二项式微分可用初等函数表示，当且仅当 $\gamma$、$\frac{\alpha+1}{\beta}$、$\frac{\alpha+1}{\beta}+\gamma$ 三数中至少有一个是整数。相应的三种有理化换元为（记 $\gamma=p/q$，$p,q$ 为整数，$q>0$）：

    - $\gamma\in\mathbb{Z}$：取 $t=x^{1/q_0}$，其中 $q_0$ 使 $\alpha q_0,\beta q_0$ 都为整数；
    - $\frac{\alpha+1}{\beta}\in\mathbb{Z}$：取 $t=(a+bx^\beta)^{1/q}$；
    - $\frac{\alpha+1}{\beta}+\gamma\in\mathbb{Z}$：取 $t=\left(\frac{a+bx^\beta}{x^\beta}\right)^{1/q}$。

充分性由换元把被积函数化为有理函数得到；必要性是 Chebyshev 的不可初等表示定理，需要 Liouville 理论，本页只引用结论。

## 例题

!!! example "例 1.1（有理函数与不可约二次因式）"
    求 $\int\frac{5x+6}{x^2+x+1}\,\mathrm{d}x$。

??? note "解答"
    **解**：把分子写成 $\frac52(2x+1)+\frac72$，并配方 $x^2+x+1=\left(x+\frac12\right)^2+\left(\frac{\sqrt3}{2}\right)^2$。于是

    $$
    \int\frac{5x+6}{x^2+x+1}\,\mathrm{d}x=\frac52\ln(x^2+x+1)+\frac72\int\frac{\mathrm{d}x}{(x+\frac12)^2+(\frac{\sqrt3}{2})^2}=\frac52\ln(x^2+x+1)+\frac7{\sqrt3}\arctan\frac{2x+1}{\sqrt3}+C.
    $$

!!! example "例 1.2（Euler 第一代换）"
    求 $\int\frac{\mathrm{d}x}{x\sqrt{1+x^2}}$。

??? note "解答"
    **解**：取 Euler 第一代换 $\sqrt{1+x^2}=t-x$，即 $t=x+\sqrt{1+x^2}$。平方整理得

    $$
    x=\frac{t^2-1}{2t},\qquad \sqrt{1+x^2}=\frac{t^2+1}{2t},\qquad \mathrm{d}x=\frac{t^2+1}{2t^2}\,\mathrm{d}t.
    $$

    代入得

    $$
    \int\frac{\mathrm{d}x}{x\sqrt{1+x^2}}=\int\frac{2\,\mathrm{d}t}{t^2-1}=\ln\left|\frac{t-1}{t+1}\right|+C.
    $$

    由 $\frac{t-1}{t+1}=\frac{x}{1+\sqrt{1+x^2}}$ 换回原变量，得 $\ln\left|\frac{x}{1+\sqrt{1+x^2}}\right|+C$，在 $x\ne0$ 的相应区间上成立。

## 习题

1. 用 Chebyshev 判别求 $\int\frac{\sqrt{1+\sqrt x}}{\sqrt x}\,\mathrm{d}x$。
2. 判断定理 1.1 中“$I$ 为区间”能否去掉：设定义域改为 $D=(-1,0)\cup(0,1)$，$f(x)=0$。构造 $f$ 在 $D$ 上的两个原函数，使它们之差不是常数。

??? note "习题答案"
    **1.** 写成 $x^{-1/2}(1+x^{1/2})^{1/2}$，故 $\alpha=-1/2$、$\beta=1/2$、$\gamma=1/2$，且 $\frac{\alpha+1}{\beta}=1\in\mathbb{Z}$。取 $t=(1+\sqrt x)^{1/2}$，则 $x=(t^2-1)^2$、$\mathrm{d}x=4t(t^2-1)\,\mathrm{d}t$，故 $I=4\int t^2\,\mathrm{d}t=\frac43t^3+C=\frac43(1+\sqrt x)^{3/2}+C$。

    **2.** 不能去掉。取 $F(x)=0$；$G(x)=0$（$x\in(-1,0)$）、$G(x)=1$（$x\in(0,1)$）。二者在 $D$ 上可导且导数都为 $0$，故都是 $f=0$ 的原函数，但 $G-F$ 在 $D$ 上不是常数。定理 1.1 的证明在 $x_1,x_2$ 分属两个分支时失效，因为连接它们的闭区间不包含于 $D$。

## 相关页面

- [本区索引](index.md)：本区页面定位与阅读顺序。
- [定积分的应用](integral-applications.md) 与 [反常积分](improper-integrals.md)：定积分式的微元法，以及无界区间与瑕点的收敛判别。
- [复积分与 Cauchy 定理](../math-physics/integration.md)：复变函数中的积分技巧，可与本页的换元、分部对照。

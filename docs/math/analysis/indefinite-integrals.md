# 不定积分技巧

求导有固定法则，求原函数却没有通用算法：同一个积分可能只差一个恒等变形就走向完全不同的换元，也可能根本不能用初等函数表示。本页把不定积分从机械计算推进到可判定的结构：先讨论原函数的存在性与导数的介值性，再系统整理换元、分部、有理函数、三角有理式与根式有理化，最后给出二项式微分的 Chebyshev 判别。

!!! tip "前置与后续"
    前置：链式法则、中值定理与 Fermat 定理见[导数与中值定理](../calculus/single-variable-differential-derivative.md)；基本积分表和简单换元见[一元函数积分学](../calculus/single-variable-integral.md)。

    后续：连续函数原函数的存在性、定积分版本的换元与分部见 [Riemann 积分与重积分](riemann-integral.md)；另一条讲法见 [Riemann 积分（实分析）](../real-analysis/lebl-integral.md)。

## 1. 原函数的存在性、Darboux 性质与不可初等表示

求导是局部运算，反向验证却要找到整个区间上的函数，所以先要回答两个问题：原函数会不会不存在？存在时是否一定能写出初等表达式？

!!! abstract "定义 1.1（原函数与不定积分）"
    设 $f$ 定义在区间 $I$ 上。若 $F$ 在 $I$ 上可导且 $F'(x)=f(x)$ 对一切 $x\in I$ 成立，则称 $F$ 为 $f$ 在 $I$ 上的**原函数**。$f$ 的全体原函数记为

    $$
    \int f(x)\,\mathrm{d}x=F(x)+C,
    $$

    其中 $C$ 为任意常数，$F$ 为任一原函数。

!!! abstract "定理 1.1（原函数相差常数）"
    若 $F,G$ 都是 $f$ 在区间 $I$ 上的原函数，则 $G-F$ 在 $I$ 上恒为常数。

??? note "证明"
    **要证**：$G-F$ 在 $I$ 上恒为常数。
    **已知**：(1) $F'(x)=G'(x)=f(x)$ 对一切 $x\in I$ 成立；(2) $I$ 为区间，任意两点间的闭区间包含于 $I$。
    **第一步**：令 $H=G-F$，则 $H'(x)=0$ 在 $I$ 上处处成立。
    **第二步**：任取 $x_1,x_2\in I$，在 $x_1,x_2$ 之间用 Lagrange 中值定理，得 $H(x_2)-H(x_1)=H'(\xi)(x_2-x_1)=0$。
    **结论**：$H(x_1)=H(x_2)$，即 $G-F$ 取同一常数。$\square$

导数不能任意：它必须具有介值性，这给出原函数存在的一个必要限制。

!!! abstract "定理 1.2（导数的介值性，Darboux）"
    若 $f$ 在 $[a,b]$ 上可导，且 $\lambda$ 严格介于 $f'(a)$ 与 $f'(b)$ 之间，则存在 $c\in(a,b)$ 使 $f'(c)=\lambda$。

??? note "证明"
    **要证**：存在 $c\in(a,b)$ 使 $f'(c)=\lambda$。
    **已知**：(1) $f$ 在 $[a,b]$ 上可导因而连续；(2) 不妨设 $f'(a)<\lambda<f'(b)$，相反情形对 $-f$ 同理。
    **第一步**：令 $g(x)=f(x)-\lambda x$，则 $g'(a)<0<g'(b)$。$g$ 在 $[a,b]$ 上连续，由最值定理取到最小值，设最小点为 $c$。
    **第二步**：若 $c=a$，则 $x>a$ 时 $g(x)\ge g(a)$，从而 $g'(a)=\lim_{x\to a^+}\frac{g(x)-g(a)}{x-a}\ge0$，矛盾；同理 $c\ne b$。故 $c\in(a,b)$。
    **结论**：由 Fermat 定理 $g'(c)=0$，即 $f'(c)=\lambda$。$\square$

所以有跳跃间断点的阶梯函数在含跳跃点的区间上没有原函数。另一方面，区间上的连续函数一定有原函数，其构造需要变上限积分，证明见 [Riemann 积分与重积分](riemann-integral.md)；但“原函数存在”与“原函数能由初等函数表出”是两回事，例如 $\int e^{-x^2}\,\mathrm{d}x$、$\int \frac{\sin x}{x}\,\mathrm{d}x$、$\int \sin(x^2)\,\mathrm{d}x$、$\int \frac{\mathrm{d}x}{\sqrt{1+x^3}}$ 的原函数存在却都不是初等函数。

## 2. 换元法与三角代换

链式法则把复合函数求导变成一个乘法；反过来读，乘法中若一部分恰是另一部分内层函数的导数，就能“凑微分”。第二类换元则主动选 $x=\psi(t)$，把难处理的部分换掉。

!!! abstract "定理 2.1（第一换元法）"
    设 $f$ 在区间 $J$ 上有原函数 $F$，$\varphi$ 在区间 $I$ 上可导且 $\varphi(I)\subset J$，则

    $$
    \int f(\varphi(x))\varphi'(x)\,\mathrm{d}x=F(\varphi(x))+C.
    $$

??? note "证明"
    **要证**：$F(\varphi(x))$ 的导数为 $f(\varphi(x))\varphi'(x)$。
    **已知**：(1) $F'(u)=f(u)$ 对 $u\in J$ 成立；(2) $\varphi$ 可导且 $\varphi(I)\subset J$。
    **第一步**：由链式法则，$\frac{\mathrm{d}}{\mathrm{d}x}F(\varphi(x))=F'(\varphi(x))\varphi'(x)$。
    **第二步**：代入 $F'=f$ 得右端等于被积函数，再由定义 1.1 加上任意常数。
    **结论**：公式成立。$\square$

!!! abstract "定理 2.2（第二换元法）"
    设 $x=\psi(t)$ 可导、单调且 $\psi'(t)\ne0$，$f$ 连续。若 $G$ 是 $f(\psi(t))\psi'(t)$ 的一个原函数，则 $\int f(x)\,\mathrm{d}x=G(\psi^{-1}(x))+C$。

这个定理的验证是对右端求导并利用反函数求导法则，关键条件是单调与 $\psi'\ne0$，它保证反函数存在；两类换元的区别只在公式使用方向，最后都要换回原变量。常见配对如下：

- 去 $\sqrt{a^2-x^2}$ 用 $x=a\sin t$，去 $\sqrt{a^2+x^2}$ 用 $x=a\tan t$，去 $\sqrt{x^2-a^2}$ 用 $x=a\sec t$；在相应区间也可用 $x=a\sinh t$ 或 $x=a\cosh t$。
- 倒代换 $x=1/t$ 适合处理 $x$ 的因子与二次根式相乘，例如 $\int\frac{\mathrm{d}x}{x\sqrt{x^2+1}}$；它把 $x=0$ 或 $x\to\infty$ 的困难移到 $t$ 的端点。

## 3. 分部积分与递推公式

当被积函数是“多项式 $\times$ 指数或三角”或“单独的对数、反三角”时，换元不直接奏效；分部把乘积的导数公式移项，用一次求导换取被积函数的简化。

!!! abstract "定理 3.1（分部积分）"
    设 $u,v$ 在区间上可导，且 $u'v$ 有原函数，则

    $$
    \int u v'\,\mathrm{d}x=uv-\int u'v\,\mathrm{d}x,\qquad \int u\,\mathrm{d}v=uv-\int v\,\mathrm{d}u.
    $$

??? note "证明"
    **要证**：上式成立。
    **已知**：(1) $u,v$ 可导；(2) $u'v$ 有原函数 $V$。
    **第一步**：由乘积求导，$(uv)'=u'v+uv'$。
    **第二步**：取 $uv-V$ 求导，得 $uv'=(uv)'-u'v$，故其原函数为 $uv-V$。
    **结论**：移项即得 $\int uv'\,\mathrm{d}x=uv-\int u'v\,\mathrm{d}x$，微分形式随之成立。$\square$

选取 $u$ 的原则是“求导后更简单”：$P(x)e^{ax}$、$P(x)\sin ax$ 取 $u=P$ 并反复分部；$\ln x$、$\arcsin x$ 与多项式之积取对数或反三角；$e^{ax}\cos bx$ 两次分部后会出现原积分，移项解出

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
    **已知**：(1) $(\sin x)'=\cos x$，$(\cos x)'=-\sin x$；(2) 定理 3.1。
    **第一步**：写 $\cos^n x=\cos^{n-1}x(\sin x)'$，分部得 $\sin x\cos^{n-1}x+(n-1)\int\sin^2x\cos^{n-2}x\,\mathrm{d}x$。
    **第二步**：用 $\sin^2x=1-\cos^2x$ 拆开，把含 $\int\cos^n x$ 的项移项。
    **结论**：解出上式。对 $n=2$ 得 $\int\cos^2x\,\mathrm{d}x=\frac12(x+\sin x\cos x)+C$。$\square$

## 4. 有理函数的部分分式积分

多项式只有有限项，积分立刻得到；有理函数的分母因式分解后，真分式可拆成若干基本分式，于是积分问题化为有限的代数与对数、反正切运算。这个方法给出“所有有理函数都可初等积分”的完整算法。

!!! abstract "定理 4.1（部分分式分解）"
    设 $R=P/Q$ 是真分式，其中

    $$
    Q(x)=\prod_i(x-a_i)^{\alpha_i}\prod_j(x^2+p_jx+q_j)^{\mu_j},\qquad p_j^2-4q_j<0.
    $$

    则 $R$ 唯一分解为

    $$
    R(x)=\sum_i\sum_{k=1}^{\alpha_i}\frac{A_{ik}}{(x-a_i)^k}+\sum_j\sum_{k=1}^{\mu_j}\frac{B_{jk}x+C_{jk}}{(x^2+p_jx+q_j)^k},
    $$

    所有系数为实数且唯一；若 $R$ 是假分式，先作多项式除法。

一次因式的项直接积分：$\int(x-a)^{-k}\,\mathrm{d}x=\ln|x-a|+C$（$k=1$），$=\dfrac{(x-a)^{1-k}}{1-k}+C$（$k\ge2$）。二次因式先配方 $x^2+px+q=(x+\frac p2)^2+a^2$、$a^2=q-\frac{p^2}{4}$，令 $u=x+\frac p2$，则

$$
\int\frac{Ax+B}{(x^2+px+q)^k}\,\mathrm{d}x=A\int\frac{u}{(u^2+a^2)^k}\,\mathrm{d}u+\left(B-\frac{Ap}{2}\right)I_k.
$$

前一个积分在 $k=1$ 时为 $\frac12\ln(u^2+a^2)$，$k\ge2$ 时为 $\frac{(u^2+a^2)^{1-k}}{2(1-k)}$；$I_k$ 由下面的递推降低指标。

!!! abstract "命题 4.1（$I_k$ 的递推）"
    记 $I_k=\int\frac{\mathrm{d}u}{(u^2+a^2)^k}$，则 $I_1=\frac1a\arctan\frac ua+C$，且对 $k\ge1$，

    $$
    I_{k+1}=\frac{u}{2ka^2(u^2+a^2)^k}+\frac{2k-1}{2ka^2}I_k.
    $$

## 5. 三角有理式与根式：万能代换与 Euler 代换

有理函数可积之后，“有理化”就成为统一目标：找新变量使被积函数变成它的有理函数。三角有理式和含二次根式的积分都能如此处理，代价是代数运算可能变长。

!!! abstract "定理 5.1（万能代换）"
    在 $|x|<\pi$ 上令 $t=\tan\frac x2$，则

    $$
    \sin x=\frac{2t}{1+t^2},\qquad \cos x=\frac{1-t^2}{1+t^2},\qquad \mathrm{d}x=\frac{2\,\mathrm{d}t}{1+t^2},
    $$

    从而 $\int R(\sin x,\cos x)\,\mathrm{d}x=\int R\!\left(\frac{2t}{1+t^2},\frac{1-t^2}{1+t^2}\right)\frac{2\,\mathrm{d}t}{1+t^2}$ 化为 $t$ 的有理函数积分。

万能代换并非总是最短：若 $R$ 关于 $\sin x$ 为奇函数可用 $u=\cos x$，关于 $\cos x$ 为奇函数可用 $u=\sin x$，关于二者同时为偶函数可用 $u=\tan x$。对 $\int R\!\left(x,\sqrt[n]{\frac{ax+b}{cx+d}}\right)\mathrm{d}x$，取 $t^n=\frac{ax+b}{cx+d}$，即 $x=\frac{dt^n-b}{a-ct^n}$；此时 $\mathrm{d}x$ 与根式都是 $t$ 的有理函数，积分化为有理函数积分。

!!! abstract "命题 5.1（Euler 代换）"
    对 $\int R(x,\sqrt{ax^2+bx+c})\,\mathrm{d}x$，可按二次三项式的形状选换元：

    - $a>0$：$\sqrt{ax^2+bx+c}=t-\sqrt a\,x$；
    - $c>0$：$\sqrt{ax^2+bx+c}=xt-\sqrt c$；
    - $ax^2+bx+c=a(x-\lambda)(x-\mu)$：$\sqrt{ax^2+bx+c}=t(x-\lambda)$。

    平方后解出 $x$ 为 $t$ 的有理函数，$\mathrm{d}x$ 与根式也随之有理化。


## 6. 二项式微分与 Chebyshev 判别

并非所有根式都能有理化。二项式微分是一类可以完全判定的积分：能否初等表示只取决于三个有理数的整数性，与积分技巧无关。

!!! abstract "定义 6.1（二项式微分）"
    形如 $\int x^\alpha(a+bx^\beta)^\gamma\,\mathrm{d}x$ 的积分，其中 $a,b\in\mathbb{R}$，$\alpha,\beta,\gamma\in\mathbb{Q}$ 且 $\beta\ne0$。

!!! abstract "定理 6.1（Chebyshev 判别）"
    设 $a,b\ne0$，则二项式微分可用初等函数表示，当且仅当 $\gamma$、$\frac{\alpha+1}{\beta}$、$\frac{\alpha+1}{\beta}+\gamma$ 三数中至少有一个是整数。相应的三种有理化换元为：

    - $\gamma\in\mathbb{Z}$：取 $t=x^\beta$，再令 $t=u^q$ 消去 $(\alpha+1)/\beta-1$ 的分数幂；
    - $\frac{\alpha+1}{\beta}\in\mathbb{Z}$：记 $\gamma=p/q$，取 $t=(a+bx^\beta)^{1/q}$；
    - $\frac{\alpha+1}{\beta}+\gamma\in\mathbb{Z}$：记 $\gamma=p/q$，取 $t=\left(\frac{a+bx^\beta}{x^\beta}\right)^{1/q}$。

    充分性由换元把被积函数化为有理函数得到；必要性是 Chebyshev 的不可初等表示定理，需要 Liouville 理论，这里只引用结论。

## 例题

!!! example "例 7.1（有理函数与不可约二次因式）"
    求 $\int\frac{5x+6}{x^2+x+1}\,\mathrm{d}x$。

??? note "解答"
    把分子拆成二次式的导数与常数：

    $$
    \frac{5x+6}{x^2+x+1}=\frac52\frac{2x+1}{x^2+x+1}+\frac72\frac1{x^2+x+1}.
    $$

    于是

    $$
    \int\frac{5x+6}{x^2+x+1}\,\mathrm{d}x=\frac52\ln(x^2+x+1)+\frac72\int\frac{\mathrm{d}x}{\left(x+\frac12\right)^2+\left(\frac{\sqrt3}{2}\right)^2}.
    $$

    第二项用 $\int\frac{\mathrm{d}u}{u^2+a^2}=\frac1a\arctan\frac ua$，取 $a=\frac{\sqrt3}{2}$，故原积分 $=\frac52\ln(x^2+x+1)+\frac7{\sqrt3}\arctan\frac{2x+1}{\sqrt3}+C$。

!!! example "例 7.2（Euler 第一代换）"
    求 $\int\frac{\mathrm{d}x}{x\sqrt{1+x^2}}$。

??? note "解答"
    取 Euler 第一代换 $\sqrt{1+x^2}=t-x$，即 $t=x+\sqrt{1+x^2}$。平方整理得

    $$
    x=\frac{t^2-1}{2t},\qquad \sqrt{1+x^2}=\frac{t^2+1}{2t},\qquad \mathrm{d}x=\frac{t^2+1}{2t^2}\,\mathrm{d}t.
    $$

    代入得

    $$
    \int\frac{\mathrm{d}x}{x\sqrt{1+x^2}}=\int\frac{2\,\mathrm{d}t}{t^2-1}=\ln\left|\frac{t-1}{t+1}\right|+C.
    $$

    由 $(t-1)/(t+1)=x/(1+\sqrt{1+x^2})$，换回原变量得 $\ln\left|\frac{x}{1+\sqrt{1+x^2}}\right|+C$；$x<0$ 时由对称性同样成立。

!!! example "例 7.3（二项式微分）"
    求 $\int\frac{\mathrm{d}x}{\sqrt{x}(1+\sqrt[3]{x})}$。

??? note "解答"
    写成 $x^{-1/2}(1+x^{1/3})^{-1}$，故 $\alpha=-1/2$、$\beta=1/3$、$\gamma=-1$，符合判别中第一种情形。令 $t=x^{1/3}$，则 $x=t^3$、$\mathrm{d}x=3t^2\mathrm{d}t$，

    $$
    I=3\int\frac{t^{1/2}}{1+t}\,\mathrm{d}t.
    $$

    再令 $u=t^{1/2}$，则 $t=u^2$、$\mathrm{d}t=2u\,\mathrm{d}u$，

    $$
    I=6\int\frac{u^2}{1+u^2}\,\mathrm{d}u=6(u-\arctan u)+C=6\left(x^{1/6}-\arctan x^{1/6}\right)+C.
    $$

## 习题

1. 求 $\int\frac{x+3}{x^2-5x+6}\,\mathrm{d}x$。
2. 用万能代换求 $\int\frac{\mathrm{d}x}{1+\sin x}$。
3. 用 Chebyshev 判别求 $\int\frac{\sqrt{1+\sqrt x}}{\sqrt x}\,\mathrm{d}x$。

??? note "习题答案"
    1. $x^2-5x+6=(x-2)(x-3)$，设 $\frac{x+3}{(x-2)(x-3)}=\frac{A}{x-2}+\frac{B}{x-3}$，解得 $A=-5$、$B=6$，故 $I=-5\ln|x-2|+6\ln|x-3|+C$。
    2. 令 $t=\tan\frac x2$，则 $1+\sin x=\frac{(t+1)^2}{1+t^2}$，故 $I=\int\frac{2\,\mathrm{d}t}{(t+1)^2}=-\frac2{1+t}+C=-\frac2{1+\tan(x/2)}+C$。
    3. 写成 $x^{-1/2}(1+x^{1/2})^{1/2}$，故 $\alpha=-1/2$、$\beta=1/2$、$\gamma=1/2$，且 $\frac{\alpha+1}{\beta}=1\in\mathbb{Z}$。令 $x=t^2$，则 $I=2\int\sqrt{1+t}\,\mathrm{d}t=\frac43(1+t)^{3/2}+C=\frac43(1+\sqrt x)^{3/2}+C$。

## 相关页面

- [一元函数积分学](../calculus/single-variable-integral.md)：基本积分表、简单换元与分部积分的入门版本。
- [导数与中值定理](../calculus/single-variable-differential-derivative.md)：链式法则、Lagrange 中值定理与 Fermat 定理。
- [Riemann 积分与重积分](riemann-integral.md)：连续函数原函数的存在性、定积分的换元与分部。
- [实数理论](real-numbers.md)：区间、确界与完备性，是常数论证的基础。
- [Riemann 积分（实分析）](../real-analysis/lebl-integral.md)：Darboux 和与微积分基本定理的另一条路线。
- [复积分与 Cauchy 定理](../math-physics/integration.md)：复变函数中的积分技巧。
- [定积分的应用](integral-applications.md) 与 [反常积分](improper-integrals.md)：前者把微元法用到面积、体积与和式估计，后者处理无界区间与瑕点。

# Zeta 函数的零点与素数定理

记 $\pi(x)$ 为不超过 $x$ 的素数个数，素数定理断言 $\pi(x)\sim x/\log x$。直接分析 $\pi(x)$ 很困难；解析证明把它化归为带权计数函数 $\psi(x)$ 与 $\psi_1(x)$ 的渐近。本页证明 Euler 乘积、$\zeta$ 在直线 $\operatorname{Re}s=1$ 上无零点、$1/\zeta$ 与 $\zeta'/\zeta$ 在附近的增长估计，并通过围道积分得到 $\psi_1(x)\sim x^2/2$，从而完成素数定理的证明。

!!! tip "前置与后续"
    前置：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)（Euler 乘积、函数方程与增长估计）、[Laurent 展开与残数定理](laurent-residue.md)、[全纯函数的积分表示](cauchy-integral.md)。后续：本页使用的零点估计与显式公式是进一步研究零点分布、Riemann 假设的入口，也可继续读[椭圆函数与 Theta 函数](elliptic-theta.md)；还可回到[复变函数目录](index.md)查看整个知识框架。

## 1. 素数计数与 $\zeta$ 的零点

Euler 乘积把 $\zeta$ 的解析性质与素数直接联系起来；$\zeta$ 的极点与零点位置则控制着素数的分布。为了回避 $\pi(x)$ 的阶跃性，引入按素数幂计权的 $\Lambda(n)$ 与 $\psi(x)$。

!!! abstract "定义 1.1（素数计数与 Chebyshev 函数）"
    对 $x\ge1$，令 $\pi(x)=\#\{p\le x:p\text{ 为素数}\}$；定义 von Mangoldt 函数

    $$\Lambda(n)=\begin{cases}\log p,&n=p^m,\ m\ge1,\\0,&\text{其他},\end{cases}$$

    并令 $\psi(x)=\sum_{n\le x}\Lambda(n)=\sum_{p^m\le x}\log p$，$\psi_1(x)=\int_1^x\psi(u)\,du=\sum_{n\le x}\Lambda(n)(x-n)$。

!!! abstract "定理 1.1（Euler 乘积）"
    对 $\operatorname{Re}s>1$，$\zeta(s)=\prod_p(1-p^{-s})^{-1}$，其中乘积遍历所有素数。故 $\zeta$ 在 $\operatorname{Re}s>1$ 上无零点。

??? note "证明"
    **要证**：Euler 乘积公式。
    **已知**：$\operatorname{Re}s>1$ 时 $\sum n^{-s}$ 绝对收敛。
    **第一步**：对 $M>N$，由算术基本定理，每个 $n\le N$ 的素因子都不超过 $N$，故

    $$\sum_{n\le N}\frac1{n^s}\le\prod_{p\le N}\left(1+\frac1{p^s}+\cdots+\frac1{p^{Ms}}\right)\le\prod_{p\le N}\frac1{1-p^{-s}}\le\prod_p\frac1{1-p^{-s}}.$$

    令 $M,N\to\infty$ 得 $\zeta(s)\le\prod_p(1-p^{-s})^{-1}$。
    **第二步**：反向地，对每个 $N$，$\prod_{p\le N}(1+p^{-s}+\cdots+p^{-Ms})\le\sum_{n\ge1}n^{-s}=\zeta(s)$；先令 $M\to\infty$ 再令 $N\to\infty$ 得反向不等式。
    **结论**：Euler 乘积成立；乘积中每因子非零且收敛，故 $\zeta$ 在 $\operatorname{Re}s>1$ 上无零点。$\square$

由 Euler 乘积取对数，对 $\operatorname{Re}s>1$ 有 $\log\zeta(s)=\sum_{p,m}\frac{p^{-ms}}{m}=\sum_{n\ge1}c_nn^{-s}$，其中 $c_n\ge0$（$n=p^m$ 时 $c_n=1/m$，否则为 $0$）。又由函数方程，$\zeta$ 在 $\operatorname{Re}s<0$ 内的零点只有负偶数 $-2,-4,\dots$；把这些称为平凡零点，剩下的区域 $0\le\operatorname{Re}s\le1$ 称为临界带。

!!! abstract "定理 1.2（在直线 $\operatorname{Re}s=1$ 上无零点）"
    对一切 $t\in\mathbb R$，$\zeta(1+it)\ne0$。

??? note "证明"
    **要证**：$\zeta(1+it_0)\ne0$ 对一切 $t_0\in\mathbb R$ 成立。
    **已知**：$\operatorname{Re}s>1$ 时 $\log\zeta(s)=\sum c_nn^{-s}$ 且 $c_n\ge0$；$\zeta$ 在 $s=1$ 有残数为 $1$ 的单极点；$\zeta$ 在 $1+it_0$ 与 $1+2it_0$ 处全纯。
    **第一步**：对 $\sigma>1$ 与 $t\in\mathbb R$，取实部并利用三角恒等式 $3+4\cos\theta+\cos2\theta=2(1+\cos\theta)^2\ge0$，得

    $$\log|\zeta(\sigma)^3\zeta(\sigma+it)^4\zeta(\sigma+2it)|=\sum_n c_nn^{-\sigma}\bigl(3+4\cos(t\log n)+\cos(2t\log n)\bigr)\ge0,$$

    故 $|\zeta(\sigma)^3\zeta(\sigma+it)^4\zeta(\sigma+2it)|\ge1$。
    **第二步**：反设 $\zeta(1+it_0)=0$（$t_0\ne0$）。因零点阶至少为 $1$，当 $\sigma\to1^+$ 时 $|\zeta(\sigma+it_0)|^4\le C(\sigma-1)^4$；由单极点得 $|\zeta(\sigma)|^3\le C'(\sigma-1)^{-3}$；又 $\zeta(\sigma+2it_0)$ 有界。故第一步中的乘积当 $\sigma\to1^+$ 时趋于 $0$，与它不小于 $1$ 矛盾。
    **结论**：$\zeta$ 在 $\operatorname{Re}s=1$ 上无零点。$\square$

## 2. $1/\zeta$ 与 $\zeta'/\zeta$ 的估计

无零点定理的定量形式是：$1/\zeta$ 在直线 $\sigma=1$ 附近只有任意小的多项式增长。结合 $\zeta'$ 的增长，可得到对数导数 $\zeta'/\zeta$ 的估计，它们用于控制围道积分余项。

!!! abstract "命题 2.1（$1/\zeta$ 的估计）"
    对每个 $\varepsilon>0$，存在 $c_\varepsilon>0$ 使当 $\sigma\ge1$、$|t|\ge1$ 时有

    $$\frac{1}{|\zeta(\sigma+it)|}\le c_\varepsilon|t|^\varepsilon.$$

??? note "证明"
    **要证**：上述估计。
    **已知**：对 $\sigma>1$，$|\zeta(\sigma)^3\zeta(\sigma+it)^4\zeta(\sigma+2it)|\ge1$；$\Gamma$ 页中的估计 $|\zeta(\sigma+2it)|\le c|t|^\varepsilon$（$\sigma\ge1$）与 $|\zeta'(\sigma+it)|\le c|t|^\varepsilon$（$\sigma\ge1$）；$\zeta$ 在 $1$ 处残数为 $1$。
    **第一步**：由 $|\zeta(\sigma)|^3\le C(\sigma-1)^{-3}$ 与 $|\zeta(\sigma+2it)|\le c|t|^\varepsilon$，得

    $$|\zeta(\sigma+it)|^4\ge c'(\sigma-1)^3|t|^{-\varepsilon}\qquad(\sigma>1,\ |t|\ge1).$$

    **第二步**：若 $\sigma-1\ge A|t|^{-5\varepsilon}$，上式立即给出 $|\zeta(\sigma+it)|\ge c|t|^{-4\varepsilon}$。若 $\sigma-1<A|t|^{-5\varepsilon}$，取 $\sigma'=1+A|t|^{-5\varepsilon}>\sigma$，由中值定理与 $|\zeta'|$ 估计，$|\zeta(\sigma'+it)-\zeta(\sigma+it)|\le C(\sigma'-1)|t|^\varepsilon$。适当选取 $A$ 使第一步的下界在 $\sigma'$ 处占优，得 $|\zeta(\sigma+it)|\ge c|t|^{-4\varepsilon}$。
    **第三步**：把 $\varepsilon$ 换成 $\varepsilon/4$，即得 $1/|\zeta(\sigma+it)|\le c_\varepsilon|t|^\varepsilon$。
    **结论**：命题成立。$\square$

!!! abstract "命题 2.2（对数导数的估计）"
    对每个 $\eta>0$，存在 $A_\eta>0$ 使 $\sigma\ge1$、$|t|\ge1$ 时

    $$\left|\frac{\zeta'(s)}{\zeta(s)}\right|\le A_\eta|t|^{\eta}.$$

由命题 2.1 与 $|\zeta'(s)|\le c|t|^{\eta}$（取 $\varepsilon=\eta/2$ 并调整常数）直接得到。

## 3. 从 $\pi(x)$ 到 $\psi(x)$ 与 $\psi_1(x)$

素数定理的证明分两步化归：先把 $\pi(x)$ 的渐近等价于 $\psi(x)$ 的渐近，再把 $\psi(x)$ 的渐近化归为更容易积分的 $\psi_1(x)$ 的渐近。

!!! abstract "命题 3.1（由 $\psi$ 推出 $\pi$）"
    若 $\psi(x)\sim x$（$x\to\infty$），则 $\pi(x)\sim x/\log x$。

??? note "证明"
    **要证**：$\lim_{x\to\infty}\pi(x)\log x/x=1$。
    **已知**：$\psi(x)=\sum_{p\le x}\left[\frac{\log x}{\log p}\right]\log p$ 且单调不减；$\psi(x)\sim x$。
    **第一步**：由 $\left[\frac{\log x}{\log p}\right]\le\frac{\log x}{\log p}$ 得 $\psi(x)\le\pi(x)\log x$，故 $\liminf\pi(x)\log x/x\ge\lim\psi(x)/x=1$。
    **第二步**：任取 $0<\alpha<1$。由 $\psi(x)\ge\sum_{x^\alpha<p\le x}\log p\ge(\pi(x)-\pi(x^\alpha))\log x^\alpha$ 得

    $$\psi(x)+\alpha\pi(x^\alpha)\log x\ge\alpha\pi(x)\log x.$$

    除以 $x$，用 $\pi(x^\alpha)\le x^\alpha$ 与 $\psi(x)/x\to1$，得 $1\ge\alpha\limsup\pi(x)\log x/x$。令 $\alpha\uparrow1$ 得 $\limsup\le1$。
    **结论**：上下极限都等于 $1$，故 $\pi(x)\sim x/\log x$。$\square$

!!! abstract "命题 3.2（由 $\psi_1$ 推出 $\psi$）"
    若 $\psi_1(x)\sim x^2/2$，则 $\psi(x)\sim x$。

??? note "证明"
    **要证**：$\lim_{x\to\infty}\psi(x)/x=1$。
    **已知**：$\psi_1(x)=\int_1^x\psi(u)du$；$\psi$ 单调不减；$\psi_1(x)\sim x^2/2$。
    **第一步**：对 $0<\alpha<1<\beta$，由 $\psi$ 单调性，

    $$\frac{1}{(1-\alpha)x}\int_{\alpha x}^{x}\psi(u)\,du\le\psi(x)\le\frac{1}{(\beta-1)x}\int_x^{\beta x}\psi(u)\,du.$$

    **第二步**：右端等于 $\frac{\psi_1(\beta x)-\psi_1(x)}{(\beta-1)x}$；由 $\psi_1(t)\sim t^2/2$，上极限不超过 $\lim\frac{\frac12\beta^2x^2-\frac12x^2}{(\beta-1)x^2}=\frac{\beta+1}{2}$。令 $\beta\downarrow1$ 得 $\limsup\psi(x)/x\le1$。
    **第三步**：同理用左端与 $\alpha\uparrow1$ 得 $\liminf\psi(x)/x\ge1$。
    **结论**：$\psi(x)\sim x$。$\square$

## 4. 显式公式与素数定理

把 $\psi_1(x)$ 写成围道积分，就能用 $\zeta$ 的解析性质计算它的渐近。积分路径从 $\operatorname{Re}s=c>1$ 向直线 $\operatorname{Re}s=1$ 移动时，只有 $s=1$ 的极点留下主项；其余部分用上一节的估计证明是小量。

!!! abstract "引理 4.1（一个围道积分）"
    设 $c>0$、$a>0$，则

    $$\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\frac{a^s}{s(s+1)}\,ds=\begin{cases}0,&0<a\le1,\\1-\dfrac{1}{a},&a\ge1.\end{cases}$$

??? note "证明"
    **要证**：上述围道积分值。
    **已知**：残数定理；$|a^s|=a^c$ 在直线 $\operatorname{Re}s=c$ 上成立。
    **第一步**：$a\ge1$ 时把围道向左闭合（$a^s=e^{s\log a}$ 在左半平面衰减），内部有 $s=0$ 与 $s=-1$ 两个单极点，残数分别为 $1$ 与 $-1/a$；半圆弧上 $|s(s+1)|\ge T^2/2$、$|a^s|\le a^c$，故弧积分 $O(T^{-1})\to0$。
    **第二步**：$0<a\le1$ 时向右闭合（$a^s$ 在右半平面衰减），内部无极点，故积分为 $0$；弧积分同样趋于零。
    **结论**：公式成立。$\square$

!!! abstract "命题 4.2（$\psi_1$ 的显式公式）"
    对 $c>1$ 与 $x>0$，

    $$\psi_1(x)=\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\frac{x^{s+1}}{s(s+1)}\left(-\frac{\zeta'(s)}{\zeta(s)}\right)ds.$$

??? note "证明"
    **要证**：上述积分恒等式。
    **已知**：$\operatorname{Re}s>1$ 时 $-\zeta'(s)/\zeta(s)=\sum_{n\ge1}\Lambda(n)n^{-s}$（对 $\log\zeta$ 逐项求导）；引理 4.1。
    **第一步**：在 $\operatorname{Re}s=c>1$ 上绝对收敛，逐项积分得

    $$\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\frac{x^{s+1}}{s(s+1)}\left(-\frac{\zeta'(s)}{\zeta(s)}\right)ds=x\sum_{n\ge1}\Lambda(n)\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\frac{(x/n)^s}{s(s+1)}ds.$$

    **第二步**：由引理 4.1（$a=x/n$），右边各项当 $n>x$ 时为 $0$，当 $n\le x$ 时为 $1-n/x$。于是结果为 $x\sum_{n\le x}\Lambda(n)(1-n/x)=\sum_{n\le x}\Lambda(n)(x-n)=\psi_1(x)$。
    **结论**：显式公式成立。$\square$

!!! abstract "定理 4.3（素数定理）"
    当 $x\to\infty$ 时，$\pi(x)\sim x/\log x$。

??? note "证明"
    **要证**：$\pi(x)\sim x/\log x$。
    **已知**：命题 4.2 的显式公式；命题 2.2 的 $|\zeta'/\zeta|\le A_\eta|t|^\eta$；定理 1.2 的 $\zeta$ 在直线 $\operatorname{Re}s=1$ 上无零点；$\zeta(s)=1/(s-1)+H(s)$（$H$ 在 $s=1$ 附近全纯）；命题 3.1 与 3.2。
    **第一步**：固定 $x\ge2$，取 $c=2$。把积分线从 $\operatorname{Re}s=2$ 向左变形到围绕 $\operatorname{Re}s=1$ 的折线：在大 $T$ 处沿 $\operatorname{Re}s=1$ 的上下两段，中间绕 $s=1$ 向左凹进宽度 $\delta$（$T$ 大、$\delta$ 小使 $1-\delta\le\sigma\le1,\ |t|\le T$ 内 $\zeta$ 无零点）。被积函数在 $s=1$ 的残数为 $x^2/2$，故积分等于 $x^2/2$ 加上变形后路径上的积分。
    **第二步**：在 $\operatorname{Re}s=1$、$|t|\ge T$ 的两段上，$|x^{s+1}|=x^2$ 且 $|\zeta'/\zeta|\le A|t|^{1/2}$，积分绝对值不超过 $Cx^2\int_T^\infty|t|^{-2+1/2}dt$；先取 $T$ 充分大使它不超过 $\varepsilon x^2$，再取相应的 $\delta$。绕 $s=1$ 的竖直小段给出 $O(x^{2-\delta})$，两条水平小段给出 $O(x^2/\log x)$（来自 $x^{1+\sigma}$ 在 $\sigma\in[1-\delta,1]$ 上积分）。
    **第三步**：于是对固定的 $\varepsilon>0$ 与足够大的 $x$，$|\psi_1(x)-x^2/2|\le\varepsilon x^2+C_Tx^{2-\delta}+C_T'x^2/\log x$。除以 $x^2/2$ 并令 $x\to\infty$（$\varepsilon$ 任意）得 $\psi_1(x)\sim x^2/2$。
    **第四步**：由命题 3.2 得 $\psi(x)\sim x$，再由命题 3.1 得 $\pi(x)\sim x/\log x$。
    **结论**：素数定理成立。$\square$

## 例题

!!! example "例 5.1"
    计算 $\psi(10)$ 与 $\psi_1(10)$。

??? note "解答"
    不超过 $10$ 的素数幂为 $2,4,8$（各贡献 $\log2$），$3,9$（各贡献 $\log3$），$5$（贡献 $\log5$），$7$（贡献 $\log7$）。故

    $$\psi(10)=3\log2+2\log3+\log5+\log7=\log(2^3\cdot3^2\cdot5\cdot7)=\log2520.$$

    再用 $\psi_1(10)=\sum_{n\le10}\Lambda(n)(10-n)$：$2,4,8$ 分别贡献 $8,6,2$ 个 $\log2$，共 $16\log2$；$3,9$ 分别贡献 $7,1$ 个 $\log3$，共 $8\log3$；$5,7$ 贡献 $5\log5$ 与 $3\log7$。故 $\psi_1(10)=16\log2+8\log3+5\log5+3\log7$。

!!! example "例 5.2"
    用引理 4.1 计算 $\frac{1}{2\pi i}\int_{2-i\infty}^{2+i\infty}\frac{2^s}{s(s+1)}ds$。

??? note "解答"
    取 $c=2$、$a=2\ge1$，引理 4.1 给出积分值为 $1-1/2=1/2$。

## 习题

1. 证明 Euler 乘积 $\zeta(s)=\prod_p(1-p^{-s})^{-1}$，并说明 $\zeta$ 在 $\operatorname{Re}s>1$ 上无零点。
2. 证明 $\operatorname{Re}s>1$ 时 $-\frac{\zeta'(s)}{\zeta(s)}=\sum_{n=1}^{\infty}\Lambda(n)n^{-s}$。
3. 记 $\theta(x)=\sum_{p\le x}\log p$。利用 $\psi(x)\sim x$ 证明 $\theta(x)\sim x$。

??? note "习题答案"
    **1.** 见定理 1.1 的证明。
    **2.** 在 $\operatorname{Re}s>1$ 上对 $\log\zeta(s)=\sum_{p,m}p^{-ms}/m$ 逐项求导，得 $\frac{\zeta'}{\zeta}(s)=-\sum_{p,m}(\log p)p^{-ms}=-\sum_{n\ge1}\Lambda(n)n^{-s}$，其中用到了 $\Lambda(p^m)=\log p$。
    **3.** 写 $\psi(x)=\sum_{m\ge1}\theta(x^{1/m})$。$m\ge2$ 的项之和不超过 $\sum_{m\ge2}\psi(x^{1/m})$；由 $\psi(y)\sim y$ 可用 $O(\sqrt{x}\log x)$ 控制，故 $\psi(x)-\theta(x)=o(x)$。再由 $\psi(x)\sim x$ 得 $\theta(x)\sim x$。

## 相关页面

- 先修：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)、[Laurent 展开与残数定理](laurent-residue.md)、[全纯函数的积分表示](cauchy-integral.md)
- 后续：[椭圆函数与 Theta 函数](elliptic-theta.md)
- 回顾：[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)、[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)
- 对照：[调和函数与多复变](harmonic.md)
- 目录：[复变函数目录](index.md)

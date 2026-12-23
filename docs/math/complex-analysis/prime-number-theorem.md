# Zeta 函数的零点与素数定理

记 $\pi(x)$ 为不超过 $x$ 的素数个数，素数定理断言 $\pi(x)\sim x/\log x$。直接分析 $\pi(x)$ 有困难，复分析的方法把它化归为按素数幂计权的 $\psi(x)$ 与更光滑的 $\psi_1(x)$ 的渐近。本页先建立 Euler 乘积与 $\zeta$ 在直线 $\operatorname{Re}s=1$ 上无零点的结论，证明 $1/\zeta$ 与 $\zeta'/\zeta$ 的增长估计，再通过围道积分得到 $\psi_1(x)\sim x^2/2$，从而证明素数定理。

!!! tip "前置与后续"
    前置：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)（Euler 乘积、亚纯开拓与 $\operatorname{Re}s\ge1$ 上的增长估计）、[Laurent 展开与残数定理](laurent-residue.md)、[全纯函数的积分表示](cauchy-integral.md)。后续：本页的零点与增长估计是研究零点分布与 Riemann 假设的起点，也可继续读[椭圆函数与 Theta 函数](elliptic-theta.md)，或返回[复变函数目录](index.md)。

## 1. 素数计数与 $\zeta$ 的零点

Euler 乘积把 $\zeta$ 的解析性质与素数直接联系起来；为回避 $\pi(x)$ 的阶跃性，先引入按素数幂计权的计数函数。

!!! abstract "定义 1.1（素数计数与 Chebyshev 函数）"
    对 $x\ge1$，令 $\pi(x)=\#\{p\le x:p\text{ 为素数}\}$，并定义 von Mangoldt 函数

    $$\Lambda(n)=\begin{cases}\log p,&n=p^m,\ m\ge1,\\0,&\text{其他},\end{cases}$$

    以及

    $$\psi(x)=\sum_{n\le x}\Lambda(n)=\sum_{p^m\le x}\log p,\qquad \psi_1(x)=\int_1^x\psi(u)\,du=\sum_{n\le x}\Lambda(n)(x-n).$$

!!! abstract "定理 1.1（Euler 乘积）"
    对 $\operatorname{Re}s>1$，有绝对收敛的乘积

    $$\zeta(s)=\prod_p(1-p^{-s})^{-1},$$

    其中乘积遍历所有素数。特别地，$\zeta$ 在 $\operatorname{Re}s>1$ 上无零点。

??? note "证明"
    **要证**：上述乘积等式与无零点性。
    **已知**：$\sigma=\operatorname{Re}s>1$ 时 $\sum_{n\ge1}n^{-\sigma}<\infty$，且 $\sum_p p^{-\sigma}<\infty$；算术基本定理。
    **第一步**：对有限个素数 $p\le N$，几何级数绝对收敛，展开得

    $$\prod_{p\le N}(1-p^{-s})^{-1}=\sum_{\substack{n\ge1\\ p\mid n\Rightarrow p\le N}}n^{-s}.$$

    **第二步**：令 $N\to\infty$，右端被 $\sum_{n\ge1}n^{-\sigma}$ 控制且每个 $n$ 最终出现，故趋于 $\zeta(s)$。因 $\sum_p p^{-\sigma}<\infty$，无穷乘积收敛且每个因子非零，故 $\zeta(s)\ne0$。
    **结论**：Euler 乘积与无零点性成立。$\square$

对 $\operatorname{Re}s>1$，取定 $\log\zeta$ 的全纯分支，由绝对收敛的 Euler 乘积可写

$$\log\zeta(s)=\sum_p\sum_{m\ge1}\frac{p^{-ms}}{m}=\sum_{n\ge1}c_nn^{-s},\qquad c_n=\begin{cases}1/m,&n=p^m,\ m\ge1,\\0,&\text{其他}.\end{cases}$$

由[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)中的函数方程，$\zeta$ 在 $\operatorname{Re}s<0$ 内的零点只有负偶数 $-2,-4,\dots$，称为**平凡零点**；其余零点位于临界带 $0\le\operatorname{Re}s\le1$ 内。

以下记 $s=\sigma+\mathrm i t$（$\sigma,t\in\mathbb R$）。

!!! abstract "定理 1.2（在直线 $\operatorname{Re}s=1$ 上无零点）"
    对一切 $t\in\mathbb R\setminus\{0\}$，有 $\zeta(1+\mathrm i t)\ne0$；在 $t=0$ 处 $\zeta$ 有单极点。

??? note "证明"
    **要证**：$\zeta(1+\mathrm i t_0)\ne0$ 对一切 $t_0\ne0$ 成立。
    **已知**：$\operatorname{Re}s>1$ 时 $\log\zeta(s)=\sum_nc_nn^{-s}$ 且 $c_n\ge0$；$\zeta$ 在 $s=1$ 有残数为 $1$ 的单极点（见[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md) 定理 4.1），且在 $t_0\ne0$ 时于 $1+\mathrm i t_0$ 与 $1+2\mathrm i t_0$ 全纯（由该页的亚纯开拓）。
    **第一步**：对 $\sigma>1$ 与 $t\in\mathbb R$，取实部并用恒等式 $3+4\cos\theta+\cos2\theta=2(1+\cos\theta)^2\ge0$，得

    $$\log|\zeta(\sigma)^3\zeta(\sigma+\mathrm i t)^4\zeta(\sigma+2\mathrm i t)|=\sum_nc_nn^{-\sigma}\bigl(3+4\cos(t\log n)+\cos(2t\log n)\bigr)\ge0,$$

    故 $|\zeta(\sigma)^3\zeta(\sigma+\mathrm i t)^4\zeta(\sigma+2\mathrm i t)|\ge1$。
    **第二步**：设 $t_0\ne0$ 且 $\zeta(1+\mathrm i t_0)=0$。由 $1+\mathrm i t_0$ 处的 Taylor 展开，$|\zeta(\sigma+\mathrm i t_0)|^4\le C(\sigma-1)^4$；由 $s=1$ 处的单极点，$|\zeta(\sigma)|^3\le C'(\sigma-1)^{-3}$；又 $\zeta(\sigma+2\mathrm i t_0)$ 在 $\sigma=1$ 附近有界。三者之积当 $\sigma\to1^+$ 时趋于 $0$，与第一步的乘积不小于 $1$ 矛盾。
    **结论**：$\zeta$ 在 $\operatorname{Re}s=1$ 上无零点；$s=1$ 是 $\zeta$ 的极点。$\square$

## 2. $1/\zeta$ 与 $\zeta'/\zeta$ 的估计

定理 1.2 的定量形式是 $1/\zeta$ 在直线 $\operatorname{Re}s=1$ 附近只有多项式增长；结合 $\zeta'$ 的增长，得到围道积分中出现的对数导数估计。

!!! abstract "命题 2.1（$1/\zeta$ 的估计）"
    对每个 $\varepsilon>0$，存在 $c_\varepsilon>0$，使当 $\sigma\ge1$、$|t|\ge1$ 时

    $$\frac1{|\zeta(\sigma+\mathrm i t)|}\le c_\varepsilon|t|^{\varepsilon}.$$

??? note "证明"
    **要证**：上述估计。
    **已知**：定理 1.2 证明中的乘积下界；[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md) 定理 4.2 给出 $|\zeta(\sigma+2\mathrm i t)|\le c|t|^\varepsilon$ 与 $|\zeta'(\sigma+\mathrm i t)|\le c|t|^\varepsilon$（$\sigma\ge1$）；$\zeta$ 在 $s=1$ 的残数为 $1$（同页定理 4.1）。
    **第一步**：由 $|\zeta(\sigma)|^3\le C(\sigma-1)^{-3}$ 与 $|\zeta(\sigma+2\mathrm i t)|\le c|t|^\varepsilon$，乘积下界给出

    $$|\zeta(\sigma+\mathrm i t)|^4\ge c'(\sigma-1)^3|t|^{-\varepsilon}\qquad(\sigma>1,\ |t|\ge1).$$

    **第二步**：若 $\sigma-1\ge A|t|^{-5\varepsilon}$，上式直接给出 $|\zeta(\sigma+\mathrm i t)|\ge c|t|^{-4\varepsilon}$。若 $\sigma-1<A|t|^{-5\varepsilon}$，取 $\sigma'=1+A|t|^{-5\varepsilon}>\sigma$；第一步在 $\sigma'$ 处给出 $|\zeta(\sigma'+\mathrm i t)|\ge cA^{3/4}|t|^{-4\varepsilon}$，而由中值定理与导数估计 $|\zeta(\sigma'+\mathrm i t)-\zeta(\sigma+\mathrm i t)|\le CA|t|^{-4\varepsilon}$。取 $A$ 足够小即得 $|\zeta(\sigma+\mathrm i t)|\ge\frac c2|t|^{-4\varepsilon}$。
    **第三步**：把 $\varepsilon$ 换成 $\varepsilon/4$，得 $1/|\zeta(\sigma+\mathrm i t)|\le c_\varepsilon|t|^\varepsilon$。
    **结论**：命题成立。$\square$

!!! abstract "命题 2.2（对数导数的估计）"
    对每个 $\eta>0$，存在 $A_\eta>0$，使当 $\sigma\ge1$、$|t|\ge1$ 时

    $$\left|\frac{\zeta'(\sigma+\mathrm i t)}{\zeta(\sigma+\mathrm i t)}\right|\le A_\eta|t|^{\eta}.$$

??? note "证明"
    **要证**：上述估计。
    **已知**：命题 2.1（取 $\varepsilon=\eta/2$）；[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md) 定理 4.2 给出 $|\zeta'(\sigma+\mathrm i t)|\le c|t|^{\eta/2}$（$\sigma\ge1$）。
    **第一步**：$|\zeta'/\zeta|=|\zeta'|\cdot|1/\zeta|\le c|t|^{\eta/2}\cdot c'|t|^{\eta/2}=A_\eta|t|^\eta$。
    **结论**：命题成立。$\square$

## 3. 从 $\pi(x)$ 到 $\psi_1(x)$

素数定理的证明分两步化归：$\pi$ 的渐近等价于 $\psi$ 的渐近，而 $\psi$ 的渐近可由更容易积分的 $\psi_1$ 推出。

!!! abstract "命题 3.1（由 $\psi$ 推出 $\pi$）"
    若 $\psi(x)\sim x$（$x\to\infty$），则 $\pi(x)\sim x/\log x$。

??? note "证明"
    **要证**：$\lim_{x\to\infty}\pi(x)\log x/x=1$。
    **已知**：$\psi(x)=\sum_{p\le x}\lfloor\log x/\log p\rfloor\log p$；$\psi(x)\sim x$。
    **第一步**：由 $\lfloor\log x/\log p\rfloor\le\log x/\log p$ 得 $\psi(x)\le\pi(x)\log x$，故 $\liminf\pi(x)\log x/x\ge1$。
    **第二步**：任取 $0<\alpha<1$。由 $\psi(x)\ge\sum_{x^\alpha<p\le x}\log p\ge(\pi(x)-\pi(x^\alpha))\alpha\log x$，得 $\psi(x)+\alpha\pi(x^\alpha)\log x\ge\alpha\pi(x)\log x$。除以 $x$，用 $\pi(x^\alpha)\le x^\alpha$ 与 $\psi(x)/x\to1$，得 $\alpha\limsup\pi(x)\log x/x\le1$。令 $\alpha\uparrow1$ 得 $\limsup\le1$。
    **结论**：上下极限都等于 $1$。$\square$

!!! abstract "命题 3.2（由 $\psi_1$ 推出 $\psi$）"
    若 $\psi_1(x)\sim x^2/2$，则 $\psi(x)\sim x$。

??? note "证明"
    **要证**：$\lim_{x\to\infty}\psi(x)/x=1$。
    **已知**：$\psi_1(x)=\int_1^x\psi(u)\,du$；$\psi$ 单调不减；$\psi_1(x)\sim x^2/2$。
    **第一步**：对 $0<\alpha<1<\beta$，由 $\psi$ 的单调性，

    $$\frac{\psi_1(x)-\psi_1(\alpha x)}{(1-\alpha)x}\le\psi(x)\le\frac{\psi_1(\beta x)-\psi_1(x)}{(\beta-1)x}.$$

    **第二步**：令 $x\to\infty$，右端除以 $x$ 的极限为 $\frac{\beta^2-1}{2(\beta-1)}=\frac{\beta+1}2$，故 $\limsup\psi(x)/x\le\frac{\beta+1}2$；令 $\beta\downarrow1$ 得上极限不超过 $1$。同理由左端得 $\liminf\psi(x)/x\ge\frac{1-\alpha^2}{2(1-\alpha)}=\frac{1+\alpha}2$，令 $\alpha\uparrow1$ 得下极限不小于 $1$。
    **结论**：$\psi(x)\sim x$。$\square$

## 4. 显式公式与素数定理

把 $\psi_1$ 写成围道积分后，$\psi_1$ 的渐近可由 $\zeta$ 的解析性质读出：路径从 $\operatorname{Re}s=c>1$ 移向 $\operatorname{Re}s=1$ 时，只有 $s=1$ 的极点留下主项，其余部分由第 2 节的估计控制。

!!! abstract "引理 4.1（一个围道积分）"
    设 $c>0$、$a>0$，则

    $$\frac1{2\pi \mathrm i}\int_{c-\mathrm i\infty}^{c+\mathrm i\infty}\frac{a^s}{s(s+1)}\,ds=\begin{cases}0,&0<a\le1,\\1-\dfrac1a,&a\ge1.\end{cases}$$

??? note "证明"
    **要证**：上述积分值。
    **已知**：残数定理；$a>1$ 时 $|a^s|\le a^c$ 在左半平面成立，$0<a\le1$ 时 $|a^s|\le1$ 在右半平面成立。
    **第一步**：$a>1$ 时取半径为 $R$ 的左半圆闭合。内部有 $s=0$ 与 $s=-1$ 两个单极点，残数分别为 $1$ 与 $-1/a$；半圆弧有 $|s(s+1)|\ge R(R-1)$，故弧积分为 $O(R^{-1})\to0$，所求积分为 $1-1/a$。
    **第二步**：$0<a\le1$ 时向右闭合，内部无极点，弧积分同样趋于 $0$，故积分为 $0$。
    **结论**：公式成立。$\square$

!!! abstract "命题 4.1（$\psi_1$ 的显式公式）"
    对 $c>1$ 与 $x>0$，

    $$\psi_1(x)=\frac1{2\pi \mathrm i}\int_{c-\mathrm i\infty}^{c+\mathrm i\infty}\frac{x^{s+1}}{s(s+1)}\left(-\frac{\zeta'(s)}{\zeta(s)}\right)ds.$$

??? note "证明"
    **要证**：上述积分恒等式。
    **已知**：$\operatorname{Re}s>1$ 时 $-\zeta'(s)/\zeta(s)=\sum_{n\ge1}\Lambda(n)n^{-s}$（对 $\log\zeta$ 逐项求导）；引理 4.1。
    **第一步**：在 $\operatorname{Re}s=c>1$ 上级数绝对收敛，逐项积分得

    $$\frac1{2\pi \mathrm i}\int_{c-\mathrm i\infty}^{c+\mathrm i\infty}\frac{x^{s+1}}{s(s+1)}\left(-\frac{\zeta'(s)}{\zeta(s)}\right)ds=x\sum_{n\ge1}\Lambda(n)\frac1{2\pi \mathrm i}\int_{c-\mathrm i\infty}^{c+\mathrm i\infty}\frac{(x/n)^s}{s(s+1)}\,ds.$$

    **第二步**：由引理 4.1（取 $a=x/n$），$n>x$ 时内层积分为 $0$，$n\le x$ 时为 $1-n/x$。于是右端等于 $x\sum_{n\le x}\Lambda(n)(1-n/x)=\sum_{n\le x}\Lambda(n)(x-n)=\psi_1(x)$。
    **结论**：显式公式成立。$\square$

!!! abstract "定理 4.1（素数定理）"
    当 $x\to\infty$ 时，$\pi(x)\sim x/\log x$。

??? note "证明"
    **要证**：$\pi(x)\sim x/\log x$。
    **已知**：命题 4.1；命题 2.2 的估计：存在 $A>0$ 使 $|\zeta'/\zeta(s)|\le A|t|^\eta$（$\sigma\ge1$、$|t|\ge1$，取 $0<\eta<1$）；定理 1.1 与定理 1.2；$\zeta(s)=1/(s-1)+H(s)$（$H$ 在 $\operatorname{Re}s>0$ 上全纯，见[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md) 定理 4.1）；Riemann–Lebesgue 引理（这里直接引用）；命题 3.1、3.2。
    **第一步**：固定 $x\ge2$，取 $c=1+1/\log x$、$T=x^2$。取 $\delta>0$ 充分小，使 $0<|s-1|\le\delta$ 内没有 $\zeta$ 的零点。考虑围道：沿 $\operatorname{Re}s=c$ 从 $c-\mathrm i T$ 到 $c+\mathrm i T$，沿水平线段到 $1+\mathrm i T$，再沿 $\operatorname{Re}s=1$ 下行至 $1+\mathrm i\delta$，以左半圆连接 $1+\mathrm i\delta$ 与 $1-\mathrm i\delta$，再沿 $\operatorname{Re}s=1$ 下行至 $1-\mathrm i T$，最后沿水平线段回到 $c-\mathrm i T$。内部除 $s=1$ 外没有奇点，被积函数在 $s=1$ 的残数为 $x^2/2$，故由残数定理围道积分为 $\mathrm i\pi x^2$。
    **第二步**：沿 $\operatorname{Re}s=c$ 的积分尾部与两条水平线段上的积分，利用 $|x^{s+1}|\le \mathrm e x^2$、$|s(s+1)|\ge c'T^2$ 与 $|\zeta'/\zeta|\le A|t|^\eta$，分别被 $Cx^2T^{\eta-1}$ 与 $Cx^2T^{\eta-2}/\log x$ 控制；代入 $T=x^2$ 后均为 $o(x^2)$。
    **第三步**：在 $\operatorname{Re}s=1$ 上写 $-\zeta'/\zeta(s)=\frac1{s-1}+h(s)$，其中 $h$ 在 $\operatorname{Re}s>1$ 上全纯、在 $s=1$ 可去、在 $\operatorname{Re}s=1$ 上连续且 $h(1+\mathrm i t)=O(|t|^\eta)$。直线段上的贡献除以 $x^2$ 后可写成常数倍的 $\int \mathrm e^{\mathrm i t\log x}g(t)\,dt$，其中 $g(t)=(-\zeta'/\zeta(1+\mathrm i t))/((1+\mathrm i t)(2+\mathrm i t))$ 在 $|t|\ge\delta$ 上可积，故由 Riemann–Lebesgue 引理其贡献为 $o(x^2)$；小圆弧上 $1/(s-1)$ 部分为 $o(x^2)$（对固定 $\delta$ 由振荡积分估计），$h$ 部分为 $O(\delta x^2)$。先令 $x\to\infty$ 再令 $\delta\downarrow0$，这部分为 $o(x^2)$。
    **第四步**：于是 $\psi_1(x)=x^2/2+o(x^2)$。由命题 3.2 得 $\psi(x)\sim x$，再由命题 3.1 得 $\pi(x)\sim x/\log x$。
    **结论**：素数定理成立。$\square$

## 例题

!!! example "例 5.1"
    计算 $\psi(10)$ 与 $\psi_1(10)$。

??? note "解答"
    不超过 $10$ 的素数幂为 $2,4,8$（各贡献 $\log2$）、$3,9$（各贡献 $\log3$）、$5$（贡献 $\log5$）、$7$（贡献 $\log7$）。故

    $$\psi(10)=3\log2+2\log3+\log5+\log7=\log(2^3\cdot3^2\cdot5\cdot7)=\log2520.$$

    再用 $\psi_1(10)=\sum_{n\le10}\Lambda(n)(10-n)$：$2,4,8$ 分别贡献 $8,6,2$ 个 $\log2$，共 $16\log2$；$3,9$ 分别贡献 $7,1$ 个 $\log3$，共 $8\log3$；$5,7$ 贡献 $5\log5$ 与 $3\log7$。故 $\psi_1(10)=16\log2+8\log3+5\log5+3\log7$。

!!! example "例 5.2"
    证明命题 4.1 中的积分在 $\operatorname{Re}s=c>1$ 上绝对收敛，并给出其绝对值的一个上界。

??? note "解答"
    在 $\operatorname{Re}s=c$ 上 $|x^{s+1}|=x^{c+1}$。取 $0<\eta<1$，由命题 2.2，$|\zeta'/\zeta(s)|\le A_\eta|t|^\eta$（$|t|\ge1$），且 $|s(s+1)|\ge c'|t|^2$（$|t|\ge1$）；在 $|t|\le1$ 上被积函数有界。故被积函数在 $|t|\ge1$ 上由 $Cx^{c+1}|t|^{\eta-2}$ 控制，积分绝对收敛，且该积分（含因子 $1/(2\pi \mathrm i)$）的绝对值不超过 $Cx^{c+1}$。

## 习题

1. 证明 $\operatorname{Re}s>1$ 时 $-\frac{\zeta'(s)}{\zeta(s)}=\sum_{n=1}^{\infty}\Lambda(n)n^{-s}$。
2. 记 $\theta(x)=\sum_{p\le x}\log p$。利用 $\psi(x)\sim x$ 证明 $\theta(x)\sim x$。

??? note "习题答案"
    **1.** 在 $\operatorname{Re}s>1$ 上对 $\log\zeta(s)=\sum_{p,m}p^{-ms}/m$ 逐项求导，得 $\frac{\zeta'}{\zeta}(s)=-\sum_{p,m}(\log p)p^{-ms}=-\sum_{n\ge1}\Lambda(n)n^{-s}$，其中用到了 $\Lambda(p^m)=\log p$。

    **2.** 写 $\psi(x)=\sum_{m\ge1}\theta(x^{1/m})$。$m\ge2$ 的项之和不超过 $\sum_{m\ge2}\psi(x^{1/m})$；由 $\psi(y)\sim y$ 可用 $O(\sqrt x\log x)$ 控制，故 $\psi(x)-\theta(x)=o(x)$。再由 $\psi(x)\sim x$ 得 $\theta(x)\sim x$。

## 相关页面

- 先修：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)、[Laurent 展开与残数定理](laurent-residue.md)、[全纯函数的积分表示](cauchy-integral.md)
- 后续：[椭圆函数与 Theta 函数](elliptic-theta.md)
- 对照：[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)、[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)、[调和函数与多复变](harmonic.md)
- 返回：[复变函数目录](index.md)

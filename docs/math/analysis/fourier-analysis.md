# Fourier 分析

周期现象可以用不同频率的简谐波叠加来描述，这一分解在数学上就是 Fourier 级数。本页依次建立 Fourier 系数与 Riemann–Lebesgue 引理，区分逐点收敛、Cesàro 求和与平方平均收敛三种意义，最后把周期展开推广到 Fourier 积分与 Fourier 变换。

!!! tip "前置与后续"
    前置：[连续性与收敛性](continuity-convergence.md) 中的 Dirichlet 核与逐点收敛定理，[函数列与函数项级数](function-series.md) 的一致收敛判别，[Riemann 积分与重积分](riemann-integral.md) 的可积性与 Fubini 定理，[无穷级数与傅里叶展开](../calculus/series.md) 的级数运算。后续：平方平均观点与 Plancherel 定理见 [L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)，偏微分方程中的应用见 [Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md)，物理中的用法见 [积分变换方法与 Green 函数](../math-physics/integral-transform.md)。

## 1. Fourier 系数、正交性与 Riemann–Lebesgue 引理

不同频率的三角函数在 $[-\pi,\pi]$ 上两两正交，因此每个系数只需对相应的基函数作一次投影。下面的定义对可积函数总成立，不预设级数收敛；Riemann–Lebesgue 引理进一步给出系数必需趋于零这一必要条件。

!!! abstract "定义 1.1（Fourier 系数与 Fourier 级数）"
    设 $f$ 在 $[-\pi,\pi]$ 上可积（无界时要求绝对可积），并作 $2\pi$-周期延拓。令

    $$a_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\cos nx\,\mathrm{d}x,\qquad b_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\sin nx\,\mathrm{d}x,$$

    其中 $a_n$ 对 $n\ge0$、$b_n$ 对 $n\ge1$。称 $f(x)\sim\frac{a_0}{2}+\sum_{n=1}^{\infty}(a_n\cos nx+b_n\sin nx)$ 为 $f$ 的 Fourier 级数，这里 $\sim$ 只表示系数由 $f$ 确定；常数项写成 $a_0/2$ 是为了让 $a_n$ 的公式对 $n=0$ 统一。不同频率的三角函数两两正交（例如 $\int_{-\pi}^{\pi}\cos nx\cos mx\,\mathrm{d}x=0$，$n\ne m$），所以上述系数是相应的投影，与级数是否收敛无关。

!!! abstract "定理 1.1（Riemann–Lebesgue 引理）"
    设 $I$ 是以实数或 $\pm\infty$ 为端点的区间，$f$ 在 $I$ 上绝对可积（有限区间上允许有限个瑕点）。则

    $$\lim_{\lambda\to+\infty}\int_I f(x)\cos\lambda x\,\mathrm{d}x=0,\qquad \lim_{\lambda\to+\infty}\int_I f(x)\sin\lambda x\,\mathrm{d}x=0.$$

??? note "证明"
    **要证**：这两个积分当 $\lambda\to+\infty$ 时都趋于零。

    **已知**：① 定理 1.1 的假设；② 有界 Riemann 可积函数可由阶梯函数按积分误差 $\int\lvert f-g\rvert$ 逼近（[Riemann 积分与重积分](riemann-integral.md)）；③ $\lvert\cos\lambda x\rvert,\lvert\sin\lambda x\rvert\le1$。

    **第一步（阶梯函数）**：设 $g=\sum_{i=1}^m c_i\mathbf 1_{[x_{i-1},x_i]}$，其中 $\mathbf 1_E$ 在 $E$ 上取 $1$、在 $E$ 外取 $0$。由

    $$\int_{x_{i-1}}^{x_i}\cos\lambda x\,\mathrm{d}x=\frac{\sin\lambda x_i-\sin\lambda x_{i-1}}{\lambda}$$

    得 $\big\lvert\int_a^b g\cos\lambda x\,\mathrm{d}x\big\rvert\le\frac{2}{\lambda}\sum_i\lvert c_i\rvert\to0$，对 $\sin$ 同理。

    **第二步（有界可积）**：任给 $\eta>0$，取阶梯函数 $g$ 使 $\int_I\lvert f-g\rvert<\eta$，则

    $$\left|\int_I f\cos\lambda x\,\mathrm{d}x\right|\le\eta+\left|\int_I g\cos\lambda x\,\mathrm{d}x\right|,$$

    先令 $\lambda\to\infty$、再令 $\eta\downarrow0$，极限为零。

    **第三步（瑕点与无穷区间）**：对 $\varepsilon>0$ 先截去尾部与瑕点附近，使截去部分上 $\int\lvert f\rvert<\varepsilon/2$；在剩余的有界区间上用第二步，令 $\lambda$ 充分大即得总积分的模小于 $\varepsilon$。

    **结论**：两式成立。于是 $f$ 的 Fourier 系数满足 $a_n,b_n\to0$。$\square$

## 2. 逐点收敛：Dirichlet 核、局部化与 Dini 判别法

记 $R[-\pi,\pi]$ 为 $[-\pi,\pi]$ 上 Riemann 可积的函数类，并把 $f$ 按定义 1.1 作 $2\pi$-周期延拓。Fourier 级数的部分和可以写成一个带 Dirichlet 核的积分；核在原点附近集中，远处的振荡由定理 1.1 消去，所以一点处的收敛只由函数在该点附近的行为决定。局部化之后，把函数与候选极限之差除以 $t$ 并检验可积性，就得到 Dini 判别法。记 Fourier 级数的第 $n$ 个部分和为 $S_n(x_0)$。由定义 1.1 与 $\frac12+\sum_{k=1}^n\cos kt=\frac{\sin((n+\frac12)t)}{2\sin(t/2)}$，得

$$S_n(x_0)=\frac1\pi\int_0^\pi\big(f(x_0+t)+f(x_0-t)\big)D_n(t)\,\mathrm{d}t,\qquad D_n(t)=\frac{\sin((n+\frac12)t)}{2\sin(t/2)},$$

!!! abstract "定理 2.1（局部化定理）"
    设 $f\in R[-\pi,\pi]$，$x_0\in\mathbb R$，$0<\delta<\pi$。则

    $$\frac1\pi\int_\delta^\pi\big(f(x_0+t)+f(x_0-t)\big)D_n(t)\,\mathrm{d}t\to0\qquad(n\to\infty),$$

    因而 $S_n(x_0)$ 的极限只由 $f$ 在 $(x_0-\delta,x_0+\delta)$ 内的值决定。

??? note "证明"
    **要证**：定理 2.1 中的积分趋于零。

    **已知**：① 定理 1.1；② $f\in R[-\pi,\pi]$ 时 $\lvert f\rvert$ 可积；③ $D_n(t)=\frac{\sin((n+\frac12)t)}{2\sin(t/2)}$。

    **第一步（有界因子）**：在 $[\delta,\pi]$ 上 $\frac1{2\sin(t/2)}$ 有界，且 $f(x_0\pm t)$ 关于 $t$ Riemann 可积，故 $g(t)=\frac{f(x_0+t)+f(x_0-t)}{2\sin(t/2)}$ 绝对可积。

    **第二步（用引理）**：该段积分正是 $g(t)\sin((n+\frac12)t)$ 的积分，由定理 1.1 趋于零。

    **结论**：极限只由 $[0,\delta]$ 上的积分决定，而 $\delta$ 任意。$\square$

!!! abstract "定理 2.2（Dini 判别法）"
    设 $f\in R[-\pi,\pi]$，$x_0,s\in\mathbb R$，令 $\varphi(t)=f(x_0+t)+f(x_0-t)-2s$。若存在 $\delta>0$ 使 $\varphi(t)/t$ 在 $(0,\delta]$ 上绝对可积，则 $\lim_{n\to\infty}S_n(x_0)=s$。

??? note "证明"
    **要证**：$\lim_{n\to\infty}S_n(x_0)=s$。

    **已知**：① 定理 2.2 的假设；② 定理 1.1；③ $\frac2\pi\int_0^\pi D_n(t)\,\mathrm{d}t=1$。

    **第一步（把常数写成积分）**：由③得 $s=\frac1\pi\int_0^\pi 2sD_n(t)\,\mathrm{d}t$，故

    $$S_n(x_0)-s=\frac1\pi\int_0^\pi\frac{\varphi(t)}{2\sin(t/2)}\sin\Big(\big(n+\frac12\big)t\Big)\,\mathrm{d}t.$$

    **第二步（检验可积性）**：在 $(0,\delta]$ 上 $2\sin(t/2)\ge 2t/\pi$，故 $\lvert\varphi(t)/(2\sin(t/2))\rvert\le\frac\pi2\lvert\varphi(t)/t\rvert$ 绝对可积；在 $[\delta,\pi]$ 上该商与 $\varphi(t)$ 只差有界因子，且 $\lvert f\rvert$ 可积，因而它也在 $(0,\pi]$ 上绝对可积。

    **第三步（用引理）**：右端是绝对可积函数乘 $\sin((n+\frac12)t)$ 的积分，由定理 1.1 得 $S_n(x_0)-s\to0$。

    **结论**：Dini 条件只需在一点附近检验，与定理 2.1 一致。$\square$

记 $f(x_0\pm0)$ 分别为 $f$ 在 $x_0$ 的右、左极限。在定理 2.2 中取 $s=\frac12(f(x_0+0)+f(x_0-0))$：若存在 $L>0$ 与 $0<\alpha\le1$ 使 $\lvert f(x_0\pm t)-f(x_0\pm0)\rvert\le Lt^\alpha$（$0<t<\delta$），则 $\lvert\varphi(t)/t\rvert\le2Lt^{\alpha-1}$ 绝对可积；特别地，有有限单侧导数时，Fourier 级数收敛于左右极限的平均值。

## 3. Cesàro 求和与 Fejér 定理

仅有连续性不能保证 Fourier 级数逐点收敛；若把部分和先取算术平均，振荡会被一个非负核平滑掉，收敛性对连续函数无条件成立。Fejér 定理还给出连续周期函数的三角多项式一致逼近，为下一节的平方平均理论提供工具。

!!! abstract "定义 3.1（Cesàro 求和）"
    对级数 $\sum_{n=1}^\infty a_n$，记部分和 $S_n=\sum_{k=1}^n a_k$ 与算术平均 $\sigma_n=\frac1n\sum_{k=1}^nS_k$。若 $\sigma_n\to\sigma$，称级数在 Cesàro 意义下收敛于 $\sigma$，记作 $\sum a_n=\sigma\,(C)$。

通常意义下收敛的级数必 Cesàro 收敛且和相同；$1-1+1-\cdots$ 的部分和为 $1,0,1,0,\dots$，其 Cesàro 和为 $1/2$。

!!! abstract "定义 3.2（Fejér 核）"
    对正整数 $n$，称 $K_n(t)=\frac1n\big(\frac{\sin(nt/2)}{\sin(t/2)}\big)^2$ 为 Fejér 核（$t=2k\pi$，$k\in\mathbb Z$ 处按连续延拓取 $K_n(2k\pi)=n$）。它满足 $K_n\ge0$、$K_n$ 为偶函数与 $\frac1{2\pi}\int_{-\pi}^{\pi}K_n(t)\,\mathrm{d}t=1$。对 Fourier 级数（$S_0=a_0/2$）记 $\sigma_n=\frac1n\sum_{k=0}^{n-1}S_k$，则

    $$\sigma_n(x_0)=\frac1{2\pi}\int_0^\pi\big(f(x_0+t)+f(x_0-t)\big)K_n(t)\,\mathrm{d}t.$$

!!! abstract "定理 3.1（Fejér 定理）"
    设 $f\in R[-\pi,\pi]$，且在 $x_0$ 处有左右极限 $f(x_0\pm0)$。则 Fourier 级数在 $x_0$ 的 Cesàro 和为 $\frac12(f(x_0+0)+f(x_0-0))$；特别地，$f$ 在 $x_0$ 连续时该和为 $f(x_0)$。

??? note "证明"
    **要证**：$\lim_{n\to\infty}\sigma_n(x_0)=s$，其中 $s=\frac12(f(x_0+0)+f(x_0-0))$。

    **已知**：① 定义 3.2 的积分表示与归一化；② $K_n\ge0$；③ 左右极限存在，故对 $\varepsilon>0$ 有 $\delta\in(0,\pi)$，当 $0<t<\delta$ 时 $\lvert f(x_0\pm t)-f(x_0\pm0)\rvert<\varepsilon/2$，从而 $\lvert\varphi(t)\rvert<\varepsilon$，这里 $\varphi(t)=f(x_0+t)+f(x_0-t)-2s$。

    **第一步（差值写成积分）**：由归一化得

    $$\sigma_n(x_0)-s=\frac1{2\pi}\int_0^\pi\varphi(t)K_n(t)\,\mathrm{d}t.$$

    **第二步（近处小）**：对 $[0,\delta]$ 上的积分，

    $$\left|\frac1{2\pi}\int_0^\delta\varphi(t)K_n(t)\,\mathrm{d}t\right|\le\frac{\varepsilon}{2\pi}\int_0^\pi K_n(t)\,\mathrm{d}t=\frac\varepsilon2.$$

    **第三步（远处小）**：在 $[\delta,\pi]$ 上 $K_n(t)\le\frac1{n\sin^2(\delta/2)}$，故该段积分的模不超过 $\frac1{2\pi n\sin^2(\delta/2)}\int_\delta^\pi\lvert\varphi(t)\rvert\,\mathrm{d}t\to0$。于是 $n$ 充分大时 $\lvert\sigma_n(x_0)-s\rvert<\varepsilon$。

    **结论**：Cesàro 和等于左右极限的平均值。若 Fourier 级数本身收敛，其 Cesàro 平均也收敛到同一值，故收敛值只能是这个平均值。$\square$

!!! abstract "定理 3.2（Fejér 一致收敛与三角逼近）"
    设 $f$ 是周期为 $2\pi$ 的连续函数。则 $\sigma_n$ 在 $\mathbb R$ 上一致收敛于 $f$，因而 $f$ 可被三角多项式 $\sigma_n$ 一致逼近。对 $[-\pi,\pi]$ 上连续且 $f(-\pi)=f(\pi)$ 的函数同样成立。

??? note "证明"
    **要证**：$\sup_x\lvert\sigma_n(x)-f(x)\rvert\to0$。

    **已知**：① 定义 3.2 的积分表示；② $f$ 在 $\mathbb R$ 上连续，故一致连续，且 $M=\sup\lvert f\rvert<\infty$；③ 定理 3.1 的近处/远处估计。

    **第一步（近处一致小）**：任给 $\varepsilon>0$，由一致连续取 $\delta>0$，使 $\lvert t\rvert<\delta$ 时 $\lvert f(x+t)-f(x)\rvert<\varepsilon/2$ 对所有 $x$ 成立。记 $\varphi_x(t)=f(x+t)+f(x-t)-2f(x)$，则 $\lvert\varphi_x(t)\rvert<\varepsilon$，故

    $$\left|\frac1{2\pi}\int_0^\delta\varphi_x(t)K_n(t)\,\mathrm{d}t\right|\le\frac{\varepsilon}{2\pi}\int_0^\pi K_n(t)\,\mathrm{d}t=\frac\varepsilon2.$$

    **第二步（远处一致小）**：在 $[\delta,\pi]$ 上 $\lvert\varphi_x(t)\rvert\le4M$ 且 $K_n(t)\le\frac1{n\sin^2(\delta/2)}$，故该段积分的模不超过 $\frac{2M}{n\sin^2(\delta/2)}\to0$，与 $x$ 无关。

    **结论**：$n$ 充分大时 $\sup_x\lvert\sigma_n(x)-f(x)\rvert<\varepsilon$。$\square$

## 4. 平方平均理论：Bessel 不等式与 Parseval 等式

对一般可积函数一致逼近往往做不到；退一步要求平方平均误差趋于零则自然得多。把平方可积函数看成内积空间，Fourier 系数就是正交投影的坐标，部分和的极值性质与 Bessel 不等式都由勾股定理给出；Parseval 等式则说明三角函数系完备。

!!! abstract "定义 4.1（平方平均内积与规范正交系）"
    设 $R^2[-\pi,\pi]$ 为 $[-\pi,\pi]$ 上平方可积函数全体（即 $f^2\in R[-\pi,\pi]$），内积与范数为 $\langle f,g\rangle=\int_{-\pi}^{\pi}f(x)g(x)\,\mathrm{d}x$、$\|f\|=\langle f,f\rangle^{1/2}$。若 $\langle\varphi_k,\varphi_l\rangle=\delta_{kl}$（$k=l$ 时 $\delta_{kl}=1$，否则为 $0$），称 $\{\varphi_k\}$ 为规范正交系。三角函数系按 $\varphi_0=1/\sqrt{2\pi}$、$\varphi_{2k-1}=\cos kx/\sqrt\pi$、$\varphi_{2k}=\sin kx/\sqrt\pi$（$k\ge1$）规范化后是 $[-\pi,\pi]$ 上的规范正交系。

!!! abstract "定理 4.1（部分和的极值性质与 Bessel 不等式）"
    设 $\{\varphi_k\}$ 是 $[-\pi,\pi]$ 上的规范正交系，$f\in R^2[-\pi,\pi]$，$c_k=\langle f,\varphi_k\rangle$。则对任意实数 $\alpha_0,\dots,\alpha_n$，

    $$\left\|f-\sum_{k=0}^n\alpha_k\varphi_k\right\|^2=\|f\|^2-\sum_{k=0}^nc_k^2+\sum_{k=0}^n(\alpha_k-c_k)^2,$$

    因而 $\alpha_k=c_k$ 时范数最小，且 $\sum_{k=0}^{\infty}c_k^2\le\|f\|^2$。

??? note "证明"
    **要证**：误差平方可配方为上式，并由此得到最小性与 Bessel 不等式。

    **已知**：① $\langle\varphi_k,\varphi_l\rangle=\delta_{kl}$；② $c_k=\langle f,\varphi_k\rangle$。

    **第一步（展开误差平方）**：记 $T=\sum_{k=0}^n\alpha_k\varphi_k$。由双线性与正交性，$\langle T,T\rangle=\sum_{k=0}^n\alpha_k^2$、$\langle f,T\rangle=\sum_{k=0}^n\alpha_kc_k$，所以

    $$\|f-T\|^2=\|f\|^2-2\sum_{k=0}^n\alpha_kc_k+\sum_{k=0}^n\alpha_k^2=\|f\|^2-\sum_{k=0}^nc_k^2+\sum_{k=0}^n(\alpha_k-c_k)^2.$$

    **第二步（取最小值）**：最后一项非负，当且仅当 $\alpha_k=c_k$ 时为零，故部分和 $\sum c_k\varphi_k$ 使误差最小。

    **第三步（令 $n\to\infty$）**：取 $\alpha_k=c_k$ 得 $\sum_{k=0}^nc_k^2\le\|f\|^2$；右端与 $n$ 无关，令 $n\to\infty$ 即得 Bessel 不等式，且 $\sum c_k^2$ 收敛、$c_k\to0$。

    **结论**：Fourier 部分和在平方平均意义下是最佳逼近。$\square$

对三角函数系，$c_0=\sqrt{\pi/2}\,a_0$、$c_{2k-1}=\sqrt\pi\,a_k$、$c_{2k}=\sqrt\pi\,b_k$（$k\ge1$），于是 Bessel 不等式化为

$$\frac{a_0^2}{2}+\sum_{k=1}^n(a_k^2+b_k^2)\le\frac1\pi\int_{-\pi}^{\pi}f^2(x)\,\mathrm{d}x.$$

!!! abstract "定理 4.2（Parseval 等式与平方平均逼近）"
    设 $f\in R^2[-\pi,\pi]$，$a_n,b_n$ 为其 Fourier 系数。则

    $$\lim_{n\to\infty}\int_{-\pi}^{\pi}\big(f(x)-S_n(x)\big)^2\,\mathrm{d}x=0,\qquad\frac{a_0^2}{2}+\sum_{n=1}^{\infty}(a_n^2+b_n^2)=\frac1\pi\int_{-\pi}^{\pi}f^2(x)\,\mathrm{d}x.$$

    后式称为 Parseval 等式；它表明三角函数系是完备的。

??? note "证明"
    **要证**：Fourier 部分和平方平均收敛于 $f$，并取极限得到 Parseval 等式。

    **已知**：① 定理 4.1 的极值性质与等式；② 定理 3.2 的三角多项式一致逼近；③ 有界可积函数可用连续函数在平方平均意义下逼近；④ $f\in R^2$ 可用截断后的有界可积函数在平方平均意义下逼近。

    **第一步（连续周期函数）**：若 $f$ 连续且 $2\pi$-周期，则由②对 $\varepsilon>0$ 取三角多项式 $T$ 使 $\lvert f-T\rvert<\varepsilon$，于是 $\|f-T\|^2<2\pi\varepsilon^2$。由定理 4.1，$n$ 充分大时 $\|f-S_n\|\le\|f-T\|$，故 $\|f-S_n\|\to0$。

    **第二步（有界可积函数）**：由③取连续周期函数 $g$ 使 $\|f-g\|<\varepsilon$。三角不等式给出 $\|f-S_n(f)\|\le\|f-g\|+\|g-S_n(g)\|+\|S_n(f-g)\|$，而定理 4.1 蕴含 $\|S_n(f-g)\|\le\|f-g\|$，故极限不超过 $2\varepsilon$。

    **第三步（一般 $R^2$ 函数）**：若有瑕点，先截去 $f$ 较大的尾部使剩余部分的平方误差小于 $\varepsilon$，再用第二步；令 $\varepsilon\downarrow0$ 即得 $\|f-S_n\|\to0$。

    **结论**：$\|f-S_n\|\to0$。由定理 4.1 的等式，$\|f-S_n\|^2=\|f\|^2-\frac\pi2a_0^2-\pi\sum_{k=1}^n(a_k^2+b_k^2)$；令 $n\to\infty$ 并除以 $\pi$，即得 Parseval 等式。$\square$

## 5. Fourier 积分与 Fourier 变换

把周期 $2l$ 的 Fourier 级数中的 $l$ 趋于无穷，离散频率 $n\pi/l$ 填满实轴，级数求和变成积分，这就是 Fourier 积分。它把全实轴上的绝对可积函数表示为连续频率的简谐波叠加；再把正余弦合并为复指数，就得到 Fourier 变换及其反演公式。本页采用含 $1/(2\pi)$ 的约定。

!!! abstract "定义 5.1（Fourier 积分）"
    设 $f$ 在 $(-\infty,+\infty)$ 上绝对可积。令

    $$a(u)=\frac1\pi\int_{-\infty}^{\infty}f(t)\cos ut\,\mathrm{d}t,\qquad b(u)=\frac1\pi\int_{-\infty}^{\infty}f(t)\sin ut\,\mathrm{d}t,$$

    并称 $f(x)\sim\int_0^\infty(a(u)\cos ux+b(u)\sin ux)\,\mathrm{d}u$ 为 $f$ 的 Fourier 积分，记部分积分 $S(\lambda,x)=\int_0^\lambda(a(u)\cos ux+b(u)\sin ux)\,\mathrm{d}u$。这里 $\sim$ 仍只表示系数由 $f$ 确定。

!!! abstract "命题 5.1（Fourier 积分的 Dirichlet 表示）"
    设 $f$ 在 $(-\infty,+\infty)$ 上绝对可积。则对每个 $\lambda>0$，

    $$S(\lambda,x)=\frac1\pi\int_0^{+\infty}\big(f(x+t)+f(x-t)\big)\frac{\sin\lambda t}{t}\,\mathrm{d}t.$$

??? note "推导"
    **要证**：$S(\lambda,x)$ 可以写成右端的对称形式。

    **已知**：① $f$ 绝对可积，含参积分绝对收敛；② 有限区间上可交换积分次序（Fubini 定理，见 [Riemann 积分与重积分](riemann-integral.md)）；③ $\int_0^\lambda\cos u(t-x)\,\mathrm{d}u=\frac{\sin\lambda(t-x)}{t-x}$。

    **第一步（合并为正弦核）**：把 $a,b$ 代入并用 $\cos ut\cos ux+\sin ut\sin ux=\cos u(t-x)$，得

    $$S(\lambda,x)=\frac1\pi\int_0^\lambda\left(\int_{-\infty}^{\infty}f(t)\cos u(t-x)\,\mathrm{d}t\right)\mathrm{d}u.$$

    **第二步（交换积分并对称化）**：先在 $[-A,A]$ 上交换，令 $A\to\infty$；绝对可积使尾部贡献由 $\int_{\lvert t\rvert>A}\lvert f\rvert$ 控制。于是

    $$S(\lambda,x)=\frac1\pi\int_{-\infty}^{\infty}f(t)\frac{\sin\lambda(t-x)}{t-x}\,\mathrm{d}t=\frac1\pi\int_0^\infty\big(f(x+t)+f(x-t)\big)\frac{\sin\lambda t}{t}\,\mathrm{d}t.$$

    **结论**：Fourier 积分的部分积分与 Fourier 级数的 Dirichlet 积分形式完全平行。$\square$

!!! abstract "定理 5.1（Fourier 积分公式）"
    设 $f$ 在 $(-\infty,+\infty)$ 上绝对可积，$s\in\mathbb R$，令 $\varphi(t)=f(x+t)+f(x-t)-2s$。若存在 $\delta>0$ 使 $\varphi(t)/t$ 在 $(0,\delta]$ 上绝对可积，则 $\lim_{\lambda\to+\infty}S(\lambda,x)=s$。特别地，取 $s=\frac12(f(x+0)+f(x-0))$，当该 Dini 条件成立时

    $$f(x)=\frac1\pi\int_0^{+\infty}\mathrm{d}u\int_{-\infty}^{+\infty}f(t)\cos u(t-x)\,\mathrm{d}t$$

    在 $f$ 的每个连续点处成立。

??? note "证明"
    **要证**：$\lim_{\lambda\to+\infty}S(\lambda,x)=s$。

    **已知**：① 命题 5.1；② $f$ 绝对可积；③ 定理 1.1；④ Dirichlet 积分 $\int_0^{+\infty}\frac{\sin u}{u}\,\mathrm{d}u=\frac\pi2$（[含参量积分与 Gamma 函数](parameter-integrals.md)）。

    **第一步（差值写成积分）**：由命题 5.1 与④，$s=\frac1\pi\int_0^{+\infty}2s\frac{\sin\lambda t}{t}\,\mathrm{d}t$，故

    $$S(\lambda,x)-s=\frac1\pi\int_0^{+\infty}\varphi(t)\frac{\sin\lambda t}{t}\,\mathrm{d}t.$$

    **第二步（近处小）**：Dini 条件使 $\varphi(t)/t$ 在 $(0,\delta]$ 上绝对可积，由定理 1.1，其在 $[0,\delta]$ 上与 $\sin\lambda t$ 的乘积积分趋于零。

    **第三步（远处小）**：在 $[\delta,+\infty)$ 上，$\frac{f(x+t)+f(x-t)}{t}$ 绝对可积，且 $\int_\delta^{+\infty}\frac{\sin\lambda t}{t}\,\mathrm{d}t=\int_{\lambda\delta}^{+\infty}\frac{\sin u}{u}\,\mathrm{d}u\to0$；故该段贡献趋于零。

    **结论**：$S(\lambda,x)\to s$。当 $f$ 在 $x$ 连续时 $s=f(x)$，即所给公式。$\square$

!!! abstract "定义 5.2（Fourier 变换）"
    设 $f$ 在 $(-\infty,+\infty)$ 上绝对可积。称

    $$\hat f(u)=\frac1{2\pi}\int_{-\infty}^{\infty}f(t)e^{-iut}\,\mathrm{d}t$$

    为 $f$ 的 Fourier 变换；$\hat f$ 是实变量 $u$ 的复值函数。

!!! abstract "定理 5.2（Fourier 反演公式）"
    设 $f$ 在 $(-\infty,+\infty)$ 上绝对可积且在 $x$ 处满足定理 5.1 的 Dini 条件，$s=\frac12(f(x+0)+f(x-0))$。则

    $$\int_{-\infty}^{\infty}\hat f(u)e^{iux}\,\mathrm{d}u=s,$$

    特别地，$f$ 在 $x$ 连续时左端等于 $f(x)$。

??? note "证明"
    **要证**：$\int_{-\infty}^{\infty}\hat f(u)e^{iux}\,\mathrm{d}u=s$。

    **已知**：① 定义 5.2；② 定理 5.1；③ 交换积分次序（Fubini 定理）。

    **第一步（展开）**：由定义 5.2，对 $\Lambda>0$，

    $$\int_{-\Lambda}^{\Lambda}\hat f(u)e^{iux}\,\mathrm{d}u=\frac1{2\pi}\int_{-\Lambda}^{\Lambda}\int_{-\infty}^{\infty}f(t)e^{iu(x-t)}\,\mathrm{d}t\,\mathrm{d}u.$$

    **第二步（奇偶分离）**：$e^{iu(x-t)}$ 的虚部关于 $u$ 为奇函数、$[-\Lambda,\Lambda]$ 上积分为零；实部为偶函数，故上式等于

    $$\frac1\pi\int_{-\infty}^{\infty}f(t)\int_0^\Lambda\cos u(x-t)\,\mathrm{d}u\,\mathrm{d}t=S(\Lambda,x).$$

    **第三步（用定理 5.1）**：令 $\Lambda\to\infty$，$S(\Lambda,x)\to s$。$\square$

## 6. 典型展开、反例与边界现象

Fourier 展开的许多恒等式可由收敛定理与 Parseval 等式直接读出，但更值得记住的是边界：系数条件只是必要条件、连续不保证逐点收敛、部分和无法在跳跃点与函数定义对齐。两个常用展开是

$$\frac{\pi-x}{2}=\sum_{n=1}^{\infty}\frac{\sin nx}{n}\quad(0<x<2\pi),\qquad x^2=\frac{\pi^2}{3}+4\sum_{n=1}^{\infty}(-1)^n\frac{\cos nx}{n^2}\quad(-\pi\le x\le\pi).$$

在第二式中取 $x=\pi$ 得 $\sum n^{-2}=\pi^2/6$，再对其用 Parseval 等式得 $\sum n^{-4}=\pi^4/90$；第一式在 $x=\pi/2$ 给出 $1-\frac13+\frac15-\cdots=\frac\pi4$。

- 连续函数的 Fourier 级数不一定逐点收敛。取消光滑性后，甚至连续函数也可能在若干点发散；Fejér 定理说明此时取 Cesàro 平均总能恢复收敛，且连续周期函数的情形一致收敛。
- 系数趋于零不是充分条件。级数 $\sum_{n=2}^\infty\sin nx/\ln n$ 的系数满足 $1/\ln n\to0$，但它不可能是 $R^2[-\pi,\pi]$ 中某个函数的 Fourier 级数：若不然，定理 4.1 的 Bessel 不等式将迫使 $\sum(\ln n)^{-2}<\infty$，矛盾。
- 跳跃点的值由左右极限决定。改变有限个点的函数值不改变 Fourier 系数，故 Fourier 级数在跳跃点只能收敛到左右极限的平均值；定理 3.1 进一步说明，若级数本身收敛它也不可能收敛到别的数。部分和在该处的过冲不随项数消失（Gibbs 现象），Cesàro 平均则把它平滑掉。

## 例题

!!! example "例 1.1（$x^2$ 的展开与 $\zeta(4)$）"
    把 $f(x)=x^2$ 在 $[-\pi,\pi]$ 上展开为 Fourier 级数，并用 Parseval 等式计算 $\sum_{n=1}^\infty n^{-4}$。

??? note "解答"
    **解**：$f$ 是偶函数，$b_n=0$，直接积分得 $a_0=\frac{2\pi^2}{3}$、$a_n=\frac{4(-1)^n}{n^2}$；周期延拓后的函数连续且分段光滑，由定理 2.2，

    $$x^2=\frac{\pi^2}{3}+4\sum_{n=1}^\infty(-1)^n\frac{\cos nx}{n^2}\quad(-\pi\le x\le\pi).$$

    再用 Parseval 等式：$\frac1\pi\int_{-\pi}^{\pi}x^4\,\mathrm{d}x=\frac{2\pi^4}{5}=\frac{2\pi^4}{9}+16\sum_{n=1}^\infty n^{-4}$，解得 $\sum_{n=1}^\infty n^{-4}=\pi^4/90$。

!!! example "例 1.2（指数衰减函数的 Fourier 变换）"
    设 $a>0$，$f(t)=e^{-a\lvert t\rvert}$。求 $\hat f(u)$，并由反演公式导出 $\int_0^\infty\frac{\cos ux}{a^2+u^2}\,\mathrm{d}u$。

??? note "解答"
    **解**：由定义 5.2，

    $$\hat f(u)=\frac1{2\pi}\int_{-\infty}^{\infty}e^{-a\lvert t\rvert}e^{-iut}\,\mathrm{d}t=\frac1{2\pi}\left(\frac1{a+iu}+\frac1{a-iu}\right)=\frac{a}{\pi(a^2+u^2)}.$$

    由定理 5.2 及 $f$ 的连续性，$e^{-a\lvert x\rvert}=\int_{-\infty}^{\infty}\frac{a}{\pi(a^2+u^2)}e^{iux}\,\mathrm{d}u$。虚部为 $u$ 的奇函数、积分为零，实部为偶函数，故 $\int_0^\infty\frac{\cos ux}{a^2+u^2}\,\mathrm{d}u=\frac{\pi}{2a}e^{-a\lvert x\rvert}$。

## 习题

1. 设 $f(x)=\ln x$（$0<x\le1$）。证明 $\lim_{\lambda\to+\infty}\int_0^1\ln x\cos^2\lambda x\,\mathrm{d}x=-\frac12$。
2. 设 $f$ 是 $2\pi$-周期函数，在 $(-\pi,0)$ 上取 $-1$、在 $(0,\pi)$ 上取 $1$、$f(0)=f(\pi)=0$。验证 Fourier 级数在 $0$ 处的 Cesàro 和为 $0$，但 $\sigma_n$ 不一致收敛于 $f$；由此说明定理 3.2 中连续性不能去掉。

??? note "习题答案"
    **1.** $\cos^2\lambda x=\frac12(1+\cos2\lambda x)$，且 $\int_0^1\ln x\,\mathrm{d}x=-1$。$\ln x$ 在 $(0,1]$ 上绝对可积（$\int_0^1\lvert\ln x\rvert\,\mathrm{d}x=1$），故由定理 1.1，$\int_0^1\ln x\cos2\lambda x\,\mathrm{d}x\to0$；于是原极限为 $-\frac12$。

    **2.** $0$ 处左右极限为 $1$ 与 $-1$，平均为 $0$；由定理 3.1，Cesàro 和为 $0$。但 $\sigma_n$ 是连续函数，若 $\sigma_n\rightrightarrows f$ 则 $f$ 应连续，与 $f$ 在 $0$ 的跳跃矛盾。故定理 3.2 的连续性假设不能去掉。

## 相关页面

- [本区索引](index.md)：本区各页的依赖关系与阅读顺序。
- [L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)：把 Fourier 变换视为 $L^2$ 上的酉算子，并讨论 Plancherel 定理。
- [Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md)：正弦、余弦级数与分离变量法。

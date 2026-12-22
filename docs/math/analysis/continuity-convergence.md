# 连续性与收敛性

连续性是「$x$ 靠近 $x_0$ 时 $f(x)$ 靠近 $f(x_0)$」，收敛性是「$n$ 变大时部分和靠近它的和」，两者都由 $\varepsilon$-$\delta$ 或 $\varepsilon$-$N$ 语言写出，因而可以互相翻译。把逐点连续加强为一致连续、把逐点收敛加强为一致收敛，才能合法地交换极限、连续与积分的次序；Fourier 级数在一点的收敛性则说明收敛问题可以局部化。

!!! note "本页定位"
    本页是跨专题综合页：连续函数与一致连续的专题展开见[函数极限与连续函数](function-limits-continuity.md)，一致收敛判别与和函数性质见[函数列与函数项级数](function-series.md)，Fourier 级数的完整理论见 [Fourier 分析](fourier-analysis.md)。本页保留 Dini 定理、Arzelà–Ascoli 定理以及串联它们的 $\varepsilon$-$N$/$\varepsilon$-$\delta$ 线索；第 5 节以 Riemann 积分为语言，可先读 [Riemann 积分与重积分](riemann-integral.md)。一般度量空间版本见[度量空间上的连续函数](metric-spaces.md)，函数列与度量空间的统一处理见[函数列与度量空间](../real-analysis/lebl-function-sequences.md)。

!!! tip "前置与后续"
    前置：[实数理论](real-numbers.md) 的完备性、Cauchy 准则与紧性；[函数极限与连续函数](function-limits-continuity.md) 的 $\varepsilon$-$\delta$ 语言与振幅。后续：[函数列与函数项级数](function-series.md) 的一致收敛判别与和函数性质；[Fourier 分析](fourier-analysis.md) 的收敛、求和与 $L^2$ 理论。

## 1. 连续的序列刻画

$\varepsilon$-$\delta$ 定义把「$x$ 靠近 $x_0$」写成距离不等式；若把点换成逼近它的数列，就得到可以调用数列极限结论的刻画。这一等价是后面把连续、一致收敛与极限交换放在同一套语言里的起点。

!!! abstract "定义 1.1（在一点连续）"
    设 $D\subseteq\mathbb{R}$ 非空，$f:D\to\mathbb{R}$，$x_0\in D$。称 $f$ 在 $x_0$ 连续，是指对任意 $\varepsilon>0$ 存在 $\delta>0$，使得对任意 $x\in D$ 满足 $\lvert x-x_0\rvert<\delta$ 都有 $\lvert f(x)-f(x_0)\rvert<\varepsilon$；若 $f$ 在 $D$ 的每一点连续，就称 $f$ 在 $D$ 上连续。

!!! abstract "定理 1.1（连续的序列刻画）"
    设 $D\subseteq\mathbb{R}$ 非空，$f:D\to\mathbb{R}$。则 $f$ 在 $D$ 上连续，当且仅当对任意 $x\in D$ 与任意满足 $x_n\in D$、$x_n\to x$ 的数列都有 $f(x_n)\to f(x)$。

??? note "证明"
    **要证**：上述两种刻画等价。

    **已知**：定义 1.1；数列极限的 $\varepsilon$-$N$ 定义（[数列极限理论](sequence-limits.md)）。

    **第一步（必要性）**：设 $f$ 在 $x$ 连续、$x_n\to x$。任给 $\varepsilon>0$，取定义 1.1 给出的 $\delta>0$，再由 $x_n\to x$ 取 $N\in\mathbb{N}$，则 $n>N$ 时 $\lvert x_n-x\rvert<\delta$，故 $\lvert f(x_n)-f(x)\rvert<\varepsilon$。

    **第二步（充分性用反证）**：设 $f$ 在 $x$ 不连续，则存在 $\varepsilon_0>0$，使对每个 $k\in\mathbb{N}$ 都能取到 $x_k\in D$ 满足 $\lvert x_k-x\rvert<1/k$ 而 $\lvert f(x_k)-f(x)\rvert\ge\varepsilon_0$。数列 $\{x_k\}$ 满足 $x_k\to x$，按假设应得 $f(x_k)\to f(x)$，与 $\varepsilon_0$ 的分离矛盾。

    **结论**：两种刻画等价。反证中把「对每个 $\delta$ 都有反例」压成一条数列的手法，在本页的一致性与一致收敛论证中会反复使用。$\square$

把 $\varepsilon$-邻域换成开集，连续等价于每个开集的原像是开集；这一拓扑刻画与振幅的定量描述见 [函数极限与连续函数](function-limits-continuity.md)，一维入门与间断点分类见[极限与连续](../calculus/single-variable-differential-limits.md)。

## 2. 一致连续与紧集

逐点连续的 $\delta$ 依赖 $x_0$，而无穷多个点上的 $\delta$ 不能直接取最小值。要求同一个 $\delta$ 对所有点通用，就是一致连续；在紧集上，连续性自动给出这种一致性。

!!! abstract "定义 2.1（一致连续）"
    设 $D\subseteq\mathbb{R}$ 非空，$f:D\to\mathbb{R}$。称 $f$ 在 $D$ 上一致连续，是指对任意 $\varepsilon>0$ 存在 $\delta>0$，使得任意 $x,y\in D$ 只要 $\lvert x-y\rvert<\delta$ 就有 $\lvert f(x)-f(y)\rvert<\varepsilon$。

!!! abstract "定理 2.1（紧集上的连续函数一致连续）"
    设 $K\subseteq\mathbb{R}$ 为非空紧集（即 $\mathbb{R}$ 中的有界闭集），$f:K\to\mathbb{R}$ 连续。则 $f$ 在 $K$ 上一致连续。

??? note "证明"
    **要证**：任给 $\varepsilon>0$，存在与 $K$ 中的点无关的 $\delta>0$，使 $\lvert x-y\rvert<\delta$ 时 $\lvert f(x)-f(y)\rvert<\varepsilon$。

    **已知**：$f$ 在 $K$ 上连续（定义 1.1）；一致连续的定义 2.1；$K$ 为紧集，故 $K$ 中任一数列有收敛子列，其极限仍在 $K$ 中（[实数理论](real-numbers.md)）。

    **第一步（反设并造两条靠拢的数列）**：若 $f$ 不一致连续，则存在 $\varepsilon_0>0$，使对每个 $k\in\mathbb{N}$ 可取 $x_k,y_k\in K$ 满足 $\lvert x_k-y_k\rvert<1/k$ 而 $\lvert f(x_k)-f(y_k)\rvert\ge\varepsilon_0$。

    **第二步（取收敛子列）**：由紧性取子列 $x_{k_j}\to x^*\in K$，再由 $\lvert y_{k_j}-x^*\rvert\le\lvert y_{k_j}-x_{k_j}\rvert+\lvert x_{k_j}-x^*\rvert\to0$ 得 $y_{k_j}\to x^*$。

    **第三步（用连续性取极限）**：于是 $f(x_{k_j})\to f(x^*)$ 且 $f(y_{k_j})\to f(x^*)$，故 $\lvert f(x_{k_j})-f(y_{k_j})\rvert\to0$，与它始终不小于 $\varepsilon_0$ 矛盾。

    **结论**：$f$ 在 $K$ 上一致连续。紧性在这里把「每点一个 $\delta$」压成有限多个局部估计。$\square$

紧性不能去掉：$f(x)=x^2$ 在 $\mathbb{R}$ 上连续但不一致连续；例 1.1 给出 $(0,1]$ 上的反例。

## 3. 级数的 Cauchy 准则与一致收敛

数项级数的收敛就是部分和数列的收敛，Cauchy 准则把它写成对尾项和的估计；若这个估计关于参数 $x$ 可以一致地做，就得到函数项级数一致收敛的判别法。

!!! abstract "定理 3.1（Cauchy 收敛准则）"
    设 $\{a_n\}$ 为实数列，$S_n=a_1+\cdots+a_n$。则级数 $\sum_{n=1}^{\infty}a_n$ 收敛，当且仅当对任意 $\varepsilon>0$ 存在 $N\in\mathbb{N}$，使得任意 $m>n>N$ 都有 $\lvert a_{n+1}+\cdots+a_m\rvert<\varepsilon$。

??? note "证明"
    **要证**：级数收敛 $\iff$ 部分和数列 $\{S_n\}$ 是 Cauchy 列。

    **已知**：$\mathbb{R}$ 完备，故数列收敛当且仅当它是 Cauchy 列（[实数理论](real-numbers.md)）；$a_{n+1}+\cdots+a_m=S_m-S_n$。

    **第一步（翻译）**：准则中的条件正是：对任意 $\varepsilon>0$ 存在 $N$，使得 $m,n>N$ 时 $\lvert S_m-S_n\rvert<\varepsilon$，即 $\{S_n\}$ 为 Cauchy 列。

    **第二步（用完备性收尾）**：由 $\mathbb{R}$ 的完备性，$\{S_n\}$ 收敛当且仅当它是 Cauchy 列；收敛时的极限就是级数的和。

    **结论**：准则成立；它只比较尾项，不必预先知道和。$\square$

!!! abstract "定义 3.1（绝对收敛与条件收敛）"
    若 $\sum_{n=1}^{\infty}\lvert a_n\rvert$ 收敛，称 $\sum_{n=1}^{\infty}a_n$ 绝对收敛；若 $\sum_{n=1}^{\infty}a_n$ 收敛而 $\sum_{n=1}^{\infty}\lvert a_n\rvert$ 发散，称 $\sum_{n=1}^{\infty}a_n$ 条件收敛。

绝对收敛蕴含收敛，反之不成立：$\sum_{n=1}^{\infty}(-1)^{n+1}/n$ 条件收敛。绝对收敛级数的重排不变性，以及条件收敛级数重排可能改变和的现象，属于数项级数的一般理论，见 [数项级数理论](series-of-numbers.md)；比较判别与 Fourier 展开的计算版本见[无穷级数与傅里叶展开](../calculus/series.md)。

!!! abstract "定义 3.2（一致收敛与 $\sup$ 范数）"
    设 $D\subseteq\mathbb{R}$ 非空，$f_n,f:D\to\mathbb{R}$。称 $f_n$ 在 $D$ 上一致收敛于 $f$（记作 $f_n\rightrightarrows f$），是指 $\lVert f_n-f\rVert_\infty=\sup_{x\in D}\lvert f_n(x)-f(x)\rvert\to0$，其中上确界允许取 $+\infty$；若函数项级数 $\sum_{n=1}^{\infty}u_n(x)$ 的部分和函数列在 $D$ 上一致收敛，就称该级数在 $D$ 上一致收敛。

!!! abstract "定理 3.2（Weierstrass 判别法）"
    设 $u_n:D\to\mathbb{R}$，$\{M_n\}$ 为非负实数列，且对一切 $x\in D$ 与一切 $n\in\mathbb{N}$ 有 $\lvert u_n(x)\rvert\le M_n$。若 $\sum_{n=1}^{\infty}M_n$ 收敛，则 $\sum_{n=1}^{\infty}u_n(x)$ 在 $D$ 上一致且绝对收敛。

??? note "证明"
    **要证**：部分和函数列在 $\sup$ 范数下收敛于和函数，且每点绝对收敛。

    **已知**：$\lvert u_n(x)\rvert\le M_n$；正项级数的比较判别（[数项级数理论](series-of-numbers.md)）；定义 3.2。

    **第一步（逐点绝对收敛）**：固定 $x\in D$，由比较判别与 $\sum M_n<\infty$ 得 $\sum_{n=1}^{\infty}\lvert u_n(x)\rvert\le\sum_{n=1}^{\infty}M_n<\infty$，故 $\sum u_n(x)$ 绝对收敛，记和为 $S(x)$。

    **第二步（在 $\sup$ 范数下是 Cauchy 列）**：对 $m>n$ 与任意 $x\in D$，

    $$\lvert S_m(x)-S_n(x)\rvert\le\sum_{k=n+1}^{m}\lvert u_k(x)\rvert\le\sum_{k=n+1}^{m}M_k,$$

    令 $m\to\infty$ 得 $\lvert S(x)-S_n(x)\rvert\le\sum_{k=n+1}^{\infty}M_k$，再取上确界得 $\lVert S-S_n\rVert_\infty\le\sum_{k=n+1}^{\infty}M_k\to0$。

    **结论**：一致收敛被归约为一个与 $x$ 无关的数项级数的收敛。$\square$

## 4. 一致收敛的刚性：Dini 定理与 Arzelà–Ascoli 定理

一致收敛的用处是让 $n\to\infty$ 与连续、积分可以交换。反过来，在紧集上逐点收敛加单调性能升级为一致收敛（Dini 定理）；再问函数列何时有收敛子列，答案是一致有界加等度连续（Arzelà–Ascoli 定理）。

!!! abstract "定理 4.1（一致收敛保持连续）"
    设 $D\subseteq\mathbb{R}$ 非空，$f_n:D\to\mathbb{R}$ 对每个 $n$ 连续，且 $f_n$ 在 $D$ 上一致收敛于 $f:D\to\mathbb{R}$。则 $f$ 在 $D$ 上连续。

??? note "证明"
    **要证**：$f$ 在任意 $x_0\in D$ 连续。

    **已知**：定义 1.1、定义 3.2；每个 $f_n$ 连续。

    **第一步（用一致性固定一个 $n$）**：任给 $\varepsilon>0$，由一致收敛取 $n\in\mathbb{N}$，使 $\sup_{x\in D}\lvert f_n(x)-f(x)\rvert<\varepsilon/3$。

    **第二步（对这个 $f_n$ 用连续性）**：由 $f_n$ 在 $x_0$ 连续取 $\delta>0$，使 $x\in D$、$\lvert x-x_0\rvert<\delta$ 时 $\lvert f_n(x)-f_n(x_0)\rvert<\varepsilon/3$。

    **第三步（三项分解）**：这时 $\lvert f(x)-f(x_0)\rvert\le\lvert f(x)-f_n(x)\rvert+\lvert f_n(x)-f_n(x_0)\rvert+\lvert f_n(x_0)-f(x_0)\rvert<\varepsilon$，故 $f$ 在 $x_0$ 连续。

    **结论**：一致收敛把连续性传给极限函数。$\square$

!!! abstract "定理 4.2（Dini 定理）"
    设 $K\subseteq\mathbb{R}$ 为非空紧集，$f_n:K\to\mathbb{R}$ 连续，且对每个 $x\in K$ 有 $f_{n+1}(x)\le f_n(x)$、$f_n(x)\to f(x)$，其中 $f:K\to\mathbb{R}$ 连续。则 $f_n$ 在 $K$ 上一致收敛于 $f$。

??? note "证明"
    **要证**：$\sup_{x\in K}\lvert f_n(x)-f(x)\rvert\to0$。

    **已知**：$K$ 为紧集，故 $K$ 中数列有收敛子列（[实数理论](real-numbers.md)）；$f_n$ 与 $f$ 连续（定义 1.1）；$f_n$ 逐点递减收敛于 $f$。

    **第一步（化为趋于零的非负列）**：令 $g_n=f_n-f$，则 $g_n$ 连续、非负、单调递减且逐点趋于 $0$；只需证 $\sup_{x\in K}g_n(x)\to0$。

    **第二步（取接近上确界的点并抽子列）**：若 $\sup_{x\in K}g_n(x)$ 不趋于 $0$，则存在 $\varepsilon_0>0$ 与严格递增子列 $n_k$ 使 $\sup_{x\in K}g_{n_k}(x)\ge\varepsilon_0$。取 $x_k\in K$ 使 $g_{n_k}(x_k)\ge\varepsilon_0/2$；由 $K$ 紧，取子列 $x_{k_j}\to x^*\in K$。

    **第三步（单调性加连续性导出矛盾）**：对固定 $m$，当 $n_{k_j}\ge m$ 时由单调性得 $g_m(x_{k_j})\ge g_{n_{k_j}}(x_{k_j})\ge\varepsilon_0/2$；令 $j\to\infty$，由 $g_m$ 连续得 $g_m(x^*)\ge\varepsilon_0/2$ 对一切 $m$ 成立，与 $g_m(x^*)\to0$ 矛盾。

    **结论**：紧性与单调性把逐点收敛升级为一致收敛；$f_n(x)=x^n$ 在 $[0,1)$ 上单调递减趋于 $0$ 却非一致收敛，说明紧性不能换成「有界」。$\square$

!!! abstract "定义 4.1（等度连续）"
    设 $D\subseteq\mathbb{R}$ 非空，$f_n:D\to\mathbb{R}$。称 $\{f_n\}$ 在 $D$ 上等度连续，是指对任意 $\varepsilon>0$ 存在 $\delta>0$，使得对一切 $n\in\mathbb{N}$ 与一切 $x,y\in D$ 满足 $\lvert x-y\rvert<\delta$ 都有 $\lvert f_n(x)-f_n(y)\rvert<\varepsilon$。

!!! abstract "定理 4.3（Arzelà–Ascoli 定理）"
    设 $K\subseteq\mathbb{R}$ 为非空紧集，$\{f_n\}$ 是 $K$ 上连续、一致有界（存在 $M>0$ 使 $\lvert f_n(x)\rvert\le M$ 对一切 $n$ 与 $x\in K$ 成立）且等度连续的函数列。则 $\{f_n\}$ 有在 $\sup$ 范数下一致收敛的子列。

??? note "证明"
    **要证**：存在子列 $\{f_{n_j}\}$ 与连续函数 $f:K\to\mathbb{R}$ 使 $\lVert f_{n_j}-f\rVert_\infty\to0$。

    **已知**：$K$ 为紧集（开覆盖刻画见[实数理论](real-numbers.md)）；$\{f_n\}$ 一致有界、等度连续（定义 4.1）；有界数列有收敛子列（[数列极限理论](sequence-limits.md)）；$\mathbb{R}$ 完备；定理 4.1。

    **第一步（可数稠密子集与对角线法）**：紧性给出 $K$ 的可数稠密子集 $E=\{r_1,r_2,\dots\}$（对每个 $m$，用半径 $1/m$ 的开区间覆盖 $K$，取有限子覆盖的中心，再合并各层）。$\{f_n(r_1)\}$ 有界，取子列收敛；对 $r_2,r_3,\dots$ 依次抽取，再用对角线取得子列 $\{f_{n_j}\}$，使 $\{f_{n_j}(r_k)\}_j$ 对每个 $k$ 都收敛。

    **第二步（等度连续给出一致 Cauchy 性）**：任给 $\varepsilon>0$，由等度连续取 $\delta>0$。由 $E$ 稠密与 $K$ 紧，取有限个 $r_{i_1},\dots,r_{i_m}\in E$ 使 $K\subseteq\bigcup_{l=1}^{m}(r_{i_l}-\delta,r_{i_l}+\delta)$。当 $p,q$ 充分大时，在这些点上 $p,q$ 两项之差小于 $\varepsilon/3$；对任意 $x\in K$ 取 $l$ 使 $\lvert x-r_{i_l}\rvert<\delta$，则

    $$\lvert f_{n_p}(x)-f_{n_q}(x)\rvert\le\lvert f_{n_p}(x)-f_{n_p}(r_{i_l})\rvert+\lvert f_{n_p}(r_{i_l})-f_{n_q}(r_{i_l})\rvert+\lvert f_{n_q}(r_{i_l})-f_{n_q}(x)\rvert<\varepsilon,$$

    故 $\{f_{n_j}\}$ 在 $\sup$ 范数下是 Cauchy 列。

    **第三步（取极限）**：对每个 $x$，$\{f_{n_j}(x)\}$ 是 Cauchy 列，由 $\mathbb{R}$ 完备收敛于某 $f(x)$。在第二步的不等式中令 $q\to\infty$ 得 $\lvert f_{n_p}(x)-f(x)\rvert\le\varepsilon$ 对一切 $x$ 成立，故 $f_{n_j}\rightrightarrows f$；再由定理 4.1 得 $f$ 连续。

    **结论**：一致有界与等度连续给出紧集上的一致收敛子列。$\square$

这些紧性结论也是函数逼近中抽取一致收敛子列的依据，数值版本见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 5. Fourier 级数的局部化与 Dirichlet 收敛定理

Fourier 级数的部分和不是正核的加权平均：Dirichlet 核在原点取到最大值，在远处剧烈振荡，所以「正核加平均」的逼近论证在这里失效。出路是局部化：把部分和写成以 Dirichlet 核为核的积分，由 Riemann–Lebesgue 引理，离所讨论点较远的那一部分自动消失。

!!! abstract "定义 5.1（Fourier 系数、部分和与 Dirichlet 核）"
    设 $f$ 是周期 $2\pi$ 且在 $[-\pi,\pi]$ 上 Riemann 可积的函数，令 $a_n=\frac{1}{\pi}\int_{-\pi}^{\pi}f(t)\cos nt\,\mathrm{d}t$（$n\ge0$）、$b_n=\frac{1}{\pi}\int_{-\pi}^{\pi}f(t)\sin nt\,\mathrm{d}t$（$n\ge1$）。对 $n\ge0$ 与 $x\in\mathbb{R}$，它的 Fourier 级数的部分和与 Dirichlet 核为

    $$S_n(x)=\frac{a_0}{2}+\sum_{k=1}^{n}(a_k\cos kx+b_k\sin kx)=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x+t)D_n(t)\,\mathrm{d}t,$$

    $$D_n(t)=\frac{1}{2}+\sum_{k=1}^{n}\cos kt=\frac{\sin\big((n+\frac{1}{2})t\big)}{2\sin(t/2)},\qquad \frac{1}{\pi}\int_{-\pi}^{\pi}D_n(t)\,\mathrm{d}t=1,$$

    其中 $D_n$ 在 $t=0$ 处按极限值 $n+\frac{1}{2}$ 补充定义。

!!! abstract "引理 5.1（Riemann–Lebesgue 引理）"
    设 $f$ 在 $[a,b]$ 上 Riemann 可积。则 $\lim_{\lambda\to+\infty}\int_a^b f(t)\sin\lambda t\,\mathrm{d}t=0$ 且 $\lim_{\lambda\to+\infty}\int_a^b f(t)\cos\lambda t\,\mathrm{d}t=0$。

??? note "证明"
    **要证**：高频振荡乘可积函数的积分趋于零。

    **已知**：$f$ Riemann 可积，故对任意 $\eta>0$ 存在阶梯函数 $g$ 使 $\int_a^b\lvert f-g\rvert<\eta$（[Riemann 积分与重积分](riemann-integral.md)）；$\lvert\sin\lambda t\rvert,\lvert\cos\lambda t\rvert\le1$。

    **第一步（阶梯逼近）**：$\big\lvert\int_a^b f(t)\sin\lambda t\,\mathrm{d}t\big\rvert\le\int_a^b\lvert f-g\rvert+\big\lvert\int_a^b g(t)\sin\lambda t\,\mathrm{d}t\big\rvert<\eta+\big\lvert\int_a^b g(t)\sin\lambda t\,\mathrm{d}t\big\rvert$。

    **第二步（对阶梯函数直接算）**：设 $g=\sum_{i=1}^{p}c_i\mathbf{1}_{[t_{i-1},t_i]}$，其中 $a=t_0<\cdots<t_p=b$。则 $\int_a^b g(t)\sin\lambda t\,\mathrm{d}t=\sum_{i=1}^{p}c_i\frac{\cos\lambda t_{i-1}-\cos\lambda t_i}{\lambda}$，其模不超过 $\frac{2}{\lambda}\sum_{i=1}^{p}\lvert c_i\rvert\to0$；$\cos$ 的情形把 $\sin$ 与 $\cos$ 互换即可。

    **第三步（先令 $\lambda\to\infty$ 再令 $\eta\downarrow0$）**：故上极限不超过 $\eta$，而 $\eta$ 是任意的，结论成立。

    **结论**：$f$ 的 Fourier 系数满足 $a_n,b_n\to0$；这一结论只用到可积性。$\square$

!!! abstract "定理 5.1（局部化定理）"
    设 $f$ 是周期 $2\pi$ 且在 $[-\pi,\pi]$ 上 Riemann 可积的函数，$x\in\mathbb{R}$，$\delta\in(0,\pi)$。则 $S_n(x)$ 是否收敛以及收敛到什么值，只由 $f$ 在 $(x-\delta,x+\delta)$ 上的取值决定。

??? note "证明"
    **要证**：把 $S_n(x)$ 分解为只依赖 $f$ 在 $(x-\delta,x+\delta)$ 上取值的项与一个当 $n\to\infty$ 时趋于零的项。

    **已知**：定义 5.1 的积分表示；$D_n$ 是偶函数；$\frac{1}{\pi}\int_{-\pi}^{\pi}D_n(t)\,\mathrm{d}t=1$；引理 5.1。

    **第一步（用偶性合并两侧）**：$S_n(x)=\frac{1}{\pi}\int_0^{\pi}\big[f(x+t)+f(x-t)\big]D_n(t)\,\mathrm{d}t$。

    **第二步（拆成近处与远处）**：对给定的 $\delta$ 把积分拆成 $[0,\delta]$ 与 $[\delta,\pi]$，在后者上 $\frac{1}{2\sin(t/2)}$ 有界，故

    $$S_n(x)=\frac{1}{\pi}\int_0^{\delta}\big[f(x+t)+f(x-t)\big]D_n(t)\,\mathrm{d}t+\frac{1}{\pi}\int_{\delta}^{\pi}\frac{f(x+t)+f(x-t)}{2\sin(t/2)}\sin\big((n+\frac{1}{2})t\big)\,\mathrm{d}t.$$

    **第三步（远处那项用引理 5.1 归零）**：后一个被积函数是 $[\delta,\pi]$ 上的可积函数乘 $\sin((n+\frac{1}{2})t)$，故第二项当 $n\to\infty$ 时趋于 $0$，收敛性与极限只由第一项决定。

    **结论**：Fourier 级数在一点的收敛是局部性质。$\square$

!!! abstract "定理 5.2（Dirichlet 收敛定理）"
    设 $f$ 是周期 $2\pi$ 的实函数，在 $[-\pi,\pi]$ 上 Riemann 可积，且对每个 $x\in\mathbb{R}$ 单侧极限 $f(x\pm0)$（$f(x+0)$、$f(x-0)$ 分别为右、左极限）与单侧导数 $f'_+(x)=\lim_{t\to0^+}\frac{f(x+t)-f(x+0)}{t}$、$f'_-(x)=\lim_{t\to0^+}\frac{f(x-0)-f(x-t)}{t}$ 均存在且有限。则 $f$ 的 Fourier 级数在 $x$ 处收敛于 $\frac{f(x+0)+f(x-0)}{2}$；特别地，若 $f$ 在 $x$ 连续，则收敛于 $f(x)$。

??? note "证明"
    **要证**：$S_n(x)\to s=\frac{f(x+0)+f(x-0)}{2}$。

    **已知**：定义 5.1；定理 5.1（局部化）；$\frac{1}{\pi}\int_{-\pi}^{\pi}D_n(t)\,\mathrm{d}t=1$ 与 $D_n$ 的偶性；引理 5.1；由单侧导数存在，$f(x\pm t)=f(x\pm0)\pm t f'_\pm(x)+o(t)$（$t\to0^+$）。

    **第一步（把常数写成积分）**：由 $\frac{1}{\pi}\int_0^{\pi}2D_n(t)\,\mathrm{d}t=1$ 得 $s=\frac{1}{\pi}\int_0^{\pi}2sD_n(t)\,\mathrm{d}t$，于是

    $$S_n(x)-s=\frac{1}{\pi}\int_0^{\pi}\varphi_x(t)\sin\big((n+\frac{1}{2})t\big)\,\mathrm{d}t,\qquad \varphi_x(t)=\frac{f(x+t)+f(x-t)-2s}{2\sin(t/2)}.$$

    **第二步（验证 $\varphi_x$ 可积）**：由单侧展开，分子为 $t\big(f'_+(x)-f'_-(x)\big)+o(t)$，而 $2\sin(t/2)\sim t$，故 $t\to0^+$ 时 $\varphi_x(t)$ 有界；$t\mapsto f(x\pm t)$ 由 $f$ 的周期性在 $[0,\pi]$ 上 Riemann 可积，补充定义 $\varphi_x(0)$ 为相应极限后，$\varphi_x$ 在 $[0,\pi]$ 上 Riemann 可积。

    **第三步（用引理 5.1）**：于是 $S_n(x)-s\to0$；当 $f$ 在 $x$ 连续时 $f(x+0)=f(x-0)=f(x)$，故极限为 $f(x)$。

    **结论**：逐点收敛只需要函数在一点处的单侧可微性；一致收敛则需要更强的整体条件。$\square$

用一般核代替 Dirichlet 核的讨论见 [L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)；把收敛定理用于分离变量见 [Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md)。

## 例题

!!! example "例 1.1（连续但不一致连续）"
    设 $f(x)=\sin\frac{1}{x}$（$0<x\le1$）。证明 $f$ 在 $(0,1]$ 上连续但不一致连续。

??? note "解答"
    **目标**：$f$ 在 $(0,1]$ 上连续，但不一致连续。

    **已知**：$x\mapsto1/x$ 与 $\sin$ 在各自定义域上连续；定义 2.1 的否定形式。

    **第一步（连续性）**：$x\mapsto1/x$ 在 $(0,1]$ 上连续，$\sin$ 在 $\mathbb{R}$ 上连续，复合仍连续。

    **第二步（构造靠拢的两列）**：取 $x_k=\dfrac{1}{2k\pi}$、$y_k=\dfrac{1}{2k\pi+\pi/2}$，则 $\lvert x_k-y_k\rvert=\dfrac{\pi/2}{(2k\pi)(2k\pi+\pi/2)}\to0$，而 $\lvert f(y_k)-f(x_k)\rvert=1$。取 $\varepsilon_0=1/2$ 即知 $f$ 不一致连续。

    **结论**：$f$ 连续但不一致连续；定义域 $(0,1]$ 不是紧集，故定理 2.1 的紧性假设不能去掉。$\square$

!!! example "例 1.2（用 Dirichlet 收敛定理算级数）"
    设 $f(x)=x$（$-\pi<x<\pi$）并以 $2\pi$ 为周期。求它的 Fourier 级数，并计算 $\sum_{k=0}^{\infty}\dfrac{(-1)^k}{2k+1}$。

??? note "解答"
    **解**：$f$ 在 $(-\pi,\pi)$ 上为奇函数，故 $a_n=0$。对 $n\ge1$，分部积分得

    $$b_n=\frac{1}{\pi}\int_{-\pi}^{\pi}t\sin nt\,\mathrm{d}t=\frac{2}{\pi}\int_0^{\pi}t\sin nt\,\mathrm{d}t=\frac{2(-1)^{n+1}}{n}.$$

    于是 $f$ 的 Fourier 级数为 $\sum_{n=1}^{\infty}\frac{2(-1)^{n+1}}{n}\sin nx$。由定理 5.2，在连续点 $x=\pi/2$ 处

    $$\frac{\pi}{2}=\sum_{n=1}^{\infty}\frac{2(-1)^{n+1}}{n}\sin\frac{n\pi}{2}.$$

    偶数 $n$ 的项为零；令 $n=2k+1$，则 $\sin\frac{(2k+1)\pi}{2}=(-1)^k$，故右端为 $\sum_{k=0}^{\infty}\frac{2(-1)^k}{2k+1}$，从而 $\sum_{k=0}^{\infty}\frac{(-1)^k}{2k+1}=\frac{\pi}{4}$。在跳跃点 $x=\pi$ 处，定理 5.2 给出的值是 $\frac{f(\pi+0)+f(\pi-0)}{2}=\frac{-\pi+\pi}{2}=0$，与级数各项 $\sin n\pi=0$ 相符。

## 习题

1. 证明 $\sum_{n=1}^{\infty}\dfrac{\sin nx}{n^{2}}$ 在 $\mathbb{R}$ 上一致收敛；若把分母换成 $n$，Weierstrass 判别法为何失效？
2. 说明 Dini 定理（定理 4.2）中「极限函数 $f$ 连续」这一假设不能去掉：在紧集 $[0,1]$ 上给出连续函数列单调递减、逐点收敛于不连续函数因而收敛不一致的例子。

??? note "习题答案"
    **1.** 对一切 $x\in\mathbb{R}$ 与 $n\ge1$ 有 $\lvert\sin nx/n^2\rvert\le1/n^2$，且 $\sum_{n=1}^{\infty}1/n^2$ 收敛，故由定理 3.2，该级数在 $\mathbb{R}$ 上一致且绝对收敛。换成 $\sum\sin nx/n$ 时，$\sup_{x\in\mathbb{R}}\lvert\sin nx/n\rvert=1/n$，故任何可行的控制项都必须满足 $M_n\ge1/n$，而 $\sum1/n$ 发散，选不出收敛的控制级数。

    **2.** $f_n(x)=x^n$ 在 $[0,1]$ 上连续且对每个 $x$ 单调递减，逐点极限为 $f(x)=0$（$0\le x<1$）、$f(1)=1$，不连续；并且 $\sup_{[0,1]}\lvert f_n-f\rvert=1$ 不趋于 $0$，故收敛不一致。这里紧性与单调性都在，失效的恰是极限函数的连续性。

## 相关页面

- [本区索引](index.md)：本区页面分工、阅读顺序与记号约定。
- [函数列与函数项级数](function-series.md)：一致收敛判别、和函数性质与逼近定理的系统展开。
- [R 的拓扑与连续函数](../real-analysis/hunter-topology.md)：开集、紧性与连通性的拓扑版本，对应本页的序列刻画与紧性论证。

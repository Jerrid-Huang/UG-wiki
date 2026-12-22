# 函数列与函数项级数

函数列在每一点收敛，只保证每个单独的数列 $\{f_n(x)\}$ 有极限；要把 $\lim_{n\to\infty}$ 与 $\lim_{x\to x_0}$、积分、求导交换，则需要同一个 $N$ 对一切 $x$ 有效，这就是一致收敛。本页用 Cauchy 准则以及 Weierstrass、Abel、Dirichlet 判别法判定一致收敛，证明和函数的连续、逐项积分与逐项求导，并用一致收敛构造 Weierstrass 多项式逼近、处处连续处处不可微的函数与填满正方形的连续曲线。

!!! tip "前置与后续"
    - 前置：[实数理论](real-numbers.md)中的完备性与 Cauchy 准则，[连续性与收敛性](continuity-convergence.md)中的一致收敛定义与 $\sup$ 范数，[数项级数理论](series-of-numbers.md)中的正项级数判别法，[函数列与度量空间](../real-analysis/lebl-function-sequences.md)中的一致范数。
    - 后续：[幂级数与 Taylor 级数](power-series-functions.md)、[Fourier 分析](fourier-analysis.md)中的和函数性质与级数展开，[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)中的数值逼近与误差估计。

## 1. 逐点收敛与一致收敛

逐点收敛的量词顺序是“对每个 $x$ 存在 $N$”，$N$ 随 $x$ 变化；$x^n$ 在 $(0,1)$ 上每点趋于 $0$，但 $x$ 越接近 $1$，要等的 $N$ 越大，因而没有统一的控制。把 $N$ 提到 $x$ 之前，就得到一致收敛：从某项起整条曲线都落进 $f$ 的 $\varepsilon$-带中。

!!! abstract "定义 1.1（逐点收敛与一致收敛）"
    设 $f_n,f:I\to\mathbb{R}$。若对每个 $x\in I$ 有 $f_n(x)\to f(x)$，称 $f_n$ 在 $I$ 上**逐点收敛**于 $f$；若对任意 $\varepsilon>0$ 存在正整数 $N=N(\varepsilon)$，使 $n>N$ 时对一切 $x\in I$ 都有 $|f_n(x)-f(x)|<\varepsilon$，则称 $f_n$ 在 $I$ 上**一致收敛**于 $f$，记作 $f_n\rightrightarrows f$。当部分和 $S_n=\sum_{k=1}^n u_k$ 一致收敛时，也称函数项级数 $\sum u_n(x)$ 在 $I$ 上一致收敛。

!!! abstract "定理 1.1（一致收敛的 Cauchy 准则）"
    函数列 $f_n$ 在 $I$ 上一致收敛的充要条件是：对任意 $\varepsilon>0$ 存在 $N$，使 $m>n>N$ 时对一切 $x\in I$ 有 $|f_m(x)-f_n(x)|<\varepsilon$。

??? note "证明"
    **要证**：一致收敛等价于上述一致 Cauchy 条件。

    **已知**：定义 1.1；$\mathbb{R}$ 的完备性（实 Cauchy 列收敛）。

    **第一步（必要性）**：若 $f_n\rightrightarrows f$，取 $N$ 使 $n>N$ 时 $|f_n(x)-f(x)|<\varepsilon/2$ 对一切 $x$ 成立，则 $m,n>N$ 时三角不等式给出 $|f_m(x)-f_n(x)|<\varepsilon$。

    **第二步（充分性）**：若条件成立，则对每个 $x\in I$，$\{f_n(x)\}$ 是实 Cauchy 列，故收敛；定义 $f(x)=\lim_{n\to\infty}f_n(x)$。

    **第三步**：固定 $n>N$ 与 $x\in I$，对任意 $p>n$ 有 $|f_p(x)-f_n(x)|<\varepsilon$；令 $p\to\infty$ 得 $|f(x)-f_n(x)|\le\varepsilon$，其中 $N$ 与 $x$ 无关。

    **结论**：$f_n$ 在 $I$ 上一致收敛于 $f$；准则只用到差 $f_m-f_n$，故不需要先知道极限。$\square$

取 $m=n+1$ 知通项必须一致趋于零，但这只是必要条件：$\sum 1/(n+x)$ 的通项在 $[0,+\infty)$ 上一致趋于零而级数逐点发散；另一方面 $\{x^n\}$ 在 $(0,1)$ 上逐点收敛于 $0$，却因 $\sup_{(0,1)}x^n=1$ 而不一致收敛。

## 2. 一致收敛的判别法

直接计算 $\sup_x|f_n(x)-f(x)|$ 需要先知道极限。下面三条判别法只考察级数的项：Weierstrass 判别法用收敛的优级数逐项控制，Abel 与 Dirichlet 判别法则把“部分和有界”与“单调因子趋于零”分开，其共同工具是分部求和。

!!! abstract "引理 2.1（Abel 引理）"
    设 $\{b_n\}$ 单调，$A_k=\sum_{j=n+1}^k a_j$（$n<k\le m$）。则

    $$\left|\sum_{k=n+1}^{m}a_kb_k\right|\le\bigl(|b_{n+1}|+2|b_m|\bigr)\max_{n<k\le m}|A_k|.$$

这个估计由分部求和 $\sum a_kb_k=A_mb_m+\sum_{k=n+1}^{m-1}A_k(b_k-b_{k+1})$ 与 $b_k$ 的单调性立即得到。

!!! abstract "定理 2.1（Weierstrass 判别法）"
    若存在收敛的正项级数 $\sum a_n$ 使 $|u_n(x)|\le a_n$ 对一切 $x\in I$ 与 $n$ 成立，则 $\sum u_n(x)$ 在 $I$ 上一致且绝对收敛；$\sum a_n$ 称为一个优级数。

由定理 1.1，$\bigl|\sum_{k=n+1}^m u_k(x)\bigr|\le\sum_{k=n+1}^m a_k$ 的右端一致地小于 $\varepsilon$，故结论成立；同一估计用于 $\sum|u_k(x)|$ 给出绝对收敛。

!!! abstract "定理 2.2（Dirichlet 判别法）"
    设 $\{b_n(x)\}$ 对每个固定的 $x\in I$ 关于 $n$ 单调，且 $b_n(x)\rightrightarrows0$ 于 $I$；又设 $\sum a_n(x)$ 的部分和在 $I$ 上一致有界，即 $\bigl|\sum_{k=1}^n a_k(x)\bigr|\le M$。则 $\sum a_n(x)b_n(x)$ 在 $I$ 上一致收敛。

??? note "证明"
    **要证**：乘积级数的部分和在 $I$ 上一致 Cauchy。

    **已知**：引理 2.1；$\bigl|\sum_{k=1}^n a_k(x)\bigr|\le M$；$b_n(x)\rightrightarrows0$。

    **第一步（控制尾和）**：对 $m>n$ 有 $\bigl|\sum_{k=n+1}^m a_k(x)\bigr|\le2M$，它是两个部分和之差。

    **第二步（用 Abel 引理）**：由引理 2.1，$\bigl|\sum_{k=n+1}^m a_k(x)b_k(x)\bigr|\le2M\bigl(|b_{n+1}(x)|+2|b_m(x)|\bigr)$。

    **第三步（一致趋于零收尾）**：任给 $\varepsilon>0$，取 $N$ 使 $n>N$ 时 $|b_n(x)|<\varepsilon/(8M)$ 对一切 $x$ 成立；则上式右端小于 $\varepsilon$，且与 $x,m$ 无关。

    **结论**：由定理 1.1 得 $\sum a_n(x)b_n(x)$ 在 $I$ 上一致收敛。$\square$

!!! abstract "定理 2.3（Abel 判别法）"
    设 $\{b_n(x)\}$ 对每个 $x$ 单调且在 $I$ 上一致有界：$|b_n(x)|\le M$；又设 $\sum a_n(x)$ 在 $I$ 上一致收敛。则 $\sum a_n(x)b_n(x)$ 在 $I$ 上一致收敛。

由引理 2.1 与定理 2.2 的尾和估计（把 $2M$ 换成 $\varepsilon/(3M)$）同样可得结论。

Weierstrass 判别法要求绝对一致收敛，条件很强：$\sum\sin nx/n$ 在 $[\delta,2\pi-\delta]$ 上由 Dirichlet 判别法一致收敛，但在 $x=\pi/2$ 处 $\sum|\sin(n\pi/2)|/n$ 发散，故不一致绝对收敛；反过来 $\sum(-1)^nx^n(1-x)$ 在 $[0,1]$ 上绝对且一致收敛，而 $\sum x^n(1-x)$ 不一致收敛。绝对收敛与一致收敛是两个独立的要求。

## 3. 和函数的分析性质

一致收敛的用处主要是交换极限次序：$\lim_{n\to\infty}$ 与 $\lim_{x\to x_0}$、积分、求导。前两者在 $f_n$ 连续或可积时只需一致收敛，而求导还要求导数本身一致收敛，否则极限函数的导数可以完全变形。

!!! abstract "定理 3.1（连续性）"
    设 $f_n$ 在 $I$ 上连续且 $f_n\rightrightarrows f$，则 $f$ 在 $I$ 上连续；因此若 $\sum u_n$ 在 $I$ 上一致收敛且每项连续，则和函数 $S=\sum u_n$ 连续。

!!! abstract "定理 3.2（逐项积分）"
    设 $f_n$ 在 $[a,b]$ 上可积且 $f_n\rightrightarrows f$，则 $f$ 在 $[a,b]$ 上可积，且 $\lim_{n\to\infty}\int_a^b f_n=\int_a^b f$。因此若 $\sum u_n$ 在 $[a,b]$ 上一致收敛且每项可积，则 $\int_a^b\sum u_n=\sum\int_a^b u_n$。

这两个定理的证明都是标准估计：连续性用三段分解 $|f(x)-f(x_0)|\le|f(x)-f_n(x)|+|f_n(x)-f_n(x_0)|+|f_n(x_0)-f(x_0)|$；积分用 $\bigl|\int_a^b f_n-\int_a^b f\bigr|\le(b-a)\|f_n-f\|_\infty$，而 $f$ 的可积性由 Darboux 判别法得到。

!!! abstract "定理 3.3（逐项求导）"
    设 $f_n$ 在 $[a,b]$ 上连续可导，$\{f_n'\}$ 在 $[a,b]$ 上一致收敛于 $g$，且至少有一点 $x_0\in[a,b]$ 处 $\{f_n(x_0)\}$ 收敛。则 $f_n$ 在 $[a,b]$ 上一致收敛于连续可导函数 $f$，且 $f'=g$。对级数：若每项连续可导、$\sum u_n'$ 在 $[a,b]$ 上一致收敛、且 $\sum u_n(x_0)$ 在一点收敛，则 $\sum u_n$ 一致收敛且 $(\sum u_n)'=\sum u_n'$。

??? note "证明"
    **要证**：$\{f_n\}$ 一致 Cauchy，且极限函数的导数为 $g$。

    **已知**：$f_n$ 连续可导；$f_n'\rightrightarrows g$；$f_n(x_0)$ 收敛；定理 1.1 与定理 3.2；Newton–Leibniz 公式。

    **第一步（两个 Cauchy 估计）**：任给 $\varepsilon>0$，取 $N$ 使 $m,n>N$ 时 $|f_m(x_0)-f_n(x_0)|<\varepsilon/2$，且 $|f_m'(t)-f_n'(t)|<\varepsilon/(2(b-a))$ 对一切 $t$ 成立。

    **第二步（积分表示）**：对 $x\in[a,b]$，

    $$f_m(x)-f_n(x)=\bigl(f_m(x_0)-f_n(x_0)\bigr)+\int_{x_0}^{x}\bigl(f_m'(t)-f_n'(t)\bigr)\,dt,$$

    故 $|f_m(x)-f_n(x)|<\varepsilon/2+\varepsilon|x-x_0|/(2(b-a))<\varepsilon$，于是 $f_n$ 一致收敛于某个 $f$。

    **第三步（取极限）**：在 $f_n(x)=f_n(x_0)+\int_{x_0}^x f_n'(t)\,dt$ 中令 $n\to\infty$，由定理 3.2 交换积分与极限得 $f(x)=f(x_0)+\int_{x_0}^x g(t)\,dt$，由微积分基本定理 $f'=g$。

    **结论**：$f$ 连续可导且 $f'=g$；对级数取部分和即得逐项求导公式。$\square$

一致收敛本身不保证可导性：$f_n(x)=\sin(nx)/\sqrt n$ 在 $\mathbb{R}$ 上一致趋于 $0$，但 $f_n'(x)=\sqrt n\cos nx$ 不收敛；$\sum\sin nx/n=(\pi-x)/2$ 在 $0<x<2\pi$ 上逐点成立且每项连续，和函数却在 $2\pi$ 的整数倍处间断，这也说明没有一致收敛时连续性会丢失。

## 4. 多项式一致逼近

幂级数展开要求函数任意阶可导，条件很窄；Weierstrass 逼近定理只要求连续。它断言紧区间上的连续函数都能被多项式在一致范数下逼近，并且连续性是充要条件。下面用 Bernstein 多项式给出构造性证明。

!!! abstract "定义 4.1（Bernstein 基与 Bernstein 多项式）"
    对 $n\ge1$ 与 $i=0,1,\dots,n$，令 $B_i^n(x)=\binom ni x^i(1-x)^{n-i}$；对 $f:[0,1]\to\mathbb{R}$，称 $B_n(f;x)=\sum_{i=0}^n f(i/n)B_i^n(x)$ 为 $f$ 的 $n$ 次 Bernstein 多项式。

由二项式定理与求导直接计算得 $B_i^n(x)\ge0$、$\sum_{i=0}^nB_i^n(x)=1$、$\sum_{i=0}^n(i/n)B_i^n(x)=x$、$\sum_{i=0}^n(i/n)^2B_i^n(x)=(1-1/n)x^2+x/n$；由此得到下面的方差估计。

!!! abstract "引理 4.1（Bernstein 方差恒等式）"
    对 $x\in[0,1]$ 有

    $$\sum_{i=0}^n(i-nx)^2B_i^n(x)=nx(1-x)\le\frac n4.$$

!!! abstract "定理 4.1（Bernstein 多项式的逼近）"
    设 $f$ 在 $[0,1]$ 上连续，则 $B_n(f;\cdot)$ 在 $[0,1]$ 上一致收敛于 $f$。

??? note "证明"
    **要证**：$\|B_n(f)-f\|_\infty\to0$。

    **已知**：$f$ 在 $[0,1]$ 上一致连续且有界，$|f|\le M$；定义 4.1；引理 4.1。

    **第一步（拆分）**：$B_n(f;x)-f(x)=\sum_{i=0}^n\bigl(f(i/n)-f(x)\bigr)B_i^n(x)$。任给 $\varepsilon>0$，取 $\delta>0$ 使 $|u-v|<\delta$ 时 $|f(u)-f(v)|<\varepsilon/2$，并按 $|i/n-x|<\delta$ 与 $\ge\delta$ 把和拆成 $S_1,S_2$。

    **第二步（近处）**：由 $\sum B_i^n=1$ 得 $|S_1|<\varepsilon/2$。

    **第三步（远处）**：在远处 $|f(i/n)-f(x)|\le2M\le2M(i-nx)^2/(n^2\delta^2)$，故由引理 4.1

    $$|S_2|\le\frac{2M}{n^2\delta^2}\sum_{i=0}^n(i-nx)^2B_i^n(x)\le\frac{2M}{n^2\delta^2}\cdot\frac n4=\frac{M}{2n\delta^2}.$$

    **结论**：取 $n>M/(\varepsilon\delta^2)$，则 $|S_2|<\varepsilon/2$，从而 $|B_n(f;x)-f(x)|<\varepsilon$ 对一切 $x$ 成立；一致收敛得证。$\square$

!!! abstract "定理 4.2（Weierstrass 逼近定理）"
    设 $f$ 在闭区间 $[a,b]$ 上连续，则对任意 $\varepsilon>0$ 存在多项式 $P$ 使 $\sup_{[a,b]}|f-P|<\varepsilon$；等价地，存在多项式序列在 $[a,b]$ 上一致收敛于 $f$。

作仿射变换 $x=a+t(b-a)$，把定理 4.1 给出的多项式 $Q_n(t)$ 换回 $P_n(x)=Q_n\bigl((x-a)/(b-a)\bigr)$，即得定理 4.2。必要性是显然的：若多项式序列一致收敛于 $f$，由定理 3.1，$f$ 必连续。定理在无穷区间失效：$1/x$ 在 $[1,+\infty)$ 上连续且有界，但任一多项式在 $[1,+\infty)$ 上无界。逼近速度方面，$B_n(x^2;x)-x^2=x(1-x)/n\le1/(4n)$，效率不高；Bernstein 多项式的价值更多在于保非负、保单调、保凸等保形性质。

## 5. 处处连续处处不可微

一致收敛保持连续，却不保证极限函数可导；更强的反例是处处连续但处处不可微的函数。下面用 van der Waerden 的折线叠加构造：每次把等腰直角三角形的斜边四等分并在每一份上再作小三角形，振幅缩小为 $1/4$，斜率始终保持 $\pm1$。

在 $[-1/2,1/2]$ 上以横轴为斜边向上作等腰直角三角形，其两条直角边确定一个连续函数，再以 $1$ 为周期延拓，记为 $u_0$；对 $n\ge1$，把 $u_{n-1}$ 的每个等腰直角三角形的斜边四等分，在每一份上向上作等腰直角三角形，所得连续折线记为 $u_n$。

!!! abstract "引理 5.1（折线函数 $u_n$ 的性质）"
    对 $n\ge0$，$u_n$ 满足：(a) 连续且以 $4^{-n}$ 为周期；(b) $0\le u_n(x)\le\frac12 4^{-n}$；(c) 当 $n\ge1$ 时，线性区间长度为 $\frac12 4^{-n}$，且每个线性区间含于 $u_{n-1}$ 的某个线性区间；(d) 在线性区间上是斜率为 $\pm1$ 的一次函数。

由引理 5.1(b) 与 Weierstrass 判别法，$\sum_{n\ge0}u_n(x)$ 在整个实轴上一致收敛；记其和函数为

$$f(x)=\sum_{n=0}^{\infty}u_n(x),$$

则 $f$ 在 $\mathbb{R}$ 上连续。

!!! abstract "定理 5.1（处处不可微）"
    上述函数 $f$ 在每一点 $x\in\mathbb{R}$ 都不可微。

??? note "证明"
    **要证**：存在 $x_n\to x$ 使差商 $\bigl(f(x_n)-f(x)\bigr)/(x_n-x)$ 不收敛。

    **已知**：引理 5.1；$f$ 的定义。

    **第一步（选点）**：固定 $x$，在 $u_n$ 的线性区间内取 $x_n$，使 $x_n$ 与 $x$ 同属该区间且 $|x_n-x|=\frac12\bigl(\frac12 4^{-n}\bigr)=4^{-n-1}$。

    **第二步（前 $n$ 项差商）**：由引理 5.1(c) 反复使用，$x_n$ 与 $x$ 同时位于 $u_k$ 的某个线性区间内（$0\le k\le n$），故由 (d) 得 $\bigl(u_k(x_n)-u_k(x)\bigr)/(x_n-x)=\pm1$。

    **第三步（其余项）**：$4^{-n-1}$ 是 $u_k$ 的周期（$k\ge n+1$），故 $u_k(x_n)=u_k(x)$，这些项对差商没有贡献；于是

    $$\frac{f(x_n)-f(x)}{x_n-x}=\sum_{k=0}^n\pm1.$$

    **第四步（奇偶性）**：上式是 $n+1$ 个 $\pm1$ 之和，$n$ 为奇数时为偶数，$n$ 为偶数时为奇数，因而随 $n$ 交替出现偶数值与奇数值。

    **结论**：若差商收敛到有限数，则充分大的 $n$ 对应的值应落在同一个长度为 $1/2$ 的区间内，不可能同时有偶整数与奇整数；故 $f$ 在 $x$ 处不可导，而 $x$ 任意。$\square$

注意 $f$ 是一致收敛的连续函数项级数的和，而每一项 $u_n$ 是分段线性函数；这说明一致极限可以把“可导”破坏得如此彻底。$f$ 的图像具有自相似结构，是分形几何的典型例子。

## 6. 填满正方形的连续曲线

连续曲线可以没有自交限制，因而可以把整个正方形走遍。Peano 在 1890 年构造了这样的曲线；下面用 Schoenberg 的三进制编码给出一个显式版本，其连续性同样来自一致收敛。

!!! abstract "定义 6.1（三进制折叠函数与 Peano 曲线）"
    在 $[0,1]$ 上令 $\varphi(t)=0$（$0\le t<1/3$）、$\varphi(t)=3t-1$（$1/3\le t<2/3$）、$\varphi(t)=1$（$2/3\le t\le1$），再延拓为周期 $2$ 的偶函数。记 $I=[0,1]$，曲线 $t\mapsto(x(t),y(t))$ 由

    $$x(t)=\sum_{n=1}^{\infty}\frac{\varphi(3^{2n-2}t)}{2^n},\qquad y(t)=\sum_{n=1}^{\infty}\frac{\varphi(3^{2n-1}t)}{2^n}\quad(t\in I)$$

    定义，称为 Schoenberg 的 Peano 曲线。

由于 $0\le\varphi\le1$，两个级数都有优级数 $\sum2^{-n}$，由 Weierstrass 判别法在 $I$ 上一致收敛，故 $x,y$ 都连续，即 $t\mapsto(x(t),y(t))$ 是一条连续曲线。

!!! abstract "定理 6.1（填满正方形）"
    对任意 $(a,b)\in I\times I$，存在 $t_0\in I$ 使 $x(t_0)=a$ 且 $y(t_0)=b$；因此曲线 $t\mapsto(x(t),y(t))$ 填满正方形 $I\times I$。

??? note "证明"
    **要证**：对给定的 $a,b$ 构造 $t_0$，并验证两个坐标。

    **已知**：定义 6.1；$0\le\varphi\le1$；每个 $a,b\in[0,1]$ 有二进制展开 $a=\sum a_n/2^n$、$b=\sum b_n/2^n$，$a_n,b_n\in\{0,1\}$。

    **第一步（交错编码）**：令 $\eta_{2n-1}=a_n$、$\eta_{2n}=b_n$，再令 $t_0=\sum_{n=1}^\infty 2\eta_n/3^n$；则 $0\le t_0\le2\sum3^{-n}=1$，故 $t_0\in I$。

    **第二步（折线函数读出编码）**：先设 $k=0$。若 $\eta_1=0$，则 $t_0\le\sum_{n\ge2}2/3^n=1/3$，故 $\varphi(t_0)=0$；若 $\eta_1=1$，则 $t_0\ge2/3$，故 $\varphi(t_0)=1$。因此 $\varphi(t_0)=\eta_1$。

    **第三步（$k\ge1$）**：计算 $3^kt_0=2\sum_{n=1}^k3^{k-n}\eta_n+\frac23\eta_{k+1}+\alpha_k$，其中 $0\le\alpha_k=2\sum_{n\ge k+2}\eta_n/3^{n-k}\le1/3$。第一项是 $2$ 的整数倍，由 $\varphi$ 的 $2$-周期性得 $\varphi(3^kt_0)=\varphi(\frac23\eta_{k+1}+\alpha_k)$；$\eta_{k+1}=0$ 时自变量在 $[0,1/3]$ 内，值为 $0$，$\eta_{k+1}=1$ 时自变量在 $[2/3,1]$ 内，值为 $1$。故 $\varphi(3^kt_0)=\eta_{k+1}$ 对一切 $k\ge0$ 成立。

    **第四步（读出两个坐标）**：取 $k=2n-2$ 与 $k=2n-1$，得 $x(t_0)=\sum_{n\ge1}\eta_{2n-1}/2^n=\sum a_n/2^n=a$，$y(t_0)=\sum_{n\ge1}\eta_{2n}/2^n=\sum b_n/2^n=b$。

    **结论**：曲线经过正方形内任一点，故填满 $I\times I$。$\square$

二进制展开在有限小数处不唯一，但上面的论证对任一种展开都成立，因此不影响结论。把 $t$ 的三进制位交错改为三组，用同样的方法可构造填满立方体 $I^3$ 的空间连续曲线。

## 例题

!!! example "例 1.1（上确界判一致收敛）"
    讨论 $f_n(x)=\dfrac{nx}{1+n^2x^2}$ 在 $(0,+\infty)$ 与 $[\delta,+\infty)$（$\delta>0$）上的一致收敛性。

??? note "解答"
    **第一步**：对每个 $x>0$，$f_n(x)\to0$，故逐点极限为 $f(x)=0$。

    **第二步**：在 $[\delta,+\infty)$ 上，$|f_n(x)|\le\dfrac{nx}{n^2x^2}=\dfrac{1}{nx}\le\dfrac{1}{n\delta}\to0$，故一致收敛。

    **第三步**：在 $(0,+\infty)$ 上，取 $x=1/n$ 得 $f_n(1/n)=1/2$，故 $\sup_{(0,+\infty)}|f_n-f|\ge1/2$，不一致收敛。$\square$

!!! example "例 2.1（Dirichlet 判别法）"
    证明 $\sum_{n\ge1}\dfrac{\cos nx}{n}$ 与 $\sum_{n\ge1}\dfrac{\sin nx}{n}$ 在 $[\delta,2\pi-\delta]$（$0<\delta<\pi$）上一致收敛。

??? note "解答"
    **第一步**：令 $a_n(x)=\cos nx$、$b_n(x)=1/n$。由积化和差，$\bigl|\sum_{k=1}^n\cos kx\bigr|\le1/\bigl|\sin(x/2)\bigr|$，而在 $[\delta,2\pi-\delta]$ 上 $\sin(x/2)\ge\sin(\delta/2)$，故部分和一致有界。

    **第二步**：$b_n=1/n$ 关于 $n$ 单调递减且一致趋于 $0$，由定理 2.2 得 $\sum\cos nx/n$ 一致收敛。

    **第三步**：对 $\sin nx$ 的部分和同样有 $\bigl|\sum_{k=1}^n\sin kx\bigr|\le1/\bigl|\sin(x/2)\bigr|$，重复第二步即得第二个级数也一致收敛。$\square$

!!! example "例 4.1（Bernstein 多项式逼近 $x^2$）"
    求 $f(x)=x^2$ 的 $n$ 次 Bernstein 多项式，并估计 $\sup_{[0,1]}|B_n(f;x)-x^2|$。

??? note "解答"
    **第一步**：由定义，$B_n(x^2;x)=\sum_{i=0}^n\dfrac{i^2}{n^2}B_i^n(x)$。

    **第二步**：用定义 4.1 后的矩公式 $\sum(i/n)^2B_i^n(x)=(1-1/n)x^2+x/n$，得 $B_n(x^2;x)=x^2+\dfrac{x(1-x)}{n}$。

    **第三步**：$x(1-x)\le1/4$，故 $\sup_{[0,1]}|B_n(x^2;x)-x^2|\le1/(4n)\to0$；这也显示 Bernstein 逼近的阶只有 $O(1/n)$。$\square$

## 习题

1. 讨论 $f_n(x)=\dfrac{1}{1+nx}$ 在 $(0,+\infty)$ 与 $[\lambda,+\infty)$（$\lambda>0$）上的一致收敛性。
2. 证明 $\sum_{n=0}^{\infty}(-1)^nx^n(1-x)$ 在 $[0,1]$ 上绝对且一致收敛，而 $\sum_{n=0}^{\infty}x^n(1-x)$ 在 $[0,1]$ 上不一致收敛。
3. 证明 $f(x)=\sum_{n=1}^{\infty}\dfrac{\cos nx}{n^4}$ 在 $\mathbb{R}$ 上有二阶连续导数，并求 $f''(x)$。

??? note "习题答案"
    **1.** 对 $x>0$，$f_n(x)\to0$。在 $[\lambda,+\infty)$ 上 $0<f_n(x)\le1/(n\lambda)\to0$，故一致收敛；在 $(0,+\infty)$ 上 $f_n(1/n)=1/2$，故不一致收敛。

    **2.** 绝对性：对每个 $x\in[0,1]$，$\sum|x^n(1-x)|\le1$。一致性：记 $b_n=x^n(1-x)$，则 $b_n\ge0$，且 $\sup_{[0,1]}b_n\le1/(n+1)\to0$，交错级数的余项不超过 $b_{n+1}$，故原级数一致收敛。$\sum x^n(1-x)$ 的和函数在 $x=1$ 为 $0$、在 $0\le x<1$ 为 $1$，不连续，由定理 3.1 它不可能一致收敛。

    **3.** 在 $x=0$ 处 $\sum1/n^4$ 收敛。由 Weierstrass 判别法，$\sum1/n^3$ 与 $\sum1/n^2$ 都收敛，故 $-\sum\sin nx/n^3$ 与 $-\sum\cos nx/n^2$ 都在 $\mathbb{R}$ 上一致收敛。由定理 3.3 逐项求导两次，$f'(x)=-\sum\sin nx/n^3$，$f''(x)=-\sum\cos nx/n^2$，且 $f''$ 连续。

## 相关页面

- [实数理论](real-numbers.md)：Cauchy 准则、完备性与确界原理，是一致收敛判据的基础。
- [连续性与收敛性](continuity-convergence.md)：Dini 定理、Arzelà–Ascoli 定理以及 Fourier 级数的收敛性。
- [无穷级数与傅里叶展开](../calculus/series.md)：数项级数的比较、绝对与条件收敛判别法。
- [函数列与度量空间](../real-analysis/lebl-function-sequences.md)：一致范数与一般度量空间中的一致收敛。
- [函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)：多项式逼近的数值算法与误差估计。
- [幂级数与 Taylor 级数](power-series-functions.md) 与 [Bernstein 多项式与 Bézier 曲线](../calculus/bernstein-bezier.md)：一致逼近与幂级数展开的两条后续路线。

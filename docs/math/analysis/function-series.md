# 函数列与函数项级数

逐点收敛只约束每一点各自的数列；要把极限与连续、积分、求导交换，需要同一个 $N$ 对区间内一切 $x$ 有效，这就是一致收敛。本页先建立一致收敛与 Cauchy 准则，再给出 Weierstrass、Abel、Dirichlet 判别法及和函数的分析性质，最后用一致收敛构造 Weierstrass 多项式逼近、处处连续处处不可微的函数与填满正方形的 Peano 曲线。

!!! tip "前置与后续"
    前置：$\mathbb{R}$ 的完备性与 Cauchy 收敛准则（[实数理论](real-numbers.md)），一致收敛的定义与 $\sup$ 范数（[连续性与收敛性](continuity-convergence.md)），正项级数的比较判别法（[数项级数理论](series-of-numbers.md)）。后续：和函数的分析性质用于[幂级数与 Taylor 级数](power-series-functions.md)与 [Fourier 分析](fourier-analysis.md)，一致逼近用于[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 一致收敛与 Cauchy 准则

逐点收敛的 $N$ 依赖 $x$，无法控制整个区间上的尾项。把 $N$ 提到 $x$ 之前，要求从某项起整条曲线同时落进 $f$ 的 $\varepsilon$-带，就得到一致收敛。

!!! abstract "定义 1.1（逐点收敛与一致收敛）"
    设 $f_n,f:I\to\mathbb{R}$。若对每个 $x\in I$ 有 $f_n(x)\to f(x)$，称 $f_n$ 在 $I$ 上**逐点收敛**于 $f$；若对任意 $\varepsilon>0$ 存在正整数 $N=N(\varepsilon)$，使 $n>N$ 时对一切 $x\in I$ 有

    $$|f_n(x)-f(x)|<\varepsilon,$$

    则称 $f_n$ 在 $I$ 上**一致收敛**于 $f$，记作 $f_n\rightrightarrows f$。当部分和 $S_n(x)=\sum_{k=1}^n u_k(x)$ 一致收敛时，称函数项级数 $\sum u_n(x)$ 在 $I$ 上一致收敛。

记 $\|g\|_\infty=\sup_{x\in I}|g(x)|$。一致收敛的 $N$ 只依赖 $\varepsilon$；例如 $x^n$ 在 $(0,1)$ 上逐点趋于 $0$，但 $\sup_{(0,1)}x^n=1$，故不一致收敛。判定不一致收敛，只需找一列 $x_n$ 使 $|f_n(x_n)-f(x_n)|$ 不趋于 $0$。

!!! abstract "定理 1.1（一致收敛的 Cauchy 准则）"
    设 $f_n:I\to\mathbb{R}$。则 $f_n$ 在 $I$ 上一致收敛的充要条件是：对任意 $\varepsilon>0$ 存在正整数 $N$，使 $m>n>N$ 时对一切 $x\in I$ 有 $|f_m(x)-f_n(x)|<\varepsilon$。

??? note "证明"
    **要证**：一致收敛等价于上述一致 Cauchy 条件。

    **已知**：定义 1.1；$\mathbb{R}$ 的完备性（实 Cauchy 列收敛）。

    **第一步（必要性）**：若 $f_n\rightrightarrows f$，取 $N$ 使 $n>N$ 时 $|f_n(x)-f(x)|<\varepsilon/2$ 对一切 $x\in I$ 成立，则 $m,n>N$ 时由三角不等式得 $|f_m(x)-f_n(x)|<\varepsilon$。

    **第二步（充分性）**：若条件成立，则对每个 $x\in I$，$\{f_n(x)\}$ 是实 Cauchy 列，由完备性收敛；定义 $f(x)=\lim_{n\to\infty}f_n(x)$。

    **第三步（$N$ 与 $x$ 无关）**：固定 $n>N$ 与 $x\in I$，对任意 $p>n$ 有 $|f_p(x)-f_n(x)|<\varepsilon$；令 $p\to\infty$ 得 $|f(x)-f_n(x)|\le\varepsilon$。

    **结论**：$f_n$ 在 $I$ 上一致收敛于 $f$；准则只用到差 $f_m-f_n$，无需先知道极限。$\square$

取 $m=n+1$ 知通项必须一致趋于零，但这不是充分条件：$\sum 1/(n+x)$ 的通项在 $[0,+\infty)$ 上一致趋于零，级数却逐点发散。

## 2. 一致收敛的判别法

直接计算 $\|f_n-f\|_\infty$ 需要先知道极限。判别法只考察级数的项，用优级数或分部求和把尾和压到与 $x$ 无关。

!!! abstract "引理 2.1（Abel 分部求和）"
    设 $b_n$ 单调，$A_k=\sum_{j=n+1}^k a_j$（$n<k\le m$），则

    $$\left|\sum_{k=n+1}^{m}a_kb_k\right|\le\bigl(|b_{n+1}|+2|b_m|\bigr)\max_{n<k\le m}|A_k|.$$

??? note "证明"
    **要证**：上式。

    **已知**：$A_k$ 的定义与 $b_n$ 的单调性。

    **第一步**：写 $a_k=A_k-A_{k-1}$（$A_n=0$），分部求和得

    $$\sum_{k=n+1}^{m}a_kb_k=A_mb_m+\sum_{k=n+1}^{m-1}A_k(b_k-b_{k+1}).$$

    **第二步**：由单调性，$\sum_{k=n+1}^{m-1}|b_k-b_{k+1}|=|b_{n+1}-b_m|\le|b_{n+1}|+|b_m|$；取绝对值即得上式。

    **结论**：上述估计成立。$\square$

!!! abstract "定理 2.1（Weierstrass 判别法）"
    设 $u_n:I\to\mathbb{R}$。若存在收敛的正项级数 $\sum a_n$ 使 $|u_n(x)|\le a_n$ 对一切 $x\in I$ 与 $n$ 成立，则 $\sum u_n(x)$ 在 $I$ 上一致且绝对收敛；$\sum a_n$ 称为一个优级数。

??? note "证明"
    **要证**：$\sum u_n$ 的部分和满足定理 1.1 的一致 Cauchy 条件，且逐点绝对收敛。

    **已知**：定理 1.1；$\sum a_n$ 收敛；正项级数的比较判别法。

    **第一步（尾和估计）**：对 $m>n$ 有 $|S_m(x)-S_n(x)|\le\sum_{k=n+1}^m|u_k(x)|\le\sum_{k=n+1}^m a_k$，右端与 $x$ 无关并可任意小。

    **第二步（绝对收敛）**：同理由比较判别法得 $\sum|u_n(x)|\le\sum a_n$ 逐点收敛。

    **结论**：由定理 1.1，$\sum u_n$ 在 $I$ 上一致且绝对收敛。$\square$

!!! abstract "定理 2.2（Abel 判别法）"
    设 $a_n,b_n:I\to\mathbb{R}$，$\{b_n(x)\}$ 对每个 $x\in I$ 关于 $n$ 单调，且 $|b_n(x)|\le M$ 对一切 $x,n$ 成立；又设 $\sum a_n(x)$ 在 $I$ 上一致收敛。则 $\sum a_n(x)b_n(x)$ 在 $I$ 上一致收敛。

??? note "证明"
    **要证**：$\sum a_nb_n$ 的部分和一致 Cauchy。

    **已知**：引理 2.1；$\sum a_n$ 一致收敛；$|b_n(x)|\le M$；定理 1.1。

    **第一步（一致尾和）**：令 $A_k(x)=\sum_{j=n+1}^k a_j(x)$。任给 $\varepsilon>0$，取 $N$ 使 $n>N$ 时 $|A_k(x)|<\varepsilon/(3M)$ 对一切 $k>n$ 与 $x\in I$ 成立。

    **第二步（用引理 2.1）**：$\bigl|\sum_{k=n+1}^m a_k(x)b_k(x)\bigr|\le3M\max|A_k(x)|<\varepsilon$，右端与 $x,m$ 无关。

    **结论**：由定理 1.1，$\sum a_nb_n$ 在 $I$ 上一致收敛。$\square$

!!! abstract "定理 2.3（Dirichlet 判别法）"
    设 $a_n,b_n:I\to\mathbb{R}$，$\{b_n(x)\}$ 对每个固定的 $x\in I$ 关于 $n$ 单调，且 $b_n(x)\rightrightarrows0$ 于 $I$；又设部分和 $A_n(x)=\sum_{k=1}^n a_k(x)$ 在 $I$ 上一致有界：$|A_n(x)|\le M$。则 $\sum a_n(x)b_n(x)$ 在 $I$ 上一致收敛。

??? note "证明"
    **要证**：乘积级数的部分和一致 Cauchy。

    **已知**：引理 2.1；$|A_n(x)|\le M$；$b_n$ 单调；$b_n\rightrightarrows0$；定理 1.1。

    **第一步（控制尾和）**：令 $C_k(x)=\sum_{j=n+1}^k a_j(x)=A_k(x)-A_n(x)$，则 $|C_k(x)|\le2M$。

    **第二步（用引理 2.1）**：由引理 2.1，$\bigl|\sum_{k=n+1}^m a_k(x)b_k(x)\bigr|\le2M\bigl(|b_{n+1}(x)|+2|b_m(x)|\bigr)$。

    **第三步（一致趋于零收尾）**：任给 $\varepsilon>0$，取 $N$ 使 $n>N$ 时 $|b_n(x)|<\varepsilon/(8M)$ 对一切 $x\in I$ 成立；则上式右端小于 $3\varepsilon/4<\varepsilon$，且与 $x,m$ 无关。

    **结论**：由定理 1.1，$\sum a_nb_n$ 在 $I$ 上一致收敛。$\square$

Weierstrass 判别法要求存在收敛的优级数，条件较强：由定理 2.3，$\sum\sin nx/n$ 在 $[\delta,2\pi-\delta]$ 上一致收敛，但 $\sum|\sin nx|/n$ 在 $x=\pi/2$ 发散，故一致收敛不蕴涵绝对收敛。

## 3. 和函数的分析性质

一致收敛的用处是交换极限次序：$\lim_{n\to\infty}$ 与 $\lim_{x\to x_0}$、积分、求导。前两者只需一致收敛，求导还要求导数一致收敛。

!!! abstract "定理 3.1（连续性与逐项积分）"
    设 $f_n$ 在 $I$ 上连续且 $f_n\rightrightarrows f$，则 $f$ 在 $I$ 上连续。若 $f_n$ 在 $[a,b]$ 上可积且 $f_n\rightrightarrows f$，则 $f$ 在 $[a,b]$ 上可积，且

    $$\lim_{n\to\infty}\int_a^b f_n(x)\,\mathrm{d}x=\int_a^b f(x)\,\mathrm{d}x.$$

    若 $\sum u_n$ 在 $[a,b]$ 上一致收敛且每项可积，则 $\int_a^b\sum u_n(x)\,\mathrm{d}x=\sum\int_a^b u_n(x)\,\mathrm{d}x$。

??? note "证明"
    **要证**：连续性与积分交换。

    **已知**：$f_n$ 连续或可积且 $f_n\rightrightarrows f$；$U(f,P),L(f,P)$ 是 $f$ 关于分割 $P$ 的 Darboux 上和、下和；Darboux 可积判据（[Riemann 积分与重积分](riemann-integral.md)）。

    **第一步（连续性）**：固定 $x_0\in I$。任给 $\varepsilon>0$，取 $n$ 使 $\|f_n-f\|_\infty<\varepsilon/3$，再取 $\delta>0$ 使 $|x-x_0|<\delta$ 时 $|f_n(x)-f_n(x_0)|<\varepsilon/3$；则

    $$|f(x)-f(x_0)|\le|f(x)-f_n(x)|+|f_n(x)-f_n(x_0)|+|f_n(x_0)-f(x_0)|<\varepsilon.$$

    **第二步（可积性）**：对任意分割 $P$，$U(f,P)-L(f,P)\le U(f_n,P)-L(f_n,P)+2(b-a)\|f_n-f\|_\infty$；先取 $n$ 大，再取使 $U(f_n,P)-L(f_n,P)$ 任意小的分割，由 Darboux 判据得 $f$ 可积。

    **第三步（积分交换）**：$\bigl|\int_a^b f_n-\int_a^b f\bigr|\le(b-a)\|f_n-f\|_\infty\to0$。

    **结论**：$f$ 连续、可积，积分与极限交换；对部分和 $S_n$ 应用即得逐项积分公式。$\square$

!!! abstract "定理 3.2（逐项求导）"
    设 $f_n$ 在 $[a,b]$ 上连续可导，$f_n'\rightrightarrows g$，且至少有一点 $x_0\in[a,b]$ 处 $f_n(x_0)$ 收敛。则 $f_n$ 在 $[a,b]$ 上一致收敛于连续可导函数 $f$，且 $f'=g$。对级数：若每项连续可导，$\sum u_n'$ 在 $[a,b]$ 上一致收敛，且 $\sum u_n(x_0)$ 在一点收敛，则 $\sum u_n$ 一致收敛且 $(\sum u_n)'=\sum u_n'$。

??? note "证明"
    **要证**：$\{f_n\}$ 一致 Cauchy，且极限函数的导数为 $g$。

    **已知**：$f_n$ 连续可导；$f_n'\rightrightarrows g$；$f_n(x_0)$ 收敛；定理 1.1、定理 3.1；Newton–Leibniz 公式。

    **第一步（两个 Cauchy 估计）**：任给 $\varepsilon>0$，取 $N$ 使 $m,n>N$ 时 $|f_m(x_0)-f_n(x_0)|<\varepsilon/2$，且 $|f_m'(t)-f_n'(t)|<\varepsilon/(2(b-a))$ 对一切 $t$ 成立。

    **第二步（积分表示）**：对 $x\in[a,b]$，

    $$f_m(x)-f_n(x)=\bigl(f_m(x_0)-f_n(x_0)\bigr)+\int_{x_0}^{x}\bigl(f_m'(t)-f_n'(t)\bigr)\,\mathrm{d}t,$$

    故 $|f_m(x)-f_n(x)|<\varepsilon/2+\varepsilon|x-x_0|/(2(b-a))\le\varepsilon$，于是 $f_n$ 一致收敛于某个 $f$。

    **第三步（取极限）**：在 $f_n(x)=f_n(x_0)+\int_{x_0}^x f_n'(t)\,\mathrm{d}t$ 中令 $n\to\infty$，由定理 3.1 交换积分与极限得 $f(x)=f(x_0)+\int_{x_0}^x g(t)\,\mathrm{d}t$，由 Newton–Leibniz 公式得 $f'=g$。

    **结论**：$f$ 连续可导且 $f'=g$；对级数取部分和即得逐项求导公式。$\square$

一致收敛本身不保证可导：$f_n(x)=\sin(nx)/\sqrt n$ 在 $\mathbb{R}$ 上一致趋于 $0$，而 $f_n'(x)=\sqrt n\cos nx$ 不收敛。$f(x)=\sum\sin nx/n=(\pi-x)/2$（$0<x<2\pi$）每项连续，和函数在 $2\pi$ 的整数倍处间断，说明去掉一致收敛后连续性会丢失。

## 4. 多项式一致逼近

幂级数展开要求任意阶可导；Weierstrass 逼近定理只要求连续：闭区间上的连续函数都能被多项式在一致范数下逼近。下面用 Bernstein 多项式给出构造性证明。

!!! abstract "定义 4.1（Bernstein 基与 Bernstein 多项式）"
    对 $n\ge1$ 与 $i=0,1,\dots,n$，令 $B_i^n(x)=\binom ni x^i(1-x)^{n-i}$；对 $f:[0,1]\to\mathbb{R}$，称 $B_n(f;x)=\sum_{i=0}^n f(i/n)B_i^n(x)$ 为 $f$ 的 $n$ 次 Bernstein 多项式。

由二项式定理与求导得 $\sum_{i=0}^nB_i^n(x)=1$、$\sum_{i=0}^n(i/n)B_i^n(x)=x$ 与 $\sum_{i=0}^n(i/n)^2B_i^n(x)=(1-1/n)x^2+x/n$，从而 $\sum_{i=0}^n(i-nx)^2B_i^n(x)=nx(1-x)\le n/4$。

!!! abstract "定理 4.1（Bernstein 多项式的逼近）"
    设 $f$ 在 $[0,1]$ 上连续，则 $B_n(f;\cdot)$ 在 $[0,1]$ 上一致收敛于 $f$。

??? note "证明"
    **要证**：$\|B_n(f)-f\|_\infty\to0$。

    **已知**：$f$ 在 $[0,1]$ 上一致连续且有界 $|f|\le M$；定义 4.1 后的矩公式与方差恒等式。

    **第一步（拆分）**：$B_n(f;x)-f(x)=\sum_{i=0}^n\bigl(f(i/n)-f(x)\bigr)B_i^n(x)$。任给 $\varepsilon>0$，取 $\delta>0$ 使 $|u-v|<\delta$ 时 $|f(u)-f(v)|<\varepsilon/2$，按 $|i/n-x|<\delta$ 与 $\ge\delta$ 把和拆成 $S_1,S_2$。

    **第二步（近处）**：由 $\sum B_i^n=1$ 得 $|S_1|<\varepsilon/2$。

    **第三步（远处）**：在远处 $|f(i/n)-f(x)|\le2M\le2M(i-nx)^2/(n^2\delta^2)$，故由方差恒等式

    $$|S_2|\le\frac{2M}{n^2\delta^2}\sum_{i=0}^n(i-nx)^2B_i^n(x)\le\frac{2M}{n^2\delta^2}\cdot\frac n4=\frac{M}{2n\delta^2}.$$

    **结论**：取 $n>M/(\varepsilon\delta^2)$，则 $|S_2|<\varepsilon/2$，从而 $|B_n(f;x)-f(x)|<\varepsilon$ 对一切 $x$ 成立。$\square$

!!! abstract "定理 4.2（Weierstrass 逼近定理）"
    设 $a<b$，$f$ 在闭区间 $[a,b]$ 上连续，则对任意 $\varepsilon>0$ 存在多项式 $P$ 使 $\sup_{[a,b]}|f-P|<\varepsilon$；等价地，存在多项式序列在 $[a,b]$ 上一致收敛于 $f$。

??? note "证明"
    **要证**：把 $[0,1]$ 上的 Bernstein 逼近搬到 $[a,b]$。

    **已知**：定理 4.1；$x=a+t(b-a)$ 把 $[a,b]$ 映为 $[0,1]$。

    **第一步**：令 $g(t)=f(a+t(b-a))$，$g$ 在 $[0,1]$ 上连续，由定理 4.1 取多项式 $Q$ 使 $\sup_{[0,1]}|g-Q|<\varepsilon$。

    **第二步**：令 $P(x)=Q\bigl((x-a)/(b-a)\bigr)$，则 $P$ 是多项式且 $\sup_{[a,b]}|f-P|=\sup_{[0,1]}|g-Q|<\varepsilon$。

    **结论**：$[a,b]$ 上的连续函数可被多项式一致逼近。$\square$

条件 $f$ 连续也是必要的：若多项式序列一致收敛于 $f$，由定理 3.1 得 $f$ 连续。无穷区间上定理失效：$1/x$ 在 $[1,+\infty)$ 上连续有界，但非常数多项式在 $[1,+\infty)$ 上无界，而常数多项式不能一致逼近 $1/x$。

## 5. 处处连续处处不可微

一致收敛保持连续，却不保证可导；更极端的对象是处处连续但处处不可微的函数。下面用 van der Waerden 的折线叠加构造：每次把等腰直角三角形的斜边四等分并再作小三角形，振幅缩小为 $1/4$，斜率始终保持 $\pm1$。

在 $[-1/2,1/2]$ 上以横轴为斜边向上作等腰直角三角形，其两条直角边确定一个连续函数，再以 $1$ 为周期延拓，记为 $u_0$；对 $n\ge1$，把 $u_{n-1}$ 每个三角形的斜边四等分，在每一份上向上作等腰直角三角形，所得连续折线记为 $u_n$。

每个 $u_n$ 连续、以 $4^{-n}$ 为周期，满足 $0\le u_n(x)\le\frac12 4^{-n}$；当 $n\ge1$ 时，把 $u_n$ 上为一次函数的极大区间称为线性区间，其长度为 $\frac12 4^{-n}$，每个线性区间含于 $u_{n-1}$ 的某个线性区间，且在线性区间上斜率为 $\pm1$。

由 Weierstrass 判别法（优级数 $\sum\frac12 4^{-n}$），$\sum u_n(x)$ 在 $\mathbb{R}$ 上一致收敛，记其和函数为

$$f(x)=\sum_{n=0}^{\infty}u_n(x),$$

由定理 3.1，$f$ 在 $\mathbb{R}$ 上连续。

!!! abstract "定理 5.1（处处不可微）"
    上述函数 $f$ 在每一点 $x\in\mathbb{R}$ 都不可微。

??? note "证明"
    **要证**：存在 $x_n\to x$ 使差商 $\bigl(f(x_n)-f(x)\bigr)/(x_n-x)$ 不收敛。

    **已知**：上述 $u_n$ 的性质；$f$ 的定义。

    **第一步（选点）**：固定 $x$，取 $u_n$ 的含 $x$ 的线性区间，在其中取 $x_n$，使 $x_n$ 与 $x$ 同属该区间且 $|x_n-x|=4^{-n-1}$。

    **第二步（前 $n$ 项差商）**：由上述嵌套性质，$x_n$ 与 $x$ 同时位于 $u_k$ 的某个线性区间内（$0\le k\le n$），故 $\bigl(u_k(x_n)-u_k(x)\bigr)/(x_n-x)=\pm1$。

    **第三步（其余项）**：$4^{-n-1}$ 是 $u_k$ 的周期（$k\ge n+1$），故 $u_k(x_n)=u_k(x)$，这些项对差商没有贡献；于是

    $$\frac{f(x_n)-f(x)}{x_n-x}=\sum_{k=0}^n\pm1.$$

    **第四步（奇偶性）**：上式是 $n+1$ 个 $\pm1$ 之和，$n$ 为奇数时是偶整数，为偶数时是奇整数，故不收敛。

    **结论**：若差商收敛，则充分大的 $n$ 对应的值应落在同一个长度为 $1/2$ 的区间内，不可能同时有偶整数与奇整数；故 $f$ 在 $x$ 处不可导，而 $x$ 任意。$\square$

$f$ 是一致收敛的连续函数项级数的和，而每一项 $u_n$ 是分段线性函数，这说明一致极限可以把可导性破坏得如此彻底。

## 6. 填满正方形的连续曲线

连续曲线没有自交限制，因而可以走遍整个正方形。下面用 Schoenberg 的三进制编码给出一个显式版本，连续性同样来自一致收敛。

!!! abstract "定义 6.1（三进制折叠函数与 Peano 曲线）"
    在 $[0,1]$ 上令 $\varphi(t)=0$（$0\le t<1/3$）、$\varphi(t)=3t-1$（$1/3\le t<2/3$）、$\varphi(t)=1$（$2/3\le t\le1$），再延拓为周期 $2$ 的偶函数。记 $I=[0,1]$，曲线 $t\mapsto(x(t),y(t))$ 由

    $$x(t)=\sum_{n=1}^{\infty}\frac{\varphi(3^{2n-2}t)}{2^n},\qquad y(t)=\sum_{n=1}^{\infty}\frac{\varphi(3^{2n-1}t)}{2^n}\quad(t\in I)$$

    定义。

因 $0\le\varphi\le1$，两个级数都有优级数 $\sum2^{-n}$，由 Weierstrass 判别法在 $I$ 上一致收敛；再由定理 3.1，$x,y$ 连续。

!!! abstract "定理 6.1（填满正方形）"
    对任意 $(a,b)\in I\times I$，存在 $t_0\in I$ 使 $x(t_0)=a$ 且 $y(t_0)=b$；因此曲线填满正方形 $I\times I$。

??? note "证明"
    **要证**：构造 $t_0$ 并验证两个坐标。

    **已知**：定义 6.1；$0\le\varphi\le1$；$a,b\in[0,1]$ 有二进制展开 $a=\sum a_n/2^n$、$b=\sum b_n/2^n$，$a_n,b_n\in\{0,1\}$。

    **第一步（交错编码）**：令 $\eta_{2n-1}=a_n$、$\eta_{2n}=b_n$，再令 $t_0=\sum_{n=1}^{\infty}2\eta_n/3^n$；则 $0\le t_0\le1$，故 $t_0\in I$。

    **第二步（读出编码）**：对 $k\ge0$ 有 $3^kt_0=2\sum_{n=1}^k3^{k-n}\eta_n+\frac23\eta_{k+1}+\alpha_k$，其中 $\alpha_k=2\sum_{n=k+2}^{\infty}\eta_n/3^{n-k}\in[0,1/3]$；第一项是 $2$ 的整数倍，由 $\varphi$ 的 $2$-周期性得 $\varphi(3^kt_0)=\varphi(\frac23\eta_{k+1}+\alpha_k)$，再由 $\varphi$ 的定义得 $\varphi(3^kt_0)=\eta_{k+1}$。

    **第三步（读出两个坐标）**：取 $k=2n-2$ 与 $k=2n-1$，得 $x(t_0)=\sum_{n\ge1}\eta_{2n-1}/2^n=a$，$y(t_0)=\sum_{n\ge1}\eta_{2n}/2^n=b$。

    **结论**：曲线经过正方形内任一点，故填满 $I\times I$。$\square$

## 例题

!!! example "例 1.1（上确界判一致收敛）"
    讨论 $f_n(x)=\dfrac{nx}{1+n^2x^2}$ 在 $(0,+\infty)$ 与 $[\delta,+\infty)$（$\delta>0$）上的一致收敛性。

??? note "解答"
    **解**：对每个 $x>0$，$f_n(x)\to0$，故逐点极限为 $f=0$。

    在 $[\delta,+\infty)$ 上，$0\le f_n(x)\le\dfrac{nx}{n^2x^2}=\dfrac1{nx}\le\dfrac1{n\delta}\to0$，故一致收敛。

    在 $(0,+\infty)$ 上，取 $x=1/n$ 得 $f_n(1/n)=1/2$，故 $\|f_n\|_\infty\ge1/2$，不一致收敛。$\square$

!!! example "例 2.1（Dirichlet 判别法）"
    证明 $\sum_{n\ge1}\dfrac{\cos nx}{n}$ 与 $\sum_{n\ge1}\dfrac{\sin nx}{n}$ 在 $[\delta,2\pi-\delta]$（$0<\delta<\pi$）上一致收敛。

??? note "解答"
    **解**：令 $a_n(x)=\cos nx$、$b_n(x)=1/n$。由积化和差，$\bigl|\sum_{k=1}^n\cos kx\bigr|\le1/\bigl|\sin(x/2)\bigr|$；在 $[\delta,2\pi-\delta]$ 上 $\sin(x/2)\ge\sin(\delta/2)$，故部分和一致有界。$b_n=1/n$ 单调且一致趋于 $0$，由定理 2.3 得 $\sum\cos nx/n$ 一致收敛。

    对 $\sin nx$ 的部分和同样有 $\bigl|\sum_{k=1}^n\sin kx\bigr|\le1/|\sin(x/2)|$，重复上述论证即得第二个级数也一致收敛。$\square$

## 习题

1. 讨论 $f_n(x)=\dfrac1{1+nx}$ 在 $(0,+\infty)$ 与 $[\lambda,+\infty)$（$\lambda>0$）上的一致收敛性。
2. 证明 $\sum_{n=0}^{\infty}(-1)^nx^n(1-x)$ 在 $[0,1]$ 上绝对且一致收敛，而 $\sum_{n=0}^{\infty}x^n(1-x)$ 不一致收敛。

??? note "习题答案"
    **1.** 对 $x>0$，$f_n(x)\to0$。在 $[\lambda,+\infty)$ 上 $0<f_n(x)\le1/(n\lambda)\to0$，故一致收敛；在 $(0,+\infty)$ 上 $f_n(1/n)=1/2$，故不一致收敛。

    **2.** 绝对性：对每个 $x\in[0,1]$，$\sum|x^n(1-x)|\le1$。一致性：$b_n=x^n(1-x)$ 关于 $n$ 单调且 $\sup_{[0,1]}b_n\le1/(n+1)\to0$，而 $\sum(-1)^n$ 的部分和有界，由定理 2.3 得一致收敛。$\sum x^n(1-x)$ 的和函数在 $x=1$ 为 $0$、在 $0\le x<1$ 为 $1$，不连续，由定理 3.1 它不可能一致收敛。

## 相关页面

- [数学分析](index.md)：本区页面定位与阅读顺序，可据此找到本页的前后页面。
- [函数列与度量空间](../real-analysis/lebl-function-sequences.md)：在一般度量空间中重看一致范数与一致收敛。
- [无穷级数与傅里叶展开](../calculus/series.md)：数项级数的比较与绝对、条件收敛判别法。
- [Bernstein 多项式与 Bézier 曲线](../calculus/bernstein-bezier.md)：Bernstein 基的保形性质与曲线应用。

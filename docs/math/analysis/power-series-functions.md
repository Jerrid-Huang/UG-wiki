# 幂级数与 Taylor 级数

幂级数是「无穷次多项式」：在收敛区间内部，它可以像多项式一样逐项求导、逐项积分、相乘，所以每一条多项式恒等式都可能升级成无穷恒等式。本页先掌握幂级数和函数在收敛区间内部与端点处的分析性质，再回答「一个有任意阶导数的函数何时真正等于它的 Taylor 级数」，最后用幂级数乘法处理组合计数中的生成函数。

!!! tip "前置与后续"
    - 前置：幂级数的收敛半径与端点敛散性（[无穷级数与傅里叶展开](../calculus/series.md)）；比值判别法（[数项级数理论](series-of-numbers.md)）；一致收敛判别法与逐项求导、逐项积分（[函数列与函数项级数](function-series.md)）；带 Lagrange 余项的 Taylor 公式（[Taylor 展开与极值](../calculus/single-variable-differential-taylor.md)）。
    - 后续：Fourier 级数见 [Fourier 分析](fourier-analysis.md)；幂级数的复平面版本见 [解析函数的级数表示](../math-physics/series.md)；连续函数的多项式一致逼近见 [函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. Abel 定理与内闭一致收敛

幂级数 $\sum_{n=0}^{\infty}a_n(x-x_0)^n$ 的每一项都在全实轴上可微，但它能收敛的点集却只能是 $x_0$ 附近的一个区间：若在某点收敛，用该点处的通项有界性就能把更内侧的点压住。区间内部一般不能整体一致收敛，但每个闭子区间上可以——这一点正是后面所有逐项运算的依据。

!!! abstract "定理 1.1（Abel 定理）"
    设 $\sum_{n=0}^{\infty}a_n(x-x_0)^n$ 在 $x_1\ne x_0$ 处收敛。则对一切 $|x-x_0|<|x_1-x_0|$ 有 $\sum_{n=0}^{\infty}|a_n(x-x_0)^n|<+\infty$；若级数在 $x_2\ne x_0$ 处发散，则对一切 $|x-x_0|>|x_2-x_0|$ 发散。

??? note "证明"
    **要证**：收敛点 $x_1$ 推出其内侧处处绝对收敛，发散点 $x_2$ 推出其外侧处处发散。

    **已知**：收敛级数的通项趋于 $0$，故有界；公比小于 $1$ 的几何级数收敛；比较判别法（[数项级数理论](series-of-numbers.md)）。

    **第一步**：由 $\sum a_n(x_1-x_0)^n$ 收敛，存在 $M>0$ 使 $|a_n(x_1-x_0)^n|\le M$ 对一切 $n$ 成立。对 $|x-x_0|<|x_1-x_0|$ 记 $\rho=|x-x_0|/|x_1-x_0|<1$，则 $|a_n(x-x_0)^n|\le M\rho^n$，由比较判别法得 $\sum|a_n(x-x_0)^n|$ 收敛。

    **第二步**：若 $|x-x_0|>|x_2-x_0|$ 而 $\sum a_n(x-x_0)^n$ 收敛，把第一步用到点 $x$，得 $\sum|a_n(x_2-x_0)^n|$ 收敛，与 $x_2$ 处发散矛盾。

    **结论**：收敛点集是以 $x_0$ 为中心的区间。$\square$

由定理 1.1，收敛点集是一个以 $x_0$ 为中心的区间，它的半径 $R\in[0,+\infty]$ 就是幂级数的**收敛半径**：$|x-x_0|<R$ 内绝对收敛，$|x-x_0|>R$ 外发散。

!!! abstract "定理 1.2（内闭一致收敛）"
    设幂级数 $\sum_{n=0}^{\infty}a_n(x-x_0)^n$ 的收敛半径为 $R>0$。则对任意 $0<r<R$，它在 $[x_0-r,x_0+r]$ 上一致收敛。

??? note "证明"
    **要证**：对每个 $0<r<R$，级数在 $[x_0-r,x_0+r]$ 上一致收敛。

    **已知**：$r<R$，故 $\sum|a_n|r^n$ 收敛（定理 1.1）；Weierstrass 判别法（[函数列与函数项级数](function-series.md)）：若 $|u_n(x)|\le M_n$ 且 $\sum M_n$ 收敛，则 $\sum u_n(x)$ 一致收敛。

    **第一步**：当 $|x-x_0|\le r$ 时 $|a_n(x-x_0)^n|\le|a_n|r^n=:M_n$。

    **第二步**：$\sum M_n=\sum|a_n|r^n$ 是收敛的数项级数，由 Weierstrass 判别法即得一致收敛。

    **结论**：幂级数在每个闭子区间 $[x_0-r,x_0+r]\subset(x_0-R,x_0+R)$ 上一致收敛。$\square$

一致性不能扩大到整个开区间：$\sum x^n$ 的收敛半径为 $1$，尾项 $\sum_{n\ge N}x^n=x^N/(1-x)$ 在 $(-1,1)$ 上无界，故它在 $(-1,1)$ 上不一致收敛。

## 2. 和函数的连续性与 Abel 极限定理

内闭一致收敛把多项式序列的良好性质逐项搬到和函数上：有限和连续、可导、可积，极限过程因此可以在闭子区间上交换。端点处不能直接用一致收敛，但若级数在该端点收敛，Abel 判别法仍能给出单侧连续性。

!!! abstract "定理 2.1（和函数的正则性）"
    设 $S(x)=\sum_{n=0}^{\infty}a_n(x-x_0)^n$ 的收敛半径为 $R>0$。则 $S$ 在 $(x_0-R,x_0+R)$ 上无穷次可微，且对一切 $k\ge1$ 与 $|x-x_0|<R$，

    $$S^{(k)}(x)=\sum_{n=k}^{\infty}n(n-1)\cdots(n-k+1)a_n(x-x_0)^{n-k},\qquad \int_{x_0}^{x}S(t)\,\mathrm{d}t=\sum_{n=0}^{\infty}\frac{a_n}{n+1}(x-x_0)^{n+1}.$$

??? note "证明"
    **要证**：$S$ 在 $(x_0-R,x_0+R)$ 上可逐项求导、逐项积分。

    **已知**：定理 1.2 的内闭一致收敛；函数项级数的逐项积分与逐项求导定理（[函数列与函数项级数](function-series.md)）；定理 1.1，且级数在 $x_0$ 处收敛。

    **第一步（优级数控制导数级数）**：任取 $0<r<R$ 与 $r<r'<R$。由定理 1.1，$\sum|a_n|(r')^n$ 收敛；又 $n(r/r')^{n-1}$ 有界，记其界为 $C$。当 $|x-x_0|\le r$ 时

    $$|a_n(x-x_0)^n|\le|a_n|r^n,\qquad |na_n(x-x_0)^{n-1}|\le n|a_n|r^{n-1}\le C|a_n|(r')^{n-1},$$

    右端两个级数都收敛，故原级数与导数级数在 $[x_0-r,x_0+r]$ 上一致收敛；由逐项求导定理得 $S'$ 等于导数级数，逐次迭代得高阶公式。

    **第二步（逐项积分）**：$[x_0,x]$（或 $[x,x_0]$）包含在某个闭子区间内，级数一致收敛，逐项积分即得所给公式。

    **结论**：幂级数在收敛区间内可以逐项求导与逐项积分。$\square$

!!! abstract "定理 2.2（Abel 极限定理）"
    设 $\sum_{n=0}^{\infty}a_n(x-x_0)^n$ 的收敛半径为 $0<R<+\infty$。若级数在 $x_0+R$ 处收敛，则

    $$\lim_{x\to(x_0+R)^-}\sum_{n=0}^{\infty}a_n(x-x_0)^n=\sum_{n=0}^{\infty}a_nR^n.$$

    若级数在 $x_0-R$ 处收敛，则和函数在 $x_0-R$ 处右连续，结论类似。

??? note "证明"
    **要证**：$\sum a_nR^n$ 收敛时，和函数在 $[x_0,x_0+R]$ 上连续并在 $x_0+R$ 处取该级数之和。

    **已知**：$\sum a_nR^n$ 收敛；对 $t\in[0,R]$，数列 $(t/R)^n$ 关于 $n$ 单调递减且一致有界；函数项级数的 Abel 判别法（[函数列与函数项级数](function-series.md)）；一致收敛级数的和函数连续。

    **第一步**：令 $t=x-x_0$。把级数写成 $\sum a_nt^n=\sum(a_nR^n)(t/R)^n$。系数级数 $\sum a_nR^n$ 收敛，而 $(t/R)^n$ 在 $[0,R]$ 上单调递减且 $0\le(t/R)^n\le1$，由 Abel 判别法，级数在 $[0,R]$ 上一致收敛。

    **第二步**：每一项 $a_nt^n$ 连续，一致收敛的连续函数项级数的和函数 $S$ 在 $[0,R]$ 上连续，故 $S(R)=\lim_{t\to R^-}S(t)$，即 $x\to(x_0+R)^-$。

    **结论**：端点 $x_0+R$ 处级数收敛时和函数左连续；对左端点令 $t=x_0-x$ 同理。$\square$

Abel 极限定理只处理收敛区间的内部与端点的单向关系：端点收敛推出单侧极限存在，反之不然。$\sum(-1)^nx^n=1/(1+x)$ 在 $-1<x<1$ 成立，$x\to1^-$ 时趋于 $1/2$，但 $\sum(-1)^n$ 发散。同一收敛半径的级数在端点还可以绝对收敛、条件收敛或发散，如 $\sum x^n/n$ 在 $x=-1$ 条件收敛、$x=1$ 发散，$\sum x^n/n^2$ 在两端绝对收敛，$\sum nx^n$ 在两端发散。若再要求 $a_n\ge0$，反向结论成立，且两边可同为 $+\infty$。

## 3. Taylor 级数、解析性与非解析光滑函数

如果 $f$ 在 $(x_0-R,x_0+R)$ 内等于一个幂级数，那么系数由 $f$ 在 $x_0$ 处的各阶导数唯一确定；反过来，任意给定一个无穷次可导的函数，都可以按这个公式写出它的 Taylor 级数。真正的困难是：这个级数是否收敛到 $f$ 本人。

!!! abstract "定义 3.1（Taylor 级数）"
    设 $f$ 在 $x_0$ 处有任意阶导数，称幂级数 $\sum_{n=0}^{\infty}\frac{f^{(n)}(x_0)}{n!}(x-x_0)^n$ 为 $f$ 在 $x_0$ 处的 **Taylor 级数**；当 $x_0=0$ 时也称为 **Maclaurin 级数**。

!!! abstract "定理 3.1（幂级数系数的唯一性）"
    若 $f(x)=\sum_{n=0}^{\infty}a_n(x-x_0)^n$ 在 $(x_0-r,x_0+r)$ 内成立，则 $a_n=\frac{f^{(n)}(x_0)}{n!}$ 对一切 $n\ge0$ 成立。

??? note "证明"
    **要证**：展开式中 $(x-x_0)^n$ 的系数等于 $f^{(n)}(x_0)/n!$。

    **已知**：幂级数可在收敛区间内逐项求导（定理 2.1）。

    **第一步**：逐项求导 $n$ 次，得 $f^{(n)}(x)=\sum_{m=n}^{\infty}m(m-1)\cdots(m-n+1)a_m(x-x_0)^{m-n}$。

    **第二步**：令 $x=x_0$，右端只剩 $m=n$ 一项，即 $f^{(n)}(x_0)=n!a_n$。

    **结论**：$a_n=f^{(n)}(x_0)/n!$。$\square$

!!! abstract "定义 3.2（解析函数）"
    若函数 $f$ 在开区间 $I$ 内的每一点 $c$ 附近都能等于自己的 Taylor 级数，即对每个 $c\in I$ 存在 $r>0$ 使

    $$f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(c)}{n!}(x-c)^n\qquad(|x-c|<r),$$

    则称 $f$ 在 $I$ 上**解析**（实解析）。

解析函数必为 $C^\infty$（即无穷次可微）。反过来不成立：

$$f(x)=\begin{cases}\mathrm{e}^{-1/x^2},&x\ne0,\\0,&x=0.\end{cases}$$

对 $x\ne0$ 直接求导并归纳，$f^{(n)}(x)$ 具有 $P_n(1/x)\mathrm{e}^{-1/x^2}$ 的形式（$P_n$ 为多项式）；指数因子趋于 $0$ 快于任意多项式，于是 $f^{(n)}$ 在 $0$ 处连续且 $f^{(n)}(0)=0$：所有导数在原点都为零，原点的 Taylor 级数恒为零，却只在原点等于 $f$。

!!! abstract "定理 3.2（导数有界的充分条件）"
    设 $\rho>0$，$f$ 在 $(x_0-\rho,x_0+\rho)$ 上有任意阶导数，且存在常数 $M$ 与 $N$ 使 $|f^{(n)}(x)|\le M$ 对区间内一切 $x$ 与一切 $n\ge N$ 成立。则

    $$f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(x_0)}{n!}(x-x_0)^n\qquad(|x-x_0|<\rho).$$

??? note "证明"
    **要证**：Taylor 余项 $R_n(x)\to0$ 对每个 $|x-x_0|<\rho$ 成立。

    **已知**：带 Lagrange 余项的 Taylor 公式（[Taylor 展开与极值](../calculus/single-variable-differential-taylor.md)）$f(x)=\sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k+R_n(x)$，其中 $R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}$，$\xi$ 介于 $x_0$ 与 $x$ 之间；导数有界条件；$\sum_{n=0}^{\infty}\frac{\rho^{n+1}}{(n+1)!}$ 收敛。

    **第一步**：对 $n\ge N$，$|R_n(x)|\le M\frac{|x-x_0|^{n+1}}{(n+1)!}\le M\frac{\rho^{n+1}}{(n+1)!}$。

    **第二步**：右侧级数的通项趋于 $0$，故 $n\ge N$ 时 $R_n(x)\to0$；有限个初始 $n$ 不影响极限。

    **结论**：部分和趋于 $f(x)$，即 $f$ 等于它的 Taylor 级数。$\square$

在每一点应用定理 3.2 可知，所有阶导数一致有界的 $C^\infty$ 函数在区间上解析。

## 4. 二项式级数与初等函数展开

常见的初等函数可以通过逐项求导、逐项积分与代数运算从几何级数得到；唯一需要单独处理的是 $(1+x)^\alpha$，因为它的系数是二项式系数而不是几何系数。它的展开式把有限二项式定理推广到任意实指数。

!!! abstract "定理 4.1（二项式级数）"
    对任意实数 $\alpha$ 与 $|x|<1$，

    $$(1+x)^\alpha=\sum_{n=0}^{\infty}\binom{\alpha}{n}x^n,\qquad \binom{\alpha}{n}=\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!},\quad \binom{\alpha}{0}=1.$$

??? note "证明"
    **要证**：级数 $y(x)=\sum_{n=0}^{\infty}\binom{\alpha}{n}x^n$ 在 $|x|<1$ 内满足 $y(x)=(1+x)^\alpha$。

    **已知**：当 $\alpha$ 不是非负整数时，比值判别法（[数项级数理论](series-of-numbers.md)）给出该级数收敛半径为 $1$；幂级数可逐项求导（定理 2.1）；在 $(-1,1)$ 上 $1+x>0$。

    **第一步（整数情形与系数递推）**：若 $\alpha$ 为非负整数，级数只有有限项，结论即二项式定理。以下设 $\alpha$ 不是非负整数。记 $c_n=\binom{\alpha}{n}$，由 $(n+1)c_{n+1}=(\alpha-n)c_n$ 得 $(1+x)y'(x)$ 中 $x^n$ 的系数为 $(n+1)c_{n+1}+nc_n=\alpha c_n$，故 $(1+x)y'=\alpha y$。

    **第二步（降为常数）**：令 $h(x)=y(x)(1+x)^{-\alpha}$，则 $h'=[(1+x)y'-\alpha y](1+x)^{-\alpha-1}=0$，$h$ 在 $(-1,1)$ 上为常数；由 $h(0)=y(0)=1$ 得 $h\equiv1$。

    **结论**：$y(x)=(1+x)^\alpha$。$\square$

端点由 Abel 极限定理（定理 2.2）与系数的渐近行为给出：$\alpha\le-1$ 时系数不趋于零；$-1<\alpha<0$ 时 $x=1$ 处的交错级数由 Leibniz 判别法收敛而 $x=-1$ 处发散；$\alpha>0$ 时系数绝对可和，两端都收敛（$\alpha=0$ 时级数退化为 $1$）。

取 $\alpha=-k$（$k$ 为正整数）并以 $-x$ 代 $x$，得到负幂的几何展开

$$(1-x)^{-k}=\sum_{n=0}^{\infty}\binom{k+n-1}{n}x^n,\qquad |x|<1.$$

由几何级数与上述展开配合逐项积分，得到常用的函数展开（其中指数函数与三角函数也可由定理 3.2 直接得到）：

$$\ln(1+x)=\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}x^n\quad(-1<x\le1),\qquad \arctan x=\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}x^{2n+1}\quad(-1\le x\le1),$$

$$\ln\frac{1+x}{1-x}=2\sum_{k=0}^{\infty}\frac{x^{2k+1}}{2k+1}\quad(-1<x<1),\qquad \mathrm{e}^x=\sum_{n=0}^{\infty}\frac{x^n}{n!},\ \sin x=\sum_{n=0}^{\infty}\frac{(-1)^nx^{2n+1}}{(2n+1)!},\ \cos x=\sum_{n=0}^{\infty}\frac{(-1)^nx^{2n}}{(2n)!}.$$

由定理 2.2，端点 $x=1$ 处收敛的展开给出 $\sum_{n=1}^{\infty}(-1)^{n-1}/n=\ln2$ 与 $\sum_{n=0}^{\infty}(-1)^n/(2n+1)=\pi/4$。

## 5. 生成函数与组合计数

数列 $\{a_n\}$ 与幂级数 $\sum a_nx^n$ 的系数表一一对应；于是对数列的加法、卷积等运算可以翻译成幂级数的代数运算。只要运算发生在收敛区间内，系数比较就给出组合恒等式或递推数列的通项，这就是**生成函数**（也称**母函数**）方法。

!!! abstract "定义 5.1（生成函数）"
    对数列 $\{a_n\}_{n\ge0}$，称幂级数 $G(x)=\sum_{n=0}^{\infty}a_nx^n$ 为它的**生成函数**（**母函数**）。在形式意义下，数列与它的生成函数一一对应：$G$ 的系数序列就是 $\{a_n\}$。

!!! abstract "定理 5.1（乘积与卷积）"
    设 $\sum_{n=0}^{\infty}a_nx^n$ 与 $\sum_{n=0}^{\infty}b_nx^n$ 的收敛半径分别为 $R_a,R_b>0$。则当 $|x|<\min\{R_a,R_b\}$ 时

    $$\Big(\sum_{n=0}^{\infty}a_nx^n\Big)\Big(\sum_{n=0}^{\infty}b_nx^n\Big)=\sum_{n=0}^{\infty}c_nx^n,\qquad c_n=\sum_{k=0}^{n}a_kb_{n-k}.$$

??? note "证明"
    **要证**：两幂级数之积的 $x^n$ 系数是两个系数列的卷积。

    **已知**：$|x|<\min\{R_a,R_b\}$ 时两个幂级数都绝对收敛；绝对收敛级数的乘积可以按 $n+m$ 的取值重新分组求和（[数项级数理论](series-of-numbers.md)）。

    **第一步**：把乘积写成二重和 $\sum_{n,m\ge0}a_nb_mx^{n+m}$。

    **第二步**：按 $n+m=N$ 分组，$x^N$ 的系数是 $\sum_{k=0}^{N}a_kb_{N-k}$；绝对收敛保证换序合法。

    **结论**：乘积的系数列是卷积 $c_n$。$\square$

!!! abstract "定理 5.2（Vandermonde 恒等式）"
    对任意实数 $\alpha,\beta$ 与非负整数 $n$，

    $$\sum_{k=0}^{n}\binom{\alpha}{k}\binom{\beta}{n-k}=\binom{\alpha+\beta}{n}.$$

??? note "证明"
    **要证**：卷积 $\sum_{k=0}^{n}\binom{\alpha}{k}\binom{\beta}{n-k}$ 等于 $\binom{\alpha+\beta}{n}$。

    **已知**：定理 4.1 的二项式级数；定理 5.1 的乘积公式；在 $|x|<1$ 上 $(1+x)^\alpha(1+x)^\beta=(1+x)^{\alpha+\beta}$。

    **第一步**：由定理 5.1，左端是乘积 $(1+x)^\alpha(1+x)^\beta$ 的 $x^n$ 系数。

    **第二步**：该乘积等于 $(1+x)^{\alpha+\beta}=\sum_{n\ge0}\binom{\alpha+\beta}{n}x^n$，再比较 $x^n$ 的系数即得。

    **结论**：Vandermonde 恒等式成立。$\square$

取 $\alpha=\beta=n$ 得 $\sum_{k=0}^{n}\binom{n}{k}^2=\binom{2n}{n}$。生成函数还能解递推：把递推式乘 $x^n$ 求和，就得到关于 $G(x)$ 的代数方程。

## 例题

!!! example "例 2.1（用 Abel 极限定理求条件收敛级数的和）"
    求 $\sum_{n=0}^{\infty}\frac{(-1)^n}{3n+1}$ 的和。

??? note "解答"
    **解**：引入 $S(x)=\sum_{n=0}^{\infty}\frac{(-1)^n}{3n+1}x^{3n+1}$（$0\le x\le1$）。它的收敛半径为 $1$，且在 $x=1$ 处是通项趋于 $0$ 的交错级数，故收敛。

    由逐项求导（定理 2.1），$S'(x)=\sum_{n=0}^{\infty}(-1)^nx^{3n}=\frac{1}{1+x^3}$，且 $S(0)=0$。

    由 Abel 极限定理（定理 2.2），$\sum_{n=0}^{\infty}\frac{(-1)^n}{3n+1}=\lim_{x\to1^-}S(x)=\int_0^1\frac{\mathrm{d}t}{1+t^3}$。

    分解 $\frac{1}{1+t^3}=\frac{1}{3}\frac{1}{1+t}+\frac{1}{3}\frac{2-t}{t^2-t+1}$ 并积分，得 $\int_0^1\frac{\mathrm{d}t}{1+t^3}=\frac{1}{3}\ln2+\frac{\pi}{3\sqrt3}$，故原级数等于

    $$\frac{1}{3}\ln2+\frac{\pi}{3\sqrt3}.$$

!!! example "例 5.1（Fibonacci 数列的生成函数与通项）"
    设 $a_n=a_{n-1}+a_{n-2}$（$n\ge2$），$a_0=a_1=1$。求 $f(x)=\sum_{n=0}^{\infty}a_nx^n$ 与 $a_n$ 的通项公式。

??? note "解答"
    **解**：把递推式乘以 $x^n$ 并对 $n\ge2$ 求和：左边是 $f(x)-1-x$，右边是 $x(f(x)-1)+x^2f(x)$，整理得

    $$(1-x-x^2)f(x)=1,\qquad f(x)=\frac{1}{1-x-x^2}.$$

    方程 $1-x-x^2=0$ 的两根为 $r_1=\frac{-1+\sqrt5}{2}$、$r_2=\frac{-1-\sqrt5}{2}$，且 $r_1r_2=-1$、$r_2-r_1=-\sqrt5$。部分分式分解与几何展开给出

    $$f(x)=\frac{1}{r_2-r_1}\Big(\frac{1}{x-r_1}-\frac{1}{x-r_2}\Big)=-\frac{1}{r_2-r_1}\sum_{n=0}^{\infty}\Big(\frac{1}{r_1^{n+1}}-\frac{1}{r_2^{n+1}}\Big)x^n,$$

    故 $a_n=\frac{1}{\sqrt5}\Big(\big(\frac{1+\sqrt5}{2}\big)^{n+1}-\big(\frac{1-\sqrt5}{2}\big)^{n+1}\Big)$。第二项除以 $\sqrt5$ 后绝对值小于 $1/2$，因此 $a_n$ 是最接近 $\frac{1}{\sqrt5}\big(\frac{1+\sqrt5}{2}\big)^{n+1}$ 的整数；收敛半径 $\frac{\sqrt5-1}{2}$ 与增长率 $\frac{1+\sqrt5}{2}$ 互为倒数。

## 习题

1. 求幂级数 $\sum_{n=1}^{\infty}nx^n$ 与 $\sum_{n=1}^{\infty}n^2x^n$ 的和，并计算 $\sum_{n=1}^{\infty}n/2^n$ 与 $\sum_{n=1}^{\infty}n^2/2^n$。
2. 设 $\sum_{n=0}^{\infty}a_nx^n$ 的收敛半径为 $R\in(0,+\infty)$ 且 $a_n\ge0$，记 $S(x)=\sum_{n=0}^{\infty}a_nx^n$。证明 $\lim_{x\to R^-}S(x)=\sum_{n=0}^{\infty}a_nR^n$（允许两端同为 $+\infty$），并说明去掉 $a_n\ge0$ 后结论不成立。

??? note "习题答案"
    **1.** 由 $\sum_{n=0}^{\infty}x^n=1/(1-x)$ 逐项求导得 $\sum_{n=1}^{\infty}nx^{n-1}=1/(1-x)^2$，乘 $x$ 得 $\sum_{n=1}^{\infty}nx^n=x/(1-x)^2$，在 $x=1/2$ 处为 $2$。再求导并整理得 $\sum_{n=1}^{\infty}n^2x^n=x(1+x)/(1-x)^3$，在 $x=1/2$ 处为 $6$。

    **2.** 由 $a_n\ge0$，对任意 $x<R$ 有 $S(x)\le\sum a_nR^n$，故 $\lim_{x\to R^-}S(x)\le\sum a_nR^n$。反过来，对每个 $N$ 有 $\sum_{n=0}^{N}a_nx^n\le S(x)$，令 $x\to R^-$ 得 $\sum_{n=0}^{N}a_nR^n\le\lim_{x\to R^-}S(x)$，再对 $N$ 取上确界即得 $\sum a_nR^n\le\lim_{x\to R^-}S(x)$（在广义实数意义下）。两式合并即得结论。取 $a_n=(-1)^n$，则 $S(x)=1/(1+x)\to1/2$，而 $\sum a_n$ 发散，故 $a_n\ge0$ 不能去掉。

## 相关页面

- [本区索引](index.md)：本区级数线与阅读顺序（数项级数 → 函数项级数 → 本页 → Fourier 分析）。
- [连续性与收敛性](continuity-convergence.md)：$\varepsilon$-$N$ 语言与函数项级数收敛的基本定义，适合作为本页的入门回顾；一致收敛与幂级数收敛半径的另一条路线可去 [函数列与度量空间](../real-analysis/lebl-function-sequences.md) 看。
- [解析函数](../math-physics/analytic.md)：Cauchy–Riemann 方程与复解析函数的基本性质，可与本页定义 3.2 的实解析概念对照。

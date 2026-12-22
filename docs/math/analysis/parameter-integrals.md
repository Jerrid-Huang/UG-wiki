# 含参量积分与 Gamma 函数

把 $u$ 固定时对 $x$ 积分，积分值便成为 $u$ 的函数：$\varphi(u)=\int_a^b f(x,u)\,\mathrm{d}x$ 或 $\int_a^{+\infty}f(x,u)\,\mathrm{d}x$。本页要回答的是：这种由积分造出的函数何时连续、可导，极限、求导与积分何时能交换次序；答案统一落在闭矩形上的一致连续性与反常积分的一致收敛上。掌握这些工具后，再研究由含参反常积分定义的 $\Gamma$ 与 $\mathrm{B}$ 两个函数，它们的递推、凸性、余元公式与彼此关系都是交换次序的产物。

!!! tip "前置与后续"
    - 前置：[连续性与收敛性](continuity-convergence.md) 中的一致连续、函数列一致收敛与 $\sup$ 范数，[Riemann 积分与重积分](riemann-integral.md) 中的累次积分与换元，[反常积分](improper-integrals.md) 中的收敛判别，以及[一元函数积分学](../calculus/single-variable-integral.md) 中的反常积分与分部积分。
    - 后续：$\Gamma$、$\mathrm{B}$ 在特殊函数中的用法见[特殊函数](../math-physics/special-functions.md)，参数积分的极限交换在 Fourier 变换中的形态见[$L^p$ 空间与 Fourier 变换](../real-analysis/lp-fourier.md)，数值求积的误差分析见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 含参变量的常义积分

设 $f$ 在闭矩形 $[a,b]\times[\alpha,\beta]$ 上连续。固定 $u$ 时 $f(\cdot,u)$ 在 $[a,b]$ 上可积，于是积分值随 $u$ 变化而定义一个函数；先看它继承了 $f$ 的哪些分析性质。

!!! abstract "定义 1.1（含参变量的常义积分）"
    设 $f$ 在闭矩形 $I=[a,b]\times[\alpha,\beta]$ 上连续，令 $\varphi(u)=\int_a^b f(x,u)\,\mathrm{d}x$（$u\in[\alpha,\beta]$）。称它为含参变量 $u$ 的常义积分；若 $[a,b]$ 无界或对某个 $u$，$f(\cdot,u)$ 无界，则相应的积分称为含参变量 $u$ 的反常积分。

!!! abstract "定理 1.1（连续性）"
    在上述条件下，$\varphi(u)=\int_a^b f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上连续；等价地，$\lim_{u\to u_0}\int_a^b f(x,u)\,\mathrm{d}x=\int_a^b f(x,u_0)\,\mathrm{d}x$。

??? note "证明"
    **要证**：$\varphi$ 在任意 $u_0\in[\alpha,\beta]$ 处连续。
    **已知**：$I$ 是闭矩形，$f$ 在 $I$ 上连续，因而在 $I$ 上一致连续；固定 $u$ 时 $f(x,u)$ 对 $x$ 可积。
    **第一步**：任给 $\varepsilon>0$，由一致连续性取 $\delta>0$，使 $|(x,u)-(x,u_0)|<\delta$ 时 $|f(x,u)-f(x,u_0)|<\varepsilon/(b-a)$（$b=a$ 时积分恒为零，结论显然）。
    **第二步**：当 $|u-u_0|<\delta$ 时，对每个 $x\in[a,b]$ 都有 $|f(x,u)-f(x,u_0)|<\varepsilon/(b-a)$，于是 $|\varphi(u)-\varphi(u_0)|\le\int_a^b|f(x,u)-f(x,u_0)|\,\mathrm{d}x<\varepsilon$。
    **结论**：$\varphi$ 在 $u_0$ 连续；由 $u_0$ 的任意性，$\varphi$ 在 $[\alpha,\beta]$ 上连续。$\square$

!!! abstract "定理 1.2（在积分号下求导）"
    若 $f$ 与 $f_u=\partial f/\partial u$ 都在 $I$ 上连续，则 $\varphi$ 在 $[\alpha,\beta]$ 上可微，且 $\varphi'(u)=\int_a^b f_u(x,u)\,\mathrm{d}x$。

??? note "证明"
    **要证**：对每个 $u_0\in[\alpha,\beta]$，差商的极限等于 $\int_a^b f_u(x,u_0)\,\mathrm{d}x$。
    **已知**：$f,f_u$ 在闭矩形 $I$ 上连续，故 $f_u$ 一致连续；对每个固定的 $x$，$f(x,\cdot)$ 在 $u$ 方向上满足中值定理的条件。
    **第一步**：取 $h\ne0$ 使 $u_0+h\in[\alpha,\beta]$。由中值定理，$\frac{f(x,u_0+h)-f(x,u_0)}{h}=f_u(x,u_0+\theta(x)h)$，其中 $\theta(x)\in(0,1)$。
    **第二步**：于是 $\frac{\varphi(u_0+h)-\varphi(u_0)}{h}=\int_a^b f_u(x,u_0+\theta(x)h)\,\mathrm{d}x$；由 $f_u$ 的一致连续性，$h\to0$ 时右端趋于 $\int_a^b f_u(x,u_0)\,\mathrm{d}x$。
    **结论**：$\varphi'(u_0)=\int_a^b f_u(x,u_0)\,\mathrm{d}x$；求导与积分可以交换。$\square$

!!! abstract "定理 1.3（积分次序交换）"
    若 $f$ 在 $I$ 上连续，则 $\int_\alpha^\beta\left(\int_a^b f(x,u)\,\mathrm{d}x\right)\mathrm{d}u=\int_a^b\left(\int_\alpha^\beta f(x,u)\,\mathrm{d}u\right)\mathrm{d}x$。

??? note "证明"
    **要证**：上式两端相等。
    **已知**：$f$ 在 $I$ 上连续；定理 1.1；定理 1.2。
    **第一步**：令 $g(t)=\int_\alpha^t\varphi(u)\,\mathrm{d}u$、$h(t)=\int_a^b\psi(x,t)\,\mathrm{d}x$，其中 $\psi(x,t)=\int_\alpha^t f(x,u)\,\mathrm{d}u$。由定理 1.1，$g'(t)=\varphi(t)$。
    **第二步**：$\psi$ 与 $\psi_t=f(x,t)$ 都在 $I$ 上连续，由定理 1.2，$h'(t)=\int_a^b f(x,t)\,\mathrm{d}x=\varphi(t)$。
    **结论**：$g'=h'$，故 $g-h$ 为常数；又 $g(\alpha)=h(\alpha)=0$，所以 $g(\beta)=h(\beta)$，即结论成立。$\square$

积分限也含参变量时，若 $p,q$ 连续且取值于 $[a,b]$，则 $\psi(u)=\int_{p(u)}^{q(u)}f(x,u)\,\mathrm{d}x$ 连续；若 $p,q$ 可微且 $f_u$ 连续，则 $\psi'(u)=\int_{p(u)}^{q(u)}f_u(x,u)\,\mathrm{d}x+f(q(u),u)q'(u)-f(p(u),u)p'(u)$。这就是变限积分的 Leibniz 求导公式。

## 2. 含参反常积分的一致收敛

当上限为 $+\infty$ 时，$\varphi(u)=\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 的收敛性依赖 $u$；逐点收敛不足以保证 $\varphi$ 连续，必须要求截断积分以同一个速度逼近极限。

!!! abstract "定义 2.1（一致收敛）"
    设对每个 $u\in[\alpha,\beta]$，$\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 都收敛。若对任意 $\varepsilon>0$，存在只依赖 $\varepsilon$ 的 $A_0>a$，使对一切 $A>A_0$ 与一切 $u\in[\alpha,\beta]$ 都有 $\left|\int_A^{+\infty}f(x,u)\,\mathrm{d}x\right|<\varepsilon$，则称该积分在 $[\alpha,\beta]$ 上一致收敛。

!!! abstract "定理 2.1（Cauchy 准则）"
    积分 $\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛，当且仅当对任意 $\varepsilon>0$ 存在 $A_0>a$，使对任意 $A',A''>A_0$ 与一切 $u\in[\alpha,\beta]$ 都有 $\left|\int_{A'}^{A''}f(x,u)\,\mathrm{d}x\right|<\varepsilon$。

??? note "证明"
    **要证**：定义 2.1 与上述 Cauchy 条件等价。
    **已知**：每个固定 $u$ 的积分收敛，故普通 Cauchy 准则可用。
    **第一步**：若一致收敛，取 $A_0$ 使 $A>A_0$ 时尾部绝对值小于 $\varepsilon/2$，则对 $A',A''>A_0$ 有 $\left|\int_{A'}^{A''}f\right|\le\left|\int_{A'}^{+\infty}f\right|+\left|\int_{A''}^{+\infty}f\right|<\varepsilon$。
    **第二步**：反之若 Cauchy 条件成立，固定 $u$ 并令 $A''\to+\infty$，先由普通 Cauchy 准则得每个 $u$ 的积分收敛；再在此极限中让 $A''\to+\infty$，得 $\left|\int_{A'}^{+\infty}f(x,u)\,\mathrm{d}x\right|\le\varepsilon$ 对一切 $u$ 成立，故一致收敛。
    **结论**：两种说法等价；它把「对每个 $u$ 取不同的 $A_0$」换成「一个 $A_0$ 适用于所有 $u$」。$\square$

!!! abstract "定理 2.2（Weierstrass 判别法）"
    设 $f$ 关于 $x$ 在 $[a,+\infty)$ 上连续。若存在 $[a,+\infty)$ 上连续的函数 $F\ge0$，使 $\int_a^{+\infty}F(x)\,\mathrm{d}x$ 收敛，且对充分大的 $x$ 与一切 $u\in[\alpha,\beta]$ 都有 $|f(x,u)|\le F(x)$，则 $\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛。

??? note "证明"
    **要证**：Cauchy 条件成立。
    **已知**：$\int_a^{+\infty}F$ 收敛，$|f(x,u)|\le F(x)$。
    **第一步**：由 $\int F$ 的 Cauchy 准则，取 $A_0$ 大于使 $|f(x,u)|\le F(x)$ 对一切 $u$ 成立的界限，并使 $A',A''>A_0$ 时 $\int_{A'}^{A''}F(x)\,\mathrm{d}x<\varepsilon$。
    **第二步**：积分得 $\left|\int_{A'}^{A''}f(x,u)\,\mathrm{d}x\right|\le\int_{A'}^{A''}|f(x,u)|\,\mathrm{d}x\le\int_{A'}^{A''}F(x)\,\mathrm{d}x<\varepsilon$，对一切 $u$ 成立。
    **结论**：由定理 2.1，积分在 $[\alpha,\beta]$ 上一致收敛。$\square$

!!! abstract "定理 2.3（Dirichlet 判别法）"
    若 (a) 存在 $M$ 使对一切 $A\ge a$ 与 $u\in[\alpha,\beta]$ 有 $\left|\int_a^A f(x,u)\,\mathrm{d}x\right|\le M$；(b) 对每个固定的 $u$，$g(x,u)$ 关于 $x$ 单调，且 $x\to+\infty$ 时 $g(x,u)\to0$ 关于 $u$ 一致，则 $\int_a^{+\infty}f(x,u)g(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛。

!!! abstract "定理 2.4（Abel 判别法）"
    若 $\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 关于 $u\in[\alpha,\beta]$ 一致收敛，且对每个 $u$，$g(x,u)$ 关于 $x$ 单调并关于 $u$ 一致有界，则 $\int_a^{+\infty}f(x,u)g(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛。

## 3. 一致收敛积分的性质

一致收敛把「截断积分这个函数列」的一致收敛性搬到连续参数上，于是连续、积分与求导三种运算可以与极限交换。下面三个定理分别对应这三件事。

!!! abstract "定理 3.1（极限函数的连续性）"
    若 $f$ 在 $[a,+\infty)\times[\alpha,\beta]$ 上连续，且 $\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛，则 $\varphi(u)=\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上连续。

??? note "证明"
    **要证**：对任意 $u_0\in[\alpha,\beta]$，$\lim_{u\to u_0}\varphi(u)=\varphi(u_0)$。
    **已知**：积分一致收敛；对任意 $A>a$，$f$ 在 $[a,A]\times[\alpha,\beta]$ 上一致连续。
    **第一步**：任给 $\varepsilon>0$，由一致收敛取 $A_0>a$，使 $A>A_0$ 时 $\left|\int_A^{+\infty}f(x,u)\,\mathrm{d}x\right|<\varepsilon/3$ 对一切 $u$ 成立；取定 $A_1>A_0$。
    **第二步**：由 $[a,A_1]\times[\alpha,\beta]$ 上的一致连续性取 $\delta>0$，使 $|u-u_0|<\delta$ 时 $|f(x,u)-f(x,u_0)|<\varepsilon/(3(A_1-a))$ 对一切 $x\in[a,A_1]$ 成立；于是 $|\varphi(u)-\varphi(u_0)|\le\int_a^{A_1}|f(x,u)-f(x,u_0)|\,\mathrm{d}x+\varepsilon/3+\varepsilon/3<\varepsilon$。
    **结论**：$\varphi$ 在 $u_0$ 连续，从而在 $[\alpha,\beta]$ 上连续。$\square$

!!! abstract "定理 3.2（积分次序交换）"
    设 $[\alpha,\beta]$ 有界，$f$ 在 $[a,+\infty)\times[\alpha,\beta]$ 上连续，$\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛，则 $\int_\alpha^\beta\left(\int_a^{+\infty}f(x,u)\,\mathrm{d}x\right)\mathrm{d}u=\int_a^{+\infty}\left(\int_\alpha^\beta f(x,u)\,\mathrm{d}u\right)\mathrm{d}x$。

??? note "证明"
    **要证**：两个累次积分相等。
    **已知**：$[\alpha,\beta]$ 有界，$f$ 连续，积分一致收敛；定理 1.3、定理 3.1。
    **第一步**：对固定 $A>a$，由定理 1.3 得 $\int_\alpha^\beta\left(\int_a^A f(x,u)\,\mathrm{d}x\right)\mathrm{d}u=\int_a^A\left(\int_\alpha^\beta f(x,u)\,\mathrm{d}u\right)\mathrm{d}x$。
    **第二步**：记 $F(A,u)=\int_a^A f(x,u)\,\mathrm{d}x$，它关于 $u$ 一致收敛于 $\varphi$，故 $\int_\alpha^\beta F(A,u)\,\mathrm{d}u\to\int_\alpha^\beta\varphi(u)\,\mathrm{d}u$；右端为 $\int_a^A H(x)\,\mathrm{d}x$，其中 $H(x)=\int_\alpha^\beta f(x,u)\,\mathrm{d}u$ 连续。
    **结论**：令 $A\to+\infty$，$\int_a^A H$ 的极限存在且等于 $\int_\alpha^\beta\varphi$，故 $\int_a^{+\infty}H$ 收敛且等式成立。$\square$

!!! abstract "定理 3.3（积分号下求导）"
    若 $f$ 与 $f_u$ 都在 $[a,+\infty)\times[\alpha,\beta]$ 上连续，且 $\int_a^{+\infty}f_u(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛，则 $\varphi$ 在 $[\alpha,\beta]$ 上可微且 $\varphi'(u)=\int_a^{+\infty}f_u(x,u)\,\mathrm{d}x$。

??? note "证明"
    **要证**：$\varphi$ 的导数等于 $f_u$ 的积分。
    **已知**：$f,f_u$ 连续，每个 $u$ 的 $\int_a^{+\infty}f$ 收敛，$\int_a^{+\infty}f_u$ 一致收敛；定理 1.2。
    **第一步**：对 $n>a$ 令 $\varphi_n(u)=\int_a^n f(x,u)\,\mathrm{d}x$。由定理 1.2，$\varphi_n'(u)=\int_a^n f_u(x,u)\,\mathrm{d}x$。
    **第二步**：由 $\int_a^{+\infty}f_u$ 一致收敛，$\varphi_n'$ 在 $[\alpha,\beta]$ 上一致收敛于 $\psi(u)=\int_a^{+\infty}f_u(x,u)\,\mathrm{d}x$；而 $\varphi_n\to\varphi$ 逐点收敛。
    **结论**：由函数列的逐项求导定理，$\varphi'=\psi$，即所求公式成立。$\square$

## 4. Gamma 函数

Gamma 函数是含参反常积分 $\int_0^{+\infty}t^{s-1}e^{-t}\,\mathrm{d}t$ 所定义的函数；$s>0$ 正是它在 $t=0$ 端收敛的条件。下面用前面的一致收敛工具一次得到光滑性、递推与凸性。

!!! abstract "定义 4.1（Gamma 函数）"
    对 $s>0$ 定义 $\Gamma(s)=\int_0^{+\infty}t^{s-1}e^{-t}\,\mathrm{d}t$。在 $t=0$ 附近被积函数为 $O(t^{s-1})$，故积分当且仅当 $s>0$ 时收敛。

!!! abstract "定理 4.1（光滑性）"
    $\Gamma$ 在 $(0,+\infty)$ 上有各阶连续导数，且 $\Gamma^{(n)}(s)=\int_0^{+\infty}t^{s-1}(\ln t)^n e^{-t}\,\mathrm{d}t$。

!!! abstract "定理 4.2（递推与凸性）"
    (1) $\Gamma(s)>0$ 且 $\Gamma(1)=1$；(2) $\Gamma(s+1)=s\Gamma(s)$，特别地 $\Gamma(n+1)=n!$（$n\in\mathbb{N}$）；(3) $\ln\Gamma$ 在 $(0,+\infty)$ 上凸。

??? note "证明"
    **要证**：三条性质。
    **已知**：定义 4.1；分部积分；对非负函数积分的 Hölder 不等式。
    **第一步**：非负性由被积函数为正；$\Gamma(1)=\int_0^{+\infty}e^{-t}\,\mathrm{d}t=1$。分部积分得 $\Gamma(s+1)=\int_0^{+\infty}t^se^{-t}\,\mathrm{d}t=[-t^se^{-t}]_0^{+\infty}+s\int_0^{+\infty}t^{s-1}e^{-t}\,\mathrm{d}t=s\Gamma(s)$；反复使用即得 $\Gamma(n+1)=n!$。
    **第二步**：对 $s_1,s_2>0$、$p,q>1$、$1/p+1/q=1$，把 $t^{s_1/p+s_2/q-1}e^{-t}$ 写成 $(t^{(s_1-1)/p}e^{-t/p})(t^{(s_2-1)/q}e^{-t/q})$，由 Hölder 得 $\Gamma(s_1/p+s_2/q)\le\Gamma(s_1)^{1/p}\Gamma(s_2)^{1/q}$；取对数即凸性。
    **结论**：三条性质成立。$\square$

!!! abstract "定理 4.3（余元公式）"
    对 $0<p<1$，$\Gamma(p)\Gamma(1-p)=\dfrac{\pi}{\sin\pi p}$。

??? note "证明"
    **要证**：乘积等于 $\pi/\sin\pi p$。
    **已知**：定义 4.1、定理 4.2、后文定理 6.1 的积分、非负函数的 Fubini 定理。
    **第一步**：$\Gamma(p)\Gamma(1-p)=\iint_{[0,+\infty)^2}t^{p-1}s^{-p}e^{-(t+s)}\,\mathrm{d}t\,\mathrm{d}s$；令 $t=ru$、$s=r(1-u)$（$r>0$，$0<u<1$，Jacobi 行列式绝对值为 $r$），得 $\int_0^{+\infty}e^{-r}\,\mathrm{d}r\int_0^1u^{p-1}(1-u)^{-p}\,\mathrm{d}u$。
    **第二步**：再令 $u=x/(1+x)$，内层积分化为 $\int_0^{+\infty}\frac{x^{p-1}}{1+x}\,\mathrm{d}x$，由定理 6.1 等于 $\pi/\sin\pi p$。
    **结论**：$\Gamma(p)\Gamma(1-p)=\pi/\sin\pi p$。$\square$

!!! abstract "推论 4.1（$\Gamma(1/2)$）"
    $\Gamma(1/2)=\sqrt{\pi}$；从而 $\int_0^{+\infty}e^{-x^2}\,\mathrm{d}x=\sqrt{\pi}/2$。

??? note "证明"
    **要证**：$\Gamma(1/2)=\sqrt{\pi}$。
    **已知**：定义 4.1；换元 $t=x^2$；非负函数的 Fubini 定理与极坐标换元。
    **第一步**：$I=\int_0^{+\infty}e^{-x^2}\,\mathrm{d}x>0$ 满足 $I^2=\iint_{[0,+\infty)^2}e^{-(x^2+y^2)}\,\mathrm{d}x\,\mathrm{d}y=\int_0^{\pi/2}\int_0^{+\infty}e^{-r^2}r\,\mathrm{d}r\,\mathrm{d}\theta=\pi/4$，故 $I=\sqrt{\pi}/2$。
    **第二步**：$\Gamma(1/2)=\int_0^{+\infty}t^{-1/2}e^{-t}\,\mathrm{d}t=2\int_0^{+\infty}e^{-x^2}\,\mathrm{d}x=\sqrt{\pi}$。
    **结论**：$\Gamma(1/2)=\sqrt{\pi}$。$\square$

## 5. Beta 函数

Beta 函数把两个正参数打包进一个有限区间上的瑕积分；它的对称性与递推来自换元与分部积分，而与 Gamma 的关系则是一次二重积分的变量替换。

!!! abstract "定义 5.1（Beta 函数）"
    对 $p>0,q>0$ 定义 $\mathrm{B}(p,q)=\int_0^1 t^{p-1}(1-t)^{q-1}\,\mathrm{d}t$；两端 $t=0,1$ 的收敛分别要求 $p>0,q>0$。

!!! abstract "定理 5.1（对称性与递推）"
    $\mathrm{B}(p,q)=\mathrm{B}(q,p)$；$\mathrm{B}(p+1,q)=\dfrac{p}{p+q}\mathrm{B}(p,q)$；$\mathrm{B}(p+1,q+1)=\dfrac{pq}{(p+q)(p+q+1)}\mathrm{B}(p,q)$。

!!! abstract "定理 5.2（B 与 $\Gamma$ 的关系）"
    对 $p,q>0$，$\mathrm{B}(p,q)=\dfrac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}$。

??? note "证明"
    **要证**：等式成立。
    **已知**：定义 4.1、5.1；非负函数的 Fubini 定理；换元 $t=ru,s=r(1-u)$。
    **第一步**：$\Gamma(p)\Gamma(q)=\int_0^{+\infty}\int_0^{+\infty}t^{p-1}s^{q-1}e^{-(t+s)}\,\mathrm{d}t\,\mathrm{d}s$。
    **第二步**：令 $t=ru,s=r(1-u)$（$r>0,0<u<1$，Jacobi 行列式为 $r$），得 $\int_0^{+\infty}r^{p+q-1}e^{-r}\,\mathrm{d}r\int_0^1u^{p-1}(1-u)^{q-1}\,\mathrm{d}u=\Gamma(p+q)\mathrm{B}(p,q)$。
    **结论**：$\mathrm{B}(p,q)=\Gamma(p)\Gamma(q)/\Gamma(p+q)$。$\square$

!!! abstract "定理 5.3（Dirichlet 积分·三角形式）"
    对 $p,q>0$，$\int_0^{\pi/2}\sin^{2p-1}\theta\cos^{2q-1}\theta\,\mathrm{d}\theta=\dfrac12\mathrm{B}(p,q)=\dfrac{\Gamma(p)\Gamma(q)}{2\Gamma(p+q)}$；等价地，当 $\alpha,\beta>-\frac12$ 时 $\int_0^{\pi/2}\sin^{2\alpha}\theta\cos^{2\beta}\theta\,\mathrm{d}\theta=\frac12\mathrm{B}(\alpha+\frac12,\beta+\frac12)$。

??? note "证明"
    **要证**：第一个等式。
    **已知**：定义 5.1；定理 5.2；换元 $t=\sin^2\theta$。
    **第一步**：由 $t=\sin^2\theta$，$\mathrm{d}t=2\sin\theta\cos\theta\,\mathrm{d}\theta$，且 $\sin^{2p-1}\theta\cos^{2q-1}\theta\,\mathrm{d}\theta=\frac12t^{p-1}(1-t)^{q-1}\,\mathrm{d}t$。
    **第二步**：$\theta$ 从 $0$ 到 $\pi/2$ 对应 $t$ 从 $0$ 到 $1$，故积分 $=\frac12\mathrm{B}(p,q)$；再由定理 5.2 得第二个表达式。
    **结论**：等式成立；取 $p=q=1/2$ 得 $\mathrm{B}(1/2,1/2)=\pi$。$\square$

## 6. 应用与例子

最后把一致收敛与 Gamma、Beta 函数用于两个典型积分：一个辅助积分用于余元公式，一个正弦积分用于展示极限交换。

!!! abstract "定理 6.1（辅助积分）"
    对 $0<p<1$，$\int_0^{+\infty}\dfrac{x^{p-1}}{1+x}\,\mathrm{d}x=\dfrac{\pi}{\sin\pi p}$。

??? note "证明"
    **要证**：积分值等于 $\pi/\sin\pi p$。
    **已知**：$0<p<1$；控制收敛定理；$\cos(tx)$ 的 Fourier 展开给出 $\frac{\pi}{\sin\pi p}=\frac1p+\sum_{n=1}^{+\infty}(-1)^n\frac{2p}{p^2-n^2}$。
    **第一步**：拆成 $I_1=\int_0^1$ 与 $I_2=\int_1^{+\infty}$。在 $(0,1)$ 上 $x^{p-1}/(1+x)=\sum_{n=0}^{+\infty}(-1)^nx^{n+p-1}$，部分和绝对值不超过 $2x^{p-1}$，由 $p>0$ 可逐项积分，得 $I_1=\sum_{n=0}^{+\infty}\frac{(-1)^n}{n+p}$。
    **第二步**：在 $I_2$ 中令 $x=1/t$，得 $I_2=\int_0^1t^{-p}/(1+t)\,\mathrm{d}t=\sum_{n=1}^{+\infty}\frac{(-1)^n}{p-n}$；两式相加并利用上面的展开，得 $I_1+I_2=\pi/\sin\pi p$。
    **结论**：等式成立。$\square$

!!! abstract "定理 6.2（Dirichlet 积分·正弦形式）"
    $\int_0^{+\infty}\dfrac{\sin x}{x}\,\mathrm{d}x=\dfrac{\pi}{2}$。

## 例题

!!! example "例 1.1（交换次序计算积分）"
    计算 $I=\int_0^1\frac{x^b-x^a}{\ln x}\,\mathrm{d}x$（$0<a<b$）。

??? note "解答"
    **第一步**：$\frac{x^b-x^a}{\ln x}=\int_a^b x^u\,\mathrm{d}u$，故 $I=\int_0^1\left(\int_a^b x^u\,\mathrm{d}u\right)\mathrm{d}x$。
    **第二步**：$f(x,u)=x^u$ 在 $[0,1]\times[a,b]$ 上连续，由定理 1.3 交换次序得 $I=\int_a^b\left(\int_0^1x^u\,\mathrm{d}x\right)\mathrm{d}u=\int_a^b\frac{\mathrm{d}u}{u+1}$。
    **结论**：$I=\ln\frac{b+1}{a+1}$。$\square$

!!! example "例 5.1（Beta 与余元公式）"
    计算 $\int_0^{\pi/2}(\tan x)^\alpha\,\mathrm{d}x$（$|\alpha|<1$）。

??? note "解答"
    **第一步**：$(\tan x)^\alpha=\sin^\alpha x\cos^{-\alpha}x$，在定理 5.3 中取 $p=\frac{1+\alpha}{2}$、$q=\frac{1-\alpha}{2}$，两个参数为正。
    **第二步**：积分为 $\frac12\mathrm{B}\left(\frac{1+\alpha}{2},\frac{1-\alpha}{2}\right)=\frac12\Gamma\left(\frac{1+\alpha}{2}\right)\Gamma\left(\frac{1-\alpha}{2}\right)$。
    **第三步**：由定理 4.3 取 $p=\frac{1+\alpha}{2}$，得 $\Gamma\left(\frac{1+\alpha}{2}\right)\Gamma\left(\frac{1-\alpha}{2}\right)=\frac{\pi}{\sin\frac{1+\alpha}{2}\pi}=\frac{\pi}{\cos\frac{\alpha\pi}{2}}$。
    **结论**：$\int_0^{\pi/2}(\tan x)^\alpha\,\mathrm{d}x=\frac{\pi}{2\cos(\alpha\pi/2)}$。$\square$

## 习题

1. 研究 $\varphi(u)=\int_0^{+\infty}\frac{\arctan x}{x^u(2+x^3)}\,\mathrm{d}x$ 的连续区间。
2. 计算 $\int_0^{\pi/2}\sin^5x\cos^6x\,\mathrm{d}x$。
3. 利用 $\int_0^1x^{\alpha-1}\,\mathrm{d}x=1/\alpha$（$\alpha>0$）计算 $\int_0^1x^{\alpha-1}(\ln x)^m\,\mathrm{d}x$（$m$ 为正整数），并说明可在积分号下求导的理由。

??? note "习题答案"
    **1.** 当 $x\to0^+$ 时被积函数 $\sim\frac12x^{1-u}$，故 $x=0$ 端积分当 $u<2$ 时收敛；当 $x\to+\infty$ 时被积函数 $\sim\frac{\pi}{2}x^{-u-3}$，故无穷端积分当 $u>-2$ 时收敛；定义域为 $(-2,2)$。对任意 $[a,b]\subset(-2,2)$，$x\in(0,1)$ 时被积函数 $\le Cx^{1-b}$，$x\in[1,+\infty)$ 时 $\le\frac{\pi}{2}x^{-a-3}$，由比较判别法积分在 $[a,b]$ 上一致收敛，故由定理 3.1 知 $\varphi$ 在 $(-2,2)$ 上连续。
    **2.** 由定理 5.3，取 $p=3,q=7/2$，积分 $=\frac12\mathrm{B}(3,7/2)=\frac12\frac{\Gamma(3)\Gamma(7/2)}{\Gamma(13/2)}$；用 $\Gamma(7/2)=\frac{15}{8}\sqrt{\pi}$、$\Gamma(13/2)=\frac{10395}{64}\sqrt{\pi}$、$\Gamma(3)=2$，得 $\frac12\cdot\frac{2\cdot15/8}{10395/64}=\frac{8}{693}$。
    **3.** 记 $F(\alpha)=\int_0^1x^{\alpha-1}\,\mathrm{d}x=1/\alpha$。对固定 $\delta>0$，在 $[\delta,+\infty)$ 上 $x^{\alpha-1}\le x^{\delta-1}$，而 $\int_0^1x^{\delta-1}|\ln x|^m\,\mathrm{d}x$ 收敛，由 Weierstrass 判别法与定理 3.3 可逐次在积分号下求导；求导 $m$ 次得 $F^{(m)}(\alpha)=(-1)^mm!/\alpha^{m+1}=\int_0^1x^{\alpha-1}(\ln x)^m\,\mathrm{d}x$。由 $\delta$ 任意，等式对一切 $\alpha>0$ 成立。

## 相关页面

- [连续性与收敛性](continuity-convergence.md)：一致连续、函数列一致收敛与 $\sup$ 范数。
- [Riemann 积分与重积分](riemann-integral.md)：累次积分与二重积分换元。
- [特殊函数](../math-physics/special-functions.md)：$\Gamma$、$\mathrm{B}$ 与 Bessel、Legendre 等特殊函数的展开。
- [反常积分](improper-integrals.md) 与 [Fourier 分析](fourier-analysis.md)：一致收敛判别与含参积分在 Fourier 变换中的极限交换。

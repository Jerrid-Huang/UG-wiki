# 含参量积分与 Gamma 函数

把 $u$ 固定时对 $x$ 积分，积分值成为 $u$ 的函数 $\varphi(u)=\int_a^b f(x,u)\,\mathrm{d}x$ 或 $\int_a^{+\infty}f(x,u)\,\mathrm{d}x$。本页回答这种函数何时连续、可导，以及极限、求导与积分何时可以交换；所需条件分别是闭矩形上的一致连续与含参反常积分的一致收敛。最后用这些工具建立 $\Gamma$ 与 $\mathrm{B}$ 函数的递推、凸性和彼此表示。

!!! tip "前置与后续"
    前置：[连续性与收敛性](continuity-convergence.md) 的一致连续与一致收敛，[Riemann 积分与重积分](riemann-integral.md) 的累次积分与换元，[反常积分](improper-integrals.md) 的收敛判别，[一元函数积分学](../calculus/single-variable-integral.md) 的分部积分。后续：$\Gamma$ 在特殊函数中的用法见[特殊函数](../math-physics/special-functions.md)，参数积分与 Fourier 变换的联系见[$L^p$ 空间与 Fourier 变换](../real-analysis/lp-fourier.md)，数值求积的逼近基础见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 含参变量的常义积分

设 $f$ 在闭矩形上连续，固定 $u$ 时积分存在；接下来考察 $\varphi$ 继承 $f$ 的连续性与可微性。

!!! abstract "定义 1.1（含参变量的常义积分）"
    设 $I=[a,b]\times[\alpha,\beta]$，$f$ 在 $I$ 上连续。对 $u\in[\alpha,\beta]$ 记 $\varphi(u)=\int_a^b f(x,u)\,\mathrm{d}x$，称它为含参变量 $u$ 的常义积分；若 $[a,b]$ 无界或对某个 $u$，$f(\cdot,u)$ 无界，相应积分称为含参变量的反常积分。

这里 $u$ 是参数，积分值随 $u$ 变化；$[a,b]$ 有限且 $f$ 有界时是常义积分。

!!! abstract "定理 1.1（连续性）"
    在上述条件下，$\varphi(u)$ 在 $[\alpha,\beta]$ 上连续；即对每个 $u_0\in[\alpha,\beta]$ 有 $\lim_{u\to u_0}\int_a^b f(x,u)\,\mathrm{d}x=\int_a^b f(x,u_0)\,\mathrm{d}x$。

??? note "证明"
    **要证**：$\varphi$ 在 $[\alpha,\beta]$ 上连续。
    
    **已知**：$I$ 是闭矩形，$f$ 在 $I$ 上连续，因而一致连续；固定 $u$ 时 $f(\cdot,u)$ 在 $[a,b]$ 上可积。
    
    **第一步（一致连续给出 $\delta$）**：任给 $\varepsilon>0$，取 $\delta>0$，使 $|(x,u)-(x',u')|<\delta$ 时 $|f(x,u)-f(x',u')|<\varepsilon/(b-a)$；当 $b=a$ 时积分恒为零。
    
    **第二步（积分估计）**：当 $|u-u_0|<\delta$ 时，对一切 $x\in[a,b]$ 有 $|f(x,u)-f(x,u_0)|<\varepsilon/(b-a)$，故 $|\varphi(u)-\varphi(u_0)|\le\int_a^b|f(x,u)-f(x,u_0)|\,\mathrm{d}x<\varepsilon$。
    
    **结论**：$\varphi$ 在 $u_0$ 连续；由 $u_0$ 的任意性，$\varphi$ 在 $[\alpha,\beta]$ 上连续。$\square$

!!! abstract "定理 1.2（积分号下求导）"
    若 $f$ 与 $f_u=\partial f/\partial u$ 都在 $I$ 上连续，则 $\varphi$ 在 $[\alpha,\beta]$ 上可微，且 $\varphi'(u)=\int_a^b f_u(x,u)\,\mathrm{d}x$。

??? note "证明"
    **要证**：对每个 $u_0\in[\alpha,\beta]$，$\varphi'(u_0)=\int_a^b f_u(x,u_0)\,\mathrm{d}x$。
    
    **已知**：$f,f_u$ 在闭矩形 $I$ 上连续，故 $f_u$ 一致连续；对固定 $x$，$u\mapsto f(x,u)$ 满足中值定理的条件。
    
    **第一步（中值定理）**：取 $h\ne0$ 使 $u_0+h\in[\alpha,\beta]$，则 $\frac{f(x,u_0+h)-f(x,u_0)}{h}=f_u(x,u_0+\theta_xh)$，其中 $\theta_x\in(0,1)$。
    
    **第二步（积分并令 $h\to0$）**：于是 $\frac{\varphi(u_0+h)-\varphi(u_0)}{h}=\int_a^b f_u(x,u_0+\theta_xh)\,\mathrm{d}x$；由 $f_u$ 一致连续，$h\to0$ 时右端趋于 $\int_a^b f_u(x,u_0)\,\mathrm{d}x$。
    
    **结论**：$\varphi'(u_0)=\int_a^b f_u(x,u_0)\,\mathrm{d}x$；求导与积分可以交换。$\square$

!!! abstract "定理 1.3（积分次序交换）"
    若 $f$ 在 $I$ 上连续，则 $\int_\alpha^\beta\left(\int_a^b f(x,u)\,\mathrm{d}x\right)\mathrm{d}u=\int_a^b\left(\int_\alpha^\beta f(x,u)\,\mathrm{d}u\right)\mathrm{d}x$。

??? note "证明"
    **要证**：上式两端相等。
    
    **已知**：$f$ 在 $I$ 上连续；定理 1.1、定理 1.2。
    
    **第一步（构造两个原函数）**：令 $g(t)=\int_\alpha^t\varphi(u)\,\mathrm{d}u$，$h(t)=\int_a^b\psi(x,t)\,\mathrm{d}x$，其中 $\psi(x,t)=\int_\alpha^t f(x,u)\,\mathrm{d}u$。由定理 1.1，$g'(t)=\varphi(t)$；$\psi$ 与 $\psi_t=f(x,t)$ 连续，由定理 1.2，$h'(t)=\int_a^b f(x,t)\,\mathrm{d}x=\varphi(t)$。
    
    **第二步（同起点）**：于是 $g-h$ 为常数；又 $g(\alpha)=h(\alpha)=0$，故 $g(\beta)=h(\beta)$，即 $\int_\alpha^\beta\varphi(u)\,\mathrm{d}u=\int_a^b\left(\int_\alpha^\beta f(x,u)\,\mathrm{d}u\right)\mathrm{d}x$。
    
    **结论**：积分次序可以交换。$\square$

## 2. 含参反常积分的一致收敛

上限为 $+\infty$ 时，$\varphi(u)=\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 的收敛性可能依赖 $u$；逐点收敛不足以保证 $\varphi$ 连续，必须要求截断积分以同一速度收敛。

!!! abstract "定义 2.1（一致收敛）"
    设对每个 $u\in[\alpha,\beta]$，积分 $\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 都收敛。若对任意 $\varepsilon>0$，存在只依赖 $\varepsilon$ 的 $A_0>a$，使对一切 $A>A_0$ 与一切 $u\in[\alpha,\beta]$ 都有 $\left|\int_A^{+\infty}f(x,u)\,\mathrm{d}x\right|<\varepsilon$，则称该积分在 $[\alpha,\beta]$ 上一致收敛。

与逐点收敛的差别是 $A_0$ 必须对一切 $u$ 通用。

!!! abstract "定理 2.1（Cauchy 准则）"
    积分 $\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛，当且仅当对任意 $\varepsilon>0$ 存在 $A_0>a$，使对任意 $A',A''>A_0$ 与一切 $u\in[\alpha,\beta]$ 都有 $\left|\int_{A'}^{A''}f(x,u)\,\mathrm{d}x\right|<\varepsilon$。

??? note "证明"
    **要证**：定义 2.1 与 Cauchy 条件等价。
    
    **已知**：每个固定 $u$ 的积分收敛，故普通 Cauchy 准则可用。
    
    **第一步（一致收敛推出 Cauchy 条件）**：由定义 2.1 取 $A_0$，使 $A>A_0$ 时 $\left|\int_A^{+\infty}f(x,u)\,\mathrm{d}x\right|<\varepsilon/2$ 对一切 $u$ 成立；则 $A',A''>A_0$ 时 $\left|\int_{A'}^{A''}f(x,u)\,\mathrm{d}x\right|\le\left|\int_{A'}^{+\infty}f\right|+\left|\int_{A''}^{+\infty}f\right|<\varepsilon$。
    
    **第二步（Cauchy 条件推出一致收敛）**：固定 $u$，由普通 Cauchy 准则得积分收敛；再令 $A''\to+\infty$，得 $\left|\int_{A'}^{+\infty}f(x,u)\,\mathrm{d}x\right|\le\varepsilon$ 对一切 $u$ 成立，故一致收敛。
    
    **结论**：两种说法等价；它把「对每个 $u$ 取不同的 $A_0$」换成「一个 $A_0$ 适用于所有 $u$」。$\square$

!!! abstract "定理 2.2（Weierstrass 判别法）"
    设 $f$ 在 $[a,+\infty)\times[\alpha,\beta]$ 上连续。若存在 $[a,+\infty)$ 上连续的非负函数 $F$，使 $\int_a^{+\infty}F(x)\,\mathrm{d}x$ 收敛，且对充分大的 $x$ 与一切 $u\in[\alpha,\beta]$ 都有 $|f(x,u)|\le F(x)$，则 $\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛。

??? note "证明"
    **要证**：Cauchy 条件成立。
    
    **已知**：$\int_a^{+\infty}F$ 收敛，$|f(x,u)|\le F(x)$ 对充分大的 $x$ 与一切 $u$ 成立。
    
    **第一步（取共同阈值）**：任给 $\varepsilon>0$，由 $F$ 积分的 Cauchy 准则取 $A_0$，使它同时大于 $|f|\le F$ 成立的范围，并使 $A',A''>A_0$ 时 $\int_{A'}^{A''}F(x)\,\mathrm{d}x<\varepsilon$。
    
    **第二步（放缩到 $F$）**：对 $A',A''>A_0$ 与一切 $u$，$\left|\int_{A'}^{A''}f(x,u)\,\mathrm{d}x\right|\le\int_{A'}^{A''}|f(x,u)|\,\mathrm{d}x\le\int_{A'}^{A''}F(x)\,\mathrm{d}x<\varepsilon$；由定理 2.1，积分一致收敛。$\square$

## 3. 一致收敛积分的性质

一致收敛把截断积分 $\int_a^A f(x,u)\,\mathrm{d}x$ 关于 $A$ 的极限变成关于 $u$ 的一致极限，于是连续、积分与求导三种运算可以同极限交换。

!!! abstract "定理 3.1（极限函数的连续性）"
    若 $f$ 在 $[a,+\infty)\times[\alpha,\beta]$ 上连续，且 $\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛，则 $\varphi(u)=\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上连续。

??? note "证明"
    **要证**：对任意 $u_0\in[\alpha,\beta]$，$\lim_{u\to u_0}\varphi(u)=\varphi(u_0)$。
    
    **已知**：积分一致收敛；对任意 $A>a$，$f$ 在 $[a,A]\times[\alpha,\beta]$ 上一致连续。
    
    **第一步（截断尾项）**：由一致收敛取 $A_0>a$，使 $A>A_0$ 时 $\left|\int_A^{+\infty}f(x,u)\,\mathrm{d}x\right|<\varepsilon/3$ 对一切 $u$ 成立；取定 $A_1>A_0$。
    
    **第二步（有限区间上估计）**：由 $[a,A_1]\times[\alpha,\beta]$ 上的一致连续性取 $\delta>0$，使 $|u-u_0|<\delta$ 时 $|f(x,u)-f(x,u_0)|<\varepsilon/(3(A_1-a))$ 对一切 $x\in[a,A_1]$ 成立；于是 $|\varphi(u)-\varphi(u_0)|\le\int_a^{A_1}|f(x,u)-f(x,u_0)|\,\mathrm{d}x+\varepsilon/3+\varepsilon/3<\varepsilon$。
    
    **结论**：$\varphi$ 在 $u_0$ 连续，从而在 $[\alpha,\beta]$ 上连续。$\square$

!!! abstract "定理 3.2（积分次序交换）"
    设 $[\alpha,\beta]$ 有界，$f$ 在 $[a,+\infty)\times[\alpha,\beta]$ 上连续，$\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛，则 $\int_\alpha^\beta\left(\int_a^{+\infty}f(x,u)\,\mathrm{d}x\right)\mathrm{d}u=\int_a^{+\infty}\left(\int_\alpha^\beta f(x,u)\,\mathrm{d}u\right)\mathrm{d}x$。

??? note "证明"
    **要证**：两个累次积分相等。
    
    **已知**：$[\alpha,\beta]$ 有界，$f$ 连续，积分一致收敛；定理 1.3、定理 1.1。
    
    **第一步（有限截断交换）**：对 $A>a$，由定理 1.3 得 $\int_\alpha^\beta\left(\int_a^A f(x,u)\,\mathrm{d}x\right)\mathrm{d}u=\int_a^A\left(\int_\alpha^\beta f(x,u)\,\mathrm{d}u\right)\mathrm{d}x$。
    
    **第二步（令 $A\to+\infty$）**：记 $F(A,u)=\int_a^A f(x,u)\,\mathrm{d}x$。由一致收敛，$F(A,\cdot)$ 在 $[\alpha,\beta]$ 上一致收敛于 $\varphi$，故 $\int_\alpha^\beta F(A,u)\,\mathrm{d}u\to\int_\alpha^\beta\varphi(u)\,\mathrm{d}u$；右端为 $\int_a^A H(x)\,\mathrm{d}x$，其中 $H(x)=\int_\alpha^\beta f(x,u)\,\mathrm{d}u$ 连续。令 $A\to+\infty$ 即得结论。$\square$

!!! abstract "定理 3.3（积分号下求导）"
    设 $f$ 与 $f_u$ 都在 $[a,+\infty)\times[\alpha,\beta]$ 上连续，对每个 $u\in[\alpha,\beta]$ 积分 $\varphi(u)=\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 收敛，且 $\int_a^{+\infty}f_u(x,u)\,\mathrm{d}x$ 在 $[\alpha,\beta]$ 上一致收敛，则 $\varphi$ 在 $[\alpha,\beta]$ 上可微且 $\varphi'(u)=\int_a^{+\infty}f_u(x,u)\,\mathrm{d}x$。

??? note "证明"
    **要证**：$\varphi'(u)=\psi(u):=\int_a^{+\infty}f_u(x,u)\,\mathrm{d}x$。
    
    **已知**：$f,f_u$ 连续；$\varphi$ 逐点有定义；$\int_a^{+\infty}f_u$ 一致收敛；定理 1.2、定理 3.1。
    
    **第一步（有限截断的导数）**：对 $A>a$ 记 $\varphi_A(u)=\int_a^A f(x,u)\,\mathrm{d}x$；由定理 1.2，$\varphi_A'(u)=\int_a^A f_u(x,u)\,\mathrm{d}x$，它关于 $u$ 连续。
    
    **第二步（导数一致收敛）**：由 $\int_a^{+\infty}f_u$ 一致收敛，$\varphi_A'$ 在 $[\alpha,\beta]$ 上一致收敛于 $\psi$。
    
    **第三步（积分后取极限）**：对 $u,u_0\in[\alpha,\beta]$，$\varphi_A(u)=\varphi_A(u_0)+\int_{u_0}^u\varphi_A'(t)\,\mathrm{d}t$；令 $A\to+\infty$，利用 $\varphi_A(u_0)\to\varphi(u_0)$ 与 $\varphi_A'\rightrightarrows\psi$ 得 $\varphi(u)=\varphi(u_0)+\int_{u_0}^u\psi(t)\,\mathrm{d}t$；由定理 3.1，$\psi$ 连续。
    
    **结论**：$\varphi'=\psi$，即求导与积分可以交换。$\square$

## 4. Gamma 函数

含参反常积分 $\int_0^{+\infty}t^{s-1}e^{-t}\,\mathrm{d}t$ 的收敛性只由两端决定；下面的工具给出 $\Gamma$ 的光滑性、递推与对数凸性。

!!! abstract "定义 4.1（Gamma 函数）"
    对 $s>0$ 定义 $\Gamma(s)=\int_0^{+\infty}t^{s-1}e^{-t}\,\mathrm{d}t$。在 $t=0$ 附近被积函数为 $O(t^{s-1})$，故积分当且仅当 $s>0$ 时收敛。

条件 $s>0$ 由 $t=0$ 端的 $t^{s-1}$ 决定，$t\to+\infty$ 端由 $e^{-t}$ 压制。

!!! abstract "定理 4.1（光滑性）"
    $\Gamma$ 在 $(0,+\infty)$ 上有各阶连续导数，且对 $n\ge0$，$\Gamma^{(n)}(s)=\int_0^{+\infty}t^{s-1}(\ln t)^ne^{-t}\,\mathrm{d}t$。

??? note "证明"
    **要证**：对任意 $n\ge0$ 与 $s>0$，上式成立且各阶导数连续。
    
    **已知**：定义 4.1；定理 2.2、定理 3.1、定理 3.3。
    
    **第一步（拆区间并换元）**：把积分拆成 $[0,1]$ 与 $[1,+\infty)$；在 $[0,1]$ 段令 $t=1/x$，化为 $\int_1^{+\infty}x^{-s-1}e^{-1/x}\,\mathrm{d}x$。
    
    **第二步（紧参数区间上的一致控制）**：任取 $0<\delta<M$；当 $s\in[\delta,M]$ 时，两段的被积函数及其对 $s$ 的 $n$ 阶导数分别被 $x^{-\delta-1}(1+|\ln x|)^n$ 与 $t^{M-1}(1+|\ln t|)^ne^{-t}$ 控制，二者在 $[1,+\infty)$ 上可积；由定理 2.2，相应积分关于 $s$ 一致收敛。
    
    **第三步（逐次求导）**：由定理 3.3 逐次在积分号下求导，得到 $\Gamma^{(n)}$ 的公式；由定理 3.1，各阶导数连续。由于 $\delta,M$ 任意，结论在 $(0,+\infty)$ 上成立。$\square$

!!! abstract "定理 4.2（递推与凸性）"
    (1) $\Gamma(s)>0$，$\Gamma(1)=1$；(2) $\Gamma(s+1)=s\Gamma(s)$，特别地 $\Gamma(n+1)=n!$（$n\in\mathbb{N}$）；(3) $\ln\Gamma$ 在 $(0,+\infty)$ 上凸。

??? note "证明"
    **要证**：三条性质。
    
    **已知**：定义 4.1；定理 4.1；分部积分；Cauchy–Schwarz 不等式。
    
    **第一步（正性与初值）**：被积函数为正，故 $\Gamma(s)>0$；$\Gamma(1)=\int_0^{+\infty}e^{-t}\,\mathrm{d}t=1$。
    
    **第二步（递推公式）**：分部积分得 $\Gamma(s+1)=\int_0^{+\infty}t^se^{-t}\,\mathrm{d}t=[-t^se^{-t}]_0^{+\infty}+s\int_0^{+\infty}t^{s-1}e^{-t}\,\mathrm{d}t=s\Gamma(s)$；反复使用即得 $\Gamma(n+1)=n!$。
    
    **第三步（中点对数凸性）**：对 $s_1,s_2>0$，取 $h_1(t)=t^{(s_1-1)/2}e^{-t/2}$、$h_2(t)=t^{(s_2-1)/2}e^{-t/2}$；由 $\int(h_1-\lambda h_2)^2\ge0$（$\lambda\in\mathbb{R}$）的判别式得 $\left(\int h_1h_2\right)^2\le\int h_1^2\int h_2^2$，即 $\Gamma\left(\frac{s_1+s_2}{2}\right)\le\Gamma(s_1)^{1/2}\Gamma(s_2)^{1/2}$，故 $\ln\Gamma$ 中点凸。
    
    **第四步（由中点凸到凸）**：由定理 4.1，$\ln\Gamma$ 连续；对二进有理权重 $m/2^k$（$k\ge1$，$0\le m\le2^k$）反复用中点不等式，再由连续性取极限，得 $\ln\Gamma(\theta s_1+(1-\theta)s_2)\le\theta\ln\Gamma(s_1)+(1-\theta)\ln\Gamma(s_2)$（$0<\theta<1$），即凸性。$\square$

!!! abstract "推论 4.1（$\Gamma(1/2)$）"
    $\Gamma(1/2)=\sqrt{\pi}$；从而 $\int_0^{+\infty}e^{-x^2}\,\mathrm{d}x=\sqrt{\pi}/2$。

??? note "证明"
    **要证**：两式成立。
    
    **已知**：定义 4.1；换元 $t=x^2$；[Riemann 积分与重积分](riemann-integral.md) 的 Fubini 定理与极坐标换元。
    
    **第一步（圆盘夹逼）**：记 $I=\int_0^{+\infty}e^{-x^2}\,\mathrm{d}x$，$I_R=\int_0^R e^{-x^2}\,\mathrm{d}x$。由 Fubini 定理 $I_R^2=\iint_{[0,R]^2}e^{-(x^2+y^2)}\,\mathrm{d}x\,\mathrm{d}y$；正方形介于半径 $R$ 与 $\sqrt2R$ 的四分之一圆盘之间，故 $\frac{\pi}{4}(1-e^{-R^2})\le I_R^2\le\frac{\pi}{4}(1-e^{-2R^2})$，令 $R\to+\infty$ 得 $I^2=\pi/4$，$I=\sqrt{\pi}/2$。
    
    **第二步（换元）**：$\Gamma(1/2)=\int_0^{+\infty}t^{-1/2}e^{-t}\,\mathrm{d}t$；令 $t=x^2$，得 $\Gamma(1/2)=2I=\sqrt{\pi}$。
    
    **结论**：两式成立。$\square$

## 5. Beta 函数与 Dirichlet 积分

$\mathrm{B}$ 函数把两个正参数打包进有限区间上的瑕积分；对称性与递推来自换元与分部积分，而与 $\Gamma$ 的关系则是二重积分换元的结果。

!!! abstract "定义 5.1（Beta 函数）"
    对 $p>0,q>0$ 定义 $\mathrm{B}(p,q)=\int_0^1t^{p-1}(1-t)^{q-1}\,\mathrm{d}t$；两端 $t=0,1$ 的收敛分别要求 $p>0,q>0$。

它是有限区间上的瑕积分，$p>0$、$q>0$ 分别保证 $t=0$ 与 $t=1$ 两端收敛。

!!! abstract "定理 5.1（对称性与递推）"
    $\mathrm{B}(p,q)=\mathrm{B}(q,p)$；$\mathrm{B}(p+1,q)=\frac{p}{p+q}\mathrm{B}(p,q)$；$\mathrm{B}(p+1,q+1)=\frac{pq}{(p+q)(p+q+1)}\mathrm{B}(p,q)$。

??? note "证明"
    **要证**：三个等式。
    
    **已知**：定义 5.1；换元 $t=1-u$；分部积分。
    
    **第一步（对称性）**：令 $t=1-u$，得 $\mathrm{B}(p,q)=\int_0^1u^{q-1}(1-u)^{p-1}\,\mathrm{d}u=\mathrm{B}(q,p)$。
    
    **第二步（递推）**：由 $(1-t)^{q-1}=(1-t)^q+t(1-t)^{q-1}$ 得 $\mathrm{B}(p,q)=\mathrm{B}(p,q+1)+\mathrm{B}(p+1,q)$；对 $\mathrm{B}(p,q+1)$ 分部积分得 $\mathrm{B}(p,q+1)=\frac{q}{p}\mathrm{B}(p+1,q)$，故 $\mathrm{B}(p+1,q)=\frac{p}{p+q}\mathrm{B}(p,q)$；同理 $\mathrm{B}(p,q+1)=\frac{q}{p+q}\mathrm{B}(p,q)$，再用一次即得 $\mathrm{B}(p+1,q+1)=\frac{pq}{(p+q)(p+q+1)}\mathrm{B}(p,q)$。$\square$

!!! abstract "定理 5.2（$\mathrm{B}$ 与 $\Gamma$ 的关系）"
    对 $p,q>0$，$\mathrm{B}(p,q)=\frac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}$。

??? note "证明"
    **要证**：$\mathrm{B}(p,q)=\frac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}$。
    
    **已知**：定义 4.1、定义 5.1；非负函数的 Fubini 定理（[乘积测度与重积分](../real-analysis/product-measure.md)）；换元 $t=ru$、$s=r(1-u)$。
    
    **第一步（乘积写成二重积分）**：$\Gamma(p)\Gamma(q)=\int_0^{+\infty}\int_0^{+\infty}t^{p-1}s^{q-1}e^{-(t+s)}\,\mathrm{d}t\,\mathrm{d}s$。
    
    **第二步（换元分离）**：令 $t=ru$、$s=r(1-u)$（$r>0$，$0<u<1$，Jacobi 行列式为 $r$），得 $\int_0^{+\infty}r^{p+q-1}e^{-r}\,\mathrm{d}r\int_0^1u^{p-1}(1-u)^{q-1}\,\mathrm{d}u=\Gamma(p+q)\mathrm{B}(p,q)$。$\square$

!!! abstract "定理 5.3（Dirichlet 积分·三角形式）"
    对 $p,q>0$，$\int_0^{\pi/2}\sin^{2p-1}\theta\cos^{2q-1}\theta\,\mathrm{d}\theta=\frac12\mathrm{B}(p,q)=\frac{\Gamma(p)\Gamma(q)}{2\Gamma(p+q)}$；等价地，当 $\alpha,\beta>-\frac12$ 时，$\int_0^{\pi/2}\sin^{2\alpha}\theta\cos^{2\beta}\theta\,\mathrm{d}\theta=\frac12\mathrm{B}(\alpha+\frac12,\beta+\frac12)$。

??? note "证明"
    **要证**：第一个等式。
    
    **已知**：定义 5.1；定理 5.2；换元 $t=\sin^2\theta$。
    
    **第一步（换元）**：由 $t=\sin^2\theta$，$\mathrm{d}t=2\sin\theta\cos\theta\,\mathrm{d}\theta$，故 $\sin^{2p-1}\theta\cos^{2q-1}\theta\,\mathrm{d}\theta=\frac12t^{p-1}(1-t)^{q-1}\,\mathrm{d}t$。
    
    **第二步（对应区间）**：$\theta$ 从 $0$ 到 $\pi/2$ 对应 $t$ 从 $0$ 到 $1$，故积分为 $\frac12\mathrm{B}(p,q)=\frac{\Gamma(p)\Gamma(q)}{2\Gamma(p+q)}$；取 $p=q=1/2$ 得 $\mathrm{B}(1/2,1/2)=\pi$。$\square$

## 例题

!!! example "例 1.1（交换次序计算积分）"
    计算 $I=\int_0^1\frac{x^b-x^a}{\ln x}\,\mathrm{d}x$（$0<a<b$，$x=1$ 处按极限补充定义）。

??? note "解答"
    **解**：由 $\frac{x^b-x^a}{\ln x}=\int_a^b x^u\,\mathrm{d}u$ 得 $I=\int_0^1\left(\int_a^b x^u\,\mathrm{d}u\right)\mathrm{d}x$。
    
    **第一步（验证条件）**：$f(x,u)=x^u$ 在 $[0,1]\times[a,b]$ 上连续（$x=0$ 处取 $0$），由定理 1.3 可交换积分次序。
    
    **第二步（计算）**：$I=\int_a^b\left(\int_0^1x^u\,\mathrm{d}x\right)\mathrm{d}u=\int_a^b\frac{\mathrm{d}u}{u+1}=\ln\frac{b+1}{a+1}$。$\square$

!!! example "例 5.1（Beta 与 Gamma 计算）"
    计算 $\int_0^{\pi/2}\sin^5x\cos^6x\,\mathrm{d}x$。

??? note "解答"
    **解**：在定理 5.3 中取 $2p-1=5$、$2q-1=6$，即 $p=3$、$q=7/2$，原积分 $=\frac12\mathrm{B}(3,7/2)=\frac{\Gamma(3)\Gamma(7/2)}{2\Gamma(13/2)}$。
    
    **第一步（由递推求值）**：由定理 4.2 与推论 4.1，$\Gamma(3)=2$、$\Gamma(7/2)=\frac{15}{8}\sqrt{\pi}$、$\Gamma(13/2)=\frac{10395}{64}\sqrt{\pi}$。
    
    **第二步（代入）**：原积分 $=\frac12\cdot\frac{2\cdot(15\sqrt{\pi}/8)}{10395\sqrt{\pi}/64}=\frac{8}{693}$。$\square$

## 习题

1. 利用 $\int_0^1x^{\eta-1}\,\mathrm{d}x=1/\eta$（$\eta>0$）计算 $\int_0^1x^{\eta-1}(\ln x)^m\,\mathrm{d}x$（$m$ 为正整数），并说明可在积分号下求导的理由。
2. 举例说明定理 3.1 中「$\int_a^{+\infty}f(x,u)\,\mathrm{d}x$ 一致收敛」不能去掉。

??? note "习题答案"
    **1.** 作 $x=e^{-t}$ 得 $F(\eta)=\int_0^1x^{\eta-1}\,\mathrm{d}x=\int_0^{+\infty}e^{-\eta t}\,\mathrm{d}t$。对固定 $[\delta,M]\subset(0,+\infty)$，$\partial_\eta^me^{-\eta t}=(-t)^me^{-\eta t}$ 被 $t^me^{-\delta t}$ 控制，它在 $[0,+\infty)$ 上可积，故由定理 2.2、定理 3.3 可逐次在积分号下求导，得 $F^{(m)}(\eta)=(-1)^m\int_0^{+\infty}t^me^{-\eta t}\,\mathrm{d}t=(-1)^mm!/\eta^{m+1}$；再由 $x=e^{-t}$ 换回，得 $\int_0^1x^{\eta-1}(\ln x)^m\,\mathrm{d}x=(-1)^mm!/\eta^{m+1}$。
    
    **2.** 取 $f(x,u)=ue^{-ux}$（$x\ge0$，$0\le u\le1$）。对 $u>0$，$\int_0^{+\infty}ue^{-ux}\,\mathrm{d}x=1$；在 $u=0$ 处积分为 $0$，故 $\varphi$ 在 $0$ 不连续。对任意 $A>0$，$\int_A^{+\infty}ue^{-ux}\,\mathrm{d}x=e^{-Au}\to1$（$u\to0^+$），故积分不一致收敛；被去掉的假设正是一致收敛。

## 相关页面

- [数学分析](index.md)：本区页面分工、阅读顺序与记号约定。
- [Fourier 分析](fourier-analysis.md)：$\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x$ 与含参积分的极限交换在 Fourier 变换中的形态。
- [乘积测度与重积分](../real-analysis/product-measure.md)：非负函数的 Fubini 定理，是定理 5.2 中二重积分的依据。

# Fourier 级数与偏微分方程

分离变量法（separation of variables）把偏微分方程拆成一个关于空间变量的特征值问题与若干关于时间的常微分方程，再用特征函数展开初始条件。这条线索的一端是 Fourier 级数，另一端是热方程与波动方程。本页先建立周期函数的正交展开与收敛条件，再讨论正弦级数与余弦级数，最后用分离变量导出两类方程的级数解，并说明边界条件如何决定特征函数族。

!!! tip "前置与后续"
    前置：[高阶线性方程](ode-higher-order.md) 的常系数方程与叠加原理、[线性方程组](ode-systems.md) 的特征值观点，以及三角函数的正交性与分部积分。后续：更一般的特征值理论见[边值问题与 Sturm–Liouville](ode-boundary-value.md)，分离变量与特殊函数见[分离变量法](../math-physics/separation.md)，定解条件的物理来源见[数学物理方程与定解问题](../math-physics/pde-modeling.md)；本区目录是[常微分方程](index.md)。

## 1. 周期函数与 Fourier 级数

许多物理量随时间周期变化：交流电、机械振动、乐音。若驱动项 $f(t)$ 周期变化，求解 $x''+\omega_0^2x=f(t)$ 的一种策略是把 $f$ 分解为不同频率的正弦与余弦，再由叠加原理相加各频率的响应。问题于是变成：任意周期函数能否展开成三角级数，系数如何计算。

!!! abstract "定义 1.1（Fourier 级数与 Fourier 系数）"
    设 $f$ 在 $[-L,L]$ 上可积，并作 $2L$-周期延拓。称形式级数

    $$f(t)\sim\frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos\frac{n\pi t}{L}+b_n\sin\frac{n\pi t}{L}\right)$$

    为 $f$ 的 **Fourier 级数**（Fourier series），其中

    $$a_n=\frac{1}{L}\int_{-L}^{L}f(t)\cos\frac{n\pi t}{L}\,\mathrm{d}t,\qquad b_n=\frac{1}{L}\int_{-L}^{L}f(t)\sin\frac{n\pi t}{L}\,\mathrm{d}t.$$

    记号 $\sim$ 表示形式展开，级数未必收敛到 $f$；系数由 $f$ 在三角函数系上的投影确定。

!!! abstract "定理 1.1（三角函数的正交性）"
    对正整数 $m,n$，有

    $$\int_{-L}^{L}\cos\frac{m\pi t}{L}\cos\frac{n\pi t}{L}\,\mathrm{d}t=L\delta_{mn},\qquad \int_{-L}^{L}\sin\frac{m\pi t}{L}\sin\frac{n\pi t}{L}\,\mathrm{d}t=L\delta_{mn},$$

    $$\int_{-L}^{L}\sin\frac{m\pi t}{L}\cos\frac{n\pi t}{L}\,\mathrm{d}t=0,\qquad \int_{-L}^{L}1\,\mathrm{d}t=2L,$$

    其中 $\delta_{mn}=1$（$m=n$）、$\delta_{mn}=0$（$m\ne n$）。

??? note "证明"
    **要证**：同频正弦（或余弦）的乘积积分为 $L$，不同频的乘积积分为零，正弦与余弦的乘积积分为零。

    **已知**：积化和差公式；对非零整数 $k$，$\int_{-L}^{L}\cos\frac{k\pi t}{L}\,\mathrm{d}t=0$ 与 $\int_{-L}^{L}\sin\frac{k\pi t}{L}\,\mathrm{d}t=0$。

    **第一步（化积为和）**：由

    $$\cos A\cos B=\frac{\cos(A-B)+\cos(A+B)}{2},\qquad \sin A\sin B=\frac{\cos(A-B)-\cos(A+B)}{2},$$

    $$\sin A\cos B=\frac{\sin(A+B)+\sin(A-B)}{2},$$

    取 $A=m\pi t/L$、$B=n\pi t/L$，把待求积分化为整周期上的余弦或正弦积分。

    **第二步（不同频）**：当 $m\ne n$ 时，$m\pm n$ 是非零整数，右端每一项在 $[-L,L]$ 上积分为零。

    **第三步（同频）**：当 $m=n$ 时，$\cos(A-B)=1$ 的积分为 $2L$，其余项积分为零，故两个同频积分为 $L$；正弦与余弦的乘积是奇函数，积分为零。

    **结论**：三角函数系在 $[-L,L]$ 上两两正交；把定义 1.1 的展开式与各基函数相乘积分，其余项消失，即可读出相应系数。$\square$

## 2. Fourier 级数的收敛与逐项运算

定义 1.1 只给出形式展开。级数在哪些点收敛、能否逐项求导或积分，决定展开式何时可以当作等式使用。

!!! abstract "定义 2.1（分段连续与分段光滑）"
    若 $[a,b]$ 可被有限个点 $a=t_0<t_1<\cdots<t_k=b$ 分成若干小区间，$f$ 在每个开区间 $(t_{j-1},t_j)$ 内连续，且所有单侧极限 $f(t_j+)$、$f(t_j-)$ 存在且有限，则称 $f$ 在 $[a,b]$ 上**分段连续**（piecewise continuous）。若进一步 $f$ 除有限个点外可导且 $f'$ 分段连续，则称 $f$ **分段光滑**（piecewise smooth）。

!!! abstract "定理（Fourier 级数的收敛性）"
    设 $f$ 是 $2L$-周期分段光滑函数，则它的 Fourier 级数对每个 $t$ 都收敛，且

    $$\frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos\frac{n\pi t}{L}+b_n\sin\frac{n\pi t}{L}\right)=\frac{f(t-)+f(t+)}{2}.$$

    特别地，若 $f$ 在 $t$ 处连续，右端就是 $f(t)$。

!!! abstract "定理（逐项求导与逐项积分）"
    设 $f$ 连续、$2L$-周期且分段光滑，$f'$ 也分段光滑。则 $f$ 的 Fourier 级数可以逐项求导，所得级数在 $f'$ 连续的点收敛到 $f'(t)$；Fourier 级数总可以逐项积分，积分后的级数收敛到 $\int f(t)\,\mathrm{d}t$ 加一个常数。

收敛并不意味着一致收敛：在跳跃点附近，部分和会出现 Gibbs 现象（Gibbs phenomenon），过冲峰值不随项数增加而消失，只被压缩到更窄的邻域。逐项求导的连续性前提也不能省：若 $f$ 有跳跃，逐项求导所得级数的通项一般不趋于零，级数发散；逐项积分会提高光滑性，因而总是安全。系数衰减速度也反映光滑性：$f$ 分段光滑但有不连续点时 $a_n,b_n=\mathcal{O}(1/n)$；若 $f$ 连续且 $f'$ 分段光滑，则 $a_n,b_n=\mathcal{O}(1/n^2)$。

## 3. 正弦级数与余弦级数

很多边值问题只在 $[0,L]$ 上给出函数，并要求端点处取零值或零导数。把函数作奇延拓或偶延拓，就可以用完整的 Fourier 级数，但展开式中只剩正弦项或只剩余弦项。

!!! abstract "定义 3.1（奇延拓与偶延拓）"
    设 $f$ 定义在 $[0,L]$ 上。令 $F_{\mathrm{odd}}(t)=f(t)$（$0\le t\le L$），$F_{\mathrm{odd}}(t)=-f(-t)$（$-L<t<0$），再作 $2L$-周期延拓，称 $F_{\mathrm{odd}}$ 为 $f$ 的**奇周期延拓**（odd periodic extension）；把第二式改为 $F_{\mathrm{even}}(t)=f(-t)$，得到**偶周期延拓**（even periodic extension）。为保证奇延拓在 $t=0$ 与 $t=\pm L$ 处连续，要求 $f(0)=f(L)=0$。

!!! abstract "定理 3.1（正弦级数与余弦级数）"
    设 $f$ 在 $[0,L]$ 上分段光滑。则奇周期延拓的 Fourier 级数为**正弦级数**

    $$F_{\mathrm{odd}}(t)\sim\sum_{n=1}^{\infty}b_n\sin\frac{n\pi t}{L},\qquad b_n=\frac{2}{L}\int_{0}^{L}f(t)\sin\frac{n\pi t}{L}\,\mathrm{d}t,$$

    偶周期延拓的 Fourier 级数为**余弦级数**

    $$F_{\mathrm{even}}(t)\sim\frac{a_0}{2}+\sum_{n=1}^{\infty}a_n\cos\frac{n\pi t}{L},\qquad a_n=\frac{2}{L}\int_{0}^{L}f(t)\cos\frac{n\pi t}{L}\,\mathrm{d}t.$$

??? note "证明"
    **要证**：奇函数的余弦系数为零，偶函数的正弦系数为零，剩余系数可用 $[0,L]$ 上的积分表示。

    **已知**：奇函数在对称区间上积分为零；偶函数在对称区间上的积分等于 $[0,L]$ 上积分的两倍；奇函数与偶函数之积为奇函数，两个奇函数之积为偶函数。

    **第一步（奇函数）**：若 $f$ 为奇函数，则 $f(t)\cos\frac{n\pi t}{L}$ 为奇函数，故 $a_n=0$（包括 $a_0$）；$f(t)\sin\frac{n\pi t}{L}$ 为偶函数，故 $b_n=\frac{2}{L}\int_{0}^{L}f\sin\frac{n\pi t}{L}\,\mathrm{d}t$。

    **第二步（偶函数）**：若 $f$ 为偶函数，则 $f(t)\sin\frac{n\pi t}{L}$ 为奇函数，故 $b_n=0$；$f(t)\cos\frac{n\pi t}{L}$ 为偶函数，故 $a_n=\frac{2}{L}\int_{0}^{L}f\cos\frac{n\pi t}{L}\,\mathrm{d}t$。

    **结论**：奇延拓只含正弦项，偶延拓只含余弦项，系数只需在 $[0,L]$ 上积分。$\square$

这些级数不是新的展开，而是边值问题的特征函数展开：端点取零 $X(0)=X(L)=0$ 给出正弦型特征函数，端点导数为零 $X'(0)=X'(L)=0$ 给出余弦型特征函数。

!!! abstract "定理 3.2（一维边值问题的特征值）"
    对 $X''+\lambda X=0$，$0<x<L$：

    1. 若 $X(0)=X(L)=0$，则特征值为 $\lambda_n=\left(\frac{n\pi}{L}\right)^2$，特征函数 $X_n(x)=\sin\frac{n\pi x}{L}$，$n=1,2,\dots$；
    2. 若 $X'(0)=X'(L)=0$，则特征值为 $\lambda_n=\left(\frac{n\pi}{L}\right)^2$，特征函数 $X_n(x)=\cos\frac{n\pi x}{L}$，$n=0,1,2,\dots$，其中 $X_0=1$ 对应 $\lambda_0=0$。

??? note "证明"
    **要证**：端点取零时仅有 $\lambda=(n\pi/L)^2$ 与 $X=\sin\frac{n\pi x}{L}$ 构成非零解；端点导数为零时还要多出零特征值与 $X=\cos\frac{n\pi x}{L}$。

    **已知**：$X''+\lambda X=0$ 的通解按 $\lambda<0$、$\lambda=0$、$\lambda>0$ 分别为双曲、线性、三角形式；$\sinh\mu L\ne0$（$\mu>0$）。

    **第一步（$\lambda\le0$）**：写 $\lambda=-\mu^2$（$\mu>0$），则 $X=A\cosh\mu x+B\sinh\mu x$。$X(0)=0$ 给 $A=0$，$X(L)=0$ 给 $B\sinh\mu L=0$，故 $B=0$；导数为零时 $X'=A\mu\sinh\mu x+B\mu\cosh\mu x$，由 $X'(0)=X'(L)=0$ 同样得 $A=B=0$。$\lambda=0$ 时 $X=Ax+B$：端点取零迫使 $A=B=0$，端点导数为零只迫使 $A=0$，故 $X=1$ 是零特征函数。

    **第二步（$\lambda>0$，端点取零）**：写 $\lambda=\mu^2$，$X=A\cos\mu x+B\sin\mu x$。$X(0)=0$ 给 $A=0$；$X(L)=0$ 且 $B\ne0$ 要求 $\sin\mu L=0$，即 $\mu L=n\pi$，于是 $\lambda=(n\pi/L)^2$，$X=\sin(n\pi x/L)$。

    **第三步（$\lambda>0$，端点导数为零）**：$X'=-A\mu\sin\mu x+B\mu\cos\mu x$。$X'(0)=0$ 给 $B=0$；$X'(L)=0$ 且 $A\ne0$ 得 $\sin\mu L=0$，故 $X=\cos(n\pi x/L)$。

    **结论**：端点取零问题的特征值为 $(n\pi/L)^2$、特征函数 $\sin(n\pi x/L)$；端点导数为零问题另有 $\lambda_0=0$ 与 $X_0=1$。$\square$

## 4. 分离变量与热方程

!!! abstract "定义 4.1（一维热方程与定解条件）"
    设 $u(x,t)$ 为杆上位置 $x$ 在时刻 $t$ 的温度，$k>0$ 为热扩散系数。称

    $$u_t=ku_{xx},\qquad 0<x<L,\ t>0$$

    为**一维热方程**（one-dimensional heat equation）。两端保持零温对应 Dirichlet 条件 $u(0,t)=u(L,t)=0$；两端绝热对应 Neumann 条件 $u_x(0,t)=u_x(L,t)=0$；初始温度分布为 $u(x,0)=f(x)$。

热方程是线性齐次的，叠加原理成立且保持齐次边界条件；物理来源与定解条件的提法见[数学物理方程与定解问题](../math-physics/pde-modeling.md)。分离变量的思路是先找出足够多的「积木」解 $u_n=X_n(x)T_n(t)$，再用线性组合匹配初始条件。

!!! abstract "定理 4.1（热方程 Dirichlet 问题的级数解）"
    设 $f$ 在 $[0,L]$ 上连续、分段光滑且 $f(0)=f(L)=0$，其正弦级数为 $f(x)=\sum_{n\ge1}b_n\sin\frac{n\pi x}{L}$。则热方程 Dirichlet 问题

    $$u_t=ku_{xx},\quad u(0,t)=u(L,t)=0,\quad u(x,0)=f(x)$$

    的解为

    $$u(x,t)=\sum_{n=1}^{\infty}b_n\sin\frac{n\pi x}{L}\mathrm{e}^{-n^2\pi^2kt/L^2}.$$

??? note "推导"
    **目标**：由 $u(x,t)=X(x)T(t)$ 与齐次边界条件导出热方程 Dirichlet 问题的级数解。

    **已知**：叠加原理对热方程成立且保持齐次边界条件；定理 3.2 给出 $X''+\lambda X=0$、$X(0)=X(L)=0$ 的特征值与特征函数；$T$ 不恒为零。

    **第一步（分离变量）**：代入 $u_t=ku_{xx}$ 得 $XT'=kX''T$，两边除以 $kXT$ 得

    $$\frac{T'}{kT}=\frac{X''}{X}=-\lambda.$$

    左端只依赖 $t$、右端只依赖 $x$，故公共值为常数 $-\lambda$；于是 $X''+\lambda X=0$，$T'+\lambda kT=0$。

    **第二步（定特征值）**：边界条件化为 $X(0)=X(L)=0$。由定理 3.2，$\lambda_n=(n\pi/L)^2$，$X_n=\sin\frac{n\pi x}{L}$，相应 $T_n=\mathrm{e}^{-\lambda_nkt}$。

    **第三步（叠加并定系数）**：叠加得 $u=\sum_{n\ge1}b_n\sin\frac{n\pi x}{L}\mathrm{e}^{-n^2\pi^2kt/L^2}$；令 $t=0$，由 $f$ 的正弦级数定出 $b_n=\frac{2}{L}\int_0^Lf(x)\sin\frac{n\pi x}{L}\,\mathrm{d}x$。

    **结论**：$u(x,t)=\sum_{n\ge1}b_n\sin\frac{n\pi x}{L}\mathrm{e}^{-n^2\pi^2kt/L^2}$，其中 $b_n$ 是 $f$ 的正弦系数。$\square$

解的长期行为一目了然：$n=1$ 的项衰减最慢，时间尺度为 $L^2/(\pi^2k)$，其余项指数更快衰减，因此 $t\to\infty$ 时 $u\to0$，杆最终达到两端温度。这也解释了为什么初始分布的高频细节消失得比低频轮廓快。

## 5. 波动方程

!!! abstract "定义 5.1（一维波动方程与定解条件）"
    设 $y(x,t)$ 为弦上位置 $x$ 在时刻 $t$ 的横向位移，$a>0$ 为波速。称

    $$y_{tt}=a^2y_{xx},\qquad 0<x<L,\ t>0$$

    为**一维波动方程**（one-dimensional wave equation）。两端固定对应 $y(0,t)=y(L,t)=0$；初始位移与初始速度分别为 $y(x,0)=f(x)$、$y_t(x,0)=g(x)$。

与热方程不同，波动方程在时间方向是二阶的，需要两个初始条件，且解不耗散：能量守恒使振动持续。分离变量的步骤相同，但时间方程变成 $T''+a^2\lambda T=0$，给出振荡而不是衰减。

!!! abstract "定理 5.1（波动方程初边值问题的级数解）"
    设 $f,g$ 在 $[0,L]$ 上连续、分段光滑，$f(0)=f(L)=g(0)=g(L)=0$，并展开为

    $$f(x)=\sum_{n\ge1}c_n\sin\frac{n\pi x}{L},\qquad g(x)=\sum_{n\ge1}b_n\sin\frac{n\pi x}{L}.$$

    则波动方程初边值问题的解为

    $$y(x,t)=\sum_{n=1}^{\infty}\sin\frac{n\pi x}{L}\left(c_n\cos\frac{n\pi at}{L}+\frac{L}{n\pi a}b_n\sin\frac{n\pi at}{L}\right).$$

??? note "推导"
    **目标**：用分离变量与叠加，把初始位移和初始速度分别满足的两个齐次问题合并为定理 5.1 的级数。

    **已知**：叠加原理对波动方程成立且保持齐次边界条件；定理 3.2 给出空间特征函数；$f,g$ 的正弦级数系数分别为 $c_n,b_n$。

    **第一步（分离变量）**：令 $y=XT$，代入 $y_{tt}=a^2y_{xx}$ 得

    $$\frac{T''}{a^2T}=\frac{X''}{X}=-\lambda,$$

    故 $X''+\lambda X=0$，$T''+\lambda a^2T=0$。

    **第二步（空间特征值）**：两端固定给 $X(0)=X(L)=0$，由定理 3.2 得 $\lambda_n=(n\pi/L)^2$，$X_n=\sin\frac{n\pi x}{L}$；时间方程化为 $T''+(n\pi a/L)^2T=0$，故

    $$T_n(t)=A_n\cos\frac{n\pi at}{L}+B_n\sin\frac{n\pi at}{L}.$$

    **第三步（叠加与初始条件）**：由 $y(x,0)=f(x)$ 得 $A_n=c_n$；由 $y_t(x,0)=g(x)$ 得 $B_n\frac{n\pi a}{L}=b_n$，即 $B_n=\frac{Lb_n}{n\pi a}$。

    **结论**：$y(x,t)=\sum_{n\ge1}\sin\frac{n\pi x}{L}\left(c_n\cos\frac{n\pi at}{L}+\frac{Lb_n}{n\pi a}\sin\frac{n\pi at}{L}\right)$。$\square$

在无界弦上，分离变量不再适用，但波动方程仍可用行波法求解。令 $\xi=x-at$、$\eta=x+at$，方程化为 $y_{\xi\eta}=0$，通解为两个行波之和。

!!! abstract "定理 5.2（d'Alembert 公式）"
    设 $f\in C^2(\mathbb{R})$，$g\in C^1(\mathbb{R})$，则无界弦初值问题 $y_{tt}=a^2y_{xx}$、$y(x,0)=f(x)$、$y_t(x,0)=g(x)$ 的解为

    $$y(x,t)=\frac{f(x-at)+f(x+at)}{2}+\frac{1}{2a}\int_{x-at}^{x+at}g(s)\,\mathrm{d}s.$$

??? note "证明"
    **要证**：满足初值的解必为 $\Phi(x-at)+\Psi(x+at)$，代入初值后合成为定理中的 d'Alembert 公式。

    **已知**：$f\in C^2(\mathbb{R})$、$g\in C^1(\mathbb{R})$，故下面用到的导数都存在；$y_{\xi\eta}=0$ 蕴含 $y=\Phi(\xi)+\Psi(\eta)$。

    **第一步（化方程）**：令 $\xi=x-at$、$\eta=x+at$。由链式法则，

    $$y_{tt}=a^2\left(y_{\xi\xi}-2y_{\xi\eta}+y_{\eta\eta}\right),\qquad y_{xx}=y_{\xi\xi}+2y_{\xi\eta}+y_{\eta\eta},$$

    故 $y_{tt}=a^2y_{xx}$ 等价于 $y_{\xi\eta}=0$。

    **第二步（行波分解）**：由 $y_{\xi\eta}=0$ 得 $y=\Phi(\xi)+\Psi(\eta)=\Phi(x-at)+\Psi(x+at)$。

    **第三步（代入初值）**：由 $y(x,0)=f(x)$ 与 $y_t(x,0)=g(x)$ 得

    $$\Phi(x)+\Psi(x)=f(x),\qquad -a\Phi'(x)+a\Psi'(x)=g(x).$$

    对第二式积分得 $\Psi(x)-\Phi(x)=\frac{1}{a}\int_{x_0}^{x}g(s)\,\mathrm{d}s+C$；与第一式联立解出 $\Phi,\Psi$，再令 $x$ 分别取 $x-at$ 与 $x+at$ 相加，常数 $C$ 抵消，即得 d'Alembert 公式。

    **结论**：解是两个相反方向传播的行波之和，初始位移平分为两半向两侧传播，初始速度的积分叠加在行波上。$\square$

## 例题

!!! example "例 6.1（锯齿波的 Fourier 级数）"
    设 $f(t)=t$（$-\pi<t\le\pi$），再作 $2\pi$-周期延拓，求其 Fourier 级数。

??? note "解答"
    **解**：$L=\pi$。$f$ 是奇函数，故 $a_n=0$（包括 $a_0=0$）。对 $n\ge1$，

    $$b_n=\frac{1}{\pi}\int_{-\pi}^{\pi}t\sin(nt)\,\mathrm{d}t=\frac{2}{\pi}\int_{0}^{\pi}t\sin(nt)\,\mathrm{d}t=\frac{2}{\pi}\left[-\frac{t\cos(nt)}{n}\Big|_{0}^{\pi}+\frac{1}{n}\int_{0}^{\pi}\cos(nt)\,\mathrm{d}t\right].$$

    第二项积分为零，而 $\cos(n\pi)=(-1)^n$，故 $b_n=\frac{2(-1)^{n+1}}{n}$。于是

    $$f(t)\sim 2\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n}\sin(nt)=2\sin t-\sin 2t+\frac{2}{3}\sin 3t-\cdots.$$

    在跳跃点 $t=\pm\pi$ 处级数收敛到 $0=\frac{f(\pi-)+f(-\pi+)}{2}$，与收敛定理一致。$\square$

!!! example "例 6.2（热方程的初值问题）"
    设 $u_t=u_{xx}$（$0<x<\pi$，$t>0$），$u(0,t)=u(\pi,t)=0$，$u(x,0)=100\sin3x$。求 $u(x,t)$，并求最大温度降到初始最大值一半所需的时间。

??? note "解答"
    **解**：初值已经是正弦级数的一项：$b_3=100$，其余 $b_n=0$。由定理 4.1，

    $$u(x,t)=100\mathrm{e}^{-9t}\sin3x.$$

    初始最大温度为 $100$（在 $x=\pi/6$ 与 $x=5\pi/6$ 处）。令 $100\mathrm{e}^{-9t}=50$，得 $t=\frac{\ln 2}{9}\approx0.077$。代回验证满足方程、边界与初值。$\square$

## 习题

1. 求 $f(t)=|t|$（$-\pi\le t\le\pi$）的 Fourier 级数。
2. 用 d'Alembert 公式求 $y_{tt}=y_{xx}$、$y(x,0)=0$、$y_t(x,0)=\cos x$ 的解。

??? note "习题答案"
    **1.** $|t|$ 为偶函数，故 $b_n=0$，且

    $$a_0=\frac{1}{\pi}\int_{-\pi}^{\pi}|t|\,\mathrm{d}t=\pi,\qquad a_n=\frac{2}{\pi}\int_{0}^{\pi}t\cos(nt)\,\mathrm{d}t=\frac{2\left((-1)^n-1\right)}{\pi n^2}.$$

    于是 $|t|\sim\frac{\pi}{2}-\frac{4}{\pi}\sum_{k=1}^{\infty}\frac{\cos((2k-1)t)}{(2k-1)^2}$。

    **2.** 取 $f=0$、$g(x)=\cos x$、$a=1$，由定理 5.2，

    $$y(x,t)=\frac{1}{2}\int_{x-t}^{x+t}\cos s\,\mathrm{d}s=\frac{\sin(x+t)-\sin(x-t)}{2}=\cos x\sin t.$$

## 相关页面

- 先修：[高阶线性方程](ode-higher-order.md) 的叠加原理、[线性方程组](ode-systems.md) 的特征值观点与[一阶方程](ode-first-order.md) 的初等求解。
- 后续：[边值问题与 Sturm–Liouville](ode-boundary-value.md) 把第 3 节的特征值问题推广到变系数、带权情形；[分离变量法](../math-physics/separation.md) 与[数学物理方程与定解问题](../math-physics/pde-modeling.md) 承接模型与边界条件。
- 相关与目录：[拉普拉斯变换](../math-physics/laplace-transform.md) 与[常微分方程数值解](../numerical-analysis/ode.md) 提供另两条求解路线；本区目录是[常微分方程](index.md)。

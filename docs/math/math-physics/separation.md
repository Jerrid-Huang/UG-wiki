# 分离变量法

分离变量法（separation of variables）又称 Fourier 级数法，是求解有界区域上混合问题与边值问题最常用的方法。它的核心是把偏微分方程的解写成几个一元函数的乘积，从而把偏微分方程化为常微分方程与本征值问题；再把本征函数叠加成级数，用初始条件确定系数。本页以有界弦与细杆为例说明这一流程，并介绍一般的 Sturm–Liouville 理论与非齐次问题的处理。

!!! tip "前置与后续"
    前置：[数学物理方程与定解问题](pde-modeling.md)中的三类方程、定解条件与叠加原理；Fourier 级数的基本知识。后续：[特殊函数](special-functions.md)讨论圆柱域与球域中分离变量导出的 Bessel 方程与 Legendre 方程；更一般的解法见[积分变换方法与 Green 函数](integral-transform.md)。正交展开的数值视角可参考[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 分离变量法的一般步骤

考虑齐次线性偏微分方程与齐次边界条件。设未知函数为 $u(x,t)$，先寻找形如

$$u(x,t)=X(x)T(t)$$

的非零特解，称为**分离变量解**（separated solution）。把它代入方程并除以 $X(x)T(t)$，可使等式一端只含 $x$、另一端只含 $t$。由于 $x,t$ 是独立变量，两端必须等于同一常数，通常记作 $-\lambda$，$\lambda$ 称为**分离常数**（separation constant）。于是偏微分方程被拆成一个关于 $X$ 的常微分方程（连同边界条件构成**本征值问题**）和一个关于 $T$ 的常微分方程。

完整流程可归纳为四步：

1. 分离变量，得到本征值问题；
2. 解本征值问题，求出全部本征值 $\lambda_n$ 与本征函数 $X_n(x)$；
3. 对每个 $n$ 解出 $T_n(t)$，由叠加原理写出级数 $u=\sum_n X_n(x)T_n(t)$；
4. 利用初始条件与 Fourier 级数系数公式确定叠加系数。

对振动问题，叠加后的级数可统一写成

$$u(x,t)=\sum_{n=1}^{\infty}X_n(x)\bigl(A_n\cos\omega_n t+B_n\sin\omega_n t\bigr),\qquad \omega_n=a\sqrt{\lambda_n}.$$

!!! abstract "定义 1.1（分离变量法）"
    设 $L$ 是线性偏微分算子，$u$ 满足齐次方程 $Lu=0$ 与齐次边界条件。若存在非零函数 $X(x),T(t)$ 使 $u=X(x)T(t)$ 满足方程与边界条件，则称这种解法为**分离变量法**（separation of variables）。把 $u=\sum_n X_n(x)T_n(t)$ 代入并逐项求导，再比较各项系数，是该方法的标准操作；其合法性由级数的一致收敛性保证。

分离常数 $\lambda$ 的取值不是任意的，它由边界条件决定；这正是本征值问题出现在分离变量法中的原因。

分离变量法的适用前提是方程与边界条件都是线性齐次的。若方程非齐次或边界条件非齐次，需要先作齐次化处理（见第 4 节）；若区域不是矩形、圆柱形或球形等可分离区域，则通常要改用积分变换或 Green 函数方法。

常见的齐次边界条件对应不同的本征函数系：

- 两端固定：$X_n(x)=\sin\dfrac{n\pi x}{l}$，$\lambda_n=\left(\dfrac{n\pi}{l}\right)^2$；
- 两端自由：$X_n(x)=\cos\dfrac{n\pi x}{l}$，$\lambda_n=\left(\dfrac{n\pi}{l}\right)^2$（$n=0,1,2,\dots$）；
- 一端固定、一端自由：$X_n(x)=\sin\dfrac{(2n-1)\pi x}{2l}$，$\lambda_n=\left(\dfrac{(2n-1)\pi}{2l}\right)^2$。

矩形区域上的 Laplace 方程 $u_{xx}+u_{yy}=0$ 是直角坐标分离变量的另一个基本例子：设 $u=X(x)Y(y)$，得 $X''/X=-Y''/Y=-\lambda$，即 $X''+\lambda X=0$ 与 $Y''-\lambda Y=0$。四条边上的边界条件决定 $\lambda$ 的取值，解出的本征函数再按另一方向叠加成 Fourier 级数。

## 2. 有界弦的自由振动

考虑两端固定的均匀弦的自由振动：

$$u_{tt}=a^2u_{xx}\quad(0<x<l,\ t>0),\qquad u(0,t)=u(l,t)=0,$$

初始条件为 $u(x,0)=\varphi(x)$，$u_t(x,0)=\psi(x)$。设 $u=X(x)T(t)$，代入方程得

$$\frac{T''}{a^2T}=\frac{X''}{X}=-\lambda.$$

由此得到 $T''+a^2\lambda T=0$ 与

$$X''+\lambda X=0,\qquad X(0)=X(l)=0.$$

!!! abstract "定理 2.1（弦振动本征值问题）"
    边值问题 $X''+\lambda X=0$，$X(0)=X(l)=0$ 的非零解只存在于
    
    $$\lambda_n=\left(\frac{n\pi}{l}\right)^2,\qquad X_n(x)=\sin\frac{n\pi x}{l},\qquad n=1,2,\dots$$
    
    这些 $\lambda_n$ 称为**本征值**（eigenvalue，教材亦作固有值），$X_n$ 称为相应的**本征函数**（eigenfunction）。

??? note "推导"
    **目标**：求边值问题 $X''+\lambda X=0$、$X(0)=X(l)=0$ 的全部本征值与本征函数，即证明非零解只出现在 $\lambda_n=(n\pi/l)^2$、$X_n(x)=\sin(n\pi x/l)$。
    
    分三种情形讨论。若 $\lambda<0$，记 $\lambda=-\mu^2$（$\mu>0$），则 $X=A\mathrm{e}^{\mu x}+B\mathrm{e}^{-\mu x}$。由 $X(0)=0$ 得 $A+B=0$，由 $X(l)=0$ 得 $A\mathrm{e}^{\mu l}+B\mathrm{e}^{-\mu l}=0$，两式迫使 $A=B=0$，无非零解。
    
    若 $\lambda=0$，则 $X=Ax+B$，$X(0)=X(l)=0$ 同样给出 $A=B=0$。
    
    若 $\lambda>0$，记 $\lambda=\mu^2$（$\mu>0$），则 $X=A\cos\mu x+B\sin\mu x$。$X(0)=0$ 给出 $A=0$；$X(l)=0$ 要求 $B\sin\mu l=0$。要得到非零解必须 $B\ne0$，故 $\sin\mu l=0$，即 $\mu l=n\pi$，于是 $\lambda_n=(n\pi/l)^2$，$X_n(x)=\sin(n\pi x/l)$。$\square$

!!! abstract "定理 2.2（有界弦自由振动的级数解）"
    若 $\varphi\in C^3[0,l]$，$\psi\in C^2[0,l]$ 且满足 $\varphi(0)=\varphi(l)=\psi(0)=\psi(l)=\varphi''(0)=\varphi''(l)=0$，则两端固定弦的自由振动混合问题 $u_{tt}=a^2u_{xx}$（$0<x<l$，$t>0$）、$u(0,t)=u(l,t)=0$、$u(x,0)=\varphi(x)$、$u_t(x,0)=\psi(x)$ 的解为
    
    $$u(x,t)=\sum_{n=1}^{\infty}\left(a_n\cos\frac{n\pi at}{l}+b_n\sin\frac{n\pi at}{l}\right)\sin\frac{n\pi x}{l},$$
    
    其中
    
    $$a_n=\frac{2}{l}\int_0^l\varphi(\xi)\sin\frac{n\pi\xi}{l}\,\mathrm{d}\xi,\qquad b_n=\frac{2}{n\pi a}\int_0^l\psi(\xi)\sin\frac{n\pi\xi}{l}\,\mathrm{d}\xi.$$

级数的每一项称为一个**驻波**（standing wave），其角频率为 $\omega_n=n\pi a/l$。最低频率 $\omega_1=\pi a/l$ 称为**基频**（fundamental frequency），其余 $\omega_n=n\omega_1$ 称为**倍频**（harmonics）。这说明弦的固有频率由弦长、张力与线密度决定，与初始条件无关；初始条件只决定各驻波的振幅与相位。

同一段弦振动也可用达朗贝尔公式写成左、右行波的叠加。行波解便于讨论波的传播与依赖区域，驻波解便于分析频谱与共振；两种描述由三角恒等式相联系，是同一个解的两种分解方式。

上述级数解称为**形式解**（formal solution）：推导时只做了形式运算，没有逐项验证求导的合法性。当初始函数足够光滑且满足相容性条件时，级数绝对一致收敛并可逐项求导，形式解就是古典解；当初始函数只有平方可积性时，级数在平方平均意义下收敛，给出的是**广义解**（generalized solution）。

## 3. 本征值问题与 Sturm–Liouville 理论

!!! abstract "定义 3.1（Sturm–Liouville 方程）"
    形如
    
    $$\frac{\mathrm{d}}{\mathrm{d}x}\left(p(x)\frac{\mathrm{d}y}{\mathrm{d}x}\right)+q(x)y+\lambda w(x)y=0$$
    
    的二阶常微分方程称为 **Sturm–Liouville 方程**（Sturm–Liouville equation），其中 $p>0$、$w>0$，$w$ 称为**权函数**（weight function）。若区间 $[a,b]$ 有限且 $p,w$ 在端点附近也为正，则称为**正则**的；若 $p$ 或 $w$ 在端点为零，则称为**奇异**的，此时常需附加有界性（自然边界条件）。

!!! abstract "定理 3.1（Sturm–Liouville 定理）"
    对正则 Sturm–Liouville 问题，若附加第一、二、三类齐次边界条件，则：
    
    1. 本征值 $\lambda_1<\lambda_2<\cdots$ 为实数，且 $\lambda_n\to+\infty$；每个本征值对应一个线性无关的本征函数；
    2. 不同本征值对应的本征函数带权正交：$\displaystyle\int_a^b w(x)y_m(x)y_n(x)\,\mathrm{d}x=0$（$m\ne n$）；
    3. 本征函数系在带权平方可积函数空间中完备：满足边界条件的函数 $f$ 可按 $\{y_n\}$ 展开为绝对且一致收敛的广义 Fourier 级数。

??? note "证明"
    **要证**：第 2 条（正交性），即当 $\lambda_m\ne\lambda_n$ 时 $\displaystyle\int_a^b w(x)y_m(x)y_n(x)\,\mathrm{d}x=0$；第 1、3 条本页不证。
    
    设 $y_m,y_n$ 分别满足
    
    $$(py_m')'+qy_m+\lambda_m wy_m=0,\qquad (py_n')'+qy_n+\lambda_n wy_n=0.$$
    
    第一式乘 $y_n$、第二式乘 $y_m$ 后相减，得
    
    $$\bigl[y_n(py_m')-y_m(py_n')\bigr]'=(\lambda_m-\lambda_n)wy_my_n.$$
    
    从 $a$ 到 $b$ 积分，左端由微积分基本定理等于 $\bigl[y_n(py_m')-y_m(py_n')\bigr]_a^b$。由 $y_m,y_n$ 满足同一组齐次边界条件可知该边界项为零，于是
    
    $$(\lambda_m-\lambda_n)\int_a^b w(x)y_m(x)y_n(x)\,\mathrm{d}x=0.$$
    
    当 $\lambda_m\ne\lambda_n$ 时即得正交性。$\square$

Sturm–Liouville 理论是分离变量法的理论基础：它保证展开系数的唯一性，也说明为什么本征函数系能像 Fourier 正弦系一样充当“坐标轴”。弦振动、细杆热传导以及圆柱、球域中的 Bessel 方程与 Legendre 方程，都是它的特例。

例如 Bessel 方程 $x^2y''+xy'+(x^2-\nu^2)y=0$ 可写成 Sturm–Liouville 形式，取 $p=x$、$w=x$、$q=-\nu^2/x$；Legendre 方程取 $p=1-x^2$、$w=1$，在端点 $x=\pm1$ 处 $p=0$，属于奇异情形，需要附加有界性条件。这两种奇异本征值问题将在[特殊函数](special-functions.md)中详细讨论。

## 4. 非齐次问题

!!! abstract "定理 4.1（本征函数展开法）"
    设齐次边界条件对应的本征函数系为 $\{X_n(x)\}$，本征值为 $\{\lambda_n\}$。对非齐次方程
    
    $$u_t=a^2u_{xx}+f(x,t)$$
    
    令 $u=\sum_n T_n(t)X_n(x)$，$f=\sum_n f_n(t)X_n(x)$，代入方程并比较系数，得
    
    $$T_n'(t)+a^2\lambda_nT_n(t)=f_n(t),\qquad T_n(0)=\varphi_n,$$
    
    其中 $\varphi_n$ 是初始函数按 $\{X_n\}$ 展开的系数。解出每个 $T_n$ 后代回级数即得解。波动方程情形的方程改为 $T_n''+a^2\lambda_nT_n=f_n$，并需两个初始条件。

??? note "推导"
    **目标**：把非齐次方程 $u_t=a^2u_{xx}+f(x,t)$ 化为关于 $T_n(t)$ 的常微分方程 $T_n'+a^2\lambda_nT_n=f_n(t)$ 与初值 $T_n(0)=\varphi_n$。
    
    将 $u=\sum_n T_nX_n$ 与 $f=\sum_n f_nX_n$ 代入 $u_t=a^2u_{xx}+f$，得
    
    $$\sum_n\bigl[T_n'+a^2\lambda_nT_n-f_n\bigr]X_n(x)=0.$$
    
    由本征函数系的完备性与线性无关性，每个方括号都必须为零，否则该级数不可能在所有 $x$ 上恒等于零。初始条件 $u(x,0)=\varphi(x)=\sum_n\varphi_nX_n(x)$ 逐项比较即得 $T_n(0)=\varphi_n$。$\square$

本征函数展开法的收敛性依赖于本征函数系的完备性。对正则 Sturm–Liouville 问题，只要源项 $f$ 与初始函数满足定理 3.1 的条件，展开级数就绝对一致收敛；若源项只在平方可积意义下给定，则所得解应理解为广义解。

!!! abstract "定理 4.2（非齐次边界条件的齐次化）"
    若边界条件非齐次，先找一个满足同样边界条件的已知函数 $w(x,t)$（例如关于 $x$ 的一次函数），令 $v=u-w$。则 $v$ 满足齐次边界条件，但方程右端增加 $Lw$ 项；再用定理 4.1 求解 $v$，最后 $u=v+w$。

对非齐次波动方程还可使用齐次化原理：把外力 $f(x,t)$ 看作连续作用的冲量，先解零初始条件的齐次方程，再把冲量响应对时间积分。两种方法与叠加原理是一致的。

例如 $u(0,t)=U_1$、$u(l,t)=U_2$ 时，取

$$w(x)=U_1+\frac{U_2-U_1}{l}x,$$

则 $w_{xx}=0$，代换 $v=u-w$ 后 $v$ 满足齐次边界条件，方程中的源项保持不变。若边界条件随时间变化，则 $w$ 也取为 $t$ 的函数，此时 $v$ 的方程会多出 $w_t$ 项。

## 例题

!!! example "例 2.1（有界弦的驻波解）"
    两端固定弦长 $l$，初位移 $u(x,0)=\sin\dfrac{3\pi x}{l}$，初速度 $u_t(x,0)=0$。求弦的自由振动。

??? note "解答"
    由定理 2.2，$\varphi(x)=\sin(3\pi x/l)$ 的 Fourier 展开只有 $n=3$ 一项，系数 $a_3=1$，其余 $a_n=0$；$\psi\equiv0$ 给出所有 $b_n=0$。因此
    
    $$u(x,t)=\cos\frac{3\pi at}{l}\sin\frac{3\pi x}{l}.$$
    
    这是三阶驻波，节点为 $x=kl/3$（$k=0,1,2,3$），弦以角频率 $3\pi a/l$ 振动。$\square$

!!! example "例 2.2（细杆的热传导）"
    长为 $l$ 的均匀细杆，两端温度保持为零，初始温度处处为常数 $u_0$。求杆内温度分布 $u(x,t)$。

??? note "解答"
    定解问题为 $u_t=a^2u_{xx}$，$u(0,t)=u(l,t)=0$，$u(x,0)=u_0$。本征函数为 $\sin(n\pi x/l)$，设
    
    $$u(x,t)=\sum_{n=1}^{\infty}T_n(t)\sin\frac{n\pi x}{l}.$$
    
    代入方程得 $T_n'+a^2(n\pi/l)^2T_n=0$，故 $T_n(t)=T_n(0)\mathrm{e}^{-a^2n^2\pi^2t/l^2}$。初始条件给出
    
    $$T_n(0)=\frac{2}{l}\int_0^l u_0\sin\frac{n\pi x}{l}\,\mathrm{d}x=\frac{2u_0}{n\pi}\bigl(1-\cos n\pi\bigr)=\begin{cases}\dfrac{4u_0}{n\pi},&n=1,3,5,\dots,\\ 0,&n=2,4,6,\dots.\end{cases}$$
    
    因此
    
    $$u(x,t)=\frac{4u_0}{\pi}\sum_{k=0}^{\infty}\frac{1}{2k+1}\exp\left(-\frac{a^2(2k+1)^2\pi^2t}{l^2}\right)\sin\frac{(2k+1)\pi x}{l}.$$
    
    当 $t\to\infty$ 时 $u\to0$，与两端恒为零的边界条件一致。$\square$

!!! example "例 2.3（非齐次热传导方程）"
    求解 $u_t=a^2u_{xx}+Q\sin\dfrac{\pi x}{l}$（$0<x<l$，$t>0$），$u(0,t)=u(l,t)=0$，$u(x,0)=0$，其中 $Q$ 为常数。

??? note "解答"
    本征函数为 $\sin(n\pi x/l)$，源项只含 $n=1$ 的项：$f_1(t)=Q$，其余 $f_n=0$。由定理 4.1，
    
    $$T_1'+a^2\left(\frac{\pi}{l}\right)^2T_1=Q,\qquad T_1(0)=0,$$
    
    解得 $T_1(t)=\dfrac{Q}{a^2\pi^2/l^2}\left(1-\mathrm{e}^{-a^2\pi^2t/l^2}\right)$，其余 $T_n\equiv0$。故
    
    $$u(x,t)=\frac{Ql^2}{a^2\pi^2}\left(1-\mathrm{e}^{-a^2\pi^2t/l^2}\right)\sin\frac{\pi x}{l}.$$
    
    当 $t\to\infty$ 时得到稳态解 $u_*=\dfrac{Ql^2}{a^2\pi^2}\sin\dfrac{\pi x}{l}$，它满足 $-a^2u_*^{''}=Q\sin(\pi x/l)$。$\square$

## 习题

1. 求解 $u_t=a^2u_{xx}$（$0<x<l$），$u(0,t)=u(l,t)=0$，$u(x,0)=\sin\dfrac{\pi x}{l}+2\sin\dfrac{3\pi x}{l}$。
2. 求本征值问题 $X''+\lambda X=0$，$X'(0)=X'(l)=0$ 的全部本征值与本征函数。
3. 求解 $u_{tt}=a^2u_{xx}$（$0<x<l$），$u(0,t)=u(l,t)=0$，$u(x,0)=0$，$u_t(x,0)=\sin\dfrac{2\pi x}{l}$。
4. 说明为什么非齐次边界条件不能直接分离变量，并写出将 $u(0,t)=0$、$u(l,t)=U_0$ 齐次化的代换。

??? note "习题答案"
    **1.** 由叠加原理，解为两个驻波之和：$u=\mathrm{e}^{-a^2\pi^2t/l^2}\sin\dfrac{\pi x}{l}+2\mathrm{e}^{-9a^2\pi^2t/l^2}\sin\dfrac{3\pi x}{l}$。
    
    **2.** 当 $\lambda=0$ 时 $X=1$ 是非零解；当 $\lambda>0$ 时 $X=A\cos\mu x+B\sin\mu x$，$X'(0)=X'(l)=0$ 给出 $B=0$、$\sin\mu l=0$，故 $\lambda_n=(n\pi/l)^2$，$X_n=\cos(n\pi x/l)$（$n=0,1,2,\dots$）。
    
    当 $\lambda<0$ 时，设 $\lambda=-\mu^2$，则 $X=A\mathrm{e}^{\mu x}+B\mathrm{e}^{-\mu x}$，由 $X'(0)=X'(l)=0$ 同样得到 $A=B=0$，故没有负本征值。
    
    **3.** 初始速度只含 $n=2$ 项，$b_2=\dfrac{l}{2\pi a}$，故 $u(x,t)=\dfrac{l}{2\pi a}\sin\dfrac{2\pi at}{l}\sin\dfrac{2\pi x}{l}$。
    
    **4.** 分离变量要求边界条件齐次，否则 $X(0)T(t)=0$ 与 $X(l)T(t)=U_0$ 无法对所有 $t$ 同时成立。可令 $w(x)=U_0x/l$，作代换 $v=u-w$，则 $v(0,t)=v(l,t)=0$。

## 相关页面

- 先修：[数学物理方程与定解问题](pde-modeling.md)、[拉普拉斯变换](laplace-transform.md)
- 后续：[特殊函数](special-functions.md)、[积分变换方法与 Green 函数](integral-transform.md)
- 正交展开：[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)
- 数值方法：[常微分方程数值解](../numerical-analysis/ode.md)

## 教材出处

教材：*数学物理方法*（严镇军），第 9 章“分离变量法”，PDF p.233–265。

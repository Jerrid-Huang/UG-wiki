# 分离变量法

分离变量法（separation of variables）又称 Fourier 级数法，用于求解有界区域上的混合问题与边值问题。它把解写成一元函数的乘积，将偏微分方程化为常微分方程，由齐次边界条件定出分离常数（separation constant），再叠加成级数并用初始条件定系数。本页先给四步流程，再解两端固定弦的振动问题，随后引入 Sturm–Liouville 理论并处理非齐次问题。

!!! tip "前置与后续"
    前置：[数学物理方程与定解问题](pde-modeling.md)中的三类典型方程、定解条件与叠加原理；Fourier 级数见 [Fourier 分析](../analysis/fourier-analysis.md)。后续：[特殊函数](special-functions.md)与[积分变换方法与 Green 函数](integral-transform.md)。本区目录是[数学物理方法](index.md)。

## 1. 分离变量的基本步骤

本节先限定方法的适用条件，再把分离变量写成可重复执行的步骤；分离常数由齐次边界条件定值，这正是本征值问题（eigenvalue problem）出现的根源。

!!! abstract "定义 1.1（分离变量解与分离常数）"
    设 $u(x,t)$ 满足齐次线性偏微分方程与齐次边界条件。若存在非零一元函数 $X(x)$ 与 $T(t)$，使 $u=X(x)T(t)$ 满足方程与边界条件，则称 $u$ 为**分离变量解**（separated solution）。代入并除以 $X(x)T(t)$ 后，等式两端分别只含 $x$、$t$，故同等于常数 $-\lambda$，$\lambda$ 称为**分离常数**（separation constant）。关于 $X$ 的方程连同齐次边界条件构成本征值问题：使问题有非零解的 $\lambda$ 称为**本征值**（eigenvalue），相应非零解 $X$ 称为**本征函数**（eigenfunction）。

方法要求方程与边界条件齐次，且区域可分离；非齐次时先齐次化，不可分离区域改用积分变换或 Green 函数。

完整流程分为四步：

1. **分离变量**：令 $u=X(x)T(t)$ 代入并除以 $XT$，得 $X$ 的本征值问题与 $T$ 的常微分方程；
2. **解本征值问题**：求全部 $\lambda_n$ 与 $X_n(x)$；
3. **叠加**：解出 $T_n(t)$，写 $u=\sum_nX_nT_n$；
4. **定系数**：用初始条件与 Fourier 系数公式确定叠加系数。

对 $[0,l]$ 上 $X''+\lambda X=0$，两端固定（$X(0)=X(l)=0$）时 $X_n=\sin(n\pi x/l)$、$\lambda_n=(n\pi/l)^2$（$n\ge1$）；两端自由（$X'(0)=X'(l)=0$）时 $X_n=\cos(n\pi x/l)$、$\lambda_n=(n\pi/l)^2$（$n\ge0$）；一端固定一端自由时 $X_n=\sin\dfrac{(2n-1)\pi x}{2l}$、$\lambda_n=\left(\dfrac{(2n-1)\pi}{2l}\right)^2$。

矩形域上解 Laplace 方程 $u_{xx}+u_{yy}=0$ 时，令 $u=X(x)Y(y)$ 得 $X''+\lambda X=0$ 与 $Y''-\lambda Y=0$，由一对边界的齐次条件定出本征函数后沿另一方向叠加。

## 2. 有界弦的自由振动

本节用最简单的混合问题走完四步流程：两端固定弦的自由振动。方程与边界条件均齐次，所以每个特解都是本征函数与时间因子的乘积。

考虑定解问题

$$u_{tt}=a^2u_{xx}\quad(0<x<l,\ t>0),\qquad u(0,t)=u(l,t)=0,$$

初始条件 $u(x,0)=\varphi(x)$、$u_t(x,0)=\psi(x)$，其中 $a>0$ 为波速。令 $u=X(x)T(t)$ 代入得 $T''/(a^2T)=X''/X=-\lambda$，即 $T''+a^2\lambda T=0$ 与 $X''+\lambda X=0$，$X(0)=X(l)=0$。

!!! abstract "定理 2.1（弦振动本征值问题）"
    边值问题 $X''+\lambda X=0$、$X(0)=X(l)=0$ 的非零解只可能在

    $$\lambda_n=\left(\frac{n\pi}{l}\right)^2,\qquad X_n(x)=\sin\frac{n\pi x}{l},\qquad n=1,2,\dots$$

    处存在；本征函数可差一个非零常数倍。

??? note "推导"
    **目标**：求 $X''+\lambda X=0$、$X(0)=X(l)=0$ 的全部本征值与本征函数，证明非零解只可能在 $\lambda_n=(n\pi/l)^2$、$X_n(x)=\sin(n\pi x/l)$。

    **已知**：$X\not\equiv0$ 满足方程与边界条件；$\lambda$ 允许为复数，$\bar X$ 表示 $X$ 的复共轭。

    **第一步（证明 $\lambda>0$）**：用 $\bar X$ 乘方程并在 $[0,l]$ 上积分，分部积分并用 $X(0)=X(l)=0$ 得

    $$-\int_0^l|X'|^2\,\mathrm{d}x=-\lambda\int_0^l|X|^2\,\mathrm{d}x,$$

    故 $\lambda=\int_0^l|X'|^2\,\mathrm{d}x/\int_0^l|X|^2\,\mathrm{d}x$ 为实数且 $\lambda\ge0$；若 $\lambda=0$，则 $X'=0$，$X$ 为常数，再由边界得 $X\equiv0$，矛盾，故 $\lambda>0$。

    **第二步（解方程）**：记 $\lambda=\mu^2$（$\mu>0$），$X=A\cos\mu x+B\sin\mu x$；$X(0)=0$ 给出 $A=0$，$X(l)=0$ 与 $X\not\equiv0$ 给出 $B\ne0$、$\sin\mu l=0$，即 $\mu l=n\pi$，于是 $\lambda_n=(n\pi/l)^2$、$X_n(x)=\sin(n\pi x/l)$（$n=1,2,\dots$）。

    **结论**：全部本征值与本征函数如上；$X_n$ 可差一个非零常数倍。$\square$

!!! abstract "定理 2.2（有界弦自由振动的级数解）"
    设 $\varphi\in C^3[0,l]$、$\psi\in C^2[0,l]$，且

    $$\varphi(0)=\varphi(l)=\psi(0)=\psi(l)=\varphi''(0)=\varphi''(l)=0.$$

    则混合问题

    $$u_{tt}=a^2u_{xx}\ (0<x<l,\ t>0),\qquad u(0,t)=u(l,t)=0,\qquad u(x,0)=\varphi(x),\quad u_t(x,0)=\psi(x)$$

    的解为

    $$u(x,t)=\sum_{n=1}^{\infty}\left(a_n\cos\frac{n\pi at}{l}+b_n\sin\frac{n\pi at}{l}\right)\sin\frac{n\pi x}{l},$$

    其中

    $$a_n=\frac{2}{l}\int_0^l\varphi(\xi)\sin\frac{n\pi\xi}{l}\,\mathrm{d}\xi,\qquad b_n=\frac{2}{n\pi a}\int_0^l\psi(\xi)\sin\frac{n\pi\xi}{l}\,\mathrm{d}\xi.$$

??? note "推导"
    **目标**：由定理 2.1 与叠加得到上述级数解，并确定系数 $a_n,b_n$。

    **已知**：定理 2.1 给出 $\lambda_n=(n\pi/l)^2$、$X_n(x)=\sin(n\pi x/l)$；方程与边界条件齐次，可用叠加原理。

    **第一步（分离）**：令 $u=X_n(x)T_n(t)$ 代入方程得 $T_n''+a^2\lambda_nT_n=0$，故 $T_n(t)=A_n\cos(n\pi at/l)+B_n\sin(n\pi at/l)$。

    **第二步（叠加）**：对 $n$ 求和，记 $a_n=A_n$、$b_n=B_n$，得

    $$u(x,t)=\sum_{n=1}^{\infty}\left(a_n\cos\frac{n\pi at}{l}+b_n\sin\frac{n\pi at}{l}\right)\sin\frac{n\pi x}{l}.$$

    **第三步（定系数）**：由初等积分 $\int_0^l\sin\frac{n\pi x}{l}\sin\frac{m\pi x}{l}\,\mathrm{d}x$ 在 $m\ne n$ 时为 $0$、$m=n$ 时为 $l/2$，用初始条件两端乘 $\sin(m\pi x/l)$ 积分得 $a_n=\frac{2}{l}\int_0^l\varphi(\xi)\sin(n\pi\xi/l)\,\mathrm{d}\xi$；对 $t$ 求导后用 $u_t(x,0)=\psi(x)$ 同法得 $b_n=\frac{2}{n\pi a}\int_0^l\psi(\xi)\sin(n\pi\xi/l)\,\mathrm{d}\xi$。

    **结论**：叠加级数与系数如上；在定理条件下级数绝对一致收敛且可逐项求导至二阶，给出古典解。$\square$

级数中的每一项是一个**驻波**（standing wave），角频率 $\omega_n=n\pi a/l$；$\omega_1=\pi a/l$ 为**基频**（fundamental frequency），$\omega_n=n\omega_1$ 为**倍频**（harmonics）。固有频率只由弦长与波速决定，初始条件只决定振幅与相位。该级数是形式运算得到的**形式解**（formal solution）：满足定理 2.2 的条件时它绝对一致收敛并可逐项求导至二阶，成为古典解；若初始数据仅平方可积，则在平方平均意义下给出**广义解**（generalized solution）。

## 3. 本征值问题与 Sturm–Liouville 理论

第 2 节的本征值问题只是特例。本节把弦、杆与高维区域中的本征值问题纳入统一框架，并给出保证本征函数正交、可展开的 Sturm–Liouville 理论。

!!! abstract "定义 3.1（Sturm–Liouville 方程）"
    形如

    $$\frac{\mathrm{d}}{\mathrm{d}x}\left(p(x)\frac{\mathrm{d}y}{\mathrm{d}x}\right)+q(x)y+\lambda w(x)y=0$$

    的二阶常微分方程称为 **Sturm–Liouville 方程**（Sturm–Liouville equation），其中 $p,q,w$ 为给定函数，$w$ 称为**权函数**（weight function）。若 $[\alpha,\beta]$ 有限、系数连续且 $p,w>0$，则称相应问题为**正则**（regular）的；若区间无界或 $p,w$ 在端点为零，则称为**奇异**（singular）的，需附加有界性条件。

!!! abstract "定理 3.1（Sturm–Liouville 本征函数的带权正交性）"
    设 $[\alpha,\beta]$ 上的 Sturm–Liouville 问题为正则，两端附加第一、二、三类齐次边界条件；$y_m,y_n$ 分别是本征值 $\lambda_m\ne\lambda_n$ 对应的本征函数。则

    $$\int_\alpha^\beta w(x)y_m(x)y_n(x)\,\mathrm{d}x=0.$$

??? note "证明"
    **要证**：当 $\lambda_m\ne\lambda_n$ 时 $\int_\alpha^\beta w(x)y_m(x)y_n(x)\,\mathrm{d}x=0$。

    **已知**：$y_m,y_n$ 满足

    $$(py_m')'+qy_m+\lambda_mwy_m=0,\qquad (py_n')'+qy_n+\lambda_nwy_n=0,$$

    且满足同一组齐次边界条件。

    **第一步（作差）**：第一式乘 $y_n$、第二式乘 $y_m$ 后相减，得

    $$\bigl[p(y_ny_m'-y_my_n')\bigr]'=(\lambda_n-\lambda_m)wy_my_n.$$

    **第二步（积分）**：在 $[\alpha,\beta]$ 上积分，由齐次边界条件（端点处 $y$ 与 $py'$ 满足同一线性关系）边界项为零，于是

    $$(\lambda_n-\lambda_m)\int_\alpha^\beta w(x)y_m(x)y_n(x)\,\mathrm{d}x=0.$$

    **第三步（取结论）**：因 $\lambda_m\ne\lambda_n$，积分必须为零，即 $y_m,y_n$ 带权正交。$\square$

Sturm–Liouville 理论还给出：本征值 $\lambda_1<\lambda_2<\cdots$ 均为实数且 $\lambda_n\to+\infty$，每个本征值只对应一个线性无关的实值本征函数；本征函数系在带权平方可积空间中完备，分段光滑且满足边界条件的函数可按本征函数展开为绝对一致收敛的级数。这两条是经典谱结论，本课程直接采用。

Bessel 方程与 Legendre 方程是奇异 Sturm–Liouville 问题的典型例子，详见[特殊函数](special-functions.md)。

## 4. 非齐次问题

分离变量法要求方程与边界条件齐次。本节给出两项标准处理：把非齐次源项按本征函数展开（eigenfunction expansion），把非齐次边界条件吸收到已知函数中；两者都依赖第 3 节的正交展开。

!!! abstract "定理 4.1（本征函数展开法）"
    设 $\{X_n\}$ 是 $[0,l]$ 上满足齐次边界条件的本征函数系，本征值为 $\lambda_n$，即 $X_n''+\lambda_nX_n=0$。对非齐次热传导问题

    $$u_t=a^2u_{xx}+f(x,t)\ (0<x<l,\ t>0),\qquad u(0,t)=u(l,t)=0,\quad u(x,0)=\varphi(x),$$

    令 $u=\sum_nT_n(t)X_n(x)$、$f=\sum_nf_n(t)X_n(x)$、$\varphi=\sum_n\varphi_nX_n(x)$，代入方程并比较系数得

    $$T_n'(t)+a^2\lambda_nT_n(t)=f_n(t),\qquad T_n(0)=\varphi_n.$$

    解出每个 $T_n$ 后代回级数即得形式解。对波动方程，相应方程为 $T_n''+a^2\lambda_nT_n=f_n$，并需两个初始条件。

??? note "推导"
    **目标**：把非齐次方程 $u_t=a^2u_{xx}+f(x,t)$ 化为关于 $T_n(t)$ 的常微分方程与初值 $T_n(0)=\varphi_n$。

    **已知**：$X_n''+\lambda_nX_n=0$ 且满足齐次边界条件；由定理 3.1，$\{X_n\}$ 在 $[0,l]$ 上正交。

    **第一步（代入）**：将 $u=\sum_nT_nX_n$ 与 $f=\sum_nf_nX_n$ 代入方程，得

    $$\sum_n\bigl[T_n'+a^2\lambda_nT_n-f_n\bigr]X_n(x)=0.$$

    **第二步（比较系数）**：用 $X_m$ 乘等式并在 $[0,l]$ 上积分，由正交性，$m=n$ 时只剩第 $n$ 个方括号，故 $T_n'+a^2\lambda_nT_n=f_n$。

    **结论**：由初始条件得 $T_n(0)=\varphi_n$；解出 $T_n$ 后代回即得形式解。$\square$

收敛性由 $\{X_n\}$ 的完备性保证：当 $f,\varphi$ 分段光滑且满足相容性条件时，级数绝对一致收敛并可逐项求导；若仅平方可积，则所得解为广义解。

!!! abstract "定理 4.2（非齐次边界条件的齐次化）"
    设 $L$ 为线性偏微分算子，$u$ 满足 $Lu=f$ 与非齐次边界条件。若 $W$ 满足同样的边界条件，令 $v=u-W$，则 $v$ 满足齐次边界条件，且 $Lv=f-LW$；初始条件按 $u=v+W$ 替换。

??? note "推导"
    **目标**：验证 $v=u-W$ 满足齐次边界条件与方程 $Lv=f-LW$，从而可用定理 4.1 求解。

    **已知**：$Lu=f$，$L$ 为线性算子，$u$ 与 $W$ 在边界上取相同值。

    **第一步（边界）**：边界上 $v=u-W=0$。

    **第二步（方程）**：由线性性，$Lv=L(u-W)=Lu-LW=f-LW$。

    **第三步（初始条件）**：初始条件同样平移，$v$ 的初始值等于 $u$ 的初始值减去 $W$ 的相应初始值；解出 $v$ 后回代 $u=v+W$。$\square$

例如 $u(0,t)=U_1$、$u(l,t)=U_2$（常数）时，取 $W(x)=U_1+\frac{U_2-U_1}{l}x$，则 $W_{xx}=0$，$v=u-W$ 满足齐次边界条件；若边界值依赖 $t$，$v$ 的方程会多出 $W_t$ 项。

非齐次波动方程也可用齐次化原理（见[数学物理方程与定解问题](pde-modeling.md)）转为零初值问题。

## 例题

!!! example "例 5.1（有界弦的驻波解）"
    两端固定弦长 $l$，初位移 $u(x,0)=\sin\dfrac{3\pi x}{l}$，初速度 $u_t(x,0)=0$。求弦的自由振动。

??? note "解答"
    **求解**：由定理 2.2，$\varphi(x)=\sin(3\pi x/l)$ 的 Fourier 展开只有 $n=3$ 一项，$a_3=1$，其余 $a_n=0$；$\psi\equiv0$ 给出所有 $b_n=0$。因此

    $$u(x,t)=\cos\frac{3\pi at}{l}\sin\frac{3\pi x}{l}.$$

    这是三阶驻波，节点为 $x=kl/3$（$k=0,1,2,3$）。$\square$

!!! example "例 5.2（非齐次热传导方程）"
    求解

    $$u_t=a^2u_{xx}+Q\sin\frac{\pi x}{l}\quad(0<x<l,\ t>0),\qquad u(0,t)=u(l,t)=0,\quad u(x,0)=0,$$

    其中 $Q$ 为常数。

??? note "解答"
    **求解**：本征函数为 $\sin(n\pi x/l)$，源项只含 $n=1$ 的项：$f_1(t)=Q$，其余 $f_n=0$。由定理 4.1，

    $$T_1'+a^2\left(\frac{\pi}{l}\right)^2T_1=Q,\qquad T_1(0)=0,$$

    解得 $T_1(t)=\dfrac{Ql^2}{a^2\pi^2}\left(1-\mathrm{e}^{-a^2\pi^2t/l^2}\right)$，其余 $T_n\equiv0$。故

    $$u(x,t)=\frac{Ql^2}{a^2\pi^2}\left(1-\mathrm{e}^{-a^2\pi^2t/l^2}\right)\sin\frac{\pi x}{l}.$$

    当 $t\to\infty$ 时得到稳态解 $u_*=\dfrac{Ql^2}{a^2\pi^2}\sin\dfrac{\pi x}{l}$，它满足 $-a^2u_*''=Q\sin\dfrac{\pi x}{l}$。$\square$

## 习题

1. 求解 $u_t=a^2u_{xx}$（$0<x<l$，$t>0$），$u(0,t)=u(l,t)=0$，$u(x,0)=\sin\dfrac{\pi x}{l}+2\sin\dfrac{3\pi x}{l}$。
2. 求本征值问题 $X''+\lambda X=0$，$X'(0)=X'(l)=0$ 的全部本征值与本征函数。

??? note "习题答案"
    **1.** 由叠加原理，解为两个驻波之和：$u=\mathrm{e}^{-a^2\pi^2t/l^2}\sin\dfrac{\pi x}{l}+2\mathrm{e}^{-9a^2\pi^2t/l^2}\sin\dfrac{3\pi x}{l}$。

    **2.** $\lambda=0$ 时 $X=1$ 是非零解；$\lambda>0$ 时设 $X=A\cos\mu x+B\sin\mu x$（$\lambda=\mu^2$），$X'(0)=X'(l)=0$ 给出 $B=0$、$\sin\mu l=0$，故 $\lambda_n=(n\pi/l)^2$，$X_n=\cos(n\pi x/l)$（$n=0,1,2,\dots$）；$\lambda<0$ 时指数解 $A\mathrm{e}^{\mu x}+B\mathrm{e}^{-\mu x}$ 同样只给出 $A=B=0$。

## 相关页面

- 先修：[数学物理方程与定解问题](pde-modeling.md)：三类方程、定解条件与叠加原理；[Fourier 分析](../analysis/fourier-analysis.md)：系数公式与级数收敛。
- 后续：[特殊函数](special-functions.md)：高维区域的分离变量；[积分变换方法与 Green 函数](integral-transform.md)：无界区域的解法；[拉普拉斯变换](laplace-transform.md)：半无界区域用变换。
- 数值视角：[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)与[常微分方程数值解](../numerical-analysis/ode.md)给出正交展开与数值求解。

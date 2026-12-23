# 特殊函数

在圆柱域与球域上用分离变量法求解 Laplace 方程、波动方程和热传导方程时，径向与角向的常微分方程不再是常系数方程，而是 Bessel 方程与 Legendre 方程。本页从分离变量得到的这两个方程出发，先定义它们的解，再给出递推关系、母函数与带权正交性，最后用正交展开与渐近行为收束。Bessel 零点、Legendre 的整数条件与球谐函数的归一化，是后续分离变量解与量子力学角动量理论的直接接口。

!!! tip "前置与后续"
    前置：[分离变量法](separation.md)中的本征值问题与 Sturm–Liouville 理论；[数学物理方程与定解问题](pde-modeling.md)中的三类典型方程与定解条件。后续：[积分变换方法与 Green 函数](integral-transform.md)处理无界区域，可与本页的有界区域展开对照；物理应用见[氢原子与角动量](../../physics/quantum/hydrogen.md)，数值计算见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。本区目录是[数学物理方法](index.md)。

## 1. 从分离变量到特殊函数

特殊函数并非人为拼凑的函数库，而是高维区域在分离变量时由边界几何与权函数决定的方程的解。本节从柱坐标与球坐标的两个分离过程，说明 Bessel 方程与 Legendre 方程的来源。

在柱坐标 $(r,\varphi,z)$ 中，Laplace 方程为

$$\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial u}{\partial r}\right)+\frac{1}{r^2}\frac{\partial^2u}{\partial\varphi^2}+\frac{\partial^2u}{\partial z^2}=0.$$

令 $u=R(r)\Phi(\varphi)Z(z)$。$\varphi$ 方向的周期条件给出 $\Phi=\mathrm{e}^{\mathrm{i}n\varphi}$（$n=0,1,2,\dots$），取 $Z''/Z=k^2$（$k>0$），则 $R$ 满足

$$r^2R''+rR'+(k^2r^2-n^2)R=0.$$

作代换 $x=kr$，得 $x^2R''+xR'+(x^2-n^2)R=0$，即第 2 节的 $n$ 阶 Bessel 方程。

在球坐标 $(r,\theta,\varphi)$ 中，令 $u=R(r)\Theta(\theta)\Phi(\varphi)$，$\Phi=\mathrm{e}^{\mathrm{i}m\varphi}$（$m\in\mathbb{Z}$）。角向函数 $\Theta$ 满足

$$\frac{1}{\sin\theta}\frac{\mathrm{d}}{\mathrm{d}\theta}\left(\sin\theta\frac{\mathrm{d}\Theta}{\mathrm{d}\theta}\right)+\left[l(l+1)-\frac{m^2}{\sin^2\theta}\right]\Theta=0,$$

其中 $l\ge0$ 与 $m\in\mathbb{Z}$ 为分离常数；作 $x=\cos\theta$ 后化为第 4 节的连带 Legendre 方程，$m=0$ 时化为第 3 节的 Legendre 方程。

## 2. Bessel 函数

Bessel 方程来自柱域的 $z$ 方向分离；在 $x=0$ 处有界的要求排除了第二类解。本节给出方程、两类解、递推关系与带权正交性，后者是圆柱域本征函数展开的基础。

!!! abstract "定义 2.1（Bessel 方程与 Bessel 函数）"
    方程

    $$x^2y''+xy'+(x^2-\nu^2)y=0\qquad(\nu\ge0)$$

    称为 **$\nu$ 阶 Bessel 方程**（Bessel equation）。它的一个特解为

    $$J_\nu(x)=\sum_{k=0}^{\infty}\frac{(-1)^k}{k!\,\Gamma(k+\nu+1)}\left(\frac{x}{2}\right)^{2k+\nu},$$

    称为**第一类 $\nu$ 阶 Bessel 函数**（Bessel function of the first kind），其中 $\Gamma$ 为 Gamma 函数。当 $\nu$ 不是整数时，$J_{-\nu}$ 与 $J_\nu$ 线性无关；当 $\nu=n\in\mathbb{Z}$ 时，$J_{-n}=(-1)^nJ_n$，第二个线性无关解由

    $$Y_\nu(x)=\frac{J_\nu(x)\cos\nu\pi-J_{-\nu}(x)}{\sin\nu\pi}$$

    的极限给出，称为**第二类 Bessel 函数**或 **Neumann 函数**（Neumann function）。

由级数可得 $J_0(0)=1$，$\nu>0$ 时 $J_\nu(0)=0$，而 $Y_\nu(x)$ 在 $x\to0^+$ 时无界。$J_n$ 与 $Y_n$ 在正半轴上有无穷多个零点；把 $J_n$ 的正零点依次记为 $0<\mu_{n,1}<\mu_{n,2}<\cdots$。

!!! abstract "定理 2.1（Bessel 函数的递推关系）"
    对 $\nu\ge0$ 与 $x>0$，有

    $$\frac{\mathrm{d}}{\mathrm{d}x}\bigl[x^\nu J_\nu(x)\bigr]=x^\nu J_{\nu-1}(x),\qquad \frac{\mathrm{d}}{\mathrm{d}x}\bigl[x^{-\nu}J_\nu(x)\bigr]=-x^{-\nu}J_{\nu+1}(x).$$

    由此得到

    $$J_{\nu-1}(x)+J_{\nu+1}(x)=\frac{2\nu}{x}J_\nu(x),\qquad J_{\nu-1}(x)-J_{\nu+1}(x)=2J_\nu'(x).$$

??? note "证明"
    **要证**：$\dfrac{\mathrm{d}}{\mathrm{d}x}\bigl[x^\nu J_\nu(x)\bigr]=x^\nu J_{\nu-1}(x)$，$\dfrac{\mathrm{d}}{\mathrm{d}x}\bigl[x^{-\nu}J_\nu(x)\bigr]=-x^{-\nu}J_{\nu+1}(x)$，以及 $J_{\nu-1}+J_{\nu+1}=\dfrac{2\nu}{x}J_\nu$，$J_{\nu-1}-J_{\nu+1}=2J_\nu'$。

    **已知**：$J_\nu$ 的级数定义与 $\Gamma(k+\nu+1)=(k+\nu)\Gamma(k+\nu)$。

    **第一步（展开 $x^\nu J_\nu$）**：记 $c_k=\dfrac{(-1)^k}{k!\,\Gamma(k+\nu+1)}$，则

    $$x^\nu J_\nu(x)=\sum_{k=0}^{\infty}\frac{c_k}{2^{2k+\nu}}x^{2k+2\nu}.$$

    **第二步（求导并比较系数）**：对 $x$ 求导得

    $$\frac{\mathrm{d}}{\mathrm{d}x}\bigl[x^\nu J_\nu(x)\bigr]=\sum_{k=0}^{\infty}\frac{(2k+2\nu)c_k}{2^{2k+\nu}}x^{2k+2\nu-1}.$$

    另一方面，由 $J_{\nu-1}$ 的级数定义与 $\Gamma(k+\nu)=(k+\nu)^{-1}\Gamma(k+\nu+1)$，有 $x^\nu J_{\nu-1}(x)=\sum_{k}\dfrac{(k+\nu)c_k}{2^{2k+\nu-1}}x^{2k+2\nu-1}$，与上式逐项相同。对 $x^{-\nu}J_\nu$ 同样计算得第二式。

    **第三步（相加减）**：把第一式乘 $x^{-\nu}$、第二式乘 $x^{\nu}$，分别得 $xJ_\nu'+\nu J_\nu=xJ_{\nu-1}$ 与 $xJ_\nu'-\nu J_\nu=-xJ_{\nu+1}$；相加、相减即得两个递推公式。

    **结论**：两个求导公式与两个递推公式成立。$\square$

!!! abstract "定理 2.2（Bessel 函数的正交性）"
    设 $a>0$。对 $n=0,1,2,\dots$，设 $\mu_{n,1}<\mu_{n,2}<\cdots$ 是 $J_n(x)$ 的全部正零点，则对 $m,k\ge1$，

    $$\int_0^a x\,J_n\left(\mu_{n,m}\frac{x}{a}\right)J_n\left(\mu_{n,k}\frac{x}{a}\right)\mathrm{d}x=\frac{a^2}{2}\bigl[J_{n+1}(\mu_{n,m})\bigr]^2\delta_{mk},$$

    其中 $\delta_{mk}$ 为 Kronecker 符号。因此 $\{J_n(\mu_{n,m}x/a)\}_{m=1}^{\infty}$ 是 $(0,a)$ 上带权 $x$ 的正交系，相应的径向本征值为 $(\mu_{n,m}/a)^2$，谱是离散的。

??? note "证明"
    **要证**：$m\ne k$ 时左端为零；$m=k$ 时左端等于 $\frac{a^2}{2}[J_{n+1}(\mu_{n,m})]^2$。

    **已知**：Bessel 方程可写成自伴形式

    $$(xy')'+\left(\lambda x-\frac{n^2}{x}\right)y=0,$$

    且 $J_n$ 在 $x=0$ 有界；这是 [分离变量法](separation.md) 中 Sturm–Liouville 方程的奇异情形。

    **第一步（化为自伴形式并相减）**：记 $y_m(x)=J_n(\mu_{n,m}x/a)$，$\lambda_m=(\mu_{n,m}/a)^2$。则 $y_m$ 满足 $(xy_m')'+(\lambda_m x-n^2/x)y_m=0$。用 $y_k$ 乘 $m$ 的方程、用 $y_m$ 乘 $k$ 的方程并相减，在 $(0,a)$ 上积分得

    $$(\lambda_m-\lambda_k)\int_0^a xy_my_k\,\mathrm{d}x=\bigl[x(y_my_k'-y_ky_m')\bigr]_0^a.$$

    右端在 $x=a$ 处因 $y_m(a)=y_k(a)=0$ 为零，在 $x=0$ 处因 $x\to0$ 且 $y_m,y_k$ 有界也为零，故 $m\ne k$ 时 $\lambda_m\ne\lambda_k$，内积为零。

    **第二步（归一化）**：对 $y=y_m$、$\lambda=\lambda_m$，令 $F(x)=\frac{x^2}{2}\left[y'^2+\left(\lambda-\frac{n^2}{x^2}\right)y^2\right]$（$x>0$）。利用自伴形式可算得 $F'(x)=\lambda xy^2$，且 $F(0)=0$，故

    $$\int_0^a xy^2\,\mathrm{d}x=\frac{F(a)}{\lambda}=\frac{a^2}{2\lambda}y'(a)^2=\frac{a^2}{2}\bigl[J_n'(\mu_{n,m})\bigr]^2.$$

    由定理 2.1 的递推关系与 $J_n(\mu_{n,m})=0$，得 $J_n'(\mu_{n,m})=-J_{n+1}(\mu_{n,m})$，代入上式即得范数公式。

    **结论**：正交性与归一化常数均成立。$\square$

## 3. Legendre 多项式

球域分离变量给出的角向方程在 $m=0$ 时是 Legendre 方程。本节定义方程与多项式解，给出母函数、递推关系与带权正交性；$l$ 必须为非负整数，这是球谐函数量子数取整数的数学来源。

!!! abstract "定义 3.1（Legendre 方程与 Legendre 多项式）"
    设 $l\ge0$。方程

    $$(1-x^2)y''-2xy'+l(l+1)y=0\qquad(-1<x<1)$$

    称为 **$l$ 阶 Legendre 方程**（Legendre equation）。当且仅当 $l$ 为整数时，它在 $[-1,1]$ 上存在非零有界解；此时解为

    $$P_l(x)=\frac{1}{2^l l!}\frac{\mathrm{d}^l}{\mathrm{d}x^l}\bigl(x^2-1\bigr)^l,$$

    称为 **$l$ 次 Legendre 多项式**（Legendre polynomial）。前几个是 $P_0=1$、$P_1=x$、$P_2=\dfrac{3x^2-1}{2}$、$P_3=\dfrac{5x^3-3x}{2}$。

Legendre 方程可写成自伴形式 $\dfrac{\mathrm{d}}{\mathrm{d}x}\bigl[(1-x^2)y'\bigr]+l(l+1)y=0$，即 $p=1-x^2$、$w=1$ 的奇异 Sturm–Liouville 方程，端点 $x=\pm1$ 处的边界条件是有界性。由定义可得 $P_l(1)=1$、$P_l(-1)=(-1)^l$，且 $P_l$ 与 $l$ 同奇偶；另外 $|P_l(x)|\le1$。

Legendre 多项式的母函数（generating function）为

$$\frac{1}{\sqrt{1-2xt+t^2}}=\sum_{l=0}^{\infty}P_l(x)t^l\qquad(|t|<1,\ |x|\le1).$$

把它对 $t$ 求导后比较 $t^l$ 的系数，即得下面的递推关系。

!!! abstract "定理 3.1（Legendre 多项式的递推关系）"
    对 $l\ge1$，Legendre 多项式满足

    $$(l+1)P_{l+1}(x)=(2l+1)xP_l(x)-lP_{l-1}(x).$$

??? note "证明"
    **要证**：$(l+1)P_{l+1}(x)=(2l+1)xP_l(x)-lP_{l-1}(x)$。

    **已知**：母函数公式 $G(x,t)=(1-2xt+t^2)^{-1/2}=\sum_{l\ge0}P_l(x)t^l$。

    **第一步（对 $t$ 求导）**：$\dfrac{\partial G}{\partial t}=\dfrac{x-t}{(1-2xt+t^2)^{3/2}}=(x-t)(1-2xt+t^2)^{-1}G$。

    **第二步（去分母并展开）**：两边乘 $1-2xt+t^2$，得

    $$(1-2xt+t^2)\sum_{l\ge1}lP_lt^{l-1}=(x-t)\sum_{l\ge0}P_lt^l.$$

    **第三步（比较系数）**：左端 $t^l$ 的系数为 $(l+1)P_{l+1}-2xlP_l+(l-1)P_{l-1}$，右端为 $xP_l-P_{l-1}$。整理得 $(l+1)P_{l+1}=(2l+1)xP_l-lP_{l-1}$。

    **结论**：递推关系成立。$\square$

!!! abstract "定理 3.2（Legendre 多项式的正交性）"
    对 $m,n\ge0$，

    $$\int_{-1}^{1}P_m(x)P_n(x)\,\mathrm{d}x=\frac{2}{2n+1}\delta_{mn}.$$

??? note "证明"
    **要证**：$m\ne n$ 时积分为零；$m=n$ 时积分为 $\frac{2}{2n+1}$。

    **已知**：$P_n$ 满足自伴形式 $\dfrac{\mathrm{d}}{\mathrm{d}x}\bigl[(1-x^2)P_n'\bigr]+n(n+1)P_n=0$ 且在 $[-1,1]$ 上有界；Rodrigues 公式给出 $P_n^{(n)}=\frac{(2n)!}{2^n n!}$。

    **第一步（相减并积分）**：用 $P_n$ 乘 $P_m$ 的方程、用 $P_m$ 乘 $P_n$ 的方程并相减，在 $[-1,1]$ 上积分得

    $$\bigl[m(m+1)-n(n+1)\bigr]\int_{-1}^{1}P_mP_n\,\mathrm{d}x=\bigl[(1-x^2)(P_mP_n'-P_nP_m')\bigr]_{-1}^{1}.$$

    右端因 $1-x^2\to0$ 且 $P_m,P_n$ 有界而为零，故 $m\ne n$ 时积分为零。

    **第二步（计算范数）**：由 Rodrigues 公式分部积分 $n$ 次，边界项因 $(x^2-1)^n$ 在 $\pm1$ 处有 $n$ 重零点而消失，得

    $$\int_{-1}^{1}P_n^2\,\mathrm{d}x=\frac{(-1)^n}{2^n n!}\int_{-1}^{1}P_n^{(n)}(x)(x^2-1)^n\,\mathrm{d}x=\frac{(-1)^n(2n)!}{2^{2n}(n!)^2}\int_{-1}^{1}(x^2-1)^n\,\mathrm{d}x.$$

    再用 $\int_{-1}^{1}(x^2-1)^n\,\mathrm{d}x=(-1)^n\frac{2^{2n+1}(n!)^2}{(2n+1)!}$，代入即得 $\frac{2}{2n+1}$。

    **结论**：正交性与范数公式成立。$\square$

## 4. 连带 Legendre 函数与球谐函数

球坐标角向方程中 $m\ne0$ 的情形由连带 Legendre 函数描述。把连带 Legendre 函数与 $\mathrm{e}^{\mathrm{i}m\varphi}$ 组合并归一化，就得到球面上承担全部角向信息的球谐函数。

!!! abstract "定义 4.1（连带 Legendre 函数）"
    对整数 $0\le m\le l$，定义

    $$P_l^m(x)=(-1)^m(1-x^2)^{m/2}\frac{\mathrm{d}^m}{\mathrm{d}x^m}P_l(x),$$

    称为 **$l$ 阶 $m$ 次连带 Legendre 函数**（associated Legendre function）。它满足

    $$(1-x^2)y''-2xy'+\left[l(l+1)-\frac{m^2}{1-x^2}\right]y=0.$$

固定 $m$ 时，由 Sturm–Liouville 理论与 $P_l^m$ 的构造可得

$$\int_{-1}^{1}P_l^m(x)P_{l'}^m(x)\,\mathrm{d}x=\frac{2}{2l+1}\frac{(l+m)!}{(l-m)!}\delta_{ll'}\qquad(l,l'\ge m).$$

!!! abstract "定义 4.2（球谐函数）"
    在球坐标的角变量 $(\theta,\varphi)$ 上，定义

    $$Y_l^m(\theta,\varphi)=\sqrt{\frac{2l+1}{4\pi}\frac{(l-m)!}{(l+m)!}}\,P_l^m(\cos\theta)\,\mathrm{e}^{\mathrm{i}m\varphi},\qquad -l\le m\le l,$$

    称为 **$l$ 阶 $m$ 次球谐函数**（spherical harmonic）。负 $m$ 按 $P_l^{-|m|}=(-1)^{|m|}\dfrac{(l-|m|)!}{(l+|m|)!}P_l^{|m|}$ 理解；这里采用 Condon–Shortley 相位约定（$(-1)^m$ 已含在 $P_l^m$ 中）。

由 $P_l^m$ 的正交性与 $\mathrm{e}^{\mathrm{i}m\varphi}$ 在 $[0,2\pi]$ 上的正交性，球谐函数在单位球面上标准正交：

$$\int_0^{2\pi}\int_0^{\pi}Y_l^m(\theta,\varphi)\overline{Y_{l'}^{m'}(\theta,\varphi)}\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi=\delta_{ll'}\delta_{mm'}.$$

球谐函数是单位球面上 Laplace–Beltrami 算子（球面 Laplace 算子）的本征函数，本征值为 $-l(l+1)$。因此球内 Laplace 方程的有界解可写成

$$u(r,\theta,\varphi)=\sum_{l=0}^{\infty}\sum_{m=-l}^{l}A_{lm}r^lY_l^m(\theta,\varphi),$$

其中 $A_{lm}$ 由边界条件确定；球外问题把 $r^l$ 换成 $r^{-l-1}$，一般区域还要叠加两项。量子力学中的氢原子波函数正是径向函数与球谐函数的乘积，见[氢原子与角动量](../../physics/quantum/hydrogen.md)。

## 5. 正交展开与渐近行为

特殊函数的最终用途是把给定函数按正交系展开。本节给出展开系数的通式、Bessel 函数的渐近式与零点近似，它们决定级数的收敛速度与截断阶数。

设 $\{\phi_n\}_{n\ge1}$ 是 $(a,b)$ 上带权 $w(x)>0$ 的完备正交系，并记 $\|\phi_n\|^2=\int_a^b w(x)\phi_n(x)^2\,\mathrm{d}x$。对满足相应边界条件的分段光滑函数 $f$，由[分离变量法](separation.md)中的本征函数展开定理，

$$f(x)=\sum_{n=1}^{\infty}c_n\phi_n(x),\qquad c_n=\frac{1}{\|\phi_n\|^2}\int_a^b w(x)f(x)\phi_n(x)\,\mathrm{d}x.$$

级数在 $f$ 的连续点收敛于 $f$，在跳跃点收敛于左右极限的平均；在平方可积意义下还成立 Parseval 等式 $\int_a^b wf^2\,\mathrm{d}x=\sum_n c_n^2\|\phi_n\|^2$。

当 $x\to\infty$ 时，Bessel 函数有渐近公式

$$J_\nu(x)\sim\sqrt{\frac{2}{\pi x}}\cos\left(x-\frac{\nu\pi}{2}-\frac{\pi}{4}\right),\qquad Y_\nu(x)\sim\sqrt{\frac{2}{\pi x}}\sin\left(x-\frac{\nu\pi}{2}-\frac{\pi}{4}\right),$$

振幅按 $x^{-1/2}$ 衰减；$J_n$ 的大零点近似为 $\mu_{n,m}\approx\left(m+\dfrac{n}{2}-\dfrac14\right)\pi$（$m$ 大）。Legendre 多项式在 $[-1,1]$ 内有界，$|P_l(x)|\le1$，但在端点附近变化加剧；这些渐近信息是判断级数收敛速度与设计数值算法的依据。

## 例题

!!! example "例 6.1（Legendre 展开）"
    将 $f(x)=x^2$ 在 $[-1,1]$ 上按 Legendre 多项式展开。

??? note "解答"
    由定理 3.2，$c_n=\dfrac{2n+1}{2}\displaystyle\int_{-1}^{1}x^2P_n(x)\,\mathrm{d}x$。$x^2$ 为偶函数，故 $c_1=0$，且 $n\ge3$ 时 $P_n$ 与 $x^2$ 正交，只需算 $c_0$ 与 $c_2$：

    $$c_0=\frac12\int_{-1}^{1}x^2\,\mathrm{d}x=\frac13,\qquad c_2=\frac52\int_{-1}^{1}x^2\frac{3x^2-1}{2}\,\mathrm{d}x=\frac23.$$

    故 $x^2=\dfrac13P_0(x)+\dfrac23P_2(x)$。代回 $P_0=1$、$P_2=(3x^2-1)/2$，右端确为 $x^2$，展开正确。$\square$

!!! example "例 6.2（圆盘冷却）"
    半径为 $R$ 的均匀圆盘，初始温度 $T_0$，边界温度保持 $0$，扩散系数为 $a^2>0$。求 $t>0$ 时的温度 $u(r,t)$。

??? note "解答"
    由对称性 $u$ 不依赖 $\varphi$，满足 $u_t=\dfrac{a^2}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right)$，$u(R,t)=0$，$u(r,0)=T_0$，且 $r=0$ 处有界。令 $u=X(r)\tau(t)$，分离变量得 $\tau'+\lambda a^2\tau=0$ 与 $\dfrac1r(rX')'+\lambda X=0$；在 $r=0$ 有界、$r=R$ 为零的本征解为 $X_m(r)=J_0(\mu_{0,m}r/R)$，本征值 $\lambda_m=(\mu_{0,m}/R)^2$。

    由叠加原理，

    $$u(r,t)=\sum_{m=1}^{\infty}c_mJ_0\left(\mu_{0,m}\frac{r}{R}\right)\mathrm{e}^{-\lambda_ma^2t}.$$

    令 $t=0$ 并用定理 2.2（把 $a$ 换为 $R$）：

    $$c_m=\frac{T_0\int_0^R rJ_0(\mu_{0,m}r/R)\,\mathrm{d}r}{\frac{R^2}{2}J_1(\mu_{0,m})^2}=\frac{2T_0}{\mu_{0,m}J_1(\mu_{0,m})},$$

    其中用了 $\int_0^R rJ_0(\mu_{0,m}r/R)\,\mathrm{d}r=\dfrac{R^2J_1(\mu_{0,m})}{\mu_{0,m}}$（令 $t=\mu_{0,m}r/R$，由 $\mathrm{d}[tJ_1(t)]/\mathrm{d}t=tJ_0(t)$ 验证）。因此

    $$u(r,t)=T_0\sum_{m=1}^{\infty}\frac{2}{\mu_{0,m}J_1(\mu_{0,m})}J_0\left(\mu_{0,m}\frac{r}{R}\right)\mathrm{e}^{-a^2\mu_{0,m}^2t/R^2}.$$

    令 $t\to0^+$ 右端回到 $T_0$，$r=R$ 时每个 $J_0(\mu_{0,m})=0$，初值与边界条件均满足。$\square$

## 习题

1. 利用定理 2.1 的递推公式，由 $J_0$ 与 $J_1$ 表示 $J_2$ 和 $J_3$。
2. 利用 Rodrigues 公式证明 $P_l(-x)=(-1)^lP_l(x)$，并求 $\displaystyle\int_{-1}^{1}xP_2(x)\,\mathrm{d}x$。

??? note "习题答案"
    **1.** 在 $J_{\nu-1}+J_{\nu+1}=\dfrac{2\nu}{x}J_\nu$ 中取 $\nu=1$，得 $J_2=\dfrac{2}{x}J_1-J_0$；再取 $\nu=2$，得 $J_3=\dfrac{4}{x}J_2-J_1=\left(\dfrac{8}{x^2}-1\right)J_1-\dfrac{4}{x}J_0$。

    **2.** $(x^2-1)^l$ 是偶函数，求 $l$ 次导数后奇偶性为 $(-1)^l$，故 $P_l(-x)=(-1)^lP_l(x)$。$xP_2(x)$ 是奇函数，在对称区间上的积分为 $0$。

## 相关页面

- 先修：[分离变量法](separation.md)、[数学物理方程与定解问题](pde-modeling.md)：本页的方程、本征值问题与正交展开来自这两页。
- 后续：[积分变换方法与 Green 函数](integral-transform.md)：无界区域改用积分变换与 Green 函数，可作对照。
- 应用：[氢原子与角动量](../../physics/quantum/hydrogen.md)给出球谐函数与径向解的物理用法；[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)讨论正交多项式的数值计算。

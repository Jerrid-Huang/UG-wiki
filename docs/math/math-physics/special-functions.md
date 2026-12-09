# 特殊函数

在圆柱域与球域上用分离变量法求解 Laplace 方程、波动方程和热传导方程时，径向或角向的常微分方程不再是简单的三角方程，而是 Bessel 方程与 Legendre 方程。它们的解——Bessel 函数、Legendre 多项式以及由后者构造的球谐函数——构成这些区域上的正交函数系。本页介绍这些特殊函数的定义、递推关系、正交性与渐近行为。

!!! tip "前置与后续"
    前置：[分离变量法](separation.md)与[数学物理方程与定解问题](pde-modeling.md)；级数与广义积分的基本运算。后续：[积分变换方法与 Green 函数](integral-transform.md)用这些函数表示高维问题的解。物理应用见[氢原子与角动量](../../physics/quantum/hydrogen.md)；正交多项式的数值计算见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 从分离变量到特殊函数

在柱坐标 $(r,\varphi,z)$ 中，Laplace 方程为

$$\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial u}{\partial r}\right)+\frac{1}{r^2}\frac{\partial^2u}{\partial\varphi^2}+\frac{\partial^2u}{\partial z^2}=0.$$

令 $u=R(r)\Phi(\varphi)Z(z)$，分离变量后 $\Phi$ 满足周期条件，$R$ 满足

$$r^2R''+rR'+(k^2r^2-n^2)R=0,$$

这正是 $n$ 阶 Bessel 方程（作自变量替换 $x=kr$ 后为标准形式）。在球坐标 $(r,\theta,\varphi)$ 中，Laplace 方程为

$$\frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial u}{\partial r}\right)+\frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial u}{\partial\theta}\right)+\frac{1}{r^2\sin^2\theta}\frac{\partial^2u}{\partial\varphi^2}=0.$$

令 $u=R(r)\Theta(\theta)\Phi(\varphi)$，角向方程经代换 $x=\cos\theta$ 后化为 Legendre 方程。由此可见，特殊函数不是人为引入的技巧，而是区域边界的几何形状在分离变量中的必然产物。

## 2. Bessel 函数

!!! abstract "定义 2.1（Bessel 方程与 Bessel 函数）"
    方程
    
    $$x^2y''+xy'+(x^2-\nu^2)y=0\qquad(\nu\ge0)$$
    
    称为 **$\nu$ 阶 Bessel 方程**（Bessel equation）。它的一个特解为
    
    $$J_\nu(x)=\sum_{k=0}^{\infty}\frac{(-1)^k}{k!\,\Gamma(k+\nu+1)}\left(\frac{x}{2}\right)^{2k+\nu},$$
    
    称为**第一类 $\nu$ 阶 Bessel 函数**（Bessel function of the first kind）。当 $\nu$ 不是整数时，$J_{-\nu}$ 与 $J_\nu$ 线性无关；当 $\nu=n$ 为整数时，$J_{-n}=(-1)^nJ_n$，第二个线性无关解由
    
    $$Y_\nu(x)=\frac{J_\nu(x)\cos\nu\pi-J_{-\nu}(x)}{\sin\nu\pi}$$
    
    的极限给出，称为**第二类 Bessel 函数**或 **Neumann 函数**（Neumann function）。

Bessel 函数在 $x=0$ 处有明确的初值：$J_0(0)=1$，而当 $\nu>0$ 时 $J_\nu(0)=0$；$Y_\nu(x)$ 在 $x\to0^+$ 时无界。$J_n$ 与 $Y_n$ 都是衰减振荡函数，在正半轴上有无穷多个零点，这一事实是圆柱域本征值问题的离散谱来源。

!!! abstract "定理 2.1（Bessel 函数的递推关系）"
    对任意阶 $\nu$，有
    
    $$\frac{\mathrm{d}}{\mathrm{d}x}\bigl[x^\nu J_\nu(x)\bigr]=x^\nu J_{\nu-1}(x),\qquad \frac{\mathrm{d}}{\mathrm{d}x}\bigl[x^{-\nu}J_\nu(x)\bigr]=-x^{-\nu}J_{\nu+1}(x).$$
    
    由此得到常用的两个递推公式
    
    $$J_{\nu-1}(x)+J_{\nu+1}(x)=\frac{2\nu}{x}J_\nu(x),\qquad J_{\nu-1}(x)-J_{\nu+1}(x)=2J_\nu'(x).$$

??? note "证明"
    **要证**：$\dfrac{\mathrm{d}}{\mathrm{d}x}\bigl[x^\nu J_\nu(x)\bigr]=x^\nu J_{\nu-1}(x)$ 与 $\dfrac{\mathrm{d}}{\mathrm{d}x}\bigl[x^{-\nu}J_\nu(x)\bigr]=-x^{-\nu}J_{\nu+1}(x)$；两个递推公式由这两式相加减得到。
    
    从级数定义出发，记 $c_k=\dfrac{(-1)^k}{k!\,\Gamma(k+\nu+1)}$，则 $J_\nu(x)=\sum_k c_k(x/2)^{2k+\nu}$。于是
    
    $$x^\nu J_\nu(x)=\sum_k\frac{c_k}{2^{2k+\nu}}x^{2k+2\nu}.$$
    
    对 $x$ 求导得
    
    $$\frac{\mathrm{d}}{\mathrm{d}x}\bigl[x^\nu J_\nu(x)\bigr]=\sum_k\frac{(2k+2\nu)c_k}{2^{2k+\nu}}x^{2k+2\nu-1}.$$
    
    另一方面，由级数定义，$x^\nu J_{\nu-1}(x)=\sum_k\dfrac{(k+\nu)c_k}{2^{2k+\nu-1}}x^{2k+2\nu-1}$，因为 $\Gamma(k+\nu)=(k+\nu)^{-1}\Gamma(k+\nu+1)$。比较两式的系数即知它们逐项相等。第二式同理，或由 $J_{-\nu}$ 的级数得到。$\square$

!!! abstract "定理 2.2（Bessel 函数的正交性）"
    设 $\mu_{n,1}<\mu_{n,2}<\cdots$ 是 $J_n(x)$ 的全部正零点，则
    
    $$\int_0^a x\,J_n\left(\mu_{n,m}\frac{x}{a}\right)J_n\left(\mu_{n,k}\frac{x}{a}\right)\mathrm{d}x=\frac{a^2}{2}\bigl[J_{n+1}(\mu_{n,m})\bigr]^2\delta_{mk}.$$
    
    因此 $\left\{J_n(\mu_{n,m}x/a)\right\}_{m=1}^{\infty}$ 是区间 $(0,a)$ 上带权 $x$ 的正交系。

## 3. Legendre 多项式

!!! abstract "定义 3.1（Legendre 方程与 Legendre 多项式）"
    方程
    
    $$(1-x^2)y''-2xy'+l(l+1)y=0\qquad(-1<x<1)$$
    
    称为 **$l$ 阶 Legendre 方程**（Legendre equation）。当 $l=0,1,2,\dots$ 时，它在 $[-1,1]$ 上的有界解为
    
    $$P_l(x)=\frac{1}{2^l l!}\frac{\mathrm{d}^l}{\mathrm{d}x^l}\bigl(x^2-1\bigr)^l,$$
    
    称为 **$l$ 次 Legendre 多项式**（Legendre polynomial）。前几个是 $P_0=1$、$P_1=x$、$P_2=\dfrac{3x^2-1}{2}$、$P_3=\dfrac{5x^3-3x}{2}$。

Legendre 方程可写成自伴形式 $\dfrac{\mathrm{d}}{\mathrm{d}x}\bigl[(1-x^2)y'\bigr]+l(l+1)y=0$，它是 Sturm–Liouville 方程在 $p=1-x^2$、$w=1$ 时的奇异情形，端点 $x=\pm1$ 处自然的边界条件是有界性。由定义立即得到 $P_l(1)=1$、$P_l(-1)=(-1)^l$，且 $P_l$ 与 $l$ 同奇偶。

!!! abstract "定理 3.1（Legendre 多项式的性质）"
    Legendre 多项式满足母函数公式
    
    $$\frac{1}{\sqrt{1-2xt+t^2}}=\sum_{l=0}^{\infty}P_l(x)t^l\qquad(|t|<1,\ |x|\le1),$$
    
    把它对 $t$ 求导后比较 $t^l$ 的系数，可得递推关系
    
    $$(l+1)P_{l+1}(x)=(2l+1)xP_l(x)-lP_{l-1}(x),$$
    
    并在 $[-1,1]$ 上带权 $1$ 正交：
    
    $$\int_{-1}^{1}P_m(x)P_n(x)\,\mathrm{d}x=\frac{2}{2n+1}\delta_{mn}.$$
    
    此外 $|P_l(x)|\le1$，且 $P_l'(1)=\dfrac{l(l+1)}{2}$。

??? note "证明"
    **要证**：递推关系 $(l+1)P_{l+1}(x)=(2l+1)xP_l(x)-lP_{l-1}(x)$，即把母函数对 $t$ 求导后比较 $t^l$ 的系数所得的关系式；定理中的其余结论本页不证。
    
    把母函数 $G(x,t)=(1-2xt+t^2)^{-1/2}=\sum_{l\ge0}P_l(x)t^l$ 对 $t$ 求导：
    
    $$\frac{\partial G}{\partial t}=\frac{x-t}{(1-2xt+t^2)^{3/2}}=(x-t)(1-2xt+t^2)^{-1}G.$$
    
    两边乘以 $1-2xt+t^2$，得
    
    $$(1-2xt+t^2)\sum_{l\ge1}lP_lt^{l-1}=(x-t)\sum_{l\ge0}P_lt^l.$$
    
    比较 $t^l$ 的系数：左端为 $(l+1)P_{l+1}-2xlP_l+(l-1)P_{l-1}$，右端为 $xP_l-P_{l-1}$。整理即得 $(l+1)P_{l+1}=(2l+1)xP_l-lP_{l-1}$。$\square$

## 4. 连带 Legendre 函数与球谐函数

!!! abstract "定义 4.1（连带 Legendre 函数）"
    对整数 $0\le m\le l$，定义
    
    $$P_l^m(x)=(-1)^m(1-x^2)^{m/2}\frac{\mathrm{d}^m}{\mathrm{d}x^m}P_l(x),$$
    
    称为 **$l$ 阶 $m$ 次连带 Legendre 函数**（associated Legendre function）。它满足
    
    $$(1-x^2)y''-2xy'+\left[l(l+1)-\frac{m^2}{1-x^2}\right]y=0,$$
    
    并在 $[-1,1]$ 上带权 $1$ 正交，范数为 $\dfrac{2}{2l+1}\dfrac{(l+m)!}{(l-m)!}$。

!!! abstract "定义 4.2（球谐函数）"
    在球坐标的角变量 $(\theta,\varphi)$ 上，定义
    
    $$Y_l^m(\theta,\varphi)=(-1)^m\sqrt{\frac{2l+1}{4\pi}\frac{(l-m)!}{(l+m)!}}\,P_l^m(\cos\theta)\,\mathrm{e}^{\mathrm{i}m\varphi},\qquad -l\le m\le l,$$
    
    称为 **$l$ 阶 $m$ 次球谐函数**（spherical harmonic）。这里采用含 $(-1)^m$ 的 Condon–Shortley 相位约定；不同教材的相位可能相差一个常数，但正交性与展开公式不变。它们在单位球面上构成标准正交系：
    
    $$\int_0^{2\pi}\int_0^{\pi}Y_l^m(\theta,\varphi)\overline{Y_{l'}^{m'}(\theta,\varphi)}\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi=\delta_{ll'}\delta_{mm'}.$$

球谐函数是球面上 Laplace–Beltrami 算子的本征函数，本征值为 $-l(l+1)$。因此球域内 Laplace 方程的有界解可写成

$$u(r,\theta,\varphi)=\sum_{l=0}^{\infty}\sum_{m=-l}^{l}A_{lm}r^lY_l^m(\theta,\varphi),$$

球外问题则把 $r^l$ 换成 $r^{-l-1}$；一般区域还要叠加两项。量子力学中的氢原子波函数正是径向函数与球谐函数的乘积，见[氢原子与角动量](../../physics/quantum/hydrogen.md)。

## 5. 正交展开与渐近行为

!!! abstract "定理 5.1（广义 Fourier 展开）"
    设 $\{\phi_n\}$ 是区间 $(a,b)$ 上带权 $w(x)>0$ 的完备正交系，则对满足适当光滑性且满足边界条件的函数 $f$，有
    
    $$f(x)=\sum_{n=1}^{\infty}c_n\phi_n(x),\qquad c_n=\frac{\int_a^b w(x)f(x)\phi_n(x)\,\mathrm{d}x}{\int_a^b w(x)\phi_n^2(x)\,\mathrm{d}x}.$$
    
    若 $f$ 分段光滑，则级数在连续点收敛于 $f$，在间断点收敛于左右极限的平均；在平方可积意义下，Parseval 等式 $\int w f^2=\sum_n c_n^2\|\phi_n\|^2$ 成立。

当 $x\to\infty$ 时，Bessel 函数有渐近公式

$$J_\nu(x)\sim\sqrt{\frac{2}{\pi x}}\cos\left(x-\frac{\nu\pi}{2}-\frac{\pi}{4}\right),\qquad Y_\nu(x)\sim\sqrt{\frac{2}{\pi x}}\sin\left(x-\frac{\nu\pi}{2}-\frac{\pi}{4}\right).$$

振幅按 $x^{-1/2}$ 衰减，零点近似为 $\mu_{n,m}\approx\left(m+\dfrac{n}{2}-\dfrac14\right)\pi$。Legendre 多项式在 $[-1,1]$ 内有界，$|P_l(x)|\le1$，但在端点附近变化加剧；这些渐近信息是判断级数收敛速度与设计数值算法的依据。

## 例题

!!! example "例 2.1（半整数阶 Bessel 函数）"
    证明 $J_{1/2}(x)=\sqrt{\dfrac{2}{\pi x}}\sin x$。

??? note "解答"
    在定义中取 $\nu=1/2$，利用 $\Gamma(k+3/2)=\dfrac{(2k+1)!}{4^k k!\,2}\sqrt{\pi}$，得
    
    $$J_{1/2}(x)=\sum_{k=0}^{\infty}\frac{(-1)^k}{k!\,\Gamma(k+3/2)}\left(\frac{x}{2}\right)^{2k+1/2}=\sqrt{\frac{2}{\pi x}}\sum_{k=0}^{\infty}\frac{(-1)^kx^{2k+1}}{(2k+1)!}.$$
    
    右端的级数正是 $\sin x$ 的 Taylor 展开，故结论成立。同理可得 $J_{-1/2}(x)=\sqrt{\dfrac{2}{\pi x}}\cos x$。$\square$

!!! example "例 3.1（Legendre 展开）"
    将 $f(x)=x^2$ 在 $[-1,1]$ 上按 Legendre 多项式展开。

??? note "解答"
    由正交性，$c_n=\dfrac{2n+1}{2}\displaystyle\int_{-1}^{1}x^2P_n(x)\,\mathrm{d}x$。由于 $x^2$ 是偶函数，$c_1=0$；
    
    $$c_0=\frac12\int_{-1}^{1}x^2\,\mathrm{d}x=\frac13,\qquad c_2=\frac52\int_{-1}^{1}x^2\frac{3x^2-1}{2}\,\mathrm{d}x=\frac23.$$
    
    $n\ge3$ 时 $x^2$ 与 $P_n$ 正交，故
    
    $$x^2=\frac13P_0(x)+\frac23P_2(x).$$
    
    代回 $P_0=1$、$P_2=(3x^2-1)/2$，右端确为 $x^2$。$\square$

!!! example "例 5.1（Bessel 级数）"
    将 $f(x)=1$ 在 $(0,a)$ 上按 $\left\{J_0(\mu_{0,m}x/a)\right\}$ 展开。

??? note "解答"
    由定理 2.2，系数为
    
    $$c_m=\frac{\int_0^a xJ_0(\mu_{0,m}x/a)\,\mathrm{d}x}{\frac{a^2}{2}J_1^2(\mu_{0,m})}.$$
    
    令 $t=\mu_{0,m}x/a$，利用 $\dfrac{\mathrm{d}}{\mathrm{d}t}[tJ_1(t)]=tJ_0(t)$，得
    
    $$\int_0^a xJ_0\left(\mu_{0,m}\frac{x}{a}\right)\mathrm{d}x=\frac{a^2}{\mu_{0,m}^2}\int_0^{\mu_{0,m}}tJ_0(t)\,\mathrm{d}t=\frac{a^2J_1(\mu_{0,m})}{\mu_{0,m}}.$$
    
    故 $c_m=\dfrac{2}{\mu_{0,m}J_1(\mu_{0,m})}$，即
    
    $$1=\sum_{m=1}^{\infty}\frac{2}{\mu_{0,m}J_1(\mu_{0,m})}J_0\left(\mu_{0,m}\frac{x}{a}\right),\qquad 0<x<a.$$
    
    $\square$

## 习题

1. 利用递推公式由 $J_0,J_1$ 表示 $J_2$ 与 $J_3$。
2. 证明 $P_l(-x)=(-1)^lP_l(x)$，并求 $\displaystyle\int_{-1}^{1}xP_2(x)\,\mathrm{d}x$。
3. 将 $f(x)=x^3$ 在 $[-1,1]$ 上按 Legendre 多项式展开。
4. 写出 $Y_1^0(\theta,\varphi)$ 与 $Y_1^1(\theta,\varphi)$ 的显式表达式（可利用 $P_1^0=\cos\theta$、$P_1^1=-\sin\theta$）。

??? note "习题答案"
    **1.** 由 $J_{\nu-1}+J_{\nu+1}=\dfrac{2\nu}{x}J_\nu$ 取 $\nu=1$ 得 $J_2=\dfrac{2}{x}J_1-J_0$；再取 $\nu=2$ 得 $J_3=\dfrac{4}{x}J_2-J_1=\left(\dfrac{8}{x^2}-1\right)J_1-\dfrac{4}{x}J_0$。
    
    **2.** Rodrigues 公式中 $(x^2-1)^l$ 是偶函数，求 $l$ 阶导数后奇偶性为 $(-1)^l$，故 $P_l(-x)=(-1)^lP_l(x)$。$xP_2(x)$ 是奇函数，积分为 $0$。
    
    **3.** $x^3=\dfrac35P_1(x)+\dfrac25P_3(x)$。
    
    **4.** $Y_1^0=\sqrt{\dfrac{3}{4\pi}}\cos\theta$；由定义，$Y_1^1=(-1)\sqrt{\dfrac{3}{8\pi}}(-\sin\theta)\mathrm{e}^{\mathrm{i}\varphi}=\sqrt{\dfrac{3}{8\pi}}\sin\theta\,\mathrm{e}^{\mathrm{i}\varphi}$。

## 相关页面

- 先修：[分离变量法](separation.md)、[数学物理方程与定解问题](pde-modeling.md)
- 后续：[积分变换方法与 Green 函数](integral-transform.md)
- 物理应用：[氢原子与角动量](../../physics/quantum/hydrogen.md)
- 数值方法：[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)

## 教材出处

教材：*数学物理方法*（严镇军），第 10 章“特殊函数”，PDF p.266–300。

# 积分变换方法与 Green 函数

积分变换把偏微分方程对某个自变量的求导运算化为像函数上的乘法：Fourier 变换适用于整个实轴上的空间变量，Laplace 变换适用于 $t\ge0$ 上的时间变量。变换后偏微分方程变成常微分方程，解出像函数再反演即可。Green 函数与基本解则从点源出发，把非齐次方程的解写成源项的积分。本页介绍这两条互相补充的解法。

!!! tip "前置与后续"
    前置：[拉普拉斯变换](laplace-transform.md)中的定义、性质与反演；[数学物理方程与定解问题](pde-modeling.md)中的定解条件与叠加原理。后续可与[分离变量法](separation.md)、[特殊函数](special-functions.md)对照阅读：有界区域常用分离变量，无界区域常用积分变换。物理应用见[薛定谔方程与一维定态问题](../../physics/quantum/schrodinger.md)。

## 1. Fourier 变换及其性质

!!! abstract "定义 1.1（Fourier 变换）"
    设 $f(x)$ 在 $(-\infty,\infty)$ 上绝对可积且逐段光滑，称
    
    $$F(\omega)=\mathcal{F}[f](\omega)=\int_{-\infty}^{\infty}f(x)\mathrm{e}^{-\mathrm{i}\omega x}\,\mathrm{d}x$$
    
    为 $f$ 的 **Fourier 变换**（Fourier transform），并称
    
    $$f(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}F(\omega)\mathrm{e}^{\mathrm{i}\omega x}\,\mathrm{d}\omega$$
    
    为**反演公式**（inversion formula）。在 $f$ 的连续点处反演公式成立；在间断点处右端收敛于左右极限的平均。

若把 $x$ 看作空间变量、$\omega$ 看作频率，Fourier 变换就是把函数分解为连续频率的复指数波。求导在频率域中变成乘以 $\mathrm{i}\omega$，这是它能解常系数偏微分方程的根本原因。

!!! abstract "定理 1.1（Fourier 变换的微分与卷积性质）"
    在 $f$ 及其导数于无穷远处趋于零、且变换存在的条件下，
    
    $$\mathcal{F}[f']=\mathrm{i}\omega\mathcal{F}[f],\qquad \mathcal{F}[f'']=-\omega^2\mathcal{F}[f].$$
    
    对高维情形，$\mathcal{F}[\Delta f]=-|\boldsymbol{k}|^2\mathcal{F}[f]$。若 $f,g$ 绝对可积，则卷积
    
    $$(f*g)(x)=\int_{-\infty}^{\infty}f(x-y)g(y)\,\mathrm{d}y$$
    
    的 Fourier 变换满足
    
    $$\mathcal{F}[f*g]=\mathcal{F}[f]\cdot\mathcal{F}[g].$$

??? note "证明"
    **要证**：$\mathcal{F}[f']=\mathrm{i}\omega\mathcal{F}[f]$、$\mathcal{F}[f'']=-\omega^2\mathcal{F}[f]$，以及 $\mathcal{F}[f*g]=\mathcal{F}[f]\cdot\mathcal{F}[g]$。
    
    由定义并分部积分，
    
    $$\mathcal{F}[f']=\int_{-\infty}^{\infty}f'(x)\mathrm{e}^{-\mathrm{i}\omega x}\,\mathrm{d}x=f(x)\mathrm{e}^{-\mathrm{i}\omega x}\Big|_{-\infty}^{\infty}+\mathrm{i}\omega\int_{-\infty}^{\infty}f(x)\mathrm{e}^{-\mathrm{i}\omega x}\,\mathrm{d}x.$$
    
    因 $f(x)\to0$（$|x|\to\infty$），边界项为零，故 $\mathcal{F}[f']=\mathrm{i}\omega\mathcal{F}[f]$。对 $f''$ 再用一次即得第二式。卷积性质由交换积分次序得到：
    
    $$\mathcal{F}[f*g]=\int\mathrm{e}^{-\mathrm{i}\omega x}\int f(x-y)g(y)\,\mathrm{d}y\,\mathrm{d}x=\int g(y)\mathrm{e}^{-\mathrm{i}\omega y}\left(\int f(x-y)\mathrm{e}^{-\mathrm{i}\omega(x-y)}\mathrm{d}x\right)\mathrm{d}y=F(\omega)G(\omega).$$
    
    $\square$

## 2. 用 Fourier 变换解 PDE

以无界杆的热传导方程为例。对空间变量 $x$ 作 Fourier 变换，记

$$\hat u(\omega,t)=\mathcal{F}[u(\cdot,t)](\omega),\qquad \hat\varphi(\omega)=\mathcal{F}[\varphi](\omega).$$

定解问题

$$u_t=a^2u_{xx},\qquad u(x,0)=\varphi(x)$$

变为常微分方程的初始问题

$$\hat u_t=-a^2\omega^2\hat u,\qquad \hat u(\omega,0)=\hat\varphi(\omega).$$

其解为 $\hat u=\hat\varphi\,\mathrm{e}^{-a^2\omega^2t}$。由于 $\mathrm{e}^{-a^2\omega^2t}$ 是热核

$$G(x,t)=\frac{1}{2a\sqrt{\pi t}}\exp\left(-\frac{x^2}{4a^2t}\right)$$

的 Fourier 变换，反演就是把 $\hat\varphi\,\mathrm{e}^{-a^2\omega^2t}$ 与热核作卷积，其结果写在下面的命题里。

!!! abstract "命题 2.1（无界杆热传导方程初值问题的解）"
    设 $\varphi$ 在 $(-\infty,\infty)$ 上连续有界，$G(x,t)=\dfrac{1}{2a\sqrt{\pi t}}\exp\left(-\dfrac{x^2}{4a^2t}\right)$ 为热核（$a>0$，$t>0$）。则初值问题 $u_t=a^2u_{xx}$、$u(x,0)=\varphi(x)$（$-\infty<x<\infty$）的解为
    
    $$u(x,t)=\int_{-\infty}^{\infty}G(x-y,t)\varphi(y)\,\mathrm{d}y.$$

??? note "推导"
    **目标**：由像函数 $\hat u(\omega,t)=\hat\varphi(\omega)\mathrm{e}^{-a^2\omega^2t}$ 反演，得到 $u(x,t)=\int_{-\infty}^{\infty}G(x-y,t)\varphi(y)\,\mathrm{d}y$，其中 $G$ 为热核。
    
    常微分方程 $\hat u_t=-a^2\omega^2\hat u$ 的解为 $\hat u=\hat\varphi(\omega)\mathrm{e}^{-a^2\omega^2t}$。为求反演，利用标准积分
    
    $$\int_{-\infty}^{\infty}\mathrm{e}^{-a^2\omega^2t}\mathrm{e}^{\mathrm{i}\omega x}\,\mathrm{d}\omega=\sqrt{\frac{\pi}{a^2t}}\,\mathrm{e}^{-x^2/(4a^2t)},$$
    
    于是 $\mathcal{F}^{-1}[\mathrm{e}^{-a^2\omega^2t}]=\dfrac{1}{2a\sqrt{\pi t}}\mathrm{e}^{-x^2/(4a^2t)}=G(x,t)$。再由 $\mathcal{F}^{-1}[\hat\varphi\mathrm{e}^{-a^2\omega^2t}]=\varphi*G$ 得到热核与初始函数的卷积，即
    
    $$u(x,t)=\int_{-\infty}^{\infty}G(x-y,t)\varphi(y)\,\mathrm{d}y.$$
    
    $\square$

热核 $G(x,t)$ 是初始时刻位于原点的单位热源在时刻 $t$ 的温度分布：它关于 $x$ 是 Gauss 分布，方差 $2a^2t$ 随时间增大，峰值按 $t^{-1/2}$ 衰减，总面积保持为 $1$。这直观地说明了扩散的平滑作用与传播速度为无穷大的特点。

## 3. 用 Laplace 变换解初值问题

!!! abstract "定义 3.1（Laplace 变换）"
    设 $f(t)$ 在 $t\ge0$ 上分段连续且增长不超过指数阶，称
    
    $$F(s)=\mathcal{L}[f](s)=\int_0^{\infty}f(t)\mathrm{e}^{-st}\,\mathrm{d}t$$
    
    为 $f$ 的 **Laplace 变换**（Laplace transform）。其基本性质为
    
    $$\mathcal{L}[f']=sF(s)-f(0),\qquad \mathcal{L}[f'']=s^2F(s)-sf(0)-f'(0),\qquad \mathcal{L}[f*g]=F(s)G(s).$$
    
    反演由 Bromwich 积分给出；实际计算常查表或利用部分分式。

用 Laplace 变换解 PDE 的步骤与 Fourier 变换类似，只是对时间 $t$ 变换，把 $x$ 留作参数：变换后得到关于 $x$ 的常微分方程，边界条件也同时变换。下面用一个半无界弦的例子说明。

## 4. $\delta$ 函数

!!! abstract "定义 4.1（$\delta$ 函数及其性质）"
    **Dirac $\delta$ 函数**（Dirac delta function）是由
    
    $$\delta(x)=0\ (x\ne0),\qquad \int_{-\infty}^{\infty}\delta(x)\,\mathrm{d}x=1$$
    
    直观定义、并由抽样性质
    
    $$\int_{-\infty}^{\infty}\delta(x-x_0)\varphi(x)\,\mathrm{d}x=\varphi(x_0)$$
    
    严格刻画广义函数。它不是古典意义下的函数，而是作用在连续函数上的线性泛函。
    
    常用性质：$\delta(-x)=\delta(x)$，$x\delta(x)=0$，$\delta*\varphi=\varphi$，$\mathcal{F}[\delta]=1$，以及
    
    $$\int_{-\infty}^{\infty}\delta'(x)\varphi(x)\,\mathrm{d}x=-\varphi'(0).$$
    
    三维 $\delta$ 函数定义为 $\delta(\boldsymbol{x})=\delta(x)\delta(y)\delta(z)$，表示集中在原点的单位点源。

$\delta$ 函数把“点源”这一物理概念变成可运算的数学对象：点电荷的体密度、集中力的分布密度、初始时刻的瞬时扰动，都可以写成 $\delta$ 的倍数。它的 Fourier 变换为 $1$，说明点源包含所有频率的成分。

## 5. 基本解

!!! abstract "定义 5.1（基本解）"
    设 $L$ 是常系数线性偏微分算子。若广义函数 $E$ 满足
    
    $$LE=\delta(\boldsymbol{x})$$
    
    则称 $E$ 为 $L$ 的**基本解**（fundamental solution），也称为**点源函数**。若点源位于 $\boldsymbol{x}_0$，相应的解为 $E(\boldsymbol{x}-\boldsymbol{x}_0)$。

!!! abstract "定理 5.1（基本解与卷积）"
    设 $E$ 是 $L$ 的基本解，$f$ 为连续且使卷积有意义的函数，则
    
    $$u=E*f$$
    
    满足 $Lu=f$。因此只要求出点源的场，任何连续分布源的场都可由叠加（卷积）得到。

??? note "证明"
    **要证**：$u=E*f$ 满足 $Lu=f$。
    
    由 $LE=\delta$ 及平移不变性，$L E(\boldsymbol{x}-\boldsymbol{y})=\delta(\boldsymbol{x}-\boldsymbol{y})$。交换微分与积分次序，
    
    $$L(E*f)(\boldsymbol{x})=\int L E(\boldsymbol{x}-\boldsymbol{y})f(\boldsymbol{y})\,\mathrm{d}\boldsymbol{y}=\int\delta(\boldsymbol{x}-\boldsymbol{y})f(\boldsymbol{y})\,\mathrm{d}\boldsymbol{y}=f(\boldsymbol{x}).$$
    
    这正是 $Lu=f$ 的定义。若还要求满足齐次边界条件，则需把 $E$ 换成相应的 Green 函数。$\square$

几个常用的基本解：三维 Laplace 算子 $-\Delta$ 的基本解为 $E=\dfrac{1}{4\pi|\boldsymbol{x}|}$；一维热算子 $\partial_t-a^2\partial_x^2$ 的基本解为 $E=G(x,t)H(t)$，其中 $G$ 是第 2 节的热核，$H$ 为 Heaviside 函数；三维波算子 $\partial_{tt}-a^2\Delta$ 的基本解为

$$E(\boldsymbol{x},t)=\frac{1}{4\pi a^2|\boldsymbol{x}|}\delta\left(t-\frac{|\boldsymbol{x}|}{a}\right).$$

它表示扰动以速度 $a$ 沿球面传播，是下一节推迟势的来源。

## 6. Green 函数与积分表示

!!! abstract "定义 6.1（Green 函数）"
    设 $\Omega$ 是有界区域。泊松方程第一边值问题的 **Green 函数**（Green function）是满足
    
    $$-\Delta_{\boldsymbol{x}}G(\boldsymbol{x},\boldsymbol{x}_0)=\delta(\boldsymbol{x}-\boldsymbol{x}_0)\quad(\boldsymbol{x}\in\Omega),\qquad G(\boldsymbol{x},\boldsymbol{x}_0)=0\quad(\boldsymbol{x}\in\partial\Omega)$$
    
    的解。它表示在接地边界内点 $\boldsymbol{x}_0$ 处放置单位点源时，区域内产生的势。Green 函数关于两个变量对称：$G(\boldsymbol{x},\boldsymbol{x}_0)=G(\boldsymbol{x}_0,\boldsymbol{x})$。

!!! abstract "定理 6.1（Green 表示公式）"
    设 $u$ 满足 $-\Delta u=f$（$\boldsymbol{x}\in\Omega$）与 $u|_{\partial\Omega}=\varphi$，则
    
    $$u(\boldsymbol{x}_0)=\int_{\Omega}G(\boldsymbol{x},\boldsymbol{x}_0)f(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}-\int_{\partial\Omega}\varphi(\boldsymbol{x})\frac{\partial G(\boldsymbol{x},\boldsymbol{x}_0)}{\partial n_x}\,\mathrm{d}S_x,$$
    
    其中 $n_x$ 是边界的外法向。第一项是体内源项的贡献，第二项是边界条件的贡献。

??? note "证明"
    **要证**：$u(\boldsymbol{x}_0)=\int_{\Omega}G(\boldsymbol{x},\boldsymbol{x}_0)f(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}-\int_{\partial\Omega}\varphi(\boldsymbol{x})\dfrac{\partial G(\boldsymbol{x},\boldsymbol{x}_0)}{\partial n_x}\,\mathrm{d}S_x$。
    
    在第二 Green 公式
    
    $$\int_{\Omega}(u\Delta G-G\Delta u)\,\mathrm{d}\boldsymbol{x}=\int_{\partial\Omega}\left(u\frac{\partial G}{\partial n}-G\frac{\partial u}{\partial n}\right)\mathrm{d}S$$
    
    中代入 $\Delta G=-\delta(\boldsymbol{x}-\boldsymbol{x}_0)$、$\Delta u=-f$。左端为
    
    $$\int_{\Omega}\bigl[-u\delta(\boldsymbol{x}-\boldsymbol{x}_0)+Gf\bigr]\mathrm{d}\boldsymbol{x}=-u(\boldsymbol{x}_0)+\int_{\Omega}Gf\,\mathrm{d}\boldsymbol{x}.$$
    
    右端因 $G|_{\partial\Omega}=0$ 只剩 $\displaystyle\int_{\partial\Omega}\varphi\frac{\partial G}{\partial n}\mathrm{d}S$。移项即得
    
    $$u(\boldsymbol{x}_0)=\int_{\Omega}G(\boldsymbol{x},\boldsymbol{x}_0)f(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}-\int_{\partial\Omega}\varphi(\boldsymbol{x})\frac{\partial G(\boldsymbol{x},\boldsymbol{x}_0)}{\partial n_x}\,\mathrm{d}S_x.$$
    
    $\square$

对上半空间 $z>0$，用镜像法可得 Green 函数

$$G(\boldsymbol{x},\boldsymbol{x}_0)=\frac{1}{4\pi}\left(\frac{1}{|\boldsymbol{x}-\boldsymbol{x}_0|}-\frac{1}{|\boldsymbol{x}-\boldsymbol{x}_0^*|}\right),$$

其中 $\boldsymbol{x}_0^*=(x_0,y_0,-z_0)$ 是 $\boldsymbol{x}_0$ 关于平面 $z=0$ 的镜像点。代入 Green 公式即得上半空间 Laplace 方程 Dirichlet 问题的 Poisson 积分

$$u(x_0,y_0,z_0)=\frac{z_0}{2\pi}\int_{\mathbb{R}^2}\frac{\varphi(\xi,\eta)}{[(x_0-\xi)^2+(y_0-\eta)^2+z_0^2]^{3/2}}\,\mathrm{d}\xi\,\mathrm{d}\eta.$$

## 例题

!!! example "例 2.1（Gauss 初值的热传导）"
    求解 $u_t=a^2u_{xx}$（$-\infty<x<\infty$），$u(x,0)=\mathrm{e}^{-x^2}$。

??? note "解答"
    由第 2 节的积分表达式，
    
    $$u(x,t)=\frac{1}{2a\sqrt{\pi t}}\int_{-\infty}^{\infty}\exp\left(-\frac{(x-y)^2}{4a^2t}-y^2\right)\mathrm{d}y.$$
    
    把指数配方：$-\dfrac{(x-y)^2}{4a^2t}-y^2=-\dfrac{(1+4a^2t)y^2-2xy+x^2}{4a^2t}$，对 $y$ 完成平方后利用 $\int\mathrm{e}^{-\alpha y^2}\mathrm{d}y=\sqrt{\pi/\alpha}$，得
    
    $$u(x,t)=\frac{1}{\sqrt{1+4a^2t}}\exp\left(-\frac{x^2}{1+4a^2t}\right).$$
    
    初始时刻 $t=0$ 时确为 $\mathrm{e}^{-x^2}$，且解关于 $x$ 为偶函数。$\square$

!!! example "例 3.1（半无界弦的 Laplace 变换解）"
    求解 $u_{tt}=a^2u_{xx}$（$x>0$，$t>0$），$u(0,t)=\sin\omega t$，$u(x,0)=u_t(x,0)=0$，并假设 $u$ 在 $x\to\infty$ 时有界。

??? note "解答"
    对 $t$ 作 Laplace 变换，记 $U(x,s)=\mathcal{L}[u(x,\cdot)](s)$。由零初始条件，$\mathcal{L}[u_{tt}]=s^2U$；边界条件变为 $U(0,s)=\dfrac{\omega}{s^2+\omega^2}$。方程化为
    
    $$a^2U_{xx}-s^2U=0,$$
    
    其有界解为 $U=A\mathrm{e}^{-sx/a}$。由边界条件得 $A=\dfrac{\omega}{s^2+\omega^2}$，故
    
    $$U(x,s)=\frac{\omega}{s^2+\omega^2}\mathrm{e}^{-sx/a}.$$
    
    查表并用位移性质 $\mathcal{L}^{-1}[F(s)\mathrm{e}^{-s\tau}]=f(t-\tau)H(t-\tau)$，得
    
    $$u(x,t)=\sin\left(\omega\left(t-\frac{x}{a}\right)\right)H\left(t-\frac{x}{a}\right).$$
    
    边界扰动以速度 $a$ 向右传播，在 $t<x/a$ 时弦尚未振动，体现了波动方程的有限传播速度。$\square$

!!! example "例 6.1（上半空间的 Green 函数）"
    求上半空间 $z>0$ 内 Laplace 方程 Dirichlet 问题的 Green 函数，并写出解的积分表示。

??? note "解答"
    设源点为 $\boldsymbol{x}_0=(x_0,y_0,z_0)$，$z_0>0$。取镜像点 $\boldsymbol{x}_0^*=(x_0,y_0,-z_0)$，令
    
    $$G(\boldsymbol{x},\boldsymbol{x}_0)=\frac{1}{4\pi}\left(\frac{1}{|\boldsymbol{x}-\boldsymbol{x}_0|}-\frac{1}{|\boldsymbol{x}-\boldsymbol{x}_0^*|}\right).$$
    
    当 $\boldsymbol{x}$ 位于平面 $z=0$ 上时，$|\boldsymbol{x}-\boldsymbol{x}_0|=|\boldsymbol{x}-\boldsymbol{x}_0^*|$，故 $G=0$，满足零边界条件；在区域内部，第二项是调和函数，第一项满足 $-\Delta(1/(4\pi r))=\delta$，故 $G$ 是 Green 函数。
    
    由定理 6.1，
    
    $$u(\boldsymbol{x}_0)=\int_{z>0}G(\boldsymbol{x},\boldsymbol{x}_0)f(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}-\int_{z=0}\varphi(\boldsymbol{x})\frac{\partial G}{\partial n_x}\mathrm{d}S_x.$$
    
    对无源情形 $f=0$，计算 $\left.\dfrac{\partial G}{\partial n_x}\right|_{z=0}$（外法向为 $-\boldsymbol{e}_z$）可得
    
    $$\frac{\partial G}{\partial n_x}\Big|_{z=0}=-\frac{z_0}{2\pi[(x_0-\xi)^2+(y_0-\eta)^2+z_0^2]^{3/2}},$$
    
    代回即得第 6 节末的 Poisson 积分。$\square$

## 习题

1. 求 $f(x)=\mathrm{e}^{-|x|}$ 的 Fourier 变换。
2. 求解 $u_t=a^2u_{xx}$（$-\infty<x<\infty$），$u(x,0)=1$（$|x|<l$），$u(x,0)=0$（$|x|>l$），用误差函数表示结果。
3. 用 Laplace 变换求解半无界热传导问题：$u_t=a^2u_{xx}$（$x>0$），$u(0,t)=u_0$，$u(x,0)=0$，$u$ 有界。
4. 验证 $E(x)=|x|/2$ 是一维 Laplace 算子 $\dfrac{\mathrm{d}^2}{\mathrm{d}x^2}$ 的基本解。

??? note "习题答案"
    **1.** $\mathcal{F}[\mathrm{e}^{-|x|}]=\displaystyle\int_{-\infty}^{0}\mathrm{e}^{x(1-\mathrm{i}\omega)}\mathrm{d}x+\int_0^{\infty}\mathrm{e}^{-x(1+\mathrm{i}\omega)}\mathrm{d}x=\frac{1}{1-\mathrm{i}\omega}+\frac{1}{1+\mathrm{i}\omega}=\frac{2}{1+\omega^2}$。
    
    **2.** $u=\dfrac12\left[\operatorname{erf}\left(\dfrac{l-x}{2a\sqrt t}\right)+\operatorname{erf}\left(\dfrac{l+x}{2a\sqrt t}\right)\right]$。
    
    **3.** 对 $t$ 变换得 $a^2U_{xx}=sU$，有界解 $U=\dfrac{u_0}{s}\mathrm{e}^{-x\sqrt{s}/a}$。由 $\mathcal{L}^{-1}\left[\dfrac1s\mathrm{e}^{-x\sqrt{s}/a}\right]=\operatorname{erfc}\left(\dfrac{x}{2a\sqrt t}\right)$ 得 $u=u_0\operatorname{erfc}\left(\dfrac{x}{2a\sqrt t}\right)$。
    
    **4.** 在分布意义下，$|x|'=\operatorname{sgn}x$，$\operatorname{sgn}'=2\delta(x)$，故 $\dfrac{\mathrm{d}^2}{\mathrm{d}x^2}\dfrac{|x|}{2}=\dfrac12\cdot2\delta(x)=\delta(x)$，即 $E=|x|/2$ 满足 $E''=\delta$。对算子 $-\dfrac{\mathrm{d}^2}{\mathrm{d}x^2}$，基本解则应取 $-|x|/2$。

## 相关页面

- 先修：[拉普拉斯变换](laplace-transform.md)、[数学物理方程与定解问题](pde-modeling.md)
- 后续：[分离变量法](separation.md)、[特殊函数](special-functions.md)
- 物理应用：[薛定谔方程与一维定态问题](../../physics/quantum/schrodinger.md)
- 数值方法：[常微分方程数值解](../numerical-analysis/ode.md)

## 教材出处

教材：*数学物理方法*（严镇军），第 11 章“积分变换方法”与第 12 章“基本解和解的积分表达式”，PDF p.301–360。

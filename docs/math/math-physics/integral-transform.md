# 积分变换方法与 Green 函数

积分变换（integral transform）把偏微分方程对某个自变量的求导化为像函数上的乘法，Fourier 变换（Fourier transform）与 Laplace 变换（Laplace transform）分别适用于整个实轴上的空间变量和 $t\ge0$ 上的时间变量。本页从 Fourier 变换的定义与运算性质出发，先解无界杆的热传导方程，再用 Laplace 变换解半无界弦，最后引入 $\delta$ 函数（Dirac delta function）、基本解（fundamental solution）与 Green 函数（Green function）的积分表示。这条路线处理无界区域，与有界区域上的分离变量法互补。

!!! tip "前置与后续"
    前置：[拉普拉斯变换](laplace-transform.md)中的微分性质；[数学物理方程与定解问题](pde-modeling.md)中的定解条件与叠加原理。后续：[分离变量法](separation.md)与[特殊函数](special-functions.md)处理有界区域，可与本页的无界区域方法对照；物理应用见[薛定谔方程与一维定态问题](../../physics/quantum/schrodinger.md)。本区目录是[数学物理方法](index.md)。

## 1. Fourier 变换及其性质

Fourier 变换把函数分解为连续频率的复指数波，求导在频率域中化为乘法；本节给出定义、反演以及求导与卷积两条运算性质。

!!! abstract "定义 1.1（Fourier 变换）"
    设 $f(x)$ 在 $(-\infty,\infty)$ 上绝对可积且逐段光滑。称

    $$F(\omega)=\mathcal{F}[f](\omega)=\int_{-\infty}^{\infty}f(x)\mathrm{e}^{-\mathrm{i}\omega x}\,\mathrm{d}x$$

    为 $f$ 的 **Fourier 变换**（Fourier transform），并称

    $$f(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}F(\omega)\mathrm{e}^{\mathrm{i}\omega x}\,\mathrm{d}\omega$$

    为**反演公式**（inversion formula），反演算子记作 $\mathcal{F}^{-1}$。在 $f$ 的连续点处反演公式成立；在间断点处右端收敛于左右极限的平均。

!!! abstract "定理 1.1（Fourier 变换的微分与卷积性质）"
    设 $f$ 二阶连续可导，$f,f',f''$ 绝对可积，且 $f(x),f'(x)\to0$（$|x|\to\infty$）。则

    $$\mathcal{F}[f']=\mathrm{i}\omega\mathcal{F}[f],\qquad \mathcal{F}[f'']=-\omega^2\mathcal{F}[f].$$

    若 $f,g$ 绝对可积，则卷积（convolution）

    $$(f*g)(x)=\int_{-\infty}^{\infty}f(x-y)g(y)\,\mathrm{d}y$$

    的 Fourier 变换满足

    $$\mathcal{F}[f*g](\omega)=\mathcal{F}[f](\omega)\mathcal{F}[g](\omega).$$

??? note "证明"
    **要证**：$\mathcal{F}[f']=\mathrm{i}\omega\mathcal{F}[f]$、$\mathcal{F}[f'']=-\omega^2\mathcal{F}[f]$ 与 $\mathcal{F}[f*g]=\mathcal{F}[f]\cdot\mathcal{F}[g]$。

    **已知**：$f,f',f''$ 绝对可积，$f(x),f'(x)\to0$（$|x|\to\infty$）；$f,g$ 绝对可积。

    **第一步（分部积分）**：由定义，

    $$\mathcal{F}[f']=\int_{-\infty}^{\infty}f'(x)\mathrm{e}^{-\mathrm{i}\omega x}\,\mathrm{d}x=f(x)\mathrm{e}^{-\mathrm{i}\omega x}\Big|_{-\infty}^{\infty}+\mathrm{i}\omega\int_{-\infty}^{\infty}f(x)\mathrm{e}^{-\mathrm{i}\omega x}\,\mathrm{d}x.$$

    因 $f(x)\to0$（$|x|\to\infty$），边界项为零，故 $\mathcal{F}[f']=\mathrm{i}\omega\mathcal{F}[f]$。

    **第二步（再求一次导）**：以 $f'$ 代 $f$（此时 $f'\to0$）重复第一步，得 $\mathcal{F}[f'']=\mathrm{i}\omega\mathcal{F}[f']=-\omega^2\mathcal{F}[f]$。

    **第三步（交换积分次序）**：记 $F=\mathcal{F}[f]$、$G=\mathcal{F}[g]$。由 $f,g$ 绝对可积可交换积分次序，

    $$\mathcal{F}[f*g]=\int_{-\infty}^{\infty}\mathrm{e}^{-\mathrm{i}\omega x}\int_{-\infty}^{\infty}f(x-y)g(y)\,\mathrm{d}y\,\mathrm{d}x=\int_{-\infty}^{\infty}g(y)\mathrm{e}^{-\mathrm{i}\omega y}\left(\int_{-\infty}^{\infty}f(x-y)\mathrm{e}^{-\mathrm{i}\omega(x-y)}\,\mathrm{d}x\right)\mathrm{d}y=G(\omega)F(\omega).$$

    **结论**：两条微分性质与卷积性质均成立。$\square$

## 2. 用 Fourier 变换解无界杆热传导方程

空间变量取遍整个实轴时没有边界条件，分离变量不再适用；Fourier 变换把空间导数化为乘法，从而把偏微分方程降为关于时间的常微分方程。

设温度 $u(x,t)$ 满足 $u_t=a^2u_{xx}$、初始条件 $u(x,0)=\varphi(x)$（$-\infty<x<\infty$，$a>0$ 为扩散系数）。对空间变量 $x$ 作 Fourier 变换，记

$$\hat u(\omega,t)=\mathcal{F}[u(\cdot,t)](\omega),\qquad \hat\varphi(\omega)=\mathcal{F}[\varphi](\omega).$$

方程与初始条件化为

$$\hat u_t=-a^2\omega^2\hat u,\qquad \hat u(\omega,0)=\hat\varphi(\omega),$$

解得 $\hat u=\hat\varphi\,\mathrm{e}^{-a^2\omega^2t}$。反演这一像函数，结果如下。

!!! abstract "命题 2.1（无界杆热传导方程初值问题的解）"
    设 $\varphi$ 在 $(-\infty,\infty)$ 上连续有界、绝对可积且逐段光滑，$a>0$，$t>0$，记热核（heat kernel）

    $$G(x,t)=\frac{1}{2a\sqrt{\pi t}}\exp\left(-\frac{x^2}{4a^2t}\right).$$

    则初值问题 $u_t=a^2u_{xx}$、$u(x,0)=\varphi(x)$（$-\infty<x<\infty$）的解为

    $$u(x,t)=\int_{-\infty}^{\infty}G(x-y,t)\varphi(y)\,\mathrm{d}y.$$

??? note "推导"
    **目标**：由 $\hat u(\omega,t)=\hat\varphi(\omega)\mathrm{e}^{-a^2\omega^2t}$ 反演，得到 $u(x,t)=\int_{-\infty}^{\infty}G(x-y,t)\varphi(y)\,\mathrm{d}y$。

    **已知**：$\varphi$ 连续有界且绝对可积；定理 1.1 的卷积性质。

    **第一步（计算标准积分）**：利用

    $$\int_{-\infty}^{\infty}\mathrm{e}^{-a^2\omega^2t}\mathrm{e}^{\mathrm{i}\omega x}\,\mathrm{d}\omega=\sqrt{\frac{\pi}{a^2t}}\,\mathrm{e}^{-x^2/(4a^2t)},$$

    得 $\mathcal{F}^{-1}[\mathrm{e}^{-a^2\omega^2t}]=\dfrac{1}{2a\sqrt{\pi t}}\mathrm{e}^{-x^2/(4a^2t)}=G(x,t)$。

    **第二步（识别热核）**：$G$ 在 $t>0$ 连续有界，故 $\hat\varphi\,\mathrm{e}^{-a^2\omega^2t}$ 的反演由卷积给出。

    **第三步（使用卷积性质）**：由定理 1.1，

    $$u(x,t)=\mathcal{F}^{-1}[\hat\varphi\,\mathrm{e}^{-a^2\omega^2t}]=\int_{-\infty}^{\infty}G(x-y,t)\varphi(y)\,\mathrm{d}y.$$

    **结论**：解是初始函数与热核的卷积。$\square$

热核 $G(x,t)$ 是 $t=0$ 时位于原点的单位热源在时刻 $t$ 的温度分布：它关于 $x$ 是 Gauss 分布，方差 $2a^2t$ 随时间增大，峰值按 $t^{-1/2}$ 衰减，总面积保持为 $1$。这直观地说明扩散的平滑作用与传播速度为无穷大的特点。

## 3. 用 Laplace 变换解初值问题

Laplace 变换的定义、存在性与反演见[拉普拉斯变换](laplace-transform.md)。本节使用其中的微分性质与位移性质：对 $t\ge0$ 上使下列变换存在的函数 $f$，记 $F(s)=\mathcal{L}[f](s)$（复变量 $s$），反演记为 $\mathcal{L}^{-1}$，则

$$\mathcal{L}[f']=sF(s)-f(0),\qquad \mathcal{L}[f'']=s^2F(s)-s f(0)-f'(0).$$

另记 Heaviside 阶跃函数 $H$（$t<0$ 时为 $0$，$t\ge0$ 时为 $1$），并用位移性质 $\mathcal{L}^{-1}[F(s)\mathrm{e}^{-s\tau}]=f(t-\tau)H(t-\tau)$（$\tau\ge0$）。用 Laplace 变换解偏微分方程时，对时间 $t$ 变换而把空间变量 $x$ 留作参数，步骤固定为：

1. 对 $t$ 取 Laplace 变换，把方程与初始、边界条件化为关于 $x$ 的常微分方程；
2. 用边界条件与有界性定出像函数 $U(x,s)=\mathcal{L}[u(x,t)](s)$；
3. 反演 $U$，代回方程并验证初始条件与边界条件。

!!! example "例 3.1（半无界弦的 Laplace 变换解）"
    求解 $u_{tt}=a^2u_{xx}$（$x>0$，$t>0$，$a>0$），$u(0,t)=\sin\omega t$（$\omega>0$），$u(x,0)=u_t(x,0)=0$，并设 $u$ 在 $x\to\infty$ 时有界。

??? note "解答"
    **求解**：对 $t$ 作 Laplace 变换，记 $U(x,s)=\mathcal{L}[u(x,t)](s)$。由零初始条件，$\mathcal{L}[u_{tt}]=s^2U$；边界条件变为 $U(0,s)=\dfrac{\omega}{s^2+\omega^2}$。方程化为

    $$a^2U_{xx}-s^2U=0,$$

    取有界解 $U=A\mathrm{e}^{-sx/a}$（$\operatorname{Re}s>0$）。由边界条件得 $A=\dfrac{\omega}{s^2+\omega^2}$，故

    $$U(x,s)=\frac{\omega}{s^2+\omega^2}\mathrm{e}^{-sx/a}.$$

    由位移性质，得

    $$u(x,t)=\sin\left(\omega\left(t-\frac{x}{a}\right)\right)H\left(t-\frac{x}{a}\right).$$

    边界扰动以速度 $a$ 向右传播；当 $t<x/a$ 时弦尚未振动，体现了波动方程的有限传播速度。$\square$

## 4. $\delta$ 函数与基本解

点电荷、集中力与瞬时扰动在数学上都对应点源；把点源写成 $\delta$ 函数后，非齐次方程的解可由点源解的叠加得到。

!!! abstract "定义 4.1（Dirac $\delta$ 函数）"
    **Dirac $\delta$ 函数**（Dirac delta function）由

    $$\delta(x)=0\ (x\ne0),\qquad \int_{-\infty}^{\infty}\delta(x)\,\mathrm{d}x=1$$

    直观定义，并由抽样性质（对连续函数 $\psi$）

    $$\int_{-\infty}^{\infty}\delta(x-x_0)\psi(x)\,\mathrm{d}x=\psi(x_0)$$

    刻画为广义函数（generalized function）：它不是古典意义下的函数，而是作用在连续函数上的线性泛函。常用性质（分布意义下）为 $\delta(-x)=\delta(x)$、$x\delta(x)=0$、$\delta*\psi=\psi$、$\mathcal{F}[\delta]=1$；三维情形为 $\delta(\boldsymbol{x})=\delta(x)\delta(y)\delta(z)$。

!!! abstract "定义 4.2（基本解）"
    设 $L$ 是常系数线性偏微分算子。若广义函数 $E$ 满足

    $LE=\delta,$

    则称 $E$ 为 $L$ 的**基本解**（fundamental solution），也称**点源函数**。点源位于 $\boldsymbol{x}_0$ 时相应的解为 $E(\boldsymbol{x}-\boldsymbol{x}_0)$。

!!! abstract "定理 4.1（基本解与卷积）"
    设 $E$ 是 $L$ 的基本解，$f$ 连续且使卷积

    $$(E*f)(\boldsymbol{x})=\int E(\boldsymbol{x}-\boldsymbol{y})f(\boldsymbol{y})\,\mathrm{d}\boldsymbol{y}$$

    有意义，则 $u=E*f$ 满足 $Lu=f$。

??? note "证明"
    **要证**：$u=E*f$ 满足 $Lu=f$。

    **已知**：$LE=\delta$，$L$ 为常系数线性偏微分算子，$f$ 连续且使卷积有意义。

    **第一步（平移）**：由 $LE=\delta$ 及平移不变性，$LE(\boldsymbol{x}-\boldsymbol{y})=\delta(\boldsymbol{x}-\boldsymbol{y})$。

    **第二步（交换微分与积分）**：

    $$L(E*f)(\boldsymbol{x})=\int LE(\boldsymbol{x}-\boldsymbol{y})f(\boldsymbol{y})\,\mathrm{d}\boldsymbol{y}=\int\delta(\boldsymbol{x}-\boldsymbol{y})f(\boldsymbol{y})\,\mathrm{d}\boldsymbol{y}.$$

    **第三步（抽样）**：由抽样性质，右端等于 $f(\boldsymbol{x})$，故 $L(E*f)=f$。

    **结论**：$Lu=f$。$\square$

几个常用的基本解：三维 Laplace 算子 $-\Delta$ 的基本解为 $E=\dfrac{1}{4\pi|\boldsymbol{x}|}$；一维热算子 $\partial_t-a^2\partial_x^2$ 的基本解为 $E=G(x,t)H(t)$，其中 $G$ 为第 2 节的热核；三维波算子 $\partial_{tt}-a^2\Delta$ 的基本解为

$$E(\boldsymbol{x},t)=\frac{1}{4\pi a^2|\boldsymbol{x}|}\delta\left(t-\frac{|\boldsymbol{x}|}{a}\right).$$

它表示扰动以速度 $a$ 沿球面传播。

## 5. Green 函数与积分表示

基本解满足全空间的 $LE=\delta$，没有边界条件；有界区域还要叠加满足齐次边界条件的解，这正是 Green 函数。

!!! abstract "定义 5.1（Green 函数）"
    设 $\Omega$ 是具有光滑边界的有界区域，记 $\Delta_{\boldsymbol{x}}$ 为关于 $\boldsymbol{x}$ 的 Laplace 算子。泊松方程（Poisson equation）的 Dirichlet 问题（第一边值问题）的 **Green 函数**（Green function）是满足

    $$-\Delta_{\boldsymbol{x}}G(\boldsymbol{x},\boldsymbol{x}_0)=\delta(\boldsymbol{x}-\boldsymbol{x}_0)\quad(\boldsymbol{x}\in\Omega),\qquad G(\boldsymbol{x},\boldsymbol{x}_0)=0\quad(\boldsymbol{x}\in\partial\Omega)$$

    的解。它表示在接地边界内点 $\boldsymbol{x}_0$ 处放置单位点源时，区域内产生的势。

!!! abstract "定理 5.1（Green 表示公式）"
    设 $\Omega$ 同定义 5.1，$u$ 在 $\overline{\Omega}$ 上二阶连续可导，满足 $-\Delta u=f$（$\boldsymbol{x}\in\Omega$）与 $u|_{\partial\Omega}=\varphi$；$n_x$ 为 $\partial\Omega$ 的外法向，$\mathrm{d}S_x$ 为面积元。则

    $$u(\boldsymbol{x}_0)=\int_{\Omega}G(\boldsymbol{x},\boldsymbol{x}_0)f(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}-\int_{\partial\Omega}\varphi(\boldsymbol{x})\frac{\partial G(\boldsymbol{x},\boldsymbol{x}_0)}{\partial n_x}\,\mathrm{d}S_x.$$

    第一项是体内源项的贡献，第二项是边界条件的贡献。

??? note "证明"
    **要证**：$u(\boldsymbol{x}_0)=\int_{\Omega}G(\boldsymbol{x},\boldsymbol{x}_0)f(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}-\int_{\partial\Omega}\varphi(\boldsymbol{x})\dfrac{\partial G(\boldsymbol{x},\boldsymbol{x}_0)}{\partial n_x}\,\mathrm{d}S_x$。

    **已知**：$-\Delta_{\boldsymbol{x}}G=\delta(\boldsymbol{x}-\boldsymbol{x}_0)$，$G|_{\partial\Omega}=0$；$-\Delta u=f$，$u|_{\partial\Omega}=\varphi$；$n_x$ 为 $\partial\Omega$ 的外法向。

    **第一步（写出第二 Green 公式）**：

    $$\int_{\Omega}(u\Delta G-G\Delta u)\,\mathrm{d}\boldsymbol{x}=\int_{\partial\Omega}\left(u\frac{\partial G}{\partial n_x}-G\frac{\partial u}{\partial n_x}\right)\mathrm{d}S_x.$$

    **第二步（代入方程与边界条件）**：左端为

    $$\int_{\Omega}\bigl[-u\delta(\boldsymbol{x}-\boldsymbol{x}_0)+Gf\bigr]\mathrm{d}\boldsymbol{x}=-u(\boldsymbol{x}_0)+\int_{\Omega}Gf\,\mathrm{d}\boldsymbol{x},$$

    右端因 $G|_{\partial\Omega}=0$ 只剩 $\displaystyle\int_{\partial\Omega}\varphi\frac{\partial G}{\partial n_x}\mathrm{d}S_x$。

    **第三步（移项）**：移项即得

    $$u(\boldsymbol{x}_0)=\int_{\Omega}G(\boldsymbol{x},\boldsymbol{x}_0)f(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}-\int_{\partial\Omega}\varphi(\boldsymbol{x})\frac{\partial G(\boldsymbol{x},\boldsymbol{x}_0)}{\partial n_x}\,\mathrm{d}S_x.$$

    **结论**：Green 表示公式成立。$\square$

对上半空间 $z>0$，记 $\boldsymbol{x}=(x,y,z)$、$\boldsymbol{x}_0=(x_0,y_0,z_0)$（$z_0>0$）及镜像点 $\boldsymbol{x}_0^*=(x_0,y_0,-z_0)$。镜像法（method of images）给出 Green 函数

$$G(\boldsymbol{x},\boldsymbol{x}_0)=\frac{1}{4\pi}\left(\frac{1}{|\boldsymbol{x}-\boldsymbol{x}_0|}-\frac{1}{|\boldsymbol{x}-\boldsymbol{x}_0^*|}\right).$$

当 $\boldsymbol{x}$ 位于平面 $z=0$ 上时两项相等，故 $G=0$；第二项在 $z>0$ 内满足齐次 Laplace 方程，第一项满足 $-\Delta(1/(4\pi|\boldsymbol{x}-\boldsymbol{x}_0|))=\delta(\boldsymbol{x}-\boldsymbol{x}_0)$，故它是上半空间的 Green 函数。代入 Green 表示公式得上半空间 Laplace 方程 Dirichlet 问题的 Poisson 积分

$$u(x_0,y_0,z_0)=\frac{z_0}{2\pi}\int_{\mathbb{R}^2}\frac{\varphi(\xi,\eta)}{[(x_0-\xi)^2+(y_0-\eta)^2+z_0^2]^{3/2}}\,\mathrm{d}\xi\,\mathrm{d}\eta.$$

## 例题

!!! example "例 6.1（Gauss 初值的热传导）"
    求解 $u_t=a^2u_{xx}$（$-\infty<x<\infty$，$t>0$），$u(x,0)=\mathrm{e}^{-x^2}$。

??? note "解答"
    **求解**：由命题 2.1，

    $$u(x,t)=\frac{1}{2a\sqrt{\pi t}}\int_{-\infty}^{\infty}\exp\left(-\frac{(x-y)^2}{4a^2t}-y^2\right)\mathrm{d}y.$$

    配方得 $-\dfrac{(x-y)^2}{4a^2t}-y^2=-\dfrac{(1+4a^2t)y^2-2xy+x^2}{4a^2t}$，对 $y$ 完成平方后用 $\int_{-\infty}^{\infty}\mathrm{e}^{-\alpha y^2}\,\mathrm{d}y=\sqrt{\pi/\alpha}$（$\alpha>0$），得

    $$u(x,t)=\frac{1}{\sqrt{1+4a^2t}}\exp\left(-\frac{x^2}{1+4a^2t}\right).$$

    当 $t=0$ 时确为 $\mathrm{e}^{-x^2}$，且解关于 $x$ 为偶函数。$\square$

## 习题

1. 求 $f(x)=\mathrm{e}^{-|x|}$ 的 Fourier 变换。
2. 验证 $E(x)=|x|/2$ 是一维 Laplace 算子 $\dfrac{\mathrm{d}^2}{\mathrm{d}x^2}$ 的基本解。

??? note "习题答案"
    **1.** $\mathcal{F}[\mathrm{e}^{-|x|}]=\displaystyle\int_{-\infty}^{0}\mathrm{e}^{x(1-\mathrm{i}\omega)}\,\mathrm{d}x+\int_0^{\infty}\mathrm{e}^{-x(1+\mathrm{i}\omega)}\,\mathrm{d}x=\frac{1}{1-\mathrm{i}\omega}+\frac{1}{1+\mathrm{i}\omega}=\frac{2}{1+\omega^2}$。

    **2.** 在分布意义下，记 $\operatorname{sgn}x$ 为符号函数（$x>0$ 时取 $1$，$x<0$ 时取 $-1$），则 $|x|'=\operatorname{sgn}x$，$\operatorname{sgn}'=2\delta(x)$，故 $\dfrac{\mathrm{d}^2}{\mathrm{d}x^2}\dfrac{|x|}{2}=\delta(x)$。对算子 $-\dfrac{\mathrm{d}^2}{\mathrm{d}x^2}$，基本解应取 $-|x|/2$。

## 相关页面

- 先修：[拉普拉斯变换](laplace-transform.md)与[数学物理方程与定解问题](pde-modeling.md)：本页使用的变换工具与定解条件来自这两页。
- 对照：[分离变量法](separation.md)与[特殊函数](special-functions.md)：有界区域用本征函数展开，无界区域用积分变换。
- 应用与数值：[薛定谔方程与一维定态问题](../../physics/quantum/schrodinger.md)中的一维定态问题可用变换方法处理；变换后的常微分方程可用[常微分方程数值解](../numerical-analysis/ode.md)求解。

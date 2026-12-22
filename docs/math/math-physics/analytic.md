# 解析函数

解析函数（analytic function）是复变函数理论的核心对象：它在一个区域内可导，就自动具有各阶导数、可展开成幂级数并由边界值决定内部值。本页先从复变函数的极限、连续与导数出发，再给出判定解析性的 Cauchy–Riemann 方程，随后定义指数、对数、幂与三角函数，最后讨论解析函数与调和函数的联系及其在平面静电场与稳定温度场中的接口。

!!! tip "前置与后续"
    前置：[复数与平面点集](complex.md)中的复数运算、模与区域概念。后续：[复积分与 Cauchy 定理](integration.md)、[解析函数的级数表示](series.md)；本区目录是[数学物理方法](index.md)。

## 1. 复变函数及其极限与连续

先约定复变函数、定义域与值域，再以实部、虚部刻画极限与连续；复极限的方向无关性使复变函数的可导性成为很强的条件。

!!! abstract "定义 1.1（复变函数）"
    设 $D\subseteq\mathbb{C}$。若对 $D$ 中每个复数 $z$ 按某种规则对应一个复数 $w$，则称 $w=f(z)$ 为定义在 $D$ 上的**复变函数**（complex function），$D$ 称为**定义域**，$f(D)$ 称为**值域**。

    记 $z=x+\mathrm{i}y$，$w=u+\mathrm{i}v$，则 $f$ 等价于两个二元实函数 $u=u(x,y)$、$v=v(x,y)$，分别称为 $f$ 的**实部**与**虚部**，记作 $u=\operatorname{Re}f$、$v=\operatorname{Im}f$。若每个 $z$ 只对应一个 $w$，称 $f$ 为**单值函数**，否则称为**多值函数**；本页除特别说明外只讨论单值函数。

!!! abstract "定义 1.2（极限与连续）"
    设 $f$ 在 $z_0$ 的去心邻域内有定义。若存在复数 $w_0$，使得对任意 $\varepsilon>0$，存在 $\delta>0$，当 $0<|z-z_0|<\delta$ 时都有 $|f(z)-w_0|<\varepsilon$，则称 $f$ 当 $z\to z_0$ 时以 $w_0$ 为**极限**，记作 $\lim_{z\to z_0}f(z)=w_0$。若 $\lim_{z\to z_0}f(z)=f(z_0)$，则称 $f$ 在 $z_0$ 处**连续**（continuous）。

    极限与连续可按实部、虚部拆开：$\lim_{z\to z_0}f(z)=w_0$ 当且仅当 $\lim_{z\to z_0}u(x,y)=u_0$ 且 $\lim_{z\to z_0}v(x,y)=v_0$；$f$ 连续当且仅当 $u,v$ 连续。复极限要求 $z$ 沿任意路径趋于 $z_0$ 时结果相同，这比实变量极限的左右两侧要求强得多。

## 2. 导数与解析函数

复可导要求差商 $(f(z_0+\Delta z)-f(z_0))/\Delta z$ 沿任意方向趋近同一极限；由此得到的是区域上的强刚性性质，而不是实分析那样的逐点性质。

!!! abstract "定义 2.1（导数与解析函数）"
    设 $f$ 在 $z_0$ 的某邻域内有定义。若极限

    $$f'(z_0)=\lim_{\Delta z\to0}\frac{f(z_0+\Delta z)-f(z_0)}{\Delta z}$$

    存在（$\Delta z$ 沿任意方向趋于零，值都相同），则称 $f$ 在 $z_0$ **可导**（differentiable），该极限称为 $f$ 在 $z_0$ 的**导数**（derivative）。

    若 $f$ 在区域 $D$ 内每一点可导，则称 $f$ 在 $D$ 内**解析**（analytic）；若 $f$ 在 $z_0$ 的某邻域内解析，则称 $f$ 在 $z_0$ 解析；若 $f$ 在整个复平面解析，则称 $f$ 为**整函数**（entire function）。

!!! abstract "定理 2.2（可导必连续）"
    若 $f$ 在 $z_0$ 可导，则 $f$ 在 $z_0$ 连续。

??? note "证明"
    **要证**：$\lim_{\Delta z\to0}f(z_0+\Delta z)=f(z_0)$。

    **已知**：$f'(z_0)=\lim_{\Delta z\to0}\dfrac{f(z_0+\Delta z)-f(z_0)}{\Delta z}$ 存在。

    **第一步（改写增量）**：对 $\Delta z\ne0$，

    $$f(z_0+\Delta z)-f(z_0)=\frac{f(z_0+\Delta z)-f(z_0)}{\Delta z}\cdot\Delta z.$$

    **第二步（分别取极限）**：$\lim_{\Delta z\to0}\dfrac{f(z_0+\Delta z)-f(z_0)}{\Delta z}=f'(z_0)$，且 $\lim_{\Delta z\to0}\Delta z=0$。

    **第三步（极限乘积）**：由极限运算法则，右端趋于 $f'(z_0)\cdot0=0$，故 $f(z_0+\Delta z)\to f(z_0)$。

    **结论**：$f$ 在 $z_0$ 连续。$\square$

解析性是**局部**概念：在一点可导并不等于在该点解析；实函数在一点可导只反映左右两侧，而复可导要求沿所有方向满足同一极限。

## 3. Cauchy–Riemann 方程

复可导要求差商沿所有方向有同一极限，这迫使实部与虚部满足一组偏微分方程。

!!! abstract "定理 3.1（Cauchy–Riemann 方程，必要条件）"
    设 $f(z)=u(x,y)+\mathrm{i}v(x,y)$ 在 $z_0=x_0+\mathrm{i}y_0$ 处可导，则在该点 $u,v$ 的一阶偏导数存在，且满足 **Cauchy–Riemann 方程**（Cauchy–Riemann equations，简称 C–R 方程）

    $$u_x=v_y,\qquad u_y=-v_x.$$

    此时

    $$f'(z_0)=u_x(x_0,y_0)+\mathrm{i}v_x(x_0,y_0)=\frac{\partial f}{\partial x}=\frac{1}{\mathrm{i}}\frac{\partial f}{\partial y}.$$

    其中 $u_x=\partial u/\partial x$，$u_y=\partial u/\partial y$，$v_x=\partial v/\partial x$，$v_y=\partial v/\partial y$，$u_{xx}$ 等记号同理。

??? note "证明"
    **要证**：若 $f$ 在 $z_0$ 可导，则 $u_x=v_y$、$u_y=-v_x$，且 $f'(z_0)=u_x+\mathrm{i}v_x$。

    **已知**：记 $\Delta z=\Delta x+\mathrm{i}\Delta y$（$\Delta x,\Delta y\in\mathbb{R}$），差商极限沿任意方向都等于 $f'(z_0)$。

    **第一步（沿实轴趋近）**：取 $\Delta y=0$、$\Delta z=\Delta x$，

    $$f'(z_0)=\lim_{\Delta x\to0}\frac{u(x_0+\Delta x,y_0)-u(x_0,y_0)+\mathrm{i}[v(x_0+\Delta x,y_0)-v(x_0,y_0)]}{\Delta x}=u_x+\mathrm{i}v_x.$$

    **第二步（沿虚轴趋近）**：取 $\Delta x=0$、$\Delta z=\mathrm{i}\Delta y$，

    $$f'(z_0)=\lim_{\Delta y\to0}\frac{u(x_0,y_0+\Delta y)-u(x_0,y_0)+\mathrm{i}[v(x_0,y_0+\Delta y)-v(x_0,y_0)]}{\mathrm{i}\Delta y}=\frac{u_y+\mathrm{i}v_y}{\mathrm{i}}=v_y-\mathrm{i}u_y.$$

    **第三步（比较实虚部）**：两式相等，故 $u_x=v_y$、$v_x=-u_y$（即 $u_y=-v_x$），并得 $f'(z_0)=u_x+\mathrm{i}v_x$。$\square$

!!! abstract "定理 3.2（Cauchy–Riemann 方程，充分条件）"
    设 $f(z)=u+\mathrm{i}v$ 在区域 $D$ 内有定义，$u,v$ 在 $D$ 内具有**连续**的一阶偏导数，且处处满足 C–R 方程 $u_x=v_y$、$u_y=-v_x$，则 $f$ 在 $D$ 内解析，且 $f'=u_x+\mathrm{i}v_x$。

??? note "证明"
    **要证**：对任意 $z_0\in D$，差商当 $\Delta z\to0$ 时极限存在且等于 $u_x(z_0)+\mathrm{i}v_x(z_0)$，从而 $f$ 在 $D$ 内解析。

    **已知**：$u,v$ 有连续的一阶偏导数，满足 $u_x=v_y$、$u_y=-v_x$。

    **第一步（写增量）**：记 $\rho=|\Delta z|=\sqrt{\Delta x^2+\Delta y^2}$。由二元函数增量公式，

    $$\Delta u=u_x\Delta x+u_y\Delta y+o(\rho),\qquad \Delta v=v_x\Delta x+v_y\Delta y+o(\rho).$$

    **第二步（代入 C–R）**：利用 $u_x=v_y$、$u_y=-v_x$，

    $$\begin{aligned}
    \Delta f&=\Delta u+\mathrm{i}\Delta v=u_x\Delta x+v_y\Delta y+\mathrm{i}(v_x\Delta x-u_x\Delta y)+o(\rho)\\
    &=(u_x+\mathrm{i}v_x)(\Delta x+\mathrm{i}\Delta y)+o(\rho).
    \end{aligned}$$

    **第三步（除以增量并取极限）**：除以 $\Delta z=\Delta x+\mathrm{i}\Delta y$，令 $\Delta z\to0$，得 $f'(z_0)=u_x+\mathrm{i}v_x$。

    **结论**：$f$ 在 $D$ 内解析，且 $f'=u_x+\mathrm{i}v_x$。$\square$

定理 3.2 给出实用的解析性判据：先验证偏导数连续与 C–R 方程，再写 $f'=u_x+\mathrm{i}v_x$。若 C–R 方程只在个别点成立，只能保证在个别点可导。

在极坐标下，若 $z=r\mathrm{e}^{\mathrm{i}\theta}$，$f=u(r,\theta)+\mathrm{i}v(r,\theta)$，C–R 方程写作

$$u_r=\frac{1}{r}v_\theta,\qquad v_r=-\frac{1}{r}u_\theta\qquad(r>0).$$

## 4. 初等函数

初等函数由指数函数与对数函数构造；在复平面上它们保持解析性，但多值性与无界性需要按主值、分支与绝对值分别处理。

!!! abstract "定义 4.1（指数函数）"
    对 $z=x+\mathrm{i}y$，定义**指数函数**（exponential function）

    $$\mathrm{e}^z=\mathrm{e}^x(\cos y+\mathrm{i}\sin y).$$

    它在整个复平面上解析，$(\mathrm{e}^z)'=\mathrm{e}^z$，且 $\mathrm{e}^{z_1+z_2}=\mathrm{e}^{z_1}\mathrm{e}^{z_2}$、$\mathrm{e}^z\ne0$；它是周期为 $2\pi\mathrm{i}$ 的周期函数。

!!! abstract "定义 4.2（对数函数与幂函数）"
    若 $\mathrm{e}^w=z$（$z\ne0$），则称 $w$ 为 $z$ 的**对数**（logarithm），记作 $w=\operatorname{Ln}z$。记主辐角（principal argument）$\arg z\in(-\pi,\pi]$，多值辐角 $\operatorname{Arg}z=\arg z+2k\pi$（$k\in\mathbb{Z}$），则由指数函数的周期性，

    $$\operatorname{Ln}z=\ln|z|+\mathrm{i}\operatorname{Arg}z=\ln|z|+\mathrm{i}(\arg z+2k\pi),\qquad k\in\mathbb{Z}.$$

    它是多值函数。取主值 $\ln z=\ln|z|+\mathrm{i}\arg z$ 为**主值对数**（principal logarithm）。对任意复数 $\alpha$，定义**幂函数**（power function）$z^\alpha=\mathrm{e}^{\alpha\operatorname{Ln}z}$，一般也是多值的。

三角函数（trigonometric functions）由指数函数定义：

$$\sin z=\frac{\mathrm{e}^{\mathrm{i}z}-\mathrm{e}^{-\mathrm{i}z}}{2\mathrm{i}},\qquad \cos z=\frac{\mathrm{e}^{\mathrm{i}z}+\mathrm{e}^{-\mathrm{i}z}}{2}.$$

它们在复平面上解析，且 $\sin^2z+\cos^2z=1$，仍以 $2\pi$ 为周期。类似地定义双曲函数（hyperbolic functions）

$$\sinh z=\frac{\mathrm{e}^z-\mathrm{e}^{-z}}{2},\qquad \cosh z=\frac{\mathrm{e}^z+\mathrm{e}^{-z}}{2},$$

它们与三角函数通过 $\sin(\mathrm{i}z)=\mathrm{i}\sinh z$、$\cos(\mathrm{i}z)=\cosh z$ 相联系。与实情形不同，$|\sin z|$ 与 $|\cos z|$ 在复平面上无界（例如 $\sin(\mathrm{i}y)=\mathrm{i}\sinh y$）；对数与幂的多值性可通过割破平面取单值分支来处理。

## 5. 调和函数

解析函数的实部与虚部都满足同一个二阶偏微分方程；本节先定义满足该方程的函数，再论证解析函数与调和函数的对应及共轭调和函数的构造。

!!! abstract "定义 5.1（调和函数）"
    设 $u(x,y)$ 是区域 $D$ 内的实函数，具有连续的二阶偏导数。若满足 **Laplace 方程**（Laplace equation）

    $$\Delta u=u_{xx}+u_{yy}=0,$$

    则称 $u$ 为 $D$ 内的**调和函数**（harmonic function）。它在热传导、静电场与无旋流场中描述无源场。

!!! abstract "定理 5.1（解析函数与调和函数）"
    设 $f(z)=u+\mathrm{i}v$ 在区域 $D$ 内解析，且 $u,v$ 有连续的二阶偏导数，则 $u$ 与 $v$ 都是 $D$ 内的调和函数。反之，若 $u$ 在**单连通**区域 $D$ 内调和，则存在调和函数 $v$，使 $f=u+\mathrm{i}v$ 在 $D$ 内解析；$v$ 称为 $u$ 的**共轭调和函数**（conjugate harmonic function），可相差一个实常数。

??? note "证明"
    **要证**：$f$ 解析且 $u,v$ 有二阶连续偏导时 $u_{xx}+u_{yy}=v_{xx}+v_{yy}=0$；反之，$u$ 在单连通区域 $D$ 内调和时存在调和函数 $v$，使 $f=u+\mathrm{i}v$ 解析。

    **已知**：解析性给出 C–R 方程 $u_x=v_y$、$u_y=-v_x$（定理 3.1），且 $u,v$ 有二阶连续偏导数；反之情形中 $u$ 调和，即 $u_{xx}+u_{yy}=0$，$D$ 单连通。

    **第一步（证 $u,v$ 调和）**：由 C–R 方程及二阶偏导数连续、混合偏导相等，

    $$u_{xx}=(u_x)_x=(v_y)_x=v_{xy}=(v_x)_y=(-u_y)_y=-u_{yy},$$

    故 $u_{xx}+u_{yy}=0$；同理

    $$v_{xx}=(v_x)_x=(-u_y)_x=-u_{xy}=-u_{yx}=-(u_x)_y=-(v_y)_y=-v_{yy},$$

    故 $v$ 也调和。

    **第二步（构造共轭调和函数）**：令 $P=-u_y$、$Q=u_x$。由 $u$ 调和，$P_y=-u_{yy}=u_{xx}=Q_x$；$D$ 单连通，由 Green 公式，向量场 $(P,Q)$ 与路径无关。固定 $z_0\in D$，定义

    $$v(x,y)=\int_{z_0}^{z}(-u_y\,\mathrm{d}x+u_x\,\mathrm{d}y).$$

    于是 $v_x=-u_y$、$v_y=u_x$，且 $v$ 有二阶连续偏导数，因而是调和函数。

    **第三步（验证解析性）**：$u,v$ 有连续一阶偏导数且满足 C–R 方程，由定理 3.2，$f=u+\mathrm{i}v$ 在 $D$ 内解析；$v$ 可相差一个实常数。

    **结论**：$u,v$ 调和，且 $v$ 为 $u$ 的共轭调和函数，$f=u+\mathrm{i}v$ 解析。$\square$

这一对应是复变函数方法求解平面静电场、稳定温度场与无旋流场的理论基础：先求调和势函数，再由共轭调和函数得到流函数或力线。

## 例题

!!! example "例 6.1（指数方程与对数的主值）"
    解方程 $\mathrm{e}^z=1+\mathrm{i}$，并求 $\operatorname{Ln}(-1)$ 与主值 $\ln(-1)$。

??? note "解答"
    设 $z=x+\mathrm{i}y$。由 $\mathrm{e}^z=\mathrm{e}^x(\cos y+\mathrm{i}\sin y)=1+\mathrm{i}$ 得

    $$\mathrm{e}^x=|1+\mathrm{i}|=\sqrt2,\qquad y=\frac{\pi}{4}+2k\pi.$$

    故 $z=\dfrac12\ln2+\mathrm{i}\left(\dfrac{\pi}{4}+2k\pi\right)$，$k\in\mathbb{Z}$。

    对 $z=-1$，$|-1|=1$，$\operatorname{Arg}(-1)=\pi+2k\pi$，故 $\operatorname{Ln}(-1)=\mathrm{i}(\pi+2k\pi)$，主值 $\ln(-1)=\mathrm{i}\pi$。$\square$

!!! example "例 6.2（共轭调和函数）"
    已知 $u(x,y)=x^2-y^2$，求其共轭调和函数 $v$ 及解析函数 $f=u+\mathrm{i}v$。

??? note "解答"
    由 $u_x=2x$、$u_y=-2y$，C–R 方程要求 $v_y=u_x=2x$、$v_x=-u_y=2y$。对 $v_y=2x$ 关于 $y$ 积分得 $v=2xy+\varphi(x)$；再由 $v_x=2y+\varphi'(x)=2y$ 得 $\varphi'(x)=0$，即 $\varphi=C$ 为实常数。故

    $$v=2xy+C,\qquad f=u+\mathrm{i}v=(x^2-y^2)+2\mathrm{i}xy+C=z^2+C.$$

    验算 $u_{xx}+u_{yy}=2-2=0$，且 $f'=2z$。$\square$

## 习题

1. 用定义证明 $f(z)=z^3$ 在任意点可导，并求 $f'(z)$。
2. 判断 $f(z)=x^2+y^2+2\mathrm{i}xy$ 在哪些点可导、在哪些点解析。

??? note "习题答案"
    **1.** $\dfrac{(z+\Delta z)^3-z^3}{\Delta z}=3z^2+3z\Delta z+(\Delta z)^2\to3z^2$，故 $f'(z)=3z^2$，$f$ 为整函数。

    **2.** $u=x^2+y^2$，$v=2xy$。$u_x=2x$，$u_y=2y$，$v_x=2y$，$v_y=2x$。C–R 方程要求 $2x=2x$（恒成立）与 $2y=-2y$（即 $y=0$）。只在实轴 $y=0$ 上可导，故处处不解析。

## 相关页面

- 先修：[复数与平面点集](complex.md)：本页的复数运算、模与平面点集。
- 后续：[复积分与 Cauchy 定理](integration.md)、[解析函数的级数表示](series.md)、[留数及其应用](residue.md)、[保形变换](conformal.md)：解析函数的积分表示、级数展开、奇点与几何性质。
- 应用：[数学物理方程与定解问题](pde-modeling.md)、[分离变量法](separation.md)：Laplace 方程与分离变量中的调和函数背景。

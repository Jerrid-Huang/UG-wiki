# 全纯函数与 Cauchy–Riemann 方程

复变函数论的核心对象是全纯函数：它在每一点都有复极限意义下的导数，因而比实可微函数具有强得多的刚性。本页从复导数出发，建立 Cauchy–Riemann 方程这一可微性判据，讨论导数的几何意义与初等全纯函数，最后介绍分式线性变换的保圆性与交比。

!!! tip "前置与后续"
    前置：[复数与复变函数](complex-numbers.md)中的模、辐角与开方，以及实变量函数的导数与二元函数的偏导数。后续：本页结论将用于[全纯函数的积分表示](cauchy-integral.md)与[Taylor 展开、辐角原理与最大模](taylor.md)；数学物理方法对照可参看[解析函数](../math-physics/analytic.md)。

## 1. 导数与全纯函数

实变函数的差商只沿实轴方向趋于极限；复变函数的差商却要求 $z$ 沿复平面上任意路径趋于 $z_0$ 时都给出同一极限。这一“方向无关”的要求使复可微性异常严格。

!!! abstract "定义 1.1（复导数与全纯函数）"
    设 $D$ 是区域，$f:D\to\mathbb C$，$z_0\in D$。若极限

    $$\lim_{z\to z_0}\frac{f(z)-f(z_0)}{z-z_0}$$

    存在（与 $z\to z_0$ 的方式无关），则称 $f$ 在 $z_0$ 处**复可微**，该极限称为 $f$ 在 $z_0$ 处的**导数**，记作 $f'(z_0)$。若 $f$ 在 $D$ 内每点复可微，则称 $f$ 在 $D$ 上**全纯**；若在 $z_0$ 的某邻域内全纯，则称 $f$ 在 $z_0$ 处全纯。在 $\mathbb C$ 上处处全纯的函数称为**整函数**。

由定义直接可见：复可微蕴含连续；设 $f,g$ 在区域 $D$ 上全纯，则 $f\pm g$、$fg$ 在 $D$ 上全纯，在 $g\ne0$ 处 $f/g$ 全纯，且求导法则与实函数相同：$(f\pm g)'=f'\pm g'$、$(fg)'=f'g+fg'$、$(f/g)'=(f'g-fg')/g^2$；若 $f:D\to G$ 与 $g:G\to\mathbb C$（$G$ 为区域）全纯，则 $(g\circ f)'(z)=g'(f(z))f'(z)$。

**与实可微的区别。** 实可微只要求 $f=u+\mathrm iv$ 的实部与虚部作为二元函数可微；复可微还要求一阶线性主部是“乘以同一个复数”，比实可微强得多。因此 $|z|^2$ 只在 $z=0$ 处复可微，$\bar z$ 处处不可微，尽管二者处处实可微。

## 2. Cauchy–Riemann 方程与调和函数

把 $f(z)=u(x,y)+\mathrm iv(x,y)$ 分解为实部与虚部；沿实轴与沿虚轴的差商必须给出同一个复数，这一约束恰好化为 $u,v$ 的偏导数之间的耦合方程。

!!! abstract "定理 2.1（Cauchy–Riemann 方程）"
    设 $f=u+\mathrm iv$ 定义在区域 $D$ 上，$z_0=x_0+\mathrm iy_0\in D$。则 $f$ 在 $z_0$ 处复可微的充要条件是：$u,v$ 在 $(x_0,y_0)$ 处作为二元函数可微，并且

    $$\frac{\partial u}{\partial x}=\frac{\partial v}{\partial y},\qquad \frac{\partial u}{\partial y}=-\frac{\partial v}{\partial x}.$$

    此时 $f'(z_0)=\dfrac{\partial u}{\partial x}+\mathrm i\dfrac{\partial v}{\partial x}$。上式称为 Cauchy–Riemann 方程（CR 方程）。特别地，若 $u,v$ 在 $D$ 内有连续一阶偏导数，则 $f$ 在 $D$ 上全纯当且仅当上式在 $D$ 内处处成立。

??? note "证明"
    **要证**：$f$ 在 $z_0$ 处复可微当且仅当 $u,v$ 在 $(x_0,y_0)$ 处可微且满足 Cauchy–Riemann 方程（CR），此时 $f'(z_0)=u_x+\mathrm iv_x$，其中记 $u_x=\partial_xu(x_0,y_0)$ 等。

    **已知**：定义 1.1 的复导数定义，以及 $u,v$ 在 $(x_0,y_0)$ 处可微的展开式

    $$u(x_0+\Delta x,y_0+\Delta y)-u(x_0,y_0)=u_x\Delta x+u_y\Delta y+o(|\Delta z|),$$

    $v$ 同理，其中 $\Delta z=\Delta x+\mathrm i\Delta y$。

    **第一步**（必要性）：设 $f$ 在 $z_0$ 处复可微，记 $f'(z_0)=\alpha+\mathrm i\beta$。由定义 1.1，

    $$f(z_0+\Delta z)-f(z_0)=(\alpha+\mathrm i\beta)(\Delta x+\mathrm i\Delta y)+o(|\Delta z|)=(\alpha\Delta x-\beta\Delta y)+\mathrm i(\beta\Delta x+\alpha\Delta y)+o(|\Delta z|).$$

    比较实部与虚部得 $u_x=v_y=\alpha$、$u_y=-v_x=-\beta$，故 CR 成立且 $f'(z_0)=u_x+\mathrm iv_x$。

    **第二步**（充分性）：设 $u,v$ 在 $(x_0,y_0)$ 处可微且满足 CR。把 $\Delta x=(\Delta z+\overline{\Delta z})/2$、$\Delta y=(\Delta z-\overline{\Delta z})/(2\mathrm i)$ 代入展开式，得

    $$f(z_0+\Delta z)-f(z_0)=A\Delta z+B\overline{\Delta z}+o(|\Delta z|),$$

    其中 $A=\frac12[(u_x+v_y)+\mathrm i(v_x-u_y)]$，$B=\frac12[(u_x-v_y)+\mathrm i(v_x+u_y)]$。由 CR 得 $B=0$、$A=u_x+\mathrm iv_x$，于是除以 $\Delta z$ 并令 $\Delta z\to0$，得 $f$ 在 $z_0$ 处复可微且 $f'(z_0)=u_x+\mathrm iv_x$。

    **结论**：定理 2.1 的充要条件与导数公式均成立。$\square$

设 $z=r\mathrm e^{\mathrm i\theta}$（$r>0$），$f(r\mathrm e^{\mathrm i\theta})=u(r,\theta)+\mathrm iv(r,\theta)$。在 $u,v$ 对 $(r,\theta)$ 可微处，$f$ 在 $z$ 处复可微当且仅当

$$\frac{\partial u}{\partial r}=\frac1r\frac{\partial v}{\partial\theta},\qquad \frac{\partial v}{\partial r}=-\frac1r\frac{\partial u}{\partial\theta},$$

此时 $f'(z)=\mathrm e^{-\mathrm i\theta}(u_r+\mathrm iv_r)$，其中 $u_r=\partial u/\partial r$、$v_r=\partial v/\partial r$。

!!! abstract "定义 2.1（调和函数）"
    设 $u$ 在区域 $D$ 内有二阶连续偏导数。若

    $$\Delta u:=\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}=0$$

    在 $D$ 内处处成立，则称 $u$ 为 $D$ 上的**调和函数**，$\Delta$ 称为 Laplace 算子。

!!! abstract "定理 2.2（全纯函数的实部与虚部调和）"
    设 $f=u+\mathrm iv$ 在区域 $D$ 上全纯，且 $u,v$ 在 $D$ 上有连续的二阶偏导数。则 $u,v$ 都是 $D$ 上的调和函数。

??? note "证明"
    **要证**：$\Delta u=0$ 且 $\Delta v=0$。

    **已知**：$f$ 在 $D$ 上全纯，故由定理 2.1 满足 CR；$u,v$ 有连续二阶偏导数，从而 $u_{xy}=u_{yx}$、$v_{xy}=v_{yx}$，其中下标表示相应的偏导数。

    **第一步**：由 CR，$u_x=v_y$、$u_y=-v_x$。对前式关于 $x$ 求偏导、对后式关于 $y$ 求偏导，得 $u_{xx}=v_{yx}$、$u_{yy}=-v_{xy}$；因 $v$ 的二阶混合偏导相等，相加得 $\Delta u=u_{xx}+u_{yy}=v_{yx}-v_{xy}=0$。

    **第二步**：同理，由 $v_x=-u_y$、$v_y=u_x$ 分别关于 $x$、$y$ 求偏导，得 $v_{xx}=-u_{yx}$、$v_{yy}=u_{xy}$，故 $\Delta v=v_{xx}+v_{yy}=-u_{yx}+u_{xy}=0$。

    **结论**：$u,v$ 都是 $D$ 上的调和函数。$\square$

## 3. 导数的几何意义

设 $f$ 在 $z_0$ 处全纯且 $f'(z_0)\ne0$。沿不同方向穿过 $z_0$ 的曲线在 $f$ 下都按同一复数 $f'(z_0)$ 作线性伸缩与旋转，因而曲线之间的夹角保持不变；把保持夹角大小与方向的映射称为**保角**的，把局部保角且局部单叶（即局部一一）的全纯映射称为**共形映射**。

!!! abstract "定理 3.1（保角性与伸缩率）"
    设 $f$ 在 $z_0$ 处全纯且 $f'(z_0)\ne0$，$\gamma_1,\gamma_2$ 是过 $z_0$ 的两条正则光滑曲线（即 $\gamma_j(a)=z_0$、$\gamma_j'(a)\ne0$）。则 $\gamma_j$ 的像曲线经 $f$ 映射后夹角的大小与旋转方向不变；$\operatorname{Arg} f'(z_0)$（模 $2\pi$）是映射在 $z_0$ 处的转动角，$|f'(z_0)|$ 是伸缩率。

??? note "证明"
    **要证**：过 $z_0$ 的两条光滑曲线的夹角在 $f$ 下保持不变，且转动角为 $\operatorname{Arg} f'(z_0)$、伸缩率为 $|f'(z_0)|$。

    **已知**：$f$ 在 $z_0$ 处全纯且 $f'(z_0)\ne0$；曲线 $\gamma_1,\gamma_2$ 满足 $\gamma_1(a)=\gamma_2(a)=z_0$、$\gamma_j'(a)\ne0$，像曲线为 $\Gamma_j=f\circ\gamma_j$。

    **第一步**：由链式法则，$\Gamma_j'(a)=f'(z_0)\gamma_j'(a)$，故 $\operatorname{Arg}\Gamma_j'(a)=\operatorname{Arg}f'(z_0)+\operatorname{Arg}\gamma_j'(a)\pmod{2\pi}$。两式相减得 $\operatorname{Arg}\Gamma_2'(a)-\operatorname{Arg}\Gamma_1'(a)=\operatorname{Arg}\gamma_2'(a)-\operatorname{Arg}\gamma_1'(a)\pmod{2\pi}$，即夹角大小与方向均不变。

    **第二步**：由导数定义，$\lim_{z\to z_0}\frac{|f(z)-f(z_0)|}{|z-z_0|}=|f'(z_0)|$，故无穷小长度之比与趋近曲线无关，极限等于 $|f'(z_0)|$。

    **结论**：$f$ 在 $z_0$ 处保角，转动角与伸缩率分别为 $\operatorname{Arg} f'(z_0)$ 与 $|f'(z_0)|$。$\square$

这里直接引用反函数定理：当 $f'(z_0)\ne0$ 时，$f$ 在 $z_0$ 的充分小邻域内局部一一、保角且局部逆全纯，满足 $(f^{-1})'(f(z_0))=1/f'(z_0)$。

## 4. 初等全纯函数

在复平面上定义初等函数时，原则是保持实轴上的旧定义并尽可能保留全纯性。指数函数由此成为构造对数、幂、三角与双曲函数的统一工具。

!!! abstract "定义 4.1（指数函数）"
    设 $z=x+\mathrm iy$，定义

    $$\mathrm e^z=\mathrm e^x(\cos y+\mathrm i\sin y).$$

    它在 $\mathbb C$ 上全纯且 $(\mathrm e^z)'=\mathrm e^z$，满足 $\mathrm e^{z_1+z_2}=\mathrm e^{z_1}\mathrm e^{z_2}$、$\mathrm e^z\ne0$，并以 $2\pi\mathrm i$ 为周期。$z\mapsto\mathrm e^z$ 把宽度小于 $2\pi$ 的水平带域单叶地映为角域。

!!! abstract "定义 4.2（对数函数与主值）"
    对 $z\ne0$，满足 $\mathrm e^w=z$ 的 $w$ 称为 $z$ 的对数，全体记作

    $$\operatorname{Log}z=\ln|z|+\mathrm i\operatorname{Arg}z=\ln|z|+\mathrm i(\arg z+2k\pi),\qquad k\in\mathbb Z.$$

    主辐角取 $-\pi<\arg z\le\pi$。在 $\mathbb C\setminus(-\infty,0]$ 上取单值全纯分支 $\log z=\ln|z|+\mathrm i\arg z$（$-\pi<\arg z<\pi$），满足 $\mathrm e^{\log z}=z$ 与 $(\log z)'=1/z$。

!!! abstract "定义 4.3（幂函数）"
    对 $\alpha\in\mathbb C$，定义 $z^\alpha=\mathrm e^{\alpha\operatorname{Log}z}$。一般多值：$\alpha=n\in\mathbb Z$ 时单值；$\alpha=p/q$ 为既约分数（$q>0$）时取 $q$ 个值；其余情形取无穷多个值。主值由主支给出 $z^\alpha=\mathrm e^{\alpha\log z}$。

!!! abstract "定义 4.4（三角函数与双曲函数）"
    $$\sin z=\frac{\mathrm e^{\mathrm i z}-\mathrm e^{-\mathrm i z}}{2\mathrm i},\qquad \cos z=\frac{\mathrm e^{\mathrm i z}+\mathrm e^{-\mathrm i z}}2,$$

    $$\sinh z=\frac{\mathrm e^z-\mathrm e^{-z}}2,\qquad \cosh z=\frac{\mathrm e^z+\mathrm e^{-z}}2.$$

    四个函数均为整函数，$(\sin z)'=\cos z$、$(\cos z)'=-\sin z$、$(\sinh z)'=\cosh z$、$(\cosh z)'=\sinh z$；$\sin z,\cos z$ 以 $2\pi$ 为周期，零点分别为 $k\pi$ 与 $\pi/2+k\pi$（$k\in\mathbb Z$），$\sinh z,\cosh z$ 以 $2\pi\mathrm i$ 为周期，且 $\sin(\mathrm iz)=\mathrm i\sinh z$、$\cos(\mathrm iz)=\cosh z$。与实三角函数不同，$\sin z,\cos z$ 在 $\mathbb C$ 上无界，例如 $\cos(\mathrm iy)=\cosh y\to+\infty$。

## 5. 分式线性变换

分式线性变换是扩充复平面上最简单的一类一一保角映射：它由一次分式给出，保持圆周与交比，因而成为将区域规范化的基本工具。

!!! abstract "定义 5.1（分式线性变换）"
    设 $a,b,c,d\in\mathbb C$ 且 $ad-bc\ne0$，称

    $$w=T(z)=\frac{az+b}{cz+d}$$

    为**分式线性变换**（Möbius 变换）。规定 $T(-d/c)=\infty$、$T(\infty)=a/c$（$c\ne0$）以及 $T(\infty)=\infty$（$c=0$），则 $T$ 是扩充复平面 $\mathbb C_\infty=\mathbb C\cup\{\infty\}$ 上的一一映射；其逆仍为分式线性变换，全体在复合下构成群。当 $c\ne0$ 时，$T$ 在 $z\ne -d/c$ 处全纯且 $T'(z)=(ad-bc)/(cz+d)^2\ne0$。

!!! abstract "定理 5.1（保圆性）"
    分式线性变换把扩充复平面上的圆周（直线视为经过 $\infty$ 的圆周）映为圆周。

??? note "证明"
    **要证**：分式线性变换将 $\mathbb C_\infty$ 上的圆周（含直线）映为圆周。

    **已知**：定义 5.1；当 $c=0$ 时 $T$ 为仿射变换；当 $c\ne0$ 时

    $$T(z)=\frac ac+\frac{bc-ad}{c(cz+d)},$$

    是仿射变换与反演 $z\mapsto1/z$ 的复合。圆周与直线统一写成

    $$\alpha z\bar z+\beta z+\bar\beta\bar z+\delta=0\qquad(\alpha,\delta\in\mathbb R,\ \beta\in\mathbb C),$$

    其中 $\alpha=0$（$\beta\ne0$）时为直线，$\alpha\ne0$ 且 $|\beta|^2-\alpha\delta>0$ 时为圆周。

    **第一步**（仿射部分）：仿射变换 $z\mapsto uz+v$（$u\ne0$）可分解为旋转、伸缩与平移，它们都把圆周映为圆周、直线映为直线，故 $c=0$ 时结论成立。

    **第二步**（反演部分）：对 $w=1/z$，把 $z=1/w$ 代入上式并乘以 $w\bar w$，得

    $$\delta w\bar w+\bar\beta w+\beta\bar w+\alpha=0.$$

    这仍是同一形式的方程，且 $|\beta|^2-\alpha\delta$ 在 $\alpha,\delta$ 互换后不变，故反演把圆周（直线）变为圆周（直线）。由这两步的分解即得一般情形。

    **结论**：分式线性变换把扩充复平面上的圆周映为圆周。$\square$

!!! abstract "定义 5.2（交比）"
    设 $z_1,z_2,z_3,z_4$ 中至少有三个不同，称

    $$(z_1,z_2,z_3,z_4)=\frac{z_1-z_3}{z_1-z_4}\bigg/\frac{z_2-z_3}{z_2-z_4}$$

    为四点的**交比**；当其中含 $\infty$ 时按极限理解，例如 $(z_1,z_2,z_3,\infty)=(z_1-z_3)/(z_2-z_3)$。

!!! abstract "定理 5.2（交比的不变性）"
    若 $T$ 是分式线性变换，则

    $$(T(z_1),T(z_2),T(z_3),T(z_4))=(z_1,z_2,z_3,z_4).$$

    并且 $T$ 由三个互异点的像唯一决定：若 $z_2,z_3,z_4$ 互异、$w_2,w_3,w_4$ 互异，则 $(w,w_2,w_3,w_4)=(z,z_2,z_3,z_4)$ 给出把 $z_j$ 映为 $w_j$（$j=2,3,4$）的分式线性变换。

??? note "证明"
    **要证**：分式线性变换 $T$ 保持交比，且由三个互异点的像唯一决定。

    **已知**：定义 5.1 与定义 5.2；设 $z_2,z_3,z_4$ 互异，$w_j=T(z_j)$。对 $z_i\ne z_j$ 且 $T(z_i),T(z_j)$ 有限，有

    $$T(z_i)-T(z_j)=\frac{(ad-bc)(z_i-z_j)}{(cz_i+d)(cz_j+d)}.$$

    **第一步**（不变性）：将上式代入交比定义，分子与分母中公共的 $ad-bc$ 及 $(cz_i+d)$ 因子相消，得

    $$(T(z_1),T(z_2),T(z_3),T(z_4))=(z_1,z_2,z_3,z_4).$$

    若某个 $T(z_k)=\infty$，由定义 5.2 的极限约定取极限即得同样结论。

    **第二步**（由三点决定）：给定互异的 $z_2,z_3,z_4$ 与互异的 $w_2,w_3,w_4$，方程 $(w,w_2,w_3,w_4)=(z,z_2,z_3,z_4)$ 关于 $w$ 是一次分式方程，解出 $w$ 即得分式线性变换且 $T(z_j)=w_j$；再由第一步的不变性知解唯一。

    **结论**：交比在分式线性变换下不变，且变换由三个点的像唯一确定。$\square$

**标准形式与映射性质。** 任意分式线性变换都是平移、旋转、伸缩与反演 $z\mapsto1/z$ 的复合。把上半平面映为单位圆盘且把 $a$（$\operatorname{Im}a>0$）送到圆心的变换为

$$T(z)=\mathrm e^{\mathrm i\theta}\frac{z-a}{z-\bar a},$$

而把单位圆盘映为自身的全纯一一映射为

$$T(z)=\mathrm e^{\mathrm i\theta}\frac{z-a}{1-\bar a z}\qquad(|a|<1),$$

其中 $\theta\in\mathbb R$。

**四点共圆的判别。** 扩充复平面上四点 $z_1,z_2,z_3,z_4$ 共圆（直线视为过 $\infty$ 的圆）当且仅当 $(z_1,z_2,z_3,z_4)\in\mathbb R$：由定理 5.2 可用分式线性变换把前三点送到实轴上的三点，第四个点的像在实轴上恰好对应于交比为实数。

## 例题

!!! example "例 6.1"
    讨论 $f(z)=\bar z$ 与 $g(z)=|z|^2$ 的可微性与全纯性。

??? note "解答"
    对 $f(x+\mathrm iy)=x-\mathrm iy$，有 $u=x$、$v=-y$，$u_x=1\ne-1=v_y$，故 Cauchy–Riemann 方程不成立，$f$ 处处不可微（尽管它在 $\mathbb R^2$ 上处处实可微）。

    对 $g(x+\mathrm iy)=x^2+y^2$，有 $u=x^2+y^2$、$v=0$，Cauchy–Riemann 方程化为 $2x=0$ 与 $2y=0$，故 $g$ 只在 $z=0$ 处复可微，且 $g'(0)=0$；它在任何邻域内都有不可微点，因而处处不全纯。

!!! example "例 6.2"
    求 $\log(-1-\mathrm i)$ 的主值，并求 $(-1-\mathrm i)^{1/2}$ 的全部值。

??? note "解答"
    $|-1-\mathrm i|=\sqrt2$，主辐角 $\arg(-1-\mathrm i)=-3\pi/4$，故

    $$\log(-1-\mathrm i)=\frac12\ln2-\frac{3\pi}{4}\mathrm i.$$

    幂函数由对数给出：

    $$(-1-\mathrm i)^{1/2}=\mathrm e^{\frac12\operatorname{Log}(-1-\mathrm i)}=2^{1/4}\mathrm e^{\mathrm i\left(-\frac{3\pi}{8}+k\pi\right)},\qquad k=0,1.$$

    两个值分别为 $2^{1/4}\mathrm e^{-3\pi\mathrm i/8}$ 与 $2^{1/4}\mathrm e^{5\pi\mathrm i/8}$，主值为前者。

## 习题

1. 设 $f=u+\mathrm iv$ 在区域 $D$ 上全纯且 $u(x,y)=x^2-y^2$，求 $v$ 与 $f$。
2. 求 $f(z)=z^2$ 在 $z_0=1+\mathrm i$ 处的伸缩率与转动角，并判断它在该点是否保角。
3. 求把上半平面映为单位圆盘且把 $\mathrm i$ 送到 $0$ 的分式线性变换，并指出实轴的像。

??? note "习题答案"
    **1.** 由 Cauchy–Riemann 方程，$v_y=u_x=2x$，故 $v=2xy+\varphi(x)$；再用 $v_x=-u_y=2y$ 得 $2y+\varphi'(x)=2y$，即 $\varphi'(x)=0$。于是 $v=2xy+C$，$f(z)=z^2+\mathrm iC$（$C\in\mathbb R$）。

    **2.** $f'(z)=2z$，$f'(1+\mathrm i)=2+2\mathrm i$，故伸缩率为 $|2+2\mathrm i|=2\sqrt2$，转动角为 $\operatorname{Arg}(2+2\mathrm i)=\pi/4$；由于 $f'(1+\mathrm i)\ne0$，$f$ 在该点保角。

    **3.** 取 $T(z)=\dfrac{z-\mathrm i}{z+\mathrm i}$（更一般地 $\mathrm e^{\mathrm i\theta}\dfrac{z-\mathrm i}{z+\mathrm i}$，$\theta\in\mathbb R$）。它把 $\mathrm i$ 送到 $0$，把实轴映为单位圆周 $|w|=1$，把上半平面映为单位圆盘内部。

## 相关页面

- 先修：[复数与复变函数](complex-numbers.md)、[复数与平面点集](../math-physics/complex.md)
- 后续：[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[共形映射与 Riemann 映射定理](conformal.md)、[调和函数与多复变](harmonic.md)
- 数学物理方法对照：[解析函数](../math-physics/analytic.md)、[保形变换](../math-physics/conformal.md)
- 返回：[复变函数目录](index.md)

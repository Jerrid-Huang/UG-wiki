# 解析函数

解析函数是复变函数课程的中心对象。它比实可导函数“刚性”得多：只要在一个区域内可导，就自动具有各阶导数、可以展开成幂级数、并由边界值完全决定内部值。本页先建立复变函数的极限、连续与导数概念，再给出判定解析性的 Cauchy–Riemann 方程，随后介绍指数、对数、幂与三角函数，最后讨论解析函数与调和函数的联系。

!!! tip "前置与后续"
    前置：[复数与平面点集](complex.md)，特别是复数运算、模与区域的概念。后续：[复积分与 Cauchy 定理](integration.md)、[解析函数的级数表示](series.md)；解析函数的几何性质见[保形变换](conformal.md)。

## 1. 复变函数及其极限与连续

!!! abstract "定义 1.1（复变函数）"
    设 $D\subseteq\mathbb{C}$。若对 $D$ 中每个复数 $z$ 按某种规则对应一个复数 $w$，则称 $w=f(z)$ 是定义在 $D$ 上的**复变函数**（complex function），$D$ 称为**定义域**，$f(D)$ 称为**值域**。
    
    记 $z=x+\mathrm{i}y$，$w=u+\mathrm{i}v$，则 $f$ 等价于两个二元实函数 $u=u(x,y)$，$v=v(x,y)$，它们分别称为 $f$ 的**实部**与**虚部**，记作 $u=\operatorname{Re}f$，$v=\operatorname{Im}f$。若对每个 $z$ 只对应一个 $w$，称 $f$ 为**单值函数**，否则称为**多值函数**。

今后若无特别说明，$f$ 均指单值函数。多值函数（如对数、根式）将在引入分支后化为单值函数处理。

与实变函数一样，复变函数的四则运算与复合运算都保持连续性：两个连续函数的和、差、积、商（分母不为零）仍连续，连续函数的复合仍连续；在适当条件下，连续函数的反函数也连续。这使初等函数在其有定义的区域内都是连续的。

!!! abstract "定义 1.2（极限与连续）"
    设 $f$ 在 $z_0$ 的去心邻域内有定义。若存在复数 $w_0$，使得对任意 $\varepsilon>0$，存在 $\delta>0$，当 $0<|z-z_0|<\delta$ 时都有 $|f(z)-w_0|<\varepsilon$，则称 $f$ 当 $z\to z_0$ 时以 $w_0$ 为**极限**，记作 $\lim_{z\to z_0}f(z)=w_0$。若 $\lim_{z\to z_0}f(z)=f(z_0)$，则称 $f$ 在 $z_0$ 处**连续**（continuous）。
    
    极限与连续都可以按实部、虚部拆开：$\lim_{z\to z_0}f(z)=w_0$ 当且仅当 $\lim_{z\to z_0}u(x,y)=u_0$ 且 $\lim_{z\to z_0}v(x,y)=v_0$；$f$ 连续当且仅当 $u,v$ 都连续。

复极限要求 $z$ 沿**任意路径**趋于 $z_0$ 时结果相同，这比实变量极限“左右两侧”的要求强得多。正是这一要求，使得复变函数的可导性成为非常强的条件。

## 2. 导数与解析函数

!!! abstract "定义 2.1（导数与解析函数）"
    设 $f$ 在 $z_0$ 的某邻域内有定义。若极限
    
    $$f'(z_0)=\lim_{\Delta z\to0}\frac{f(z_0+\Delta z)-f(z_0)}{\Delta z}$$
    
    存在（$\Delta z$ 沿任意方向趋于零，值都相同），则称 $f$ 在 $z_0$ **可导**（differentiable），该极限称为 $f$ 在 $z_0$ 的**导数**（derivative）。
    
    若 $f$ 在区域 $D$ 内每一点可导，则称 $f$ 在 $D$ 内**解析**（analytic）或**全纯**（holomorphic），记作 $f\in H(D)$。若 $f$ 在整个复平面解析，则称 $f$ 为**整函数**（entire function）。

由定义 2.1 可直接推出：可导必连续。事实上，当 $\Delta z\to0$ 时，

$$f(z_0+\Delta z)-f(z_0)=\frac{f(z_0+\Delta z)-f(z_0)}{\Delta z}\cdot\Delta z\longrightarrow f'(z_0)\cdot0=0.$$

解析性是一个**局部**概念：$f$ 在 $z_0$ 解析，意味着 $z_0$ 的某个邻域内处处可导；而在一点可导并不等于在该点解析。这一点与实函数“可导即可”有本质区别：实函数在一点可导只反映该点附近沿左右两个方向的性质，而复可导要求沿所有方向都满足同一极限。

!!! example "例 2.1"
    用定义求 $f(z)=z^2$ 的导数，并说明 $g(z)=\bar z$ 处处不可导。

??? note "解答"
    对 $f(z)=z^2$，
    
    $$\frac{(z+\Delta z)^2-z^2}{\Delta z}=\frac{2z\Delta z+(\Delta z)^2}{\Delta z}=2z+\Delta z\longrightarrow2z,$$
    
    故 $f'(z)=2z$，$f$ 是整函数。
    
    对 $g(z)=\bar z$，
    
    $$\frac{\overline{z_0+\Delta z}-\bar z_0}{\Delta z}=\frac{\overline{\Delta z}}{\Delta z}.$$
    
    若 $\Delta z=\rho\mathrm{e}^{\mathrm{i}\theta}$，则右端等于 $\mathrm{e}^{-2\mathrm{i}\theta}$，随趋近方向 $\theta$ 改变，极限不存在。故 $g$ 处处不可导，更不解析。

## 3. Cauchy–Riemann 方程

复可导要求“沿所有方向”的差商极限相同，这迫使实部与虚部满足一组偏微分方程。

!!! abstract "定理 3.1（Cauchy–Riemann 方程，必要条件）"
    设 $f(z)=u(x,y)+\mathrm{i}v(x,y)$ 在 $z_0=x_0+\mathrm{i}y_0$ 处可导，则在该点 $u,v$ 的一阶偏导数存在，且满足 **Cauchy–Riemann 方程**（C–R 方程）
    
    $$u_x=v_y,\qquad u_y=-v_x.$$
    
    此时
    其中 $u_x=\partial u/\partial x$，$u_y=\partial u/\partial y$，$v_x=\partial v/\partial x$，$v_y=\partial v/\partial y$；下文的 $u_{xx}$ 等记号同理。

    
    $$f'(z_0)=u_x(x_0,y_0)+\mathrm{i}v_x(x_0,y_0)=\frac{\partial f}{\partial x}=\frac{1}{\mathrm{i}}\frac{\partial f}{\partial y}.$$

??? note "证明"
    **要证**：若差商沿任何方向趋近 $z_0$ 都有同一极限 $f'(z_0)$，则 $f'(z_0)$ 既等于 $u_x+\mathrm{i}v_x$ 又等于 $v_y-\mathrm{i}u_y$，于是 $u_x=v_y$、$u_y=-v_x$，且 $f'(z_0)=u_x(x_0,y_0)+\mathrm{i}v_x(x_0,y_0)$。

    记 $\Delta z=\Delta x+\mathrm{i}\Delta y$，由可导性，差商的极限与趋近方向无关。先沿实轴方向 $\Delta y=0$ 趋近：
    
    $$f'(z_0)=\lim_{\Delta x\to0}\frac{u(x_0+\Delta x,y_0)-u(x_0,y_0)+\mathrm{i}[v(x_0+\Delta x,y_0)-v(x_0,y_0)]}{\Delta x}=u_x+\mathrm{i}v_x.$$
    
    再沿虚轴方向 $\Delta x=0$ 趋近，注意 $\Delta z=\mathrm{i}\Delta y$：
    
    $$f'(z_0)=\lim_{\Delta y\to0}\frac{u(x_0,y_0+\Delta y)-u(x_0,y_0)+\mathrm{i}[v(x_0,y_0+\Delta y)-v(x_0,y_0)]}{\mathrm{i}\Delta y}=\frac{u_y+\mathrm{i}v_y}{\mathrm{i}}=v_y-\mathrm{i}u_y.$$
    
    两式都等于 $f'(z_0)$，比较实部与虚部得 $u_x=v_y$，$v_x=-u_y$，即 $u_y=-v_x$。$\square$

!!! abstract "定理 3.2（Cauchy–Riemann 方程，充分条件）"
    设 $f(z)=u+\mathrm{i}v$ 在区域 $D$ 内有定义，$u,v$ 在 $D$ 内具有**连续**的一阶偏导数，且处处满足 C–R 方程 $u_x=v_y$，$u_y=-v_x$，则 $f$ 在 $D$ 内解析，且 $f'=u_x+\mathrm{i}v_x$。

??? note "证明"
    **要证**：对任意 $z_0\in D$，差商当 $\Delta z\to0$ 时极限存在，且等于 $u_x(z_0)+\mathrm{i}v_x(z_0)$，从而 $f$ 在 $D$ 内解析。

    任取 $z_0\in D$，记 $\rho=|\Delta z|=\sqrt{\Delta x^2+\Delta y^2}$。由于 $u,v$ 有连续偏导数，由二元函数的增量公式
    
    $$\Delta u=u_x\Delta x+u_y\Delta y+o(\rho),\qquad \Delta v=v_x\Delta x+v_y\Delta y+o(\rho).$$
    
    利用 C–R 方程 $u_x=v_y$、$u_y=-v_x$，得
    
    $$\begin{aligned}
    \Delta f&=\Delta u+\mathrm{i}\Delta v=u_x\Delta x+v_y\Delta y+\mathrm{i}(v_x\Delta x-u_x\Delta y)+o(\rho)\\
    &=(u_x+\mathrm{i}v_x)(\Delta x+\mathrm{i}\Delta y)+o(\rho).
    \end{aligned}$$
    
    两边除以 $\Delta z=\Delta x+\mathrm{i}\Delta y$，令 $\Delta z\to0$，得 $f'(z_0)=u_x+\mathrm{i}v_x$。$u_x+\mathrm{i}v_x$ 连续，故 $f$ 在 $D$ 内解析。$\square$

定理 3.2 给出了实用的解析性判据：先验证偏导数连续与 C–R 方程，再写 $f'=u_x+\mathrm{i}v_x$。若 C–R 方程只在个别点成立，只能保证在个别点可导。

!!! example "例 3.1"
    讨论 $f(z)=|z|^2$ 的可导性与解析性。

??? note "解答"
    此时 $u=x^2+y^2$，$v=0$，故 $u_x=2x$，$u_y=2y$，$v_x=v_y=0$。C–R 方程要求 $2x=0$ 且 $2y=0$，即只在 $z=0$ 处成立。
    
    因此 $f$ 只在 $z=0$ 处可导，且 $f'(0)=u_x(0,0)+\mathrm{i}v_x(0,0)=0$。但 $z=0$ 的任何邻域内都有不可导的点，所以 $f$ 在 $z=0$ 也不解析，在整个复平面上处处不解析。

在极坐标下，若 $z=r\mathrm{e}^{\mathrm{i}\theta}$，$f=u(r,\theta)+\mathrm{i}v(r,\theta)$，C–R 方程写作

$$u_r=\frac{1}{r}v_\theta,\qquad v_r=-\frac{1}{r}u_\theta\qquad(r>0).$$

## 4. 初等函数

!!! abstract "定义 4.1（指数函数）"
    对 $z=x+\mathrm{i}y$，定义**指数函数**（exponential function）
    
    $$\mathrm{e}^z=\mathrm{e}^x(\cos y+\mathrm{i}\sin y).$$
    
    它在整个复平面上解析，$(\mathrm{e}^z)'=\mathrm{e}^z$，且 $\mathrm{e}^{z_1+z_2}=\mathrm{e}^{z_1}\mathrm{e}^{z_2}$，$\mathrm{e}^z\ne0$。它是周期为 $2\pi\mathrm{i}$ 的周期函数。

!!! abstract "定义 4.2（对数函数与幂函数）"
    若 $\mathrm{e}^w=z$（$z\ne0$），则称 $w$ 为 $z$ 的**对数**（logarithm），记作 $w=\operatorname{Ln}z$。由指数函数的周期性，
    
    $$\operatorname{Ln}z=\ln|z|+\mathrm{i}\operatorname{Arg}z=\ln|z|+\mathrm{i}(\arg z+2k\pi),\qquad k\in\mathbb{Z}.$$
    
    它是多值函数。取主辐角 $\arg z\in(-\pi,\pi]$ 得到**主值对数**（principal logarithm）$\ln z=\ln|z|+\mathrm{i}\arg z$。对任意复数 $\alpha$，定义**幂函数**（power function）$z^\alpha=\mathrm{e}^{\alpha\operatorname{Ln}z}$，一般也是多值的。

三角函数由指数函数定义：

$$\sin z=\frac{\mathrm{e}^{\mathrm{i}z}-\mathrm{e}^{-\mathrm{i}z}}{2\mathrm{i}},\qquad \cos z=\frac{\mathrm{e}^{\mathrm{i}z}+\mathrm{e}^{-\mathrm{i}z}}{2}.$$

它们在复平面上解析，且 $\sin^2z+\cos^2z=1$，$\sin z$ 与 $\cos z$ 仍以 $2\pi$ 为周期。类似地定义双曲函数

$$\sinh z=\frac{\mathrm{e}^z-\mathrm{e}^{-z}}{2},\qquad \cosh z=\frac{\mathrm{e}^z+\mathrm{e}^{-z}}{2},$$

它们与三角函数通过 $\sin(\mathrm{i}z)=\mathrm{i}\sinh z$、$\cos(\mathrm{i}z)=\cosh z$ 相联系。与实情形不同，$|\sin z|$ 与 $|\cos z|$ 在复平面上无界（例如 $\sin(\mathrm{i}y)=\mathrm{i}\sinh y$）。对数函数与幂函数的多值性可通过“割破平面”取单值分支来处理。

## 5. 调和函数

设 $u(x,y)$ 是区域 $D$ 内的实函数，具有连续的二阶偏导数。若满足 **Laplace 方程**（Laplace equation）

$$\Delta u=u_{xx}+u_{yy}=0,$$

则称 $u$ 为 $D$ 内的**调和函数**（harmonic function）。调和函数在热传导、静电场与流体力学中描述无源场。

调和函数与解析函数是一枚硬币的两面：解析函数的实部、虚部都是调和函数，而单连通区域上的调和函数又总能配上一个共轭调和函数成为解析函数。这一对应是复变函数方法求解平面静电场、稳定温度场与无旋流场的理论基础：先求调和势函数，再由共轭调和函数得到流函数或力线。

!!! abstract "定理 5.1（解析函数与调和函数）"
    若 $f(z)=u+\mathrm{i}v$ 在区域 $D$ 内解析，则 $u$ 与 $v$ 都是 $D$ 内的调和函数。反之，若 $u$ 在**单连通**区域 $D$ 内调和，则存在调和函数 $v$，使 $f=u+\mathrm{i}v$ 在 $D$ 内解析；$v$ 称为 $u$ 的**共轭调和函数**（conjugate harmonic function），可相差一个实常数。

??? note "证明"
    **要证**：$f=u+\mathrm{i}v$ 在 $D$ 内解析时 $u_{xx}+u_{yy}=0$、$v_{xx}+v_{yy}=0$；反之，若 $u$ 在单连通区域 $D$ 内调和，则存在调和函数 $v$，使 $u+\mathrm{i}v$ 在 $D$ 内解析，这个 $v$ 就是 $u$ 的共轭调和函数。

    先证前半部分。由解析性，$u,v$ 满足 C–R 方程 $u_x=v_y$，$u_y=-v_x$，且 $u,v$ 有连续的二阶偏导数。于是
    
    $$u_{xx}=(u_x)_x=(v_y)_x=v_{yx}=v_{xy}=(v_x)_y=(-u_y)_y=-u_{yy},$$
    
    故 $u_{xx}+u_{yy}=0$。同理
    
    $$v_{xx}=(v_x)_x=(-u_y)_x=-u_{xy}=-u_{yx}=-(u_x)_y=-(v_y)_y=-v_{yy},$$
    
    故 $v$ 也调和。
    
    再证后半部分。令 $P=-u_y$，$Q=u_x$。由 $u$ 调和，$P_y=-u_{yy}=u_{xx}=Q_x$，故向量场 $(P,Q)$ 在单连通区域 $D$ 内与路径无关。固定 $z_0\in D$，定义
    
    $$v(x,y)=\int_{z_0}^{z}(-u_y\,\mathrm{d}x+u_x\,\mathrm{d}y).$$
    
    则 $v_x=-u_y$，$v_y=u_x$，即 $u_x=v_y$，$u_y=-v_x$，C–R 方程成立，故 $f=u+\mathrm{i}v$ 解析。$\square$

## 例题

!!! example "例 6.1"
    解方程 $\mathrm{e}^z=1+\mathrm{i}$，并求 $\operatorname{Ln}(-1)$ 与主值 $\ln(-1)$。

??? note "解答"
    设 $z=x+\mathrm{i}y$。由 $\mathrm{e}^z=\mathrm{e}^x(\cos y+\mathrm{i}\sin y)=1+\mathrm{i}$ 得
    
    $$\mathrm{e}^x=|1+\mathrm{i}|=\sqrt2,\qquad y=\frac{\pi}{4}+2k\pi.$$
    
    故 $z=\dfrac12\ln2+\mathrm{i}\left(\dfrac{\pi}{4}+2k\pi\right)$，$k\in\mathbb{Z}$。
    
    对 $z=-1$，有 $|-1|=1$，$\operatorname{Arg}(-1)=\pi+2k\pi$，故 $\operatorname{Ln}(-1)=\mathrm{i}(\pi+2k\pi)$；主值 $\ln(-1)=\mathrm{i}\pi$。

!!! example "例 6.2"
    已知 $u(x,y)=x^2-y^2$，求其共轭调和函数 $v$ 及解析函数 $f=u+\mathrm{i}v$。

??? note "解答"
    由 $u_x=2x$，$u_y=-2y$，C–R 方程要求 $v_y=u_x=2x$，$v_x=-u_y=2y$。对 $v_y=2x$ 关于 $y$ 积分得 $v=2xy+\varphi(x)$；再由 $v_x=2y+\varphi'(x)=2y$ 得 $\varphi'(x)=0$，即 $\varphi$ 为常数。故
    
    $$v=2xy+C,\qquad f=u+\mathrm{i}v=(x^2-y^2)+2\mathrm{i}xy+C=z^2+C.$$

## 习题

1. 用定义证明 $f(z)=z^3$ 在任意点可导，并求 $f'(z)$。
2. 判断 $f(z)=x^2+y^2+2\mathrm{i}xy$ 在哪些点可导、在哪些点解析。
3. 求 $\sin(1+\mathrm{i})$ 的实部与虚部。
4. 证明：若 $f=u+\mathrm{i}v$ 在区域 $D$ 内解析且 $u$ 为常数，则 $f$ 为常数。

??? note "习题答案"
    **1.** $\dfrac{(z+\Delta z)^3-z^3}{\Delta z}=3z^2+3z\Delta z+(\Delta z)^2\to3z^2$，故 $f'(z)=3z^2$，$f$ 为整函数。
    
    **2.** $u=x^2+y^2$，$v=2xy$。$u_x=2x$，$u_y=2y$，$v_x=2y$，$v_y=2x$。C–R 方程要求 $2x=2x$（恒成立）与 $2y=-2y$（即 $y=0$）。只在实轴 $y=0$ 上可导，故处处不解析。
    
    **3.** $\sin(1+\mathrm{i})=\sin1\cos\mathrm{i}+\cos1\sin\mathrm{i}=\sin1\cosh1+\mathrm{i}\cos1\sinh1$，故实部为 $\sin1\cosh1$，虚部为 $\cos1\sinh1$。
    
    **4.** 若 $u\equiv c$，则 $u_x=u_y=0$。由 C–R 方程 $v_x=-u_y=0$，$v_y=u_x=0$，故 $v$ 的两个偏导数都为零，$v$ 在区域内为常数，从而 $f$ 为常数。

## 相关页面

- 先修：[复数与平面点集](complex.md)
- 后续：[复积分与 Cauchy 定理](integration.md)、[解析函数的级数表示](series.md)、[留数及其应用](residue.md)、[保形变换](conformal.md)
- 应用：[数学物理方程与定解问题](pde-modeling.md)、[分离变量法](separation.md)

## 教材出处

教材：*数学物理方法*（严镇军，中国科学技术大学出版社），第 2 章“复变数函数”，PDF p.41–80。
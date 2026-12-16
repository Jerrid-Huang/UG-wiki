# 全纯函数与 Cauchy–Riemann 方程

复变函数论的核心对象是全纯函数：它在每一点都有复极限意义下的导数，因而比实可微函数具有强得多的刚性。本页从复导数的定义出发，建立 Cauchy–Riemann 方程这一可微性判据，讨论导数的几何意义，梳理指数、对数、幂、三角与双曲函数，最后介绍分式线性变换的保圆性与交比。全纯函数是后续积分、级数与保形变换理论的共同起点。

!!! tip "前置与后续"
    前置：实变量函数的导数、二元函数的偏导数与全微分，以及[复数与复平面](complex-numbers.md)中的模、辐角与开方。后续：读完本页可进入 [Cauchy 积分理论](cauchy-integral.md)、[解析函数的级数表示](taylor.md)、[保形变换](conformal.md) 与 [调和函数](harmonic.md)；与旧版 [解析函数](../math-physics/analytic.md) 可对照阅读。

## 1. 导数与全纯函数

实变函数的差商只沿实轴方向趋于极限；复变函数的差商却要求 $z$ 沿复平面上任意路径趋于 $z_0$ 时都给出同一极限。这一“方向无关”的要求使复可微性异常严格：$f(z)=\bar z$ 处处连续却处处不可微。

!!! abstract "定义 1.1（复导数与全纯函数）"
    设 $f$ 定义在区域 $D$ 上，$z_0\in D$。若极限

    $$\lim_{z\to z_0}\frac{f(z)-f(z_0)}{z-z_0}$$

    存在（即与 $z\to z_0$ 的方式无关），则称 $f$ 在 $z_0$ 处**复可微**，该极限称为 $f$ 在 $z_0$ 处的**导数**，记作 $f'(z_0)$。若 $f$ 在 $D$ 内每点复可微，则称 $f$ 在 $D$ 上**全纯**；若在 $z_0$ 的某邻域内全纯，则称 $f$ 在 $z_0$ 处全纯。在复平面上处处全纯的函数称为**整函数**。

!!! abstract "定理 1.1（可微蕴含连续）"
    若 $f$ 在 $z_0$ 处复可微，则 $f$ 在 $z_0$ 处连续。

!!! abstract "定理 1.2（求导法则与链式法则）"
    设 $f,g$ 在区域 $D$ 上全纯，则 $f\pm g$、$fg$ 全纯，在 $g$ 不取零处 $f/g$ 全纯，且

    $$(f\pm g)'=f'\pm g',\qquad (fg)'=f'g+fg',\qquad \left(\frac fg\right)'=\frac{f'g-fg'}{g^2}.$$

    若 $f:D\to G$ 与 $g:G\to\mathbb C$ 全纯，则 $g\circ f$ 在 $D$ 上全纯，且 $(g\circ f)'(z)=g'(f(z))f'(z)$。

**与实可微的区别。** 实可微只要求 $f=u+iv$ 的两个分量在 $\mathbb R^2$ 上可微；复可微还要求一阶线性主部是“乘以同一个复数”，即下一节的 Cauchy–Riemann 方程。因此 $|z|^2=z\bar z$ 只在 $z=0$ 处复可微，$\bar z$ 处处不可微，尽管二者作为二元映射处处实可微；也正因要求更强，全纯函数随后会自动具有任意阶导数与幂级数展开。

## 2. Cauchy–Riemann 方程与调和函数

把 $f(z)=u(x,y)+iv(x,y)$ 分解为实部与虚部。复可微时，沿实轴与沿虚轴的差商必须给出同一个复数，这一约束恰好化为 $u,v$ 的一阶偏导数之间的耦合方程。

这里，$f$ 在 $z_0$ 处**实可微**是指 $u,v$ 在 $(x_0,y_0)$ 处作为二元函数可微，即

$$f(z_0+\Delta z)-f(z_0)=(u_x+iv_x)\Delta x+(u_y+iv_y)\Delta y+o(|\Delta z|),$$

其中 $\Delta z=\Delta x+i\Delta y$，偏导在 $(x_0,y_0)$ 处取值。

!!! abstract "定理 2.1（Cauchy–Riemann 方程）"
    设 $f=u+iv$ 定义在区域 $D$ 上，$z_0=x_0+iy_0\in D$。则 $f$ 在 $z_0$ 处复可微的充要条件是：$u,v$ 在 $(x_0,y_0)$ 处实可微，并且

    $$\frac{\partial u}{\partial x}=\frac{\partial v}{\partial y},\qquad \frac{\partial u}{\partial y}=-\frac{\partial v}{\partial x}.$$

    此时 $f'(z_0)=\dfrac{\partial u}{\partial x}+i\dfrac{\partial v}{\partial x}$。特别地，若 $u,v$ 在 $D$ 内有连续一阶偏导数，则 $f$ 在 $D$ 上全纯当且仅当上式（Cauchy–Riemann 方程）在 $D$ 内处处成立。

??? note "证明"
    **要证**：$f$ 在 $z_0$ 处复可微当且仅当 $u,v$ 在 $(x_0,y_0)$ 处实可微且满足 Cauchy–Riemann 方程（CR），此时 $f'(z_0)=u_x+iv_x$。

    **已知**：定义 1.1 的复导数与实可微的展开式，以及 $u,v$ 在 $(x_0,y_0)$ 处的偏导记号 $u_x,u_y,v_x,v_y$。

    **第一步**（必要性）：设 $f$ 在 $z_0$ 处复可微，记 $f'(z_0)=\alpha+i\beta$。由定义 1.1，

    $$f(z_0+\Delta z)-f(z_0)=(\alpha+i\beta)(\Delta x+i\Delta y)+o(|\Delta z|)=(\alpha\Delta x-\beta\Delta y)+i(\beta\Delta x+\alpha\Delta y)+o(|\Delta z|).$$

    比较实部与虚部即知 $u,v$ 实可微，且 $u_x=v_y=\alpha$、$u_y=-v_x=-\beta$，故 CR 成立且 $f'(z_0)=u_x+iv_x$。

    **第二步**（充分性）：设 $u,v$ 实可微且满足 CR。将 $\Delta x=(\Delta z+\overline{\Delta z})/2$、$\Delta y=(\Delta z-\overline{\Delta z})/(2i)$ 代入实可微展开，得

    $$f(z_0+\Delta z)-f(z_0)=A\Delta z+B\overline{\Delta z}+o(|\Delta z|),$$

    其中 $A=\frac12[(u_x+v_y)+i(v_x-u_y)]$，$B=\frac12[(u_x-v_y)+i(v_x+u_y)]$。由 CR 得 $B=0$、$A=u_x+iv_x$，于是除以 $\Delta z$ 并令 $\Delta z\to0$，得 $f$ 在 $z_0$ 处复可微且 $f'(z_0)=u_x+iv_x$。

    **结论**：定理 2.1 的充要条件与导数公式均成立。$\square$

!!! abstract "定理 2.2（Cauchy–Riemann 方程的极坐标形式）"
    设 $z=re^{i\theta}$，$f(re^{i\theta})=u(r,\theta)+iv(r,\theta)$。在 $u,v$ 对 $(r,\theta)$ 实可微处，$f$ 复可微的充要条件是

    $$\frac{\partial u}{\partial r}=\frac1r\frac{\partial v}{\partial\theta},\qquad \frac{\partial v}{\partial r}=-\frac1r\frac{\partial u}{\partial\theta},$$

    且此时 $f'(z)=e^{-i\theta}\left(\partial_r u+i\partial_r v\right)$。

!!! abstract "定义 2.1（调和函数）"
    设 $u$ 在区域 $D$ 内有二阶连续偏导数。若

    $$\Delta u:=\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}=0$$

    在 $D$ 内处处成立，则称 $u$ 为 $D$ 上的**调和函数**，$\Delta$ 称为 Laplace 算子。

!!! abstract "定理 2.3（全纯函数的实部与虚部调和）"
    设 $f=u+iv$ 在 $D$ 上全纯，且 $u,v$ 有连续二阶偏导数（这一条件对全纯函数自动成立，可由 Cauchy 积分公式验证）。则 $u,v$ 都是 $D$ 上的调和函数。

??? note "证明"
    **要证**：$\Delta u=0$ 且 $\Delta v=0$。

    **已知**：$f$ 在 $D$ 上全纯，故由定理 2.1 满足 CR；$u,v$ 有连续二阶偏导数，从而 $u_{xy}=u_{yx}$、$v_{xy}=v_{yx}$。

    **第一步**：由 CR，$u_x=v_y$、$u_y=-v_x$。对前式关于 $x$ 求偏导、对后式关于 $y$ 求偏导，得 $u_{xx}=v_{yx}$、$u_{yy}=-v_{xy}$；因 $v$ 的二阶混合偏导相等，相加得 $\Delta u=u_{xx}+u_{yy}=v_{yx}-v_{xy}=0$。

    **第二步**：同理，由 $v_x=-u_y$、$v_y=u_x$ 分别关于 $x$、$y$ 求偏导，得 $v_{xx}=-u_{yx}$、$v_{yy}=u_{xy}$，故 $\Delta v=v_{xx}+v_{yy}=-u_{yx}+u_{xy}=0$。

    **结论**：$u,v$ 都是 $D$ 上的调和函数。$\square$

!!! abstract "定义 2.2（共轭调和函数）"
    设 $u,v$ 是区域 $D$ 上的调和函数且满足 CR 方程，则称 $v$ 为 $u$ 的**共轭调和函数**。

!!! abstract "定理 2.4（共轭调和函数的存在性）"
    设 $u$ 是单连通区域 $D$ 上的调和函数，则存在 $u$ 的共轭调和函数 $v$，使 $u+iv$ 在 $D$ 上全纯（$v$ 在相差一个实常数的意义下唯一）。

## 3. 导数的几何意义

设 $f$ 在 $z_0$ 处全纯且 $f'(z_0)\ne0$。沿不同方向穿过 $z_0$ 的曲线在 $f$ 下都按同一复数 $f'(z_0)$ 作线性伸缩与旋转，因而曲线之间的夹角保持不变；把保持夹角大小与方向的映射称为**保角**的，把局部保角且局部单叶的全纯映射称为**共形映射**。

!!! abstract "定理 3.1（保角性与伸缩率）"
    设 $f$ 在 $z_0$ 处全纯且 $f'(z_0)\ne0$，则过 $z_0$ 的任意两条光滑曲线经 $f$ 映射后夹角的大小与旋转方向不变；$\operatorname{Arg}f'(z_0)$ 是映射在 $z_0$ 处的转动角，$|f'(z_0)|$ 是伸缩率。

??? note "证明"
    **要证**：过 $z_0$ 的两条光滑曲线的夹角在 $f$ 下保持不变，且转动角为 $\operatorname{Arg}f'(z_0)$、伸缩率为 $|f'(z_0)|$。

    **已知**：$f$ 在 $z_0$ 处全纯且 $f'(z_0)\ne0$；曲线 $\gamma_1,\gamma_2$ 满足 $\gamma_1(a)=\gamma_2(a)=z_0$、$\gamma_j'(a)\ne0$，像曲线为 $\Gamma_j=f\circ\gamma_j$。

    **第一步**：由链式法则，$\Gamma_j'(a)=f'(z_0)\gamma_j'(a)$，故 $\arg\Gamma_j'(a)=\arg f'(z_0)+\arg\gamma_j'(a)$（模 $2\pi$）。两式相减得 $\arg\Gamma_2'(a)-\arg\Gamma_1'(a)=\arg\gamma_2'(a)-\arg\gamma_1'(a)$，即夹角大小与方向均不变。

    **第二步**：由导数定义，$\lim_{z\to z_0}\frac{|f(z)-f(z_0)|}{|z-z_0|}=|f'(z_0)|$，故无穷小长度之比与趋近曲线无关，极限等于 $|f'(z_0)|$。

    **结论**：$f$ 在 $z_0$ 处保角，转动角与伸缩率分别为 $\operatorname{Arg}f'(z_0)$ 与 $|f'(z_0)|$。$\square$

当 $f'(z_0)\ne0$ 时，$f$ 在 $z_0$ 的充分小邻域内是局部共形映射：它局部一一、保角，且局部逆全纯，满足 $(f^{-1})'(f(z_0))=1/f'(z_0)$。分式线性变换在整个扩充复平面上由同类刚性决定，见第 5 节。

## 4. 初等全纯函数

在复平面上定义初等函数时，原则是保持实轴上的旧定义并尽可能保留全纯性。指数函数由此成为构造对数、幂、三角与双曲函数的统一工具。

!!! abstract "定义 4.1（指数函数）"
    设 $z=x+iy$，定义

    $$e^z=e^x(\cos y+i\sin y).$$

    它在 $\mathbb C$ 上全纯且 $(e^z)'=e^z$，满足 $e^{z_1+z_2}=e^{z_1}e^{z_2}$、$e^z\ne0$，并以 $2\pi i$ 为周期。$z\mapsto e^z$ 把宽度不超过 $2\pi$ 的水平带域单叶地映为角域。

!!! abstract "定义 4.2（对数函数与主值）"
    对 $z\ne0$，满足 $e^w=z$ 的 $w$ 称为 $z$ 的对数，全体记作

    $$\operatorname{Log}z=\ln|z|+i\operatorname{Arg}z=\ln|z|+i(\arg z+2k\pi),\qquad k\in\mathbb Z.$$

    在去掉原点和无穷远点的单连通区域（如 $\mathbb C\setminus(-\infty,0]$）上可取单值全纯分支；主支取 $-\pi<\arg z<\pi$，记作 $\log z$，满足 $e^{\log z}=z$ 与 $(\log z)'=1/z$。$0$ 与 $\infty$ 是支点。

!!! abstract "定义 4.3（幂函数）"
    对复数 $\alpha$，定义 $z^\alpha=e^{\alpha\operatorname{Log}z}$。一般多值：$\alpha=n\in\mathbb Z$ 时单值，$\alpha=p/q$ 为既约有理数时取 $q$ 个值，$\alpha$ 为无理数或虚部非零时取无穷多个值；主值由主支给出 $z^\alpha=e^{\alpha\log z}$。

!!! abstract "定义 4.4（三角函数）"
    $$\sin z=\frac{e^{iz}-e^{-iz}}{2i},\qquad \cos z=\frac{e^{iz}+e^{-iz}}2.$$

    二者均为整函数，$(\sin z)'=\cos z$、$(\cos z)'=-\sin z$，以 $2\pi$ 为周期，零点分别位于 $k\pi$ 与 $\pi/2+k\pi$（$k\in\mathbb Z$）。但与实三角函数不同，$\sin z,\cos z$ 在 $\mathbb C$ 上无界，例如 $\cos(iy)=\cosh y\to+\infty$。

!!! abstract "定义 4.5（双曲函数）"
    $$\sinh z=\frac{e^z-e^{-z}}2,\qquad \cosh z=\frac{e^z+e^{-z}}2.$$

    它们由 $\sin(iz)=i\sinh z$、$\cos(iz)=\cosh z$ 与三角函数联系，满足 $(\sinh z)'=\cosh z$、$(\cosh z)'=\sinh z$，并以 $2\pi i$ 为周期。

## 5. 分式线性变换

分式线性变换是扩充复平面上最简单的自同构：它由一次分式给出，保持圆周与交比，因而成为将区域规范化的基本工具。

!!! abstract "定义 5.1（分式线性变换）"
    设 $a,b,c,d\in\mathbb C$ 且 $ad-bc\ne0$，称

    $$w=T(z)=\frac{az+b}{cz+d}$$

    为**分式线性变换**（Möbius 变换）。规定 $T(-d/c)=\infty$、$T(\infty)=a/c$（$c\ne0$）以及 $T(\infty)=\infty$（$c=0$），则 $T$ 是扩充复平面 $\widehat{\mathbb C}=\mathbb C\cup\{\infty\}$ 上的一一映射。其逆仍为分式线性变换，全体在复合下构成群；当 $c\ne0$ 时，$T$ 在 $z\ne -d/c$ 处全纯且 $T'(z)=(ad-bc)/(cz+d)^2\ne0$。

!!! abstract "定理 5.1（保圆性）"
    分式线性变换把扩充复平面上的圆周（直线视为经过 $\infty$ 的圆周）映为圆周。

??? note "证明"
    **要证**：分式线性变换将扩充复平面上的圆周（含直线）映为圆周。

    **已知**：分式线性变换由仿射变换 $z\mapsto az+b$ 与反演 $z\mapsto1/z$ 复合而成；圆周与直线可统一写成

    $$\alpha z\bar z+\beta z+\bar\beta\bar z+d=0\qquad(\alpha,d\in\mathbb R),$$

    当 $\alpha=0$ 时为直线，否则为圆周。

    **第一步**（仿射部分）：仿射变换可分解为旋转、伸缩与平移，三者都保持圆周与直线，故 $c=0$ 的情形成立。

    **第二步**（反演部分）：只需验证 $w=1/z$。把 $z=1/w$ 代入上式并乘以 $w\bar w$，得 $d w\bar w+\bar\beta w+\beta\bar w+\alpha=0$，这仍是同一形式的方程，故反演把圆周（直线）变为圆周（直线）。复合上述结论即得一般情形。

    **结论**：分式线性变换把扩充复平面上的圆周映为圆周。$\square$

!!! abstract "定义 5.2（交比）"
    设 $z_1,z_2,z_3,z_4$ 中至少有三个不同，称

    $$(z_1,z_2,z_3,z_4)=\frac{z_1-z_3}{z_1-z_4}\bigg/\frac{z_2-z_3}{z_2-z_4}$$

    为四点的**交比**；当其中含 $\infty$ 时按极限理解（例如 $(z_1,z_2,z_3,\infty)=(z_1-z_3)/(z_2-z_3)$）。

!!! abstract "定理 5.2（交比的不变性）"
    若 $T$ 是分式线性变换，则

    $$(T(z_1),T(z_2),T(z_3),T(z_4))=(z_1,z_2,z_3,z_4).$$

    并且 $T$ 由三个点的像唯一决定：$(w,w_2,w_3,w_4)=(z,z_2,z_3,z_4)$ 给出把 $z_j$ 映为 $w_j$（$j=2,3,4$）的变换。

!!! abstract "命题 5.1（四点共圆的交比判据）"
    扩充复平面上四点 $z_1,z_2,z_3,z_4$ 共圆（直线情形视为过 $\infty$ 的圆）当且仅当 $(z_1,z_2,z_3,z_4)\in\mathbb R$。

**标准形式与映射性质。** 任意分式线性变换都是平移、旋转、伸缩与反演 $z\mapsto1/z$ 的复合。把上半平面映为单位圆盘且把 $a$（$\operatorname{Im}a>0$）送到圆心的变换为

$$T(z)=e^{i\theta}\frac{z-a}{z-\bar a},$$

而单位圆盘的全纯自同构为

$$T(z)=e^{i\theta}\frac{z-a}{1-\bar a z}\qquad(|a|<1).$$

分式线性变换还保持圆周关于有序三点的左、右侧，并保持关于圆周的对称点：若 $z,z^*$ 关于圆周 $\Gamma$ 对称，则 $T(z),T(z^*)$ 关于像圆周 $T(\Gamma)$ 对称。

## 例题

!!! example "例 6.1"
    讨论 $f(z)=\bar z$ 与 $g(z)=|z|^2$ 的可微性与全纯性。

??? note "解答"
    对 $f(x+iy)=x-iy$，有 $u=x$、$v=-y$，$u_x=1\ne -1=v_y$，故 CR 不成立，$f$ 处处不可微（尽管它在 $\mathbb R^2$ 上处处实可微）。

    对 $g(x+iy)=x^2+y^2$，有 $u=x^2+y^2$、$v=0$，CR 化为 $2x=0$ 与 $2y=0$，故 $g$ 只在 $z=0$ 处复可微，且 $g'(0)=0$；它在任何邻域内都有不可微点，因而处处不全纯。

!!! example "例 6.2"
    求把 $0,1,\infty$ 分别映为 $1,i,-1$ 的分式线性变换。

??? note "解答"
    由交比不变性应有 $(w,1,i,-1)=(z,0,1,\infty)$，右端为 $1-z$。由 $\dfrac{w-i}{w+1}(1+i)=1-z$ 解得

    $$w=\frac{1+i-(1-i)z}{1+i+(1-i)z}.$$

!!! example "例 6.3"
    求 $\log(-1-i)$ 的主值，并求 $(-1-i)^{1/2}$ 的全部值。

??? note "解答"
    $|-1-i|=\sqrt2$，主辐角 $\arg(-1-i)=-3\pi/4$，故

    $$\log(-1-i)=\frac12\ln2-\frac{3\pi}{4}i.$$

    幂函数由对数给出：

    $$(-1-i)^{1/2}=\exp\left(\frac12\operatorname{Log}(-1-i)\right)=2^{1/4}\exp\left(i\left(-\frac{3\pi}{8}+k\pi\right)\right),\qquad k=0,1.$$

    两个值分别为 $2^{1/4}e^{-3\pi i/8}$ 与 $2^{1/4}e^{5\pi i/8}$，主值为前者。

## 习题

1. 设 $f=u+iv$ 在区域 $D$ 上全纯且 $u(x,y)=x^2-y^2$，求 $v$ 与 $f$。
2. 求 $f(z)=z^2$ 在 $z_0=1+i$ 处的伸缩率与转动角，并判断它在该点是否保角。
3. 求把上半平面映为单位圆盘且把 $i$ 送到 $0$ 的分式线性变换，并指出实轴的像。

??? note "习题答案"
    **1.** 由 CR，$v_y=u_x=2x$，故 $v=2xy+\varphi(x)$；再用 $v_x=-u_y=2y$ 得 $2y+\varphi'(x)=2y$，即 $\varphi'(x)=0$。于是 $v=2xy+C$，$f(z)=z^2+iC$（$C\in\mathbb R$）。

    **2.** $f'(z)=2z$，$f'(1+i)=2+2i$，故伸缩率为 $|2+2i|=2\sqrt2$，转动角为 $\operatorname{Arg}(2+2i)=\pi/4$；由于 $f'(1+i)\ne0$，$f$ 在该点保角。

    **3.** 取 $T(z)=\dfrac{z-i}{z+i}$（更一般地 $e^{i\theta}\dfrac{z-i}{z+i}$，$\theta\in\mathbb R$）。它把 $i$ 送到 $0$，把实轴映为单位圆周 $|w|=1$，把上半平面映为单位圆盘内部。

## 相关页面

- 先修：[复数与复平面](complex-numbers.md)、[复数与平面点集](../math-physics/complex.md)
- 后续：[Cauchy 积分理论](cauchy-integral.md)、[解析函数的级数表示](taylor.md)、[保形变换](conformal.md)、[调和函数](harmonic.md)
- 旧版对照：[解析函数](../math-physics/analytic.md)、[保形变换](../math-physics/conformal.md)

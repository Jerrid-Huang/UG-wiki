# 向量场与微分形式

Green、Gauss、Stokes 三个公式都在说「区域内部的导数积分等于边界上的积分」。本页先引入微分形式与楔积，把被积对象与积分维数放进同一套记号；再用外微分把三式收成一条广义 Stokes 公式；随后整理场的数学：梯度、散度、旋度，有势场与向量势，以及它们存在所依赖的区域条件。

!!! tip "前置与后续"
    前置：[重积分与场论公式](multiple-integrals.md)中的 Green、Gauss、Stokes 计算与散度、旋度定义，以及[多元函数微分学](multivariable-differential.md)中的方向导数、梯度与等值面。后续：把场方程放进物理背景读[麦克斯韦方程组与电磁波](../../physics/electromagnetism/maxwell-waves.md)；调和函数与复解析函数的联系见[解析函数](../math-physics/analytic.md)。

## 1. 微分形式与楔积

Green 公式左端是平面区域上的二重积分，右端是边界上的曲线积分；Gauss 公式与 Stokes 公式也有同样的「内部 / 边界」两侧。差别看起来在维数与被积对象，而不是公式的结构。把这些对象统一成同一种符号，正是微分形式要解决的问题。

!!! abstract "定义 1.1（外积与 $p$ 次形式）"
    在 $\mathbb{R}^3$ 的坐标微分之间规定外积 $\wedge$：

    $$\mathrm{d}x\wedge\mathrm{d}x=0,\qquad \mathrm{d}x\wedge\mathrm{d}y=-\mathrm{d}y\wedge\mathrm{d}x,\qquad (\mathrm{d}x\wedge\mathrm{d}y)\wedge\mathrm{d}z=\mathrm{d}x\wedge(\mathrm{d}y\wedge\mathrm{d}z).$$

    函数 $f$ 称为 $0$ 次形式；$P\mathrm{d}x+Q\mathrm{d}y+R\mathrm{d}z$、$P\mathrm{d}y\wedge\mathrm{d}z+Q\mathrm{d}z\wedge\mathrm{d}x+R\mathrm{d}x\wedge\mathrm{d}y$、$R\mathrm{d}x\wedge\mathrm{d}y\wedge\mathrm{d}z$ 分别称为 $1$、$2$、$3$ 次形式。任意四个坐标微分的楔积为零，故 $\mathbb{R}^3$ 中没有更高次形式。

!!! abstract "定义 1.2（楔积的展开）"
    对 $p$ 次形式 $\omega$ 与 $q$ 次形式 $\theta$，楔积满足 $\omega\wedge\theta=(-1)^{pq}\theta\wedge\omega$，并可按双线性逐项展开。若 $\omega=f\mathrm{d}x+g\mathrm{d}y+h\mathrm{d}z$、$\theta=P\mathrm{d}x+Q\mathrm{d}y+R\mathrm{d}z$，则

    $$\omega\wedge\theta=(gR-hQ)\mathrm{d}y\wedge\mathrm{d}z+(hP-fR)\mathrm{d}z\wedge\mathrm{d}x+(fQ-gP)\mathrm{d}x\wedge\mathrm{d}y.$$

    一个 $1$ 次形式与一个 $2$ 次形式的楔积则化为 $3$ 次形式：

    $$(f\mathrm{d}x+g\mathrm{d}y+h\mathrm{d}z)\wedge(P\mathrm{d}y\wedge\mathrm{d}z+Q\mathrm{d}z\wedge\mathrm{d}x+R\mathrm{d}x\wedge\mathrm{d}y)=(fP+gQ+hR)\mathrm{d}x\wedge\mathrm{d}y\wedge\mathrm{d}z.$$

    一般地，$\mathbb{R}^n$ 中的 $p$ 次形式写成 $\omega=\sum_{i_1<\cdots<i_p}a_{i_1\cdots i_p}(\boldsymbol x)\mathrm{d}x_{i_1}\wedge\cdots\wedge\mathrm{d}x_{i_p}$；重复指标项因 $\mathrm{d}x_i\wedge\mathrm{d}x_i=0$ 消失，其余项按反对称性合并。

## 2. 外微分与广义 Stokes 公式

外微分把 $p$ 次形式变成 $p+1$ 次形式，并且在系数上执行「偏导 + 反对称化」。它在 $0$ 次形式上是全微分，在 $1$ 次形式上是旋度，在 $2$ 次形式上是散度。

!!! abstract "定义 2.1（外微分）"
    对 $0$ 次形式 $f$，令

    $$\mathrm{d}f=\frac{\partial f}{\partial x}\mathrm{d}x+\frac{\partial f}{\partial y}\mathrm{d}y+\frac{\partial f}{\partial z}\mathrm{d}z.$$

    对 $1$ 次形式 $\omega=P\mathrm{d}x+Q\mathrm{d}y+R\mathrm{d}z$，令 $\mathrm{d}\omega=\mathrm{d}P\wedge\mathrm{d}x+\mathrm{d}Q\wedge\mathrm{d}y+\mathrm{d}R\wedge\mathrm{d}z$，展开得

    $$\mathrm{d}\omega=\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right)\mathrm{d}y\wedge\mathrm{d}z+\left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right)\mathrm{d}z\wedge\mathrm{d}x+\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\mathrm{d}x\wedge\mathrm{d}y.$$

    对 $2$ 次形式 $\omega=P\mathrm{d}y\wedge\mathrm{d}z+Q\mathrm{d}z\wedge\mathrm{d}x+R\mathrm{d}x\wedge\mathrm{d}y$，类似地展开得

    $$\mathrm{d}\omega=\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}\right)\mathrm{d}x\wedge\mathrm{d}y\wedge\mathrm{d}z.$$

!!! abstract "定理 2.1（$\mathrm{d}^2=0$）"
    若 $\omega$ 是 $C^2$ 的 $p$ 次形式，则 $\mathrm{d}(\mathrm{d}\omega)=0$。

??? note "证明"
    **要证**：对任意 $C^2$ 的 $p$ 次形式 $\omega$，$\mathrm{d}(\mathrm{d}\omega)=0$。
    **已知**：(1) 外微分的定义 2.1；(2) $\omega$ 的分量有二阶连续偏导数，混合偏导相等。
    **第一步**：$p=0$ 时 $\omega=f$。$\mathrm{d}(\mathrm{d}f)$ 中 $\mathrm{d}x\wedge\mathrm{d}y$ 的系数为 $-f_{xy}+f_{yx}=0$，另两个系数同理，故 $\mathrm{d}(\mathrm{d}f)=0$。
    **第二步**：$p=1$ 时 $\omega=P\mathrm{d}x+Q\mathrm{d}y+R\mathrm{d}z$，$\mathrm{d}\omega$ 的分量是 $R_y-Q_z$、$P_z-R_x$、$Q_x-P_y$；再外微分时，每个系数都是某个二阶混合偏导与反向次序之差，如 $P_{xy}$ 与 $P_{yx}$，故全部抵消。
    **第三步**：$p=2$ 时 $\mathrm{d}\omega=(P_x+Q_y+R_z)\mathrm{d}x\wedge\mathrm{d}y\wedge\mathrm{d}z$；再外微分需楔入四个坐标微分，而四个中必有两个相同，结果为零。
    **结论**：对所有 $C^2$ 的 $p$ 次形式，$\mathrm{d}(\mathrm{d}\omega)=0$。 $\square$

!!! abstract "定义 2.2（微分形式在曲面上的积分）"
    设 $\Phi:E\subset\mathbb{R}^p\to\mathbb{R}^n$ 是 $C^1$ 映射，$\omega=\sum_I a_I\mathrm{d}x_I$ 是 $p$ 次形式，定义

    $$\int_\Phi\omega=\int_E\sum_I a_I(\Phi(\boldsymbol u))\frac{\partial(x_{i_1},\cdots,x_{i_p})}{\partial(u_1,\cdots,u_p)}\mathrm{d}u_1\cdots\mathrm{d}u_p.$$

    当 $p=2$ 时，$P\mathrm{d}y\wedge\mathrm{d}z+Q\mathrm{d}z\wedge\mathrm{d}x+R\mathrm{d}x\wedge\mathrm{d}y$ 在定向曲面上的积分正是通量 $\iint_\Sigma(P\cos\alpha+Q\cos\beta+R\cos\gamma)\mathrm{d}S$。

!!! abstract "定理 2.2（广义 Stokes 公式）"
    设 $\Omega$ 是 $k$ 维带边区域（$k=1,2,3$），$\omega$ 是 $\Omega$ 上 $C^1$ 的 $k-1$ 次形式，$\partial\Omega$ 取由 $\Omega$ 诱导的定向，则

    $$\int_{\partial\Omega}\omega=\int_\Omega\mathrm{d}\omega.$$

$k=1$ 取 $\omega=f$ 得 Newton–Leibniz 公式；$k=2$ 在平面区域上取 $\omega=P\mathrm{d}x+Q\mathrm{d}y$ 得 Green 公式，在定向曲面上取 $\omega=P\mathrm{d}x+Q\mathrm{d}y+R\mathrm{d}z$ 得 Stokes 公式；$k=3$ 取 $\omega=P\mathrm{d}y\wedge\mathrm{d}z+Q\mathrm{d}z\wedge\mathrm{d}x+R\mathrm{d}x\wedge\mathrm{d}y$ 得 Gauss 公式。三个公式的区别只剩区域与边界的维数，公式本身只有 $\int_{\partial\Omega}\omega=\int_\Omega\mathrm{d}\omega$ 一条。一般证明要用参数立方体剖分把区域逐块比较，此处不展开。

## 3. 梯度、散度、旋度

物理上，空间中每点若有一个温度或一个力，就得到数量场或向量场。数学上只保留「每点配一个数或一个向量」这一结构；梯度、散度、旋度是同一套偏导记号在三个不同阶数上的表现。

!!! abstract "定义 3.1（数量场与向量场）"
    设 $D\subset\mathbb{R}^3$ 是区域。映射 $f:D\to\mathbb{R}$ 称为 $D$ 上的数量场；映射 $\boldsymbol F:D\to\mathbb{R}^3$ 称为 $D$ 上的向量场。以下默认它们在所需范围内有连续偏导数。

!!! abstract "定义 3.2（梯度）"
    数量场 $f$ 的梯度是

    $$\operatorname{grad}f=\nabla f=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y},\frac{\partial f}{\partial z}\right).$$

    沿单位方向 $\boldsymbol u$ 的方向导数为 $\nabla f\cdot\boldsymbol u$，故它在 $\nabla f$ 方向取最大值 $\|\nabla f\|$；同时 $\nabla f$ 垂直于等值面 $f=c$。

!!! abstract "定义 3.3（通量与散度）"
    设 $\Sigma$ 为定向曲面、$\boldsymbol n$ 为单位法向量，$\iint_\Sigma\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S$ 称为 $\boldsymbol F$ 通过 $\Sigma$ 的通量。记 $S$ 为包围点 $M$ 的闭曲面、$V$ 为其所围区域，若极限存在，则

    $$\operatorname{div}\boldsymbol F(M)=\lim_{V\to M}\frac{1}{|V|}\iint_S\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S.$$

    当 $\boldsymbol F=(P,Q,R)$ 有连续偏导数时，由 Gauss 公式与积分中值定理得 $\operatorname{div}\boldsymbol F=\nabla\cdot\boldsymbol F=\partial_xP+\partial_yQ+\partial_zR$。

!!! abstract "定义 3.4（环量与旋度）"
    设 $\Gamma$ 为正向闭曲线、$\boldsymbol t$ 为其单位切向量，$\oint_\Gamma\boldsymbol F\cdot\boldsymbol t\,\mathrm{d}s$ 称为环量。过点 $M$ 取以 $\boldsymbol n$ 为法向量的小曲面，其面积为 $A$、边界为 $\Gamma$，若

    $$\lim_{\Gamma\to M}\frac{1}{A}\oint_\Gamma\boldsymbol F\cdot\boldsymbol t\,\mathrm{d}s$$

    存在，它称为以 $\boldsymbol n$ 为轴的漩涡强度。使该强度最大的方向为旋度方向、最大值等于旋度的模；由此得到

    $$\operatorname{curl}\boldsymbol F=\nabla\times\boldsymbol F=\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z},\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x},\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right).$$

!!! abstract "定理 3.1（基本恒等式）"
    设 $f$ 为数量场，$\boldsymbol F,\boldsymbol G$ 为向量场，各阶偏导连续，则

    $$\nabla\times(\nabla f)=\boldsymbol 0,\qquad \nabla\cdot(\nabla\times\boldsymbol F)=0,\qquad \nabla\times(\nabla\times\boldsymbol F)=\nabla(\nabla\cdot\boldsymbol F)-\Delta\boldsymbol F,$$

    $$\nabla\cdot(f\boldsymbol F)=f\nabla\cdot\boldsymbol F+\boldsymbol F\cdot\nabla f,\qquad \nabla\times(f\boldsymbol F)=\nabla f\times\boldsymbol F+f\nabla\times\boldsymbol F.$$

    其中 $\Delta=\partial_x^2+\partial_y^2+\partial_z^2$ 为 Laplace 算子。称 $\Delta u=0$ 的 $C^2$ 函数为调和函数；当 $\boldsymbol p=(x,y,z)\ne\boldsymbol 0$ 时，$\operatorname{div}(\boldsymbol p/\|\boldsymbol p\|^3)=0$ 且 $\Delta(1/\|\boldsymbol p\|)=0$。

## 4. 有势场与势函数

若 $\boldsymbol F=\nabla\varphi$，则 $\boldsymbol F\cdot\mathrm{d}\boldsymbol r=\mathrm{d}\varphi$，沿曲线的积分只依赖端点。反之，什么时候一个场能写成梯度？答案是局部看旋度，整体看区域的连通方式。

!!! abstract "定义 4.1（有势场与势函数）"
    若区域 $D$ 上存在数量场 $\varphi$ 使 $\boldsymbol F=\nabla\varphi$，则称 $\boldsymbol F$ 为有势场，$\varphi$ 为势函数；$-\varphi$ 称为势能。

!!! abstract "定义 4.2（保守场与无旋场）"
    若对 $D$ 内每条逐段光滑闭曲线 $\Gamma$ 都有 $\oint_\Gamma\boldsymbol F\cdot\mathrm{d}\boldsymbol r=0$，则称 $\boldsymbol F$ 为保守场；若 $\nabla\times\boldsymbol F=\boldsymbol 0$ 在 $D$ 上处处成立，则称为无旋场。保守等价于曲线积分与路径无关。

!!! abstract "定义 4.3（曲面单连通）"
    若对 $D$ 内每条逐段光滑闭曲线 $\Gamma$，都能在 $D$ 内找到以 $\Gamma$ 为边界的逐片光滑曲面，则称 $D$ 为曲面单连通区域。平面单连通区域与「每条闭曲线可缩为一点」的三维区域都满足它；三维实心环不满足：绕环孔一周的闭曲线无法在区域内张成曲面。

!!! abstract "定理 4.1（有势、保守、无旋的等价）"
    设 $D\subset\mathbb{R}^3$ 曲面单连通，$\boldsymbol F=(P,Q,R)\in C^2(D)$，则以下三条等价：
    (1) $\boldsymbol F=\nabla\varphi$，即 $\boldsymbol F$ 有势；
    (2) $\nabla\times\boldsymbol F=\boldsymbol 0$，即 $\boldsymbol F$ 无旋；
    (3) 对 $D$ 内每条逐段光滑闭曲线 $\Gamma$，$\oint_\Gamma\boldsymbol F\cdot\mathrm{d}\boldsymbol r=0$，即 $\boldsymbol F$ 保守。

??? note "证明"
    **要证**：在曲面单连通区域上，(1)$\Rightarrow$(2)$\Rightarrow$(3)$\Rightarrow$(1)。
    **已知**：(1) $D$ 曲面单连通；(2) $\boldsymbol F=(P,Q,R)\in C^2(D)$；(3) Stokes 公式（定理 2.2）。
    **第一步**：若 $\boldsymbol F=\nabla\varphi$，则 $R_y=\varphi_{zy}=\varphi_{yz}=Q_z$，同理 $P_z=R_x$、$Q_x=P_y$，故 $\nabla\times\boldsymbol F=\boldsymbol 0$，即 (1)$\Rightarrow$(2)。
    **第二步**：若 $\nabla\times\boldsymbol F=\boldsymbol 0$，任取闭曲线 $\Gamma$；由曲面单连通性取以 $\Gamma$ 为边界的曲面 $\Sigma\subset D$。由 Stokes 公式 $\oint_\Gamma\boldsymbol F\cdot\mathrm{d}\boldsymbol r=\iint_\Sigma(\nabla\times\boldsymbol F)\cdot\boldsymbol n\,\mathrm{d}S=0$，即 (2)$\Rightarrow$(3)。
    **第三步**：若 (3) 成立，固定 $A\in D$，定义 $\varphi(X)=\int_A^X\boldsymbol F\cdot\mathrm{d}\boldsymbol r$，它由路径无关性良定义。对 $X=(x,y,z)$，沿 $x$ 轴走小段 $h$：

    $$\varphi(x+h,y,z)-\varphi(x,y,z)=\int_x^{x+h}P(t,y,z)\mathrm{d}t=hP(x^*,y,z),$$

    令 $h\to0$，由 $P$ 的连续性得 $\varphi_x=P$；同理 $\varphi_y=Q$、$\varphi_z=R$，故 $\boldsymbol F=\nabla\varphi$，即 (3)$\Rightarrow$(1)。
    **结论**：在曲面单连通区域上，有势、无旋、保守三条件等价，且势函数可由路径无关的线积分构造。 $\square$

势函数在连通的 $D$ 上只差一个常数：若 $\nabla\varphi=\nabla\psi$，则 $\nabla(\varphi-\psi)=\boldsymbol 0$，连通性给出 $\varphi-\psi$ 为常数。

## 5. 旋度场、向量势与 Poincaré 引理

无源场（$\operatorname{div}\boldsymbol F=0$）是不是某个场的旋度？在 $\mathbb{R}^3$ 上答案是肯定的，但在去掉原点的 $\mathbb{R}^3$ 上不一定。外微分的语言把这件事说得更清楚：闭形式 $\mathrm{d}\omega=0$ 能否成为恰当形式 $\omega=\mathrm{d}\eta$，取决于区域能否缩成一点。

!!! abstract "定义 5.1（旋度场与向量势）"
    若区域 $D$ 上存在向量场 $\boldsymbol G$ 使 $\boldsymbol F=\nabla\times\boldsymbol G$，则称 $\boldsymbol F$ 为旋度场，$\boldsymbol G$ 为 $\boldsymbol F$ 的一个向量势。

!!! abstract "定理 5.1（旋度场是无源场）"
    $\nabla\cdot(\nabla\times\boldsymbol G)=0$，因此旋度场必满足 $\operatorname{div}\boldsymbol F=0$。

这一步直接由混合偏导可交换得到；反向则不总成立，反例见例 7.3。反过来，在星形区域上无源与旋度场等价，并且向量势可以写成一个显式积分。

!!! abstract "定理 5.2（星形区域上的旋度场判定）"
    设 $D\subset\mathbb{R}^3$ 关于 $P_0$ 星形（任取 $P\in D$，线段 $\overline{PP_0}\subset D$），$\boldsymbol F\in C^1(D)$。则 $\boldsymbol F$ 是旋度场当且仅当 $\operatorname{div}\boldsymbol F=0$。

??? note "证明"
    **要证**：星形区域上 $\operatorname{div}\boldsymbol F=0$ 时存在 $\boldsymbol G$ 使 $\boldsymbol F=\nabla\times\boldsymbol G$。
    **已知**：(1) $D$ 关于 $P_0$ 星形；(2) $\boldsymbol F=(P,Q,R)\in C^1(D)$；(3) $P_x+Q_y+R_z=0$。
    **第一步**：先设 $P_0=0$，令 $\boldsymbol G(X)=\int_0^1 t\,\boldsymbol F(tX)\times X\,\mathrm{d}t$；一般 $P_0$ 把射线 $tX$ 换成 $P_0+t(X-P_0)$ 即可。
    **第二步**：记 $\boldsymbol G=(G_1,G_2,G_3)$，直接求导并利用 (3) 得 $\partial_yG_3-\partial_zG_2=P$；关键一步是

    $$P(X)=\int_0^1\frac{\partial}{\partial t}\big(t^2P(tX)\big)\mathrm{d}t=2\int_0^1tP(tX)\mathrm{d}t+\int_0^1t^2(X\cdot\nabla P)(tX)\mathrm{d}t.$$

    同理可得 $\partial_zG_1-\partial_xG_3=Q$、$\partial_xG_2-\partial_yG_1=R$，故 $\nabla\times\boldsymbol G=\boldsymbol F$。
    **结论**：星形区域上 $\operatorname{div}\boldsymbol F=0$ 的场必有向量势；结合定理 5.1，无源场与旋度场等价。 $\square$

!!! abstract "定理 5.3（Poincaré 引理）"
    设 $D\subset\mathbb{R}^n$ 是星形区域，$1\le p\le n$，$\omega$ 是 $D$ 上 $C^1$ 的闭 $p$ 次形式（$\mathrm{d}\omega=0$）。则存在 $D$ 上 $C^2$ 的 $p-1$ 次形式 $\eta$，使 $\omega=\mathrm{d}\eta$。

当 $p=1$ 时，闭条件 $\mathrm{d}\omega=0$ 就是 $\nabla\times\boldsymbol F=\boldsymbol 0$，恰当条件 $\omega=\mathrm{d}\varphi$ 就是有势场；当 $p=2$ 时，令 $\omega=P\mathrm{d}y\wedge\mathrm{d}z+Q\mathrm{d}z\wedge\mathrm{d}x+R\mathrm{d}x\wedge\mathrm{d}y$，闭条件恰为 $\operatorname{div}\boldsymbol F=0$，恰当条件恰为 $\boldsymbol F=\nabla\times\boldsymbol G$。所以星形区域上的定理 4.1 与定理 5.2 分别是 Poincaré 引理在 $p=1,2$ 时的特殊情形；一般 $p$ 的证明与定理 5.2 的射线积分相同，只是把向量换成分量，细节从略。

向量势也不唯一：若 $\boldsymbol G$ 是 $\boldsymbol F$ 的向量势、$\varphi\in C^1(D)$，则 $\boldsymbol G+\nabla\varphi$ 也是；因为 $\nabla\times(\nabla\varphi)=\boldsymbol 0$（定理 3.1）。

## 6. 应用：Maxwell 方程组与等周问题

微分形式在物理中最直接的应用是把场方程写成不依赖坐标的形式；在几何中则是把面积写成边界上 $1$ 次形式的积分。

!!! abstract "定义 6.1（电磁场的微分形式）"
    在 $\mathbb{R}^3$ 中令 $\alpha=E_x\mathrm{d}x+E_y\mathrm{d}y+E_z\mathrm{d}z$ 与 $\beta=B_x\mathrm{d}y\wedge\mathrm{d}z+B_y\mathrm{d}z\wedge\mathrm{d}x+B_z\mathrm{d}x\wedge\mathrm{d}y$ 分别编码电场与磁场，则 Faraday 定律与 $\nabla\cdot\boldsymbol B=0$ 写成

    $$\mathrm{d}\alpha=-\frac{\partial\beta}{\partial t},\qquad \mathrm{d}\beta=0.$$

    在四维时空中把两者合成 $2$ 次形式 $F$，齐次 Maxwell 方程组就是 $\mathrm{d}F=0$；在星形时空区域上由 Poincaré 引理存在 $1$ 次形式 $A$（电磁势）使 $F=\mathrm{d}A$。含源的两条方程用 Hodge 星号 $*$（把 $k$ 次形式变为 $4-k$ 次形式）写成 $\mathrm{d}*F=*J$（适当单位下）。

等周问题同样可以写成形式语言。对平面区域 $D$，取 $\omega=x\mathrm{d}y-y\mathrm{d}x$，则 $\mathrm{d}\omega=2\mathrm{d}x\wedge\mathrm{d}y$，于是 Green 公式给出

$$A(D)=\frac12\int_{\partial D}x\mathrm{d}y-y\mathrm{d}x.$$

周长固定时最大化这个边界积分，答案是圆周：$4\pi A\le L^2$，等号当且仅当 $\partial D$ 为圆。它说明「边界的积分决定内部面积」不只是计算技巧，也是变分问题的出发点；证明需 Wirtinger 不等式，本页不展开。

## 例题

!!! example "例 7.1（外微分与 $\mathrm{d}^2=0$）"
    设 $\omega=x^2y\,\mathrm{d}z+z^2\,\mathrm{d}y$，求 $\mathrm{d}\omega$ 与 $\mathrm{d}(\mathrm{d}\omega)$，并用定理 2.1 解释结果。

??? note "解答"
    由定义 2.1，

    $$\mathrm{d}\omega=\mathrm{d}(x^2y)\wedge\mathrm{d}z+\mathrm{d}(z^2)\wedge\mathrm{d}y=(2xy\,\mathrm{d}x+x^2\mathrm{d}y)\wedge\mathrm{d}z+2z\,\mathrm{d}z\wedge\mathrm{d}y.$$

    用 $\mathrm{d}x\wedge\mathrm{d}z=-\mathrm{d}z\wedge\mathrm{d}x$、$\mathrm{d}z\wedge\mathrm{d}y=-\mathrm{d}y\wedge\mathrm{d}z$ 化简得

    $$\mathrm{d}\omega=2xy\,\mathrm{d}x\wedge\mathrm{d}z+(x^2-2z)\mathrm{d}y\wedge\mathrm{d}z.$$

    再外微分，前一项中 $\mathrm{d}x\wedge\mathrm{d}x=0$，两项的 $\mathrm{d}x\wedge\mathrm{d}y\wedge\mathrm{d}z$ 系数分别为 $-2x$ 与 $+2x$，抵消，故 $\mathrm{d}(\mathrm{d}\omega)=0$，与定理 2.1 一致。

!!! example "例 7.2（由无旋求势函数）"
    设 $\boldsymbol F=(x^2-2yz,\ y^2-2xz,\ z^2-2xy)$。验证它有势，并求一个势函数。

??? note "解答"
    记 $\boldsymbol F=(P,Q,R)$。直接算得 $R_y=-2x=Q_z$、$P_z=-2y=R_x$、$Q_x=-2z=P_y$，故 $\nabla\times\boldsymbol F=\boldsymbol 0$；$\mathbb{R}^3$ 曲面单连通，由定理 4.1 它是有势场。

    固定原点，取折线 $O\to(0,0,z)\to(0,y,z)\to(x,y,z)$。由路径无关，

    $$\varphi(x,y,z)=\int_0^z t^2\,\mathrm{d}t+\int_0^y t^2\,\mathrm{d}t+\int_0^x(t^2-2yz)\,\mathrm{d}t=\frac{x^3+y^3+z^3}{3}-2xyz.$$

    用直线段 $\xi=xt,\eta=yt,\zeta=zt$ 复算会得到同一个式子。

!!! example "例 7.3（无源但无向量势）"
    在 $D=\mathbb{R}^3\setminus\{0\}$ 上取 $\boldsymbol F=\boldsymbol p/r^3$，其中 $\boldsymbol p=(x,y,z)$、$r=\|\boldsymbol p\|$。验证 $\operatorname{div}\boldsymbol F=0$，并证明 $D$ 上不存在以 $\boldsymbol F$ 为旋度的 $\boldsymbol G$。

??? note "解答"
    由 $\nabla\cdot\boldsymbol p=3$ 与 $\nabla r=\boldsymbol p/r$，

    $$\operatorname{div}\frac{\boldsymbol p}{r^3}=\frac{3}{r^3}-\frac{3}{r^5}\boldsymbol p\cdot\boldsymbol p=0.$$

    若 $\boldsymbol F=\nabla\times\boldsymbol G$，取半径为 $r$ 的球面 $\Sigma$ 并分成上下两个半球 $\Sigma_1,\Sigma_2$。它们沿赤道圈的定向相反，由 Stokes 公式，两个半球的通量都等于赤道圈上 $\oint\boldsymbol G\cdot\mathrm{d}\boldsymbol r$ 或其相反数，故整球通量为零。

    但 $\boldsymbol F\cdot\boldsymbol n=(\boldsymbol p/r^3)\cdot(\boldsymbol p/r)=1/r^2$，球面面积为 $4\pi r^2$，于是 $\iint_\Sigma\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S=4\pi\ne0$，矛盾。故这样的 $\boldsymbol G$ 不存在；$D$ 虽然不是星形区域，却仍是曲面单连通的，这说明对 $p=2$，Poincaré 引理中的星形条件不能放宽为曲面单连通。

## 习题

1. 计算 $(x\mathrm{d}x+y\mathrm{d}y)\wedge(z\mathrm{d}z-z\mathrm{d}x)$，并求 $\omega=xy\,\mathrm{d}x+x^2\,\mathrm{d}y$ 的 $\mathrm{d}\omega$。
2. 求 $\boldsymbol F=\left(1-\frac1y+\frac yz,\ \frac xz+\frac x{y^2},\ -\frac{xy}{z^2}\right)$ 的势函数，并说明其曲线积分与路径无关。
3. 验证 $\boldsymbol F=(xy+1,\ z,\ -yz)$ 是 $\mathbb{R}^3$ 上的旋度场，并求它的一个向量势。

??? note "习题答案"
    **1.** 第一式为 $xz\,\mathrm{d}x\wedge\mathrm{d}z+yz\,\mathrm{d}x\wedge\mathrm{d}y+yz\,\mathrm{d}y\wedge\mathrm{d}z$。第二式由 $\mathrm{d}(xy)\wedge\mathrm{d}x+\mathrm{d}(x^2)\wedge\mathrm{d}y=-x\,\mathrm{d}x\wedge\mathrm{d}y+2x\,\mathrm{d}x\wedge\mathrm{d}y=x\,\mathrm{d}x\wedge\mathrm{d}y$。
    **2.** $P_y=\frac1{y^2}+\frac1z=Q_x$、$P_z=-\frac y{z^2}=R_x$、$Q_z=-\frac x{z^2}=R_y$，故 $\nabla\times\boldsymbol F=\boldsymbol 0$。取 $\varphi=x-\frac xy+\frac{xy}{z}$，则 $\nabla\varphi=\boldsymbol F$；于是线积分等于势函数增量，从 $(1,1,1)$ 到 $(2,2,2)$ 的积分为 $3-1=2$。
    **3.** $\operatorname{div}\boldsymbol F=y+0-y=0$，$\mathbb{R}^3$ 是星形区域，由定理 5.2 它是旋度场。取 $\boldsymbol G=\left(\frac{z^2}{2},-z(xy+1),0\right)$，直接算出 $\nabla\times\boldsymbol G=(xy+1,z,-yz)=\boldsymbol F$。

## 相关页面

- [重积分与场论公式](multiple-integrals.md)：三大公式的坐标计算与通量、环量
- [多元函数微分学](multivariable-differential.md)：方向导数、梯度与等值面
- [空间解析几何与向量代数](space-analytic-geometry.md)：向量代数与曲线、曲面的定向
- [麦克斯韦方程组与电磁波](../../physics/electromagnetism/maxwell-waves.md)：场方程的物理推导与平面波
- [解析函数](../math-physics/analytic.md)：调和函数与解析函数
- [Riemann 积分与重积分](../analysis/riemann-integral.md)：三大公式与重积分换元的严格积分版本，可与本页的外微分与广义 Stokes 公式对读。
- [微积分](index.md)：本区目录与全部页面的阅读顺序。

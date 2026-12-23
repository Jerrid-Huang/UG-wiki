# 向量场与微分形式

Green、Gauss、Stokes 三个公式都在说「区域内部的导数积分等于边界上的积分」。本页用微分形式与楔积统一被积对象和积分维数，用外微分把三式收成一条广义 Stokes 公式，再整理梯度、散度、旋度以及有势场、向量势所需的区域条件。

!!! tip "前置与后续"
    前置：[重积分与场论公式](multiple-integrals.md)给出 Green、Gauss、Stokes 的坐标计算与散度、旋度；[多元函数微分学](multivariable-differential.md)给出方向导数、梯度与等值面。后续：把场方程放进物理背景读[麦克斯韦方程组与电磁波](../../physics/electromagnetism/maxwell-waves.md)。

## 1. 微分形式与楔积

Green 公式左端是平面区域上的二重积分，右端是边界曲线积分；Gauss、Stokes 公式也在比较内部与边界。差别在积分维数与被积对象，统一记号需要微分形式。

!!! abstract "定义 1.1（微分形式与楔积）"
    $\mathbb{R}^3$ 中规定坐标微分之间的楔积满足

    $$\mathrm{d}x\wedge\mathrm{d}x=0,\qquad \mathrm{d}x\wedge\mathrm{d}y=-\mathrm{d}y\wedge\mathrm{d}x,\qquad (\mathrm{d}x\wedge\mathrm{d}y)\wedge\mathrm{d}z=\mathrm{d}x\wedge(\mathrm{d}y\wedge\mathrm{d}z).$$

    函数 $f$ 称为 $0$ 次形式；$P\mathrm{d}x+Q\mathrm{d}y+R\mathrm{d}z$、$P\mathrm{d}y\wedge\mathrm{d}z+Q\mathrm{d}z\wedge\mathrm{d}x+R\mathrm{d}x\wedge\mathrm{d}y$、$R\mathrm{d}x\wedge\mathrm{d}y\wedge\mathrm{d}z$ 分别称为 $1,2,3$ 次形式。任意四个坐标微分的楔积为零，故 $\mathbb{R}^3$ 中没有更高次形式。

!!! abstract "定义 1.2（楔积的展开）"
    若 $\omega$ 是 $p$ 次形式、$\theta$ 是 $q$ 次形式，则 $\omega\wedge\theta=(-1)^{pq}\theta\wedge\omega$，且楔积双线性。特别地，对 $\omega=f\mathrm{d}x+g\mathrm{d}y+h\mathrm{d}z$ 与 $\theta=P\mathrm{d}x+Q\mathrm{d}y+R\mathrm{d}z$，

    $$\omega\wedge\theta=(gR-hQ)\mathrm{d}y\wedge\mathrm{d}z+(hP-fR)\mathrm{d}z\wedge\mathrm{d}x+(fQ-gP)\mathrm{d}x\wedge\mathrm{d}y.$$

## 2. 外微分与广义 Stokes 公式

外微分把 $p$ 次形式变成 $p+1$ 次形式，系数上执行偏导与反对称化；它与形式积分一起，把三大公式收成一条。以下用 $C^k$ 表示有连续 $k$ 阶偏导的函数或形式。

!!! abstract "定义 2.1（外微分）"
    以下记 $P_x=\partial P/\partial x$、$P_{xy}=\partial^2P/\partial y\partial x$，其余同理。对 $0$ 次形式 $f$ 令

    $$\mathrm{d}f=f_x\mathrm{d}x+f_y\mathrm{d}y+f_z\mathrm{d}z.$$

    对 $1$ 次形式 $\omega=P\mathrm{d}x+Q\mathrm{d}y+R\mathrm{d}z$，令 $\mathrm{d}\omega=\mathrm{d}P\wedge\mathrm{d}x+\mathrm{d}Q\wedge\mathrm{d}y+\mathrm{d}R\wedge\mathrm{d}z$，展开得

    $$\mathrm{d}\omega=(R_y-Q_z)\mathrm{d}y\wedge\mathrm{d}z+(P_z-R_x)\mathrm{d}z\wedge\mathrm{d}x+(Q_x-P_y)\mathrm{d}x\wedge\mathrm{d}y.$$

    对 $2$ 次形式 $\omega=P\mathrm{d}y\wedge\mathrm{d}z+Q\mathrm{d}z\wedge\mathrm{d}x+R\mathrm{d}x\wedge\mathrm{d}y$，类似得

    $$\mathrm{d}\omega=(P_x+Q_y+R_z)\mathrm{d}x\wedge\mathrm{d}y\wedge\mathrm{d}z.$$

!!! abstract "定义 2.2（微分形式在曲面上的积分）"
    设 $p\ge1$，$\Phi:E\subset\mathbb{R}^p\to\mathbb{R}^3$ 是 $C^1$ 映射，$\omega=\sum_Ia_I\mathrm{d}x_I$ 是 $p$ 次形式，其中 $I=(i_1<\cdots<i_p)$、$\mathrm{d}x_I=\mathrm{d}x_{i_1}\wedge\cdots\wedge\mathrm{d}x_{i_p}$，记 $\boldsymbol u=(u_1,\ldots,u_p)$。定义

    $$\int_\Phi\omega=\int_E\sum_Ia_I(\Phi(\boldsymbol u))\frac{\partial(x_{i_1},\ldots,x_{i_p})}{\partial(u_1,\ldots,u_p)}\,\mathrm{d}u_1\cdots\mathrm{d}u_p.$$

    当 $p=2$ 时，$P\mathrm{d}y\wedge\mathrm{d}z+Q\mathrm{d}z\wedge\mathrm{d}x+R\mathrm{d}x\wedge\mathrm{d}y$ 在定向曲面 $\Sigma$ 上的积分等于 $\iint_\Sigma\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S$，其中 $\boldsymbol F=(P,Q,R)$、$\boldsymbol n$ 是与定向相容的单位法向量。

!!! abstract "定理 2.1（$\mathrm{d}^2=0$）"
    若 $\omega$ 是 $C^2$ 的 $p$ 次形式（$p=0,1,2,3$），则 $\mathrm{d}(\mathrm{d}\omega)=0$。

??? note "证明"
    **要证**：对任意 $C^2$ 的 $p$ 次形式 $\omega$，$\mathrm{d}(\mathrm{d}\omega)=0$。

    **已知**：定义 1.1、定义 2.1；$\omega$ 的分量有二阶连续偏导，故混合偏导相等。

    **第一步（$p=0$）**：$\omega=f$。$\mathrm{d}(\mathrm{d}f)$ 中 $\mathrm{d}x\wedge\mathrm{d}y$ 的系数为 $f_{yx}-f_{xy}=0$，另两个系数同理。

    **第二步（$p=1$）**：$\mathrm{d}\omega$ 的三个系数为 $R_y-Q_z$、$P_z-R_x$、$Q_x-P_y$；再外微分时，$\mathrm{d}x\wedge\mathrm{d}y\wedge\mathrm{d}z$ 的系数为 $(R_y-Q_z)_x+(P_z-R_x)_y+(Q_x-P_y)_z$，各二阶混合偏导成对抵消。

    **第三步（$p=2,3$）**：$p=2$ 时 $\mathrm{d}\omega$ 是 $3$ 次形式，再外微分需要四个坐标微分，而任意四个坐标微分的楔积为零；$p=3$ 时 $\mathrm{d}\omega=0$。两种情形都有 $\mathrm{d}(\mathrm{d}\omega)=0$。

    **结论**：对 $C^2$ 的 $p$ 次形式，$\mathrm{d}(\mathrm{d}\omega)=0$。 $\square$

!!! abstract "定理 2.2（广义 Stokes 公式）"
    设 $\Omega$ 是平面或 $\mathbb{R}^3$ 中的分片光滑 $k$ 维带边区域（$k=1,2,3$），$\omega$ 是 $\Omega$ 上 $C^1$ 的 $(k-1)$ 次形式，$\partial\Omega$ 取由 $\Omega$ 诱导的定向，则

    $$\int_{\partial\Omega}\omega=\int_\Omega\mathrm{d}\omega.$$

    定向约定：$k=2$ 的平面区域沿边界正向（区域在左侧），$k=2$ 的空间曲面边界方向与法向量成右手系，$k=3$ 的闭曲面取外侧；并约定 $k=1$ 时左端为定向端点值之差。$k=1,2,3$ 分别给出 Newton–Leibniz 公式、Green 与 Stokes 公式、Gauss 公式。

??? note "证明"
    **要证**：$\int_{\partial\Omega}\omega=\int_\Omega\mathrm{d}\omega$。

    **已知**：定义 2.1、定义 2.2；$\Omega$ 是分片光滑的 $k$ 维带边区域，$\omega$ 为 $C^1$ 的 $(k-1)$ 次形式；Newton–Leibniz 公式与链式法则。

    **第一步（单位方块）**：$k=1$ 时公式就是 Newton–Leibniz 公式；以下设 $k\ge2$。任意 $(k-1)$ 次形式是形如 $f\mathrm{d}x_2\wedge\cdots\wedge\mathrm{d}x_k$ 的项之和（坐标重编号）。记 $x'=(x_2,\ldots,x_k)$。对单项式，$\mathrm{d}\omega=f_{x_1}\mathrm{d}x_1\wedge\cdots\wedge\mathrm{d}x_k$，由 Newton–Leibniz 公式

    $$\int_Q\mathrm{d}\omega=\int_{[0,1]^{k-1}}\big[f(1,x')-f(0,x')\big]\mathrm{d}x',\qquad Q=[0,1]^k.$$

    **第二步（边界项）**：$\partial Q$ 上只有 $x_1=1$ 与 $x_1=0$ 两个面有贡献且定向相反，其余面因某个 $\mathrm{d}x_j=0$（$j\ge2$）拉回为零，故 $\int_{\partial Q}\omega$ 也等于第一步的右端。

    **第三步（剖分与拉回）**：一般 $\Omega$ 可剖分为有限个单位方块，相邻方块公共面上的积分方向相反而抵消，只剩 $\partial\Omega$；参数化 $\Phi$ 时，记 $\Phi^*\omega$ 为沿 $\Phi$ 拉回参数域的形式，由链式法则 $\Phi^*\mathrm{d}\omega=\mathrm{d}(\Phi^*\omega)$，故结论对曲面区域同样成立。

    **结论**：逐项相加得 $\int_{\partial\Omega}\omega=\int_\Omega\mathrm{d}\omega$。 $\square$

## 3. 梯度、散度、旋度

每点配一个数或一个向量，就得到数量场或向量场。梯度、散度、旋度是同一套偏导记号在三个阶数上的表现，下面用分量形式给出，并把它们与定理 2.2 的积分形式对应起来。

!!! abstract "定义 3.1（数量场与向量场）"
    设 $D\subset\mathbb{R}^3$ 为区域。映射 $f:D\to\mathbb{R}$ 称为 $D$ 上的数量场，映射 $\boldsymbol F:D\to\mathbb{R}^3$ 称为 $D$ 上的向量场。以下默认它们有所需阶数的连续偏导。

!!! abstract "定义 3.2（梯度）"
    数量场 $f$ 的梯度为

    $$\operatorname{grad}f=\nabla f=(f_x,f_y,f_z).$$

    它指向 $f$ 增长最快的方向，并垂直于等值面 $f=c$。

!!! abstract "定义 3.3（通量与散度）"
    设 $\Sigma$ 是定向曲面、$\boldsymbol n$ 为单位法向量，$\iint_\Sigma\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S$ 称为 $\boldsymbol F$ 通过 $\Sigma$ 的通量。记 $S$ 为包围点 $M$ 的闭曲面（取外侧）、$V$ 为其所围区域，定义

    $$\operatorname{div}\boldsymbol F(M)=\lim_{V\to M}\frac{1}{|V|}\iint_S\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S.$$

    当 $\boldsymbol F=(P,Q,R)$ 有连续偏导时，由定理 2.2 的 $k=3$ 情形（Gauss 公式）与积分中值定理得

    $$\operatorname{div}\boldsymbol F=\nabla\cdot\boldsymbol F=P_x+Q_y+R_z.$$

    $\operatorname{div}\boldsymbol F=0$ 的场称为无源场。

!!! abstract "定义 3.4（环量与旋度）"
    设 $\Gamma$ 为有向闭曲线、$\boldsymbol t$ 为单位切向量，$\oint_\Gamma\boldsymbol F\cdot\boldsymbol t\,\mathrm{d}s$ 称为环量。过点 $M$ 取以 $\boldsymbol n$ 为法向、面积为 $A$、边界为 $\Gamma$（方向与 $\boldsymbol n$ 成右手系）的小曲面，则极限

    $$\lim_{\Gamma\to M}\frac{1}{A}\oint_\Gamma\boldsymbol F\cdot\boldsymbol t\,\mathrm{d}s$$

    称为环量面密度；由定理 2.2 的 $k=2$ 情形（Stokes 公式），它等于 $(\nabla\times\boldsymbol F)\cdot\boldsymbol n$，其中

    $$\operatorname{curl}\boldsymbol F=\nabla\times\boldsymbol F=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y).$$

!!! abstract "定理 3.1（基本恒等式）"
    设 $f$ 为 $C^2$ 数量场、$\boldsymbol F$ 为 $C^2$ 向量场，则

    $$\nabla\times(\nabla f)=\boldsymbol 0,\qquad \nabla\cdot(\nabla\times\boldsymbol F)=0.$$

??? note "证明"
    **要证**：$\nabla\times(\nabla f)=\boldsymbol 0$，$\nabla\cdot(\nabla\times\boldsymbol F)=0$。

    **已知**：定义 3.2、3.3、3.4；$f,\boldsymbol F$ 的各二阶偏导连续。

    **第一步（梯度的旋度）**：按定义 3.4

    $$\nabla\times(\nabla f)=(f_{zy}-f_{yz},\ f_{xz}-f_{zx},\ f_{yx}-f_{xy})=\boldsymbol 0.$$

    **第二步（旋度的散度）**：记 $\nabla\times\boldsymbol F=(A,B,C)$，则

    $$\nabla\cdot(\nabla\times\boldsymbol F)=A_x+B_y+C_z=(R_{yx}-Q_{zx})+(P_{zy}-R_{xy})+(Q_{xz}-P_{yz})=0.$$

    **结论**：由二阶混合偏导相等，两式成立。 $\square$

## 4. 有势场与势函数

若 $\boldsymbol F=\nabla\varphi$，则 $\boldsymbol F\cdot\mathrm{d}\boldsymbol r=\mathrm{d}\varphi$，沿曲线的积分只依赖端点。反过来，一个场何时能写成梯度？局部看旋度，整体看区域的连通方式。

!!! abstract "定义 4.1（有势场与势函数）"
    若区域 $D$ 上存在数量场 $\varphi$ 使 $\boldsymbol F=\nabla\varphi$，则称 $\boldsymbol F$ 为有势场，$\varphi$ 为势函数；$-\varphi$ 称为势能。

!!! abstract "定义 4.2（保守场与无旋场）"
    记 $\mathrm{d}\boldsymbol r=(\mathrm{d}x,\mathrm{d}y,\mathrm{d}z)$。若对 $D$ 内每条逐段光滑闭曲线 $\Gamma$ 都有 $\oint_\Gamma\boldsymbol F\cdot\mathrm{d}\boldsymbol r=0$，则称 $\boldsymbol F$ 为保守场；若 $\nabla\times\boldsymbol F=\boldsymbol 0$ 在 $D$ 上处处成立，则称 $\boldsymbol F$ 为无旋场。曲线积分与路径无关等价于保守：两条路径拼成闭曲线即可。

!!! abstract "定义 4.3（曲面单连通）"
    若对 $D$ 内每条逐段光滑闭曲线 $\Gamma$，都能在 $D$ 内找到以 $\Gamma$ 为边界的逐片光滑曲面，则称 $D$ 为曲面单连通区域。平面单连通区域与可缩为一点的三维区域满足它；三维实心环不满足。

!!! abstract "定理 4.1（有势、保守、无旋的等价）"
    设 $D\subset\mathbb{R}^3$ 曲面单连通，$\boldsymbol F=(P,Q,R)\in C^1(D)$，则以下三条等价：
    (1) $\boldsymbol F=\nabla\varphi$（此时 $\varphi\in C^2(D)$）；
    (2) $\nabla\times\boldsymbol F=\boldsymbol 0$；
    (3) 对 $D$ 内每条逐段光滑闭曲线 $\Gamma$，$\oint_\Gamma\boldsymbol F\cdot\mathrm{d}\boldsymbol r=0$。

??? note "证明"
    **要证**：在曲面单连通区域上，(1)$\Rightarrow$(2)$\Rightarrow$(3)$\Rightarrow$(1)。

    **已知**：$D$ 曲面单连通；$\boldsymbol F\in C^1(D)$；定理 2.2 的 $k=2$ 情形即 Stokes 公式。

    **第一步**：若 $\boldsymbol F=\nabla\varphi$，则 $R_y=\varphi_{zy}=\varphi_{yz}=Q_z$，同理 $P_z=R_x$、$Q_x=P_y$，故 $\nabla\times\boldsymbol F=\boldsymbol 0$。

    **第二步**：若 $\nabla\times\boldsymbol F=\boldsymbol 0$，任取逐段光滑闭曲线 $\Gamma$，由曲面单连通性取以 $\Gamma$ 为边界的曲面 $\Sigma\subset D$。由 Stokes 公式 $\oint_\Gamma\boldsymbol F\cdot\mathrm{d}\boldsymbol r=\iint_\Sigma(\nabla\times\boldsymbol F)\cdot\boldsymbol n\,\mathrm{d}S=0$。

    **第三步**：若 (3) 成立，固定 $A\in D$，定义 $\varphi(X)=\int_A^X\boldsymbol F\cdot\mathrm{d}\boldsymbol r$；闭曲线积分为零使路径无关。沿 $x$ 方向走小段 $h$：

    $$\varphi(x+h,y,z)-\varphi(x,y,z)=\int_x^{x+h}P(t,y,z)\,\mathrm{d}t=hP(x^*,y,z),$$

    其中 $x^*$ 介于 $x$ 与 $x+h$ 之间。令 $h\to0$ 得 $\varphi_x=P$；同理 $\varphi_y=Q$、$\varphi_z=R$，故 $\boldsymbol F=\nabla\varphi$。

    **结论**：在曲面单连通区域上三条件等价；单连通性用于第二步构造曲面。 $\square$

势函数在连通区域上只差一个常数。

## 5. 旋度场、向量势与 Poincaré 引理

无源场是不是某个场的旋度？在 $\mathbb{R}^3$ 上答案是肯定的，但在去掉原点的 $\mathbb{R}^3$ 上不一定；这取决于区域能否缩成一点。

!!! abstract "定义 5.1（旋度场与向量势）"
    若区域 $D$ 上存在向量场 $\boldsymbol G$ 使 $\boldsymbol F=\nabla\times\boldsymbol G$，则称 $\boldsymbol F$ 为旋度场，$\boldsymbol G$ 为 $\boldsymbol F$ 的一个向量势。

!!! abstract "定理 5.1（星形区域上的旋度场判定）"
    设 $D\subset\mathbb{R}^3$ 关于 $P_0$ 星形（$P_0\in D$；任取 $P\in D$，线段 $\overline{PP_0}\subset D$），$\boldsymbol F\in C^1(D)$。则 $\boldsymbol F$ 是旋度场当且仅当 $\operatorname{div}\boldsymbol F=0$。

??? note "证明"
    **要证**：星形区域上 $\operatorname{div}\boldsymbol F=0$ 时存在 $\boldsymbol G$ 使 $\boldsymbol F=\nabla\times\boldsymbol G$；反之由定理 3.1 得 $\operatorname{div}\boldsymbol F=0$。

    **已知**：$D$ 关于 $P_0$ 星形；$\boldsymbol F\in C^1(D)$；定义 3.3、定义 3.4、定义 5.1、定理 3.1。

    **第一步（逆方向）**：若 $\boldsymbol F=\nabla\times\boldsymbol G$，由定理 3.1 的 $\nabla\cdot(\nabla\times\boldsymbol G)=0$ 得 $\operatorname{div}\boldsymbol F=0$。

    **第二步（构造）**：平移使 $P_0=0$，记 $\boldsymbol F=(F_1,F_2,F_3)$，令 $\boldsymbol G(X)=\int_0^1t\,\boldsymbol F(tX)\times X\,\mathrm{d}t$。按定义 3.4 与 $\operatorname{div}\boldsymbol F=0$ 逐分量展开（$l=1,2,3$），得

    $$(\nabla\times\boldsymbol G)_l=2\int_0^1tF_l(tX)\,\mathrm{d}t+\int_0^1t^2(X\cdot\nabla F_l)(tX)\,\mathrm{d}t=F_l(X),$$

    最后一个等号是 $\int_0^1\frac{\mathrm{d}}{\mathrm{d}t}\big(t^2F_l(tX)\big)\mathrm{d}t=F_l(X)$。故 $\nabla\times\boldsymbol G=\boldsymbol F$。

    **结论**：星形区域上无源场与旋度场等价。 $\square$

!!! abstract "定理 5.2（Poincaré 引理）"
    设 $D\subset\mathbb{R}^3$ 关于 $P_0$ 星形（$P_0\in D$），$\omega$ 是 $D$ 上 $C^1$ 的闭 $1$ 次或 $2$ 次形式（即 $\mathrm{d}\omega=0$）。则 $\omega$ 恰当：若 $\omega$ 是 $1$ 次形式，存在函数 $\varphi$ 使 $\omega=\mathrm{d}\varphi$；若 $\omega$ 是 $2$ 次形式，存在 $1$ 次形式 $\eta$ 使 $\omega=\mathrm{d}\eta$。

??? note "证明"
    **要证**：星形区域上闭的 $1$ 次、$2$ 次形式分别恰当。

    **已知**：定义 1.1、定义 2.1、定义 4.3、定理 4.1、定理 5.1；星形区域沿线段缩到 $P_0$，故曲面单连通。

    **第一步（$1$ 次形式）**：写 $\omega=P\mathrm{d}x+Q\mathrm{d}y+R\mathrm{d}z$。由定义 2.1，$\mathrm{d}\omega=0$ 等价于 $(R_y-Q_z,P_z-R_x,Q_x-P_y)=\boldsymbol 0$，即 $\nabla\times\boldsymbol F=\boldsymbol 0$（$\boldsymbol F=(P,Q,R)$）。由定理 4.1，$\boldsymbol F=\nabla\varphi$，故 $\omega=\mathrm{d}\varphi$。

    **第二步（$2$ 次形式）**：写 $\omega=P\mathrm{d}y\wedge\mathrm{d}z+Q\mathrm{d}z\wedge\mathrm{d}x+R\mathrm{d}x\wedge\mathrm{d}y$，记 $\boldsymbol F=(P,Q,R)$。$\mathrm{d}\omega=0$ 等价于 $P_x+Q_y+R_z=0$，即 $\operatorname{div}\boldsymbol F=0$。由定理 5.1，$\boldsymbol F=\nabla\times\boldsymbol G$，记 $\boldsymbol G=(G_1,G_2,G_3)$；取 $\eta=G_1\mathrm{d}x+G_2\mathrm{d}y+G_3\mathrm{d}z$，则 $\mathrm{d}\eta=(\partial_yG_3-\partial_zG_2)\mathrm{d}y\wedge\mathrm{d}z+(\partial_zG_1-\partial_xG_3)\mathrm{d}z\wedge\mathrm{d}x+(\partial_xG_2-\partial_yG_1)\mathrm{d}x\wedge\mathrm{d}y=\omega$。

    **结论**：两类闭形式在星形区域上都恰当。 $\square$

闭 $1$ 次形式对应无旋场，恰当 $1$ 次形式对应有势场；闭 $2$ 次形式对应无源场，恰当 $2$ 次形式对应旋度场。向量势也不唯一：若 $\boldsymbol G$ 是 $\boldsymbol F$ 的向量势、$\psi\in C^2(D)$，则 $\boldsymbol G+\nabla\psi$ 也是，因为 $\nabla\times(\nabla\psi)=\boldsymbol 0$（定理 3.1）。

## 6. 应用：Maxwell 方程组与等周问题

微分形式在物理中把场方程写成不依赖坐标的形式；在几何中则把面积写成边界上 $1$ 次形式的积分。

!!! abstract "定义 6.1（电磁场的微分形式）"
    设 $\boldsymbol E=(E_x,E_y,E_z)$、$\boldsymbol B=(B_x,B_y,B_z)$，在 $\mathbb{R}^3$ 中令

    $$\alpha=E_x\mathrm{d}x+E_y\mathrm{d}y+E_z\mathrm{d}z,\qquad \beta=B_x\mathrm{d}y\wedge\mathrm{d}z+B_y\mathrm{d}z\wedge\mathrm{d}x+B_z\mathrm{d}x\wedge\mathrm{d}y.$$

    则 Faraday 定律与 $\nabla\cdot\boldsymbol B=0$ 写成 $\mathrm{d}\alpha=-\frac{\partial\beta}{\partial t}$、$\mathrm{d}\beta=0$。在四维时空中把两者合成 $2$ 次形式 $F$，齐次 Maxwell 方程组就是 $\mathrm{d}F=0$；把定理 5.2 的 Poincaré 引理推广到四维，星形时空区域上存在 $1$ 次形式 $A$（电磁势）使 $F=\mathrm{d}A$。

对平面区域 $D$，取 $\omega=x\mathrm{d}y-y\mathrm{d}x$，则 $\mathrm{d}\omega=2\mathrm{d}x\wedge\mathrm{d}y$，由定理 2.2 得面积 $A(D)=\frac12\int_{\partial D}(x\mathrm{d}y-y\mathrm{d}x)$（边界取正向）。记 $L$ 为周长；$L$ 固定时 $4\pi A\le L^2$，等号仅当 $\partial D$ 为圆。证明需 Wirtinger 不等式，本页不展开。

## 例题

!!! example "例 7.1（由无旋场求势函数）"
    设 $\boldsymbol F=(x^2-2yz,\ y^2-2xz,\ z^2-2xy)$。验证它有势，并求一个势函数。

??? note "解答"
    记 $\boldsymbol F=(P,Q,R)$。直接算得 $R_y=-2x=Q_z$、$P_z=-2y=R_x$、$Q_x=-2z=P_y$，故 $\nabla\times\boldsymbol F=\boldsymbol 0$；$\mathbb{R}^3$ 曲面单连通，由定理 4.1 它是有势场。

    固定原点，取折线 $O\to(0,0,z)\to(0,y,z)\to(x,y,z)$。由路径无关，

    $$\varphi(x,y,z)=\int_0^z t^2\,\mathrm{d}t+\int_0^y t^2\,\mathrm{d}t+\int_0^x(t^2-2yz)\,\mathrm{d}t=\frac{x^3+y^3+z^3}{3}-2xyz.$$

    用直线段 $\xi=xt,\eta=yt,\zeta=zt$ 复算会得到同一个式子。

!!! example "例 7.2（无源但无向量势）"
    在 $D=\mathbb{R}^3\setminus\{0\}$ 上取 $\boldsymbol F=\boldsymbol p/r^3$，其中 $\boldsymbol p=(x,y,z)$、$r=\|\boldsymbol p\|$。验证 $\operatorname{div}\boldsymbol F=0$，并证明 $D$ 上不存在以 $\boldsymbol F$ 为旋度的 $\boldsymbol G$。

??? note "解答"
    由 $\nabla\cdot\boldsymbol p=3$ 与 $\nabla r=\boldsymbol p/r$，

    $$\operatorname{div}\frac{\boldsymbol p}{r^3}=\frac{3}{r^3}-\frac{3}{r^5}\boldsymbol p\cdot\boldsymbol p=0.$$

    若 $\boldsymbol F=\nabla\times\boldsymbol G$，取半径为 $r$ 的球面 $\Sigma$ 并分成上下两个半球 $\Sigma_1,\Sigma_2$。它们沿赤道圈的定向相反，由 Stokes 公式，两个半球的通量都等于赤道圈上 $\oint\boldsymbol G\cdot\mathrm{d}\boldsymbol r$ 或其相反数，故整球通量为零。

    但 $\boldsymbol F\cdot\boldsymbol n=(\boldsymbol p/r^3)\cdot(\boldsymbol p/r)=1/r^2$，球面面积为 $4\pi r^2$，于是 $\iint_\Sigma\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S=4\pi\ne0$，矛盾。故这样的 $\boldsymbol G$ 不存在；$D$ 中任意逐段光滑闭曲线都能在 $D$ 内张成曲面，故 $D$ 曲面单连通，但它不是星形区域。这说明对 $p=2$，Poincaré 引理中的星形条件不能放宽为曲面单连通。

## 习题

1. 计算 $(x\mathrm{d}x+y\mathrm{d}y)\wedge(z\mathrm{d}z-z\mathrm{d}x)$，并求 $\omega=xy\,\mathrm{d}x+x^2\,\mathrm{d}y$ 的 $\mathrm{d}\omega$。
2. 验证 $\boldsymbol F=(xy+1,\ z,\ -yz)$ 是 $\mathbb{R}^3$ 上的旋度场，并求它的一个向量势。

??? note "习题答案"
    **1.** 第一式为 $xz\,\mathrm{d}x\wedge\mathrm{d}z+yz\,\mathrm{d}x\wedge\mathrm{d}y+yz\,\mathrm{d}y\wedge\mathrm{d}z$。第二式由 $\mathrm{d}(xy)\wedge\mathrm{d}x+\mathrm{d}(x^2)\wedge\mathrm{d}y=-x\,\mathrm{d}x\wedge\mathrm{d}y+2x\,\mathrm{d}x\wedge\mathrm{d}y=x\,\mathrm{d}x\wedge\mathrm{d}y$。

    **2.** $\operatorname{div}\boldsymbol F=y+0-y=0$，$\mathbb{R}^3$ 是星形区域，由定理 5.1 它是旋度场。取 $\boldsymbol G=\left(\frac{z^2}{2},-z(xy+1),0\right)$，直接算出 $\nabla\times\boldsymbol G=(xy+1,z,-yz)=\boldsymbol F$。

## 相关页面

- [空间解析几何与向量代数](space-analytic-geometry.md)：向量代数与曲线、曲面的定向
- [解析函数](../math-physics/analytic.md)：调和函数与复解析函数的联系
- [Riemann 积分与重积分](../analysis/riemann-integral.md)：三大公式与重积分换元的严格积分版本，可与本页的外微分与广义 Stokes 公式对读
- [微积分](index.md)：本区目录与全部页面的阅读顺序

# 稳定性与相平面

连续依赖只保证有限时间区间内轨线不跑远；时间趋于无穷时，需要区分「起初靠得近」「一直靠得近」「最终靠拢」。本页先给出 Lyapunov 稳定的定义与量词顺序，再用线性化与 Lyapunov 第二方法建立判别路线，最后在平面上用迹—行列式分类初等奇点并讨论极限环。判别以平衡点的局部邻域为主；线性化在特征值实部为零时失效。

!!! tip "前置与后续"
    前置：[线性方程组](ode-systems.md) 的矩阵指数与迹—行列式判据、[解的存在唯一性](ode-existence.md) 的初值连续依赖，以及[一阶方程](ode-first-order.md) 的一维相图。后续：周期解见[边值问题与 Sturm–Liouville](ode-boundary-value.md)，跨模块的能量方法见[分离变量法](../math-physics/separation.md)；本区目录是[常微分方程](index.md)。

## 1. 相空间、轨线与平衡点

记 $x=(x_1,\dots,x_n)$、$\dot x=\mathrm{d}x/\mathrm{d}t$。自治系统（autonomous system）$\dot x=f(x)$ 的右端不显含 $t$，解在时间平移下仍是解；把积分曲线沿 $t$ 轴投影到状态空间，就得到不随时间变化的轨线。本节给出这些对象的定义，并说明不同轨线为什么不会相交；一维的退化情形见[一阶方程](ode-first-order.md)。

!!! abstract "定义 1.1（相空间、轨线与平衡点）"
    设 $f:D\to\mathbb{R}^n$ 在区域 $D\subset\mathbb{R}^n$ 上连续且使初值问题的解唯一。称 $D$ 为**相空间**（phase space），$x\in D$ 为**相点**（phase point）。设 $x=\varphi(t;x_0)$ 是满足 $\varphi(0;x_0)=x_0$ 的解，存在区间为 $J$，则称

    $$\gamma(x_0)=\{x\in D\mid x=\varphi(t;x_0),\ t\in J\}$$

    为过 $x_0$ 的**轨线**（trajectory）。它是积分曲线（integral curve）$\{(t,\varphi(t;x_0))\}$ 沿 $t$ 轴投影到 $D$ 中的像。若 $f(x_0)=0$，则 $x\equiv x_0$ 是解，称 $x_0$ 为**平衡点**（equilibrium point）；此时也称 $x_0$ 为向量场 $f$ 的**奇点**（singularity）。

!!! abstract "引理 1.1（轨线互不相交）"
    若两条轨线 $\gamma(x_0)$ 与 $\gamma(y_0)$ 有公共点，则 $\gamma(x_0)=\gamma(y_0)$。

??? note "证明"
    **要证**：两条轨线一旦有公共点就完全重合。

    **已知**：解的存在唯一性；若 $\varphi(t)$ 是解，则 $\varphi(t+c)$ 也是解。

    **第一步（把交点对齐到同一时刻）**：设 $\varphi(T;x_0)=\varphi(\alpha;y_0)=z$。令 $\psi(t)=\varphi(t+\alpha-T;y_0)$，则 $\psi$ 是解且 $\psi(T)=z$。

    **第二步（用唯一性）**：$\varphi(t;x_0)$ 与 $\psi(t)$ 都是满足 $x(T)=z$ 的解，故 $\varphi(t;x_0)\equiv\varphi(t+\alpha-T;y_0)$，两条轨线作为集合相同。$\square$

若轨线是闭曲线，则称其为**闭轨线**（closed orbit），它对应周期解；平衡点的轨线是单点集，其余轨线需要局部或整体判据判断走向。

## 2. Lyapunov 稳定性

连续依赖只保证有限时间内的靠近，稳定性要求对一切 $t\ge t_0$ 都受控。

!!! abstract "定义 2.1（Lyapunov 稳定与渐近稳定）"
    设 $x=\varphi(t)$ 是 $\dot x=f(t,x)$ 在 $[t_0,+\infty)$ 上的解，$x(t;t_0,x_0)$ 表示满足 $x(t_0)=x_0$ 的解（$t_0=0$ 时简记 $x(t;x_0)$）。若对任意 $\varepsilon>0$，存在 $\delta=\delta(\varepsilon,t_0)>0$，使得只要 $|x_0-\varphi(t_0)|<\delta$ 就有

    $$|x(t;t_0,x_0)-\varphi(t)|<\varepsilon,\qquad t\ge t_0,$$

    则称 $\varphi$ 是 **Lyapunov 稳定**（Lyapunov stable）的。若 $\varphi$ 稳定且存在 $\delta_0>0$，使 $|x_0-\varphi(t_0)|<\delta_0$ 时还有

    $$\lim_{t\to+\infty}\bigl|x(t;t_0,x_0)-\varphi(t)\bigr|=0,$$

    则称为**渐近稳定**（asymptotically stable）的；不满足稳定性条件的解称为**不稳定**（unstable）。当 $\varphi\equiv x_0$ 是平衡点时，也说平衡点具有相应的稳定性。

量词顺序不能交换：稳定性是 $\forall\varepsilon>0\ \exists\delta=\delta(\varepsilon,t_0)>0\ \forall x_0$（$|x_0-\varphi(t_0)|<\delta$）$\ \forall t\ge t_0$，$\delta$ 只能依赖 $\varepsilon$ 与 $t_0$，不能依赖 $t$。

注意：**吸引（attraction）不蕴含稳定**。在单位圆周 $S^1$ 上考虑 $\dot\theta=1+\cos\theta$，其解记为 $\theta(t;\theta_0)$；$\theta\equiv\pi$ 是平衡解，其余点的 $\theta$ 单调增加并最终绕回 $\pi$，故 $\theta(t;\theta_0)\to\pi$（$t\to+\infty$）；但从 $\theta_0=\pi+\varepsilon$ 出发的解要先绕圆周一周才靠近，途中离开任意小的邻域，所以只是吸引而不稳定。稳定与渐近稳定都要求先稳定。

!!! abstract "定理（常系数线性系统的稳定性判据）"
    设 $A$ 为 $n\times n$ 常矩阵，考虑 $\dot x=Ax$。则零解渐近稳定，当且仅当 $A$ 的全部特征值（eigenvalue）实部为负；零解稳定，当且仅当全部特征值实部非正，且实部为零的特征值对应的 Jordan 块（Jordan block）全为一阶；若存在实部为正的特征值，或实部为零的特征值对应非一阶 Jordan 块，则零解不稳定。

实部为零且 Jordan 块为一阶时，解是振荡型有界函数；一旦出现 $p\times p$（$p\ge2$）的 Jordan 块，解中就有 $t^{p-1}$ 因子，必然趋于无穷。Jordan 标准形（Jordan canonical form）见[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)。

## 3. 按线性近似判断稳定性

把非线性系统在平衡点附近写成 $\dot x=Ax+N(t,x)$，其中 $A$ 为线性主部，$N$ 为高阶小量。线性主部的特征值不落在虚轴上时，高阶小量无法改变稳定性；落在虚轴上时，线性化失去判别力。

对 $C^1$ 的 $f$，$A=Df(0)$ 是 Jacobi 矩阵（Jacobian matrix），$N(x)=f(x)-Ax=o(|x|)$；定理中允许 $N$ 再依赖 $t$，以覆盖时变扰动。

!!! abstract "定理 3.1（线性化判据：渐近稳定）"
    设 $\dot x=Ax+N(t,x)$，其中 $A$ 为 $n\times n$ 常矩阵，$N$ 连续且 $|N(t,x)|/|x|\to0$（$x\to0$）对 $t$ 一致。若 $A$ 的全部特征值实部为负，则对任意 $t_0$，零解是渐近稳定的。

??? note "证明"
    **要证**：存在 $\delta>0$，使 $|x_0|<\delta$ 时 $|x(t;0,x_0)|\to0$（$t\to+\infty$）。

    **已知**：存在 $A_0\ge1$、$\sigma>0$ 使 $|\mathrm{e}^{tA}|\le A_0\mathrm{e}^{-\sigma t}$（$t\ge0$）；对任意 $\epsilon>0$ 存在 $\eta>0$，使 $|x|<\eta$ 时 $|N(t,x)|\le\epsilon|x|$。

    **第一步（常数变易）**：由时间平移不妨取 $t_0=0$，解满足

    $$x(t)=\mathrm{e}^{tA}x_0+\int_0^t\mathrm{e}^{(t-s)A}N\bigl(s,x(s)\bigr)\,\mathrm{d}s,$$

    于是

    $$|x(t)|\le A_0|x_0|\mathrm{e}^{-\sigma t}+A_0\epsilon\int_0^t\mathrm{e}^{-\sigma(t-s)}|x(s)|\,\mathrm{d}s.$$

    **第二步（Gronwall 估计）**：令 $W(t)=\int_0^t\mathrm{e}^{\sigma s}|x(s)|\,\mathrm{d}s$，上式乘 $\mathrm{e}^{\sigma t}$ 得 $W'(t)\le A_0|x_0|+A_0\epsilon W(t)$，故 $W(t)\le\frac{|x_0|}{\epsilon}\bigl(\mathrm{e}^{A_0\epsilon t}-1\bigr)$。代回得

    $$|x(t)|\le A_0|x_0|\mathrm{e}^{-(\sigma-A_0\epsilon)t}.$$

    **第三步（选参数）**：取 $\epsilon<\sigma/A_0$。由局部存在性，解在首次离开 $|x|<\eta$ 之前有定义；取 $|x_0|<\delta$ 使 $A_0\delta<\eta$，则估计给出 $|x(t)|<\eta$，矛盾，故解不会离开该球，估计对一切 $t\ge0$ 成立。

    **结论**：零解渐近稳定。$\square$

!!! abstract "定理（线性化判据：不稳定）"
    设 $N$ 连续且 $|N(t,x)|/|x|\to0$（$x\to0$）对 $t$ 一致。若常矩阵 $A$ 至少有一个实部为正的特征值，则零解不稳定：存在任意接近原点的初值，其轨线在有限时间离开任意给定的邻域。

当 $A$ 有实部为零的特征值时，高阶项可以决定一切。$\dot x=y$、$\dot y=-x$ 的零解是中心（稳定但不渐近稳定），而 $\dot x=y+x(x^2+y^2)$、$\dot y=-x+y(x^2+y^2)$ 的零解是向外盘旋的焦点（不稳定）：两者线性化完全相同。于是实部为零时不能只靠线性化判别。

## 4. Lyapunov 第二方法

线性化在实部为零时失效，因此需要不依赖线性化的判别工具。Lyapunov 第二方法寻找一个在平衡点取严格极小、沿轨线不增的「能量」函数：能量不增把轨线限制在等值面围成的区域内，能量严格下降则轨线最终落向平衡点。

!!! abstract "定义 4.1（正定函数）"
    设 $f=(f_1,\dots,f_n)$，$V:U\to\mathbb{R}$ 在原点邻域 $U$ 上连续可微。若 $V(0)=0$ 且当 $x\ne0$ 时 $V(x)>0$，则称 $V$ 是**正定函数**（positive definite function）。记 $V$ 沿 $\dot x=f(x)$ 的导数为

    $$\dot V(x)=\nabla V(x)\cdot f(x)=\sum_{i=1}^n\frac{\partial V}{\partial x_i}(x)f_i(x).$$

!!! abstract "定理 4.1（Lyapunov 稳定性定理）"
    设 $f$ 在原点附近连续且 $f(0)=0$，$V$ 在原点附近正定且连续可微。若 $\dot V(x)\le0$（$x\ne0$），则零解是稳定的；若 $\dot V(x)<0$（$x\ne0$），则零解是渐近稳定的。

??? note "证明"
    **要证**：对任意 $\varepsilon>0$ 找到 $\delta>0$，使 $|x_0|<\delta$ 时轨线永不出球 $|x|<\varepsilon$；在严格不等式下轨线还趋于原点。

    **已知**：$V(0)=0$，$V$ 在原点附近连续可微且 $x\ne0$ 时 $V(x)>0$；$\dot V\le0$。

    **第一步（用等值面设门槛）**：取 $\varepsilon>0$ 使球 $|x|\le\varepsilon$ 在定义域内。令 $\eta=\min_{|x|=\varepsilon}V(x)$，由正定性 $\eta>0$。由 $V$ 连续、$V(0)=0$，存在 $\delta\in(0,\varepsilon)$ 使 $|x|<\delta$ 时 $V(x)<\eta$。

    **第二步（轨线出不去）**：设 $|x_0|<\delta$。沿轨线 $V(x(t;x_0))$ 单调不增，故 $V(x(t;x_0))\le V(x_0)<\eta$。若某个时刻 $|x(t;x_0)|=\varepsilon$，则该点 $V\ge\eta$，矛盾。故轨线始终留在球内。

    **第三步（严格不等式给出吸引）**：设 $\dot V(x)<0$（$x\ne0$）。$V(x(t;x_0))$ 单调下降且有下界 $0$，设极限为 $c_0$。若 $c_0>0$，则轨线停留在紧环域 $\{c_0\le V\le V(x_0)\}\setminus\{0\}$ 内，该处 $\dot V\le-a<0$，于是 $V(x(t))\le V(x_0)-at\to-\infty$，与 $V\ge0$ 矛盾。故 $c_0=0$，再由 $V$ 正定知 $x(t)\to0$。

    **结论**：零解稳定；加强条件下渐近稳定。$\square$

定理 4.1 只给充分条件，$V$ 需要自己构造。力学系统的总能量是最常见的选择：能量守恒给出稳定而不渐近稳定，能量耗散给出渐近稳定。

## 5. 平面初等奇点的分类

平面自治系统 $\dot x=X(x,y)$、$\dot y=Y(x,y)$ 的轨线互不相交，奇点附近的相图类型有限。对线性化矩阵非退化的奇点，线性化方程组的类型由迹与行列式决定；线性系统的完整分类已在[线性方程组](ode-systems.md) 中给出。

!!! abstract "定义 5.1（初等奇点）"
    设 $(x_0,y_0)$ 是 $\dot x=X(x,y)$、$\dot y=Y(x,y)$ 的奇点。若 Jacobi 矩阵在该点非退化，即

    $$\det\frac{\partial(X,Y)}{\partial(x,y)}\Big|_{(x_0,y_0)}\ne0,$$

    则称 $(x_0,y_0)$ 是**初等奇点**（elementary singularity）。以 $(0,0)$ 为初等奇点时，记 $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ 为其 Jacobi 矩阵，$T=\operatorname{tr}A$，$D=\det A$。

!!! abstract "定理（初等奇点的类型）"
    对线性化方程组 $\dot x=Ax$（$D\ne0$），按 $T$、$D$ 分类：

    | 条件 | 类型 | 稳定性 |
    | :--- | :--- | :--- |
    | $D<0$ | 鞍点（saddle） | 不稳定 |
    | $D>0,\ T^2>4D$ | 结点（node） | $T<0$ 渐近稳定，$T>0$ 不稳定 |
    | $D>0,\ T^2=4D$ | 单向结点或星形结点 | $T<0$ 渐近稳定，$T>0$ 不稳定 |
    | $D>0,\ 0<T^2<4D$ | 焦点（focus） | $T<0$ 渐近稳定，$T>0$ 不稳定 |
    | $D>0,\ T=0$ | 中心（center） | 稳定但不渐近稳定 |

分类的几何内容是「沿哪个方向靠近或离开」。若轨线沿过奇点的直线 $y=kx$ 趋向奇点，就称该方向为**特殊方向**（special direction）：结点（$T^2>4D$）与鞍点有两个，星形结点有无穷多个，单向结点有一个，焦点与中心没有。求特殊方向只需把 $y=kx$ 代入 $\mathrm{d}y/\mathrm{d}x=Y/X$ 解出 $k$；竖直线 $x=0$ 单独检查。

注意：$D>0,T=0$ 时线性化是中心，但非线性系统在奇点附近可能是中心、焦点或更复杂；这正是第 3 节所说实部为零时线性化失效的平面情形。

## 6. 极限环

平衡点刻画静止，闭轨线刻画周期运动；孤立的闭轨线在实验与数值中最容易观察到。本节定义极限环，并给出平面系统中判断闭轨线存在与不存在的两个工具。

!!! abstract "定义 6.1（极限环）"
    若方程组的一条闭轨线 $\Gamma$ 的某个环形邻域内不再有别的闭轨线，则称 $\Gamma$ 为**极限环**（limit cycle）。若 $\Gamma$ 两侧附近的轨线当 $t\to+\infty$ 时都盘旋趋向 $\Gamma$，称 $\Gamma$ 为**稳定**的；当 $t\to-\infty$ 时都盘旋趋向 $\Gamma$，称**负向稳定**；一侧正向趋近而另一侧负向趋近，称**半稳定**（semi-stable）。

!!! abstract "定理（Poincaré–Bendixson 环域定理）"
    设平面区域 $G$ 由两条简单闭曲线 $L_1$、$L_2$ 围成环域，方程组在闭区域 $\bar G$ 上无奇点，且从 $L_1$、$L_2$ 出发的轨线都不能离开（或都不能进入）$\bar G$。若 $L_1$、$L_2$ 本身都不是闭轨线，则 $\bar G$ 内至少有一条闭轨线，且它不能收缩为一点。

!!! abstract "定理 6.1（Bendixson 判据）"
    设 $P,Q$ 在单连通区域 $D$ 上连续可微，且在 $D$ 内 $\dfrac{\partial P}{\partial x}+\dfrac{\partial Q}{\partial y}$ 恒不为零（从而不变号），则方程组 $\dot x=P(x,y)$、$\dot y=Q(x,y)$ 在 $D$ 内没有闭轨线。

??? note "证明"
    **要证**：$D$ 内不存在闭轨线。

    **已知**：散度 $\partial_xP+\partial_yQ$ 在 $D$ 上连续、不变号且处处非零；$D$ 单连通。

    **第一步（反设闭轨线）**：设 $\Gamma\subset D$ 是闭轨线，它围成的内部区域为 $\Omega$。单连通性保证 $\Omega\subset D$。

    **第二步（Green 公式）**：沿 $\Gamma$ 有 $\mathrm{d}x=P\,\mathrm{d}t$、$\mathrm{d}y=Q\,\mathrm{d}t$，故 $P\,\mathrm{d}y-Q\,\mathrm{d}x=(PQ-QP)\mathrm{d}t=0$，即

    $$0=\oint_{\Gamma}P\,\mathrm{d}y-Q\,\mathrm{d}x=\iint_{\Omega}\Bigl(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}\Bigr)\mathrm{d}x\,\mathrm{d}y.$$

    **第三步（得到矛盾）**：被积函数连续且不变号、处处非零，$\Omega$ 的面积为正，故右端积分严格不为零，与左端为零矛盾。

    **结论**：$D$ 内无闭轨线。$\square$

存在性不能由 Bendixson 判据给出。van der Pol 方程 $\ddot x+\mu(x^2-1)\dot x+x=0$（取 $\mu=1$）等价于 $\dot x=y-(x^3/3-x)$、$\dot y=-x$，其散度 $1-x^2$ 在 $x=\pm1$ 处变号，故 Bendixson 判据在包含这两条直线的区域上失效；取 $V=(x^2+y^2)/2$ 得 $\dot V=x^2(1-x^2/3)\ge0$（$|x|\le\sqrt3$），故小圆周 $L_1$ 上的轨线向外走，再在大 $|x|$ 处用圆弧与线段拼出使轨线向内走的闭曲线 $L_2$，环域内必有闭轨线。

## 例题

!!! example "例 7.1（Hamilton 系统的平衡点）"
    设 $H(x,y)$ 二次连续可微且 $(0,0)$ 是其驻点，记 $H_x=\partial H/\partial x$、$H_y=\partial H/\partial y$，$H_x(0,0)=H_y(0,0)=0$。证明：若 $(0,0)$ 是 $H$ 的严格极值点，则 Hamilton 系统 $\dot x=H_y$、$\dot y=-H_x$ 的奇点 $(0,0)$ 是 Lyapunov 稳定的，但不是渐近稳定的。

??? note "解答"
    **解**：不妨设 $(0,0)$ 为严格极小值点，令 $V=H(x,y)-H(0,0)$，则 $V(0,0)=0$，$(x,y)\ne(0,0)$ 时 $V>0$。沿轨线

    $$\dot V=H_x\dot x+H_y\dot y=H_xH_y-H_yH_x=0,$$

    故 $V$ 沿轨线为常数，由定理 4.1 知 $(0,0)$ 稳定。由于轨线始终停留在等值线 $V=c$ 上，$c=V(x_0,y_0)>0$ 时永远到不了 $V=0$，故不渐近稳定。$\square$

!!! example "例 7.2（鞍点的特殊方向）"
    判断 $\dot x=2x+3y$、$\dot y=2x-3y$ 的奇点类型，并求其特殊方向。

??? note "解答"
    **解**：系数矩阵 $A=\begin{pmatrix}2&3\\2&-3\end{pmatrix}$，$D=2\cdot(-3)-3\cdot2=-12<0$，故 $(0,0)$ 是鞍点，有两个特殊方向。设 $y=kx$，由

    $$k=\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{2x-3y}{2x+3y}=\frac{2-3k}{2+3k}$$

    得 $3k^2+5k-2=0$，即 $k=1/3$ 与 $k=-2$。沿 $y=x/3$ 的轨线在 $t\to+\infty$ 时离开原点、在 $t\to-\infty$ 时趋于原点，沿 $y=-2x$ 的则相反。再取 $(1,0)$ 处的向量场 $(2,2)$ 可定出各区域中轨线的走向。$\square$

## 习题

1. 证明：常系数线性方程组 $\dot x=Ax$ 零解的 Lyapunov 渐近稳定性，等价于对任意 $x_0\in\mathbb{R}^n$ 都有 $x(t;x_0)\to0$（$t\to+\infty$）。
2. 在极坐标下讨论方程组 $\dot r=r(r^2-1)^2$、$\dot\theta=1$ 的闭轨线，并判断其稳定性类型。

??? note "习题答案"
    **1.** （$\Rightarrow$）渐近稳定已保证足够小的 $x_0$ 满足 $x(t;x_0)\to0$；又 $x(t;c x_0)=c\,x(t;x_0)$，放大初值只放大解，故对任意 $x_0$ 也成立。（$\Leftarrow$）若对一切 $x_0$ 都有 $x(t;x_0)\to0$，则每个解有界，于是 $A$ 不可能有实部大于等于零的特征值：若某个特征值 $\lambda$ 满足 $\operatorname{Re}\lambda\ge0$，取对应的实解（实特征值取特征向量，复特征值取实部与虚部），它不会趋于 $0$，矛盾。故全部特征值实部为负，由常系数线性系统的稳定性判据得零解渐近稳定。

    **2.** $\dot r=r(r^2-1)^2$ 在 $r=0$ 与 $r=1$ 处为零，故单位圆周 $r=1$ 是闭轨线。$0<r<1$ 时 $\dot r>0$，$r$ 增大而趋于 $1$；$r>1$ 时 $\dot r>0$，$r$ 增大而远离 $1$。所以从内部出发的轨线当 $t\to+\infty$ 时盘旋趋向 $r=1$，从外部出发的当 $t\to-\infty$ 时盘旋趋向 $r=1$，故 $r=1$ 是半稳定极限环。

## 相关页面

- [线性方程组](ode-systems.md)：矩阵指数给出线性系统的显式解，迹—行列式判据是本页奇点分类的来源。
- [解的存在唯一性](ode-existence.md)：唯一性保证轨线不相交，初值连续依赖与 Gronwall 估计是本页线性化证明的起点。
- [边值问题与 Sturm–Liouville](ode-boundary-value.md)：稳定极限环给出周期解，周期边值问题研究参数取何值时存在周期解。

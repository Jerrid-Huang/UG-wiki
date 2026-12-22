# 边值问题的表述：三类边界条件与唯一性定理

导体附近的静电场不能"由电荷直接算场"：感应电荷的分布本身就是待求量，手里只有"表面等势""总电量固定"这类边界信息。本页把这类问题写成 Poisson 方程与 Laplace 方程的边值问题，说清三类边界条件各自约束了什么，再用唯一性定理把"求解"换成"构造并检验"。

!!! tip "前置与后续"
    - 前置：[静电场](electrostatics.md)（高斯定理、电势、导体的静电平衡与电容）；[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（Laplace 方程与定解条件的分类）
    - 后续：[镜像法与 Green 函数](boundary-value-images-green.md) 按"边界能反射"构造解，[分离变量与电容矩阵](boundary-value-separation-capacitance.md) 按"边界不能反射"展开成级数，两者都靠本页的定理收工

## 1. 静电势为什么成了边值问题

把一个带电导体放进外场，电荷会重新分布直到导体内部场强为零。可我们并不知道分布长什么样，只知道"导体是等势体"和"它总共带多少电"。求解的对象于是从"由已知电荷算场"变成"由边界条件倒推未知电荷"：未知的分布必须与边界条件自洽，这正是偏微分方程定解问题的语言。之所以能这样换手，是因为静电场方程已退化成一条椭圆型方程——区域内的场由源决定，边界上的场由边界数据决定，剩下的只是把两者对接。

!!! abstract "定义 1.1（静电边值问题）"
    在区域 $V$ 内求静电势 $\varphi$，使其满足 Poisson 方程

    $$-\nabla^2\varphi=\frac{\rho}{\varepsilon_0},$$

    并在边界 $S=\partial V$ 上满足指定的边界条件。$V$ 内无自由电荷时退化为 Laplace 方程 $\nabla^2\varphi=0$。$\varphi$ 一旦求出，$\boldsymbol E=-\nabla\varphi$ 与面电荷密度 $\sigma=-\varepsilon_0\partial_n\varphi$ 全部随之确定，其余导出量都按定义从这两个量算出。

## 2. 三类边界条件

边界上能给什么信息，取决于边界的物理身份：导体接地时电压被外部电源钉住，导体绝缘而带固定电量时被钉住的是面电荷，两种情形各管一头。

!!! abstract "定义 2.1（三类边界条件）"
    - **Dirichlet 条件**：给定 $S$ 上电势的值，$\varphi|_S=f$。导体接地（$f=0$）或接恒压源属此类。
    - **Neumann 条件**：给定 $S$ 上法向导数，$\partial_n\varphi|_S=g$。由 $E_n=\sigma/\varepsilon_0$ 与 $E_n=-\partial_n\varphi$，这等价于给定面电荷密度 $\sigma=-\varepsilon_0g$，其中 $\boldsymbol n$ 取 $V$ 的外法向。
    - **混合条件**：部分边界给 $\varphi$、其余给 $\partial_n\varphi$；或同一段边界上给 $\alpha\varphi+\beta\partial_n\varphi=h$。

孤立导体只知道总电量 $Q_T$，不知道分布，约束只能写成"$\varphi$ 在导体上取同一常数（数值待定）且 $\oint_S\sigma\,dS=Q_T$"。这看似缺一个条件，其实不缺：常数由总电量定，分布由方程定，定理 4.1 与定理 4.2 说明边界信息正好够用。

## 3. Neumann 数据不能随便给

Neumann 数据看上去最自由——每个面元的面电荷都可以单独指定。但法向导数沿整张闭曲面加起来并不是独立量：散度定理把它与体内总电荷锁在一起，所以纯 Neumann 问题的边界数据必须与体内源匹配，否则问题无解。

!!! abstract "定理 3.1（Neumann 数据的相容性条件）"
    设 $V$ 有界、$S$ 分段光滑，$V$ 内总自由电荷为 $Q$。若 $\varphi$ 在 $V$ 内满足 $\nabla^2\varphi=-\rho/\varepsilon_0$，则必有

    $$\oint_S\frac{\partial\varphi}{\partial n}\,dS=-\frac{Q}{\varepsilon_0}.$$

    因此纯 Neumann 问题只有当边界数据满足此式时才有解；数据与体内电荷不匹配时无解。

??? note "证明"
    **要证**：由 $\nabla^2\varphi=-\rho/\varepsilon_0$ 推出 $\oint_S\partial_n\varphi\,dS=-Q/\varepsilon_0$。

    **已知**：(1) Poisson 方程（定义 1.1）；(2) 散度定理 $\int_V\nabla\cdot\boldsymbol A\,dV=\oint_S\boldsymbol A\cdot\boldsymbol n\,dS$；(3) $Q=\int_V\rho\,dV$。

    **第一步**（把体内信息搬到边界）：取 $\boldsymbol A=\nabla\varphi$，则 $\nabla\cdot\boldsymbol A=\nabla^2\varphi$，散度定理给出 $\int_V\nabla^2\varphi\,dV=\oint_S\partial_n\varphi\,dS$。之所以要这样搬，是因为右端才是给定或可测的边界量，左端无法直接读出。

    **第二步**（代入方程）：由 (1) 得 $\int_V\nabla^2\varphi\,dV=-\frac{1}{\varepsilon_0}\int_V\rho\,dV=-\frac{Q}{\varepsilon_0}$，与第一步的右端相等。

    **结论**：$\oint_S\partial_n\varphi\,dS=-Q/\varepsilon_0$；边界数据违背此式时问题无解。$\square$

## 4. 唯一性定理：猜法的许可证

大多数几何的边值问题积不出来，只能靠"猜一个满足条件的表达式"。唯一性定理就是猜法的许可证：解至多一个，那么任何在 $V$ 内满足方程、在 $S$ 上满足条件的表达式已经是真解，不必再担心还有别的解藏在别处。这条定理也预告了后面所有方法的共同骨架——体内由源决定，边界由边界数据决定。

!!! abstract "定理 4.1（Dirichlet 唯一性定理）"
    设 $V$ 有界、$S$ 分段光滑。若 $\varphi_1,\varphi_2$ 在 $V$ 内满足同一 Poisson 方程 $\nabla^2\varphi=-\rho/\varepsilon_0$，且 $\varphi_1|_S=\varphi_2|_S$，则在 $V$ 内 $\varphi_1\equiv\varphi_2$。

??? note "证明"
    **要证**：$w=\varphi_1-\varphi_2$ 在 $V$ 内恒为零。

    **已知**：(1) $\varphi_1,\varphi_2$ 满足同一 Poisson 方程；(2) 边界上 $\varphi_1|_S=\varphi_2|_S$；(3) 第一 Green 恒等式 $\int_V(u\nabla^2v+\nabla u\cdot\nabla v)\,dV=\oint_Su\,\partial_nv\,dS$。

    **第一步**（相减消去未知量）：$w$ 在 $V$ 内满足 $\nabla^2w=0$，在 $S$ 上满足 $w=0$。方程相减消掉了未知的 $\rho$，边界条件相减消掉了边界数据，问题退化为零数据。这一步是全部唯一性论证的枢纽。

    **第二步**（能量积分）：在 (3) 中取 $u=v=w$，得 $\int_V(w\nabla^2w+|\nabla w|^2)\,dV=\oint_Sw\,\partial_nw\,dS$；左端 $w\nabla^2w=0$，右端因 $w|_S=0$ 而为零，于是

    $$\int_V|\nabla w|^2\,dV=0 .$$

    **第三步**（由积分到逐点）：被积函数非负且连续，积分等于零迫使 $\nabla w=\boldsymbol 0$，$w$ 在连通区域上为常数；而 $S$ 上 $w=0$，该常数只能是零。

    **结论**：$\varphi_1\equiv\varphi_2$，Dirichlet 问题的解唯一。$\square$

!!! abstract "定理 4.2（Neumann 情形：只差一个常数）"
    若 $\varphi_1,\varphi_2$ 在 $V$ 内满足同一 Poisson 方程，且 $\partial_n\varphi_1|_S=\partial_n\varphi_2|_S$，则 $\varphi_1-\varphi_2$ 在 $V$ 内为常数。该常数由电势零点固定，电场 $\boldsymbol E=-\nabla\varphi$ 唯一；补上"某点电势已知"或"总电量已知"后解唯一。

??? note "证明"
    **要证**：$w=\varphi_1-\varphi_2$ 在 $V$ 内为常数。

    **已知**：(1) 两者满足同一 Poisson 方程；(2) $\partial_nw|_S=\partial_n\varphi_1|_S-\partial_n\varphi_2|_S=0$；(3) 第一 Green 恒等式。

    **第一步**（与定理 4.1 的第一步相同）：方程相减得 $\nabla^2w=0$ 于 $V$ 内，边界上只剩法向导数为零。

    **第二步**（能量积分）：取 $u=v=w$，边界项 $\oint_Sw\,\partial_nw\,dS=0$ 因 $\partial_nw|_S=0$ 而消失，故 $\int_V|\nabla w|^2\,dV=0$，从而 $\nabla w=\boldsymbol 0$。

    **结论**：$w$ 为常数，$\boldsymbol E_1\equiv\boldsymbol E_2$；Neumann 数据只定电场，不定电势的零点。$\square$

## 5. 唯一性定理的三处用处

唯一性定理不是装饰，它直接决定了后面每一种方法的写法。

- **让"构造 + 检验"成为合法解法**：镜像法只需验一个面就收工，分离变量只需算出系数就收工，都不必去解微分方程。
- **标定边界数据的信息量**：多给一条会与定理 3.1 冲突，少给一条就差一个常数；定理 4.1 与定理 4.2 的差别恰好就是"常数"这一自由度。
- **把解拆成两部分**：体内源的贡献与边界数据的贡献可以分开算，这个分裂在 [镜像法与 Green 函数](boundary-value-images-green.md) 的 Green 表示定理里被写成显式公式。

## 例题

!!! example "例 1.1（Neumann 数据的相容性核对）"
    半径 $R=0.10\ \mathrm{m}$ 的球内均匀分布体电荷，密度 $\rho_0=1.0\times10^{-6}\ \mathrm{C/m^3}$。若边界上只准给法向导数，问与体内电荷相容的 $\partial_n\varphi|_S$ 取何值？再说明若有人交来 $\partial_n\varphi|_S=0$ 的数据，问题为什么无解。

??? note "解答"
    **第一步**（体内总电荷）：$Q=\frac43\pi R^3\rho_0=\frac43\pi(1.0\times10^{-3})(1.0\times10^{-6})=4.19\times10^{-9}\ \mathrm{C}$。

    **第二步**（由定理 3.1 定数据）：球对称性要求 $g=\partial_n\varphi|_S$ 沿球面为常数，定理 3.1 给出 $4\pi R^2g=-Q/\varepsilon_0$，故

    $$g=-\frac{Q}{4\pi\varepsilon_0R^2}=-\frac{4.19\times10^{-9}}{4\pi(8.854\times10^{-12})(0.010)}=-3.8\times10^{3}\ \mathrm{V/m}.$$

    负号表示 $\partial_n\varphi<0$，即外法向场强 $E_n=-\partial_n\varphi>0$，与 $Q>0$ 时场线朝外一致。

    **第三步**（不相容数据的表现）：若取 $g=0$，则 $\oint_S\partial_n\varphi\,dS=0$，而定理 3.1 要求左端等于 $-Q/\varepsilon_0=-4.7\times10^{2}\ \mathrm{V\cdot m}$，两者差一个非零量，没有任何 $\varphi$ 能同时满足方程与这个边界数据。

    **结论**：相容数据为 $g=-3.8\times10^{3}\ \mathrm{V/m}$；$g=0$ 与体内电荷矛盾，问题无解。$\square$

!!! example "例 1.2（混合边界：半空间里解至多一个）"
    取上半空间 $z>0$，边界平面 $z=0$ 上给定 $\varphi=f(x,y)$，并要求 $r\to\infty$ 时 $\varphi\to0$。说明满足 $\nabla^2\varphi=0$ 的解至多一个；再说明为什么把边界条件换成 $\partial_z\varphi=g(x,y)$ 时不能照搬这个论证。

??? note "解答"
    **第一步**（相减）：设 $\varphi_1,\varphi_2$ 都满足方程与边界数据，取 $w=\varphi_1-\varphi_2$，则 $\nabla^2w=0$ 于 $z>0$，$w=0$ 于 $z=0$，且 $r\to\infty$ 时 $w\to0$。

    **第二步**（在有界区域上做能量积分）：取半径 $\rho$ 的半球 $V_\rho$（球心在原点、底面落在 $z=0$），在第一 Green 恒等式中取 $u=v=w$，得 $\int_{V_\rho}\lvert\nabla w\rvert^2\,dV=\oint_{\partial V_\rho}w\,\partial_nw\,dS$。底面上 $w=0$，该部分为零；球面上被积项 $w\,\partial_nw$ 对点电荷型解按 $\rho^{-3}$ 衰减，乘球面积 $\sim\rho^2$ 后总量按 $\rho^{-1}\to0$，故右端趋于零。

    **第三步**（取极限）：$\int_{z>0}\lvert\nabla w\rvert^2\,dV=0$，被积函数非负连续，故 $\nabla w=\boldsymbol 0$，$w$ 为常数；又 $r\to\infty$ 时 $w\to0$，该常数为零。

    **第四步**（换成 Neumann 的差别）：若只给 $\partial_z\varphi=g$，则 $w$ 在底面上只有 $\partial_zw=0$，第一步的"$w=0$ 于底面"不再成立，能量积分只能给出 $w$ 为常数——这正是定理 4.2 的情形；而且常数是否相容还受定理 3.1 约束，$\int g\,dS$ 必须与"无穷远处无源"匹配。

    **结论**：Dirichlet 数据配合无穷远衰减条件定解；Neumann 数据只定到常数，且需相容。$\square$

## 习题

1. 两块同心球面 $r=R_1<R_2$ 围成区域 $V$，其间均匀分布体电荷，密度 $\rho_0$。若纯 Neumann 数据在两个球面上各为常数，记内球面上的外法向导数为 $g_1$、外球面上的为 $g_2$，求 $g_1,g_2$ 必须满足的相容关系，并说明这组数据能否把两者各自定死。
2. 无电荷区域 $V$ 的边界 $S$ 上 $\varphi=V_0$（常数）。证明 $V$ 内 $\varphi\equiv V_0$。
3. 区域 $V$ 内满足 Poisson 方程 $\nabla^2\varphi=-\rho/\varepsilon_0$，边界分成 $S_D$（给 $\varphi$ 的值）与 $S_N$（给 $\partial_n\varphi$），且 $S_D$ 非空。证明解至多一个。

??? note "习题答案"
    **1.** 区域边界由两块球面拼成，外法向在外球面取 $\hat{\boldsymbol r}$、在内球面取 $-\hat{\boldsymbol r}$；体内总电荷 $Q=\frac43\pi(R_2^3-R_1^3)\rho_0$。定理 3.1 给出

    $$4\pi R_2^2g_2-4\pi R_1^2g_1=-\frac{Q}{\varepsilon_0}\ \Longrightarrow\ R_2^2g_2-R_1^2g_1=-\frac{\rho_0(R_2^3-R_1^3)}{3\varepsilon_0}.$$

    只有这一个线性关系，两个常数仍有一个自由度；要定死它们还得补一条电势零点，正是定理 4.2 说的那一个常数。

    **2.** 常函数 $\varphi\equiv V_0$ 满足 $\nabla^2\varphi=0$ 与 $\varphi|_S=V_0$；由定理 4.1（取 $\rho=0$）解唯一，故 $V$ 内只能是它。

    **3.** 设 $\varphi_1,\varphi_2$ 都满足条件，取 $w=\varphi_1-\varphi_2$，则 $\nabla^2w=0$ 于 $V$ 内，$w=0$ 于 $S_D$，$\partial_nw=0$ 于 $S_N$。取 $u=v=w$ 代入第一 Green 恒等式：$\oint_Sw\,\partial_nw\,dS$ 在 $S_D$ 上因 $w=0$ 为零、在 $S_N$ 上因 $\partial_nw=0$ 为零，故 $\int_V\lvert\nabla w\rvert^2\,dV=0$，$\nabla w=\boldsymbol 0$，$w$ 为常数；再由 $S_D$ 上 $w=0$ 得 $w\equiv0$。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：$\varphi$、$\boldsymbol E$ 与导体静电平衡的定义都在这里，本页的前置。

- [镜像法与 Green 函数](boundary-value-images-green.md)：镜像法的三条定理与 Green 表示定理，唯一性定理的第一条构造路线。

- [分离变量与电容矩阵](boundary-value-separation-capacitance.md)：直角、球坐标的级数解与电容矩阵，唯一性定理的第二条构造路线。

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：磁场边值问题与这里的标量势问题同构，矢量势的处理可对照阅读。

- [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)：椭圆型方程、定解条件与分离变量的数学背景。

- [电磁学索引](index.md)：本区各页的总览与阅读顺序。

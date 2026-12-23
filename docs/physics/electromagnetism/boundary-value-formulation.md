# 边值问题的表述：三类边界条件与唯一性定理

导体附近的静电场不能由已知电荷直接算出：感应电荷的分布本身就是待求量，已知的只是“导体表面等势”“总电量一定”这类边界信息。本页把这类边值问题（boundary value problem）写成 Poisson 方程（Poisson equation）与 Laplace 方程（Laplace equation）的定解问题，说明三类边界条件各约束什么，再用唯一性定理（uniqueness theorem）把“求解”变成“构造并检验”。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（电势、高斯定理与导体静电平衡）；[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（Laplace 方程与定解条件）
    - 后续：[镜像法与 Green 函数](boundary-value-images-green.md) 与 [分离变量与电容矩阵](boundary-value-separation-capacitance.md) 用本页的唯一性定理为构造法收尾

## 1. 静电势为什么成了边值问题

把一个带电导体放进外场，电荷会重新分布直到导体内部场强为零；分布未知，已知的只有“导体等势”和“总电量”。求解对象于是从“由已知电荷算场”变成“由边界条件倒推电荷”，未知分布必须与边界条件自洽。静电场满足椭圆型的 Poisson 方程与 Laplace 方程：区域内由源决定，边界上由边界数据决定。

!!! abstract "定义 1.1（静电边值问题）"
    在区域 $V$ 内求场点 $\boldsymbol r$ 处的静电势（electrostatic potential）$\varphi(\boldsymbol r)$，使其满足 Poisson 方程
    
    $$-\nabla^2\varphi=\frac{\rho}{\varepsilon_0},$$
    
    并在边界 $S=\partial V$ 上满足指定的边界条件。这里 $\rho$ 为体电荷密度（volume charge density），$\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$ 为真空电容率（vacuum permittivity）；$\hat{\boldsymbol n}$ 为 $S$ 上由 $V$ 指向外部的单位法向，$\partial_n\varphi=\nabla\varphi\cdot\hat{\boldsymbol n}$。$V$ 内无自由电荷时方程退化为 Laplace 方程 $\nabla^2\varphi=0$；求出 $\varphi$ 后由 $\boldsymbol E=-\nabla\varphi$ 得电场强度（electric field strength）。

!!! abstract "性质 1.1（解的叠加原理）"
    若 $\varphi_1,\varphi_2$ 分别满足 $\nabla^2\varphi_i=-\rho_i/\varepsilon_0$（$i=1,2$），并在 $S$ 上满足同类型的边界条件（给定 $\varphi_i|_S=f_i$ 或给定 $\partial_n\varphi_i|_S=g_i$，也可为两者的线性组合），则 $\varphi_1+\varphi_2$ 满足源为 $\rho_1+\rho_2$ 的 Poisson 方程，边界数据为原来两组数据之和。

??? note "证明"
    **要证**：$\varphi_1+\varphi_2$ 满足叠加后的方程与边界条件。
    
    **已知**：Laplace 算子与边界条件都是线性的；$\nabla^2\varphi_i=-\rho_i/\varepsilon_0$；$\varphi_i|_S=f_i$ 或 $\partial_n\varphi_i|_S=g_i$。
    
    **第一步**（方程）：$\nabla^2(\varphi_1+\varphi_2)=\nabla^2\varphi_1+\nabla^2\varphi_2=-\dfrac{\rho_1+\rho_2}{\varepsilon_0}$。
    
    **第二步**（边界）：给定 $\varphi$ 的情形 $(\varphi_1+\varphi_2)|_S=f_1+f_2$；给定 $\partial_n\varphi$ 的情形 $\partial_n(\varphi_1+\varphi_2)|_S=g_1+g_2$；两种数据同时出现时按线性组合相加。
    
    **结论**：叠加后的函数满足相加后的方程与边界条件，因此线性边值问题的解可按源与边界数据分解。 $\square$

## 2. 三类边界条件与孤立导体

边界上能给什么信息，取决于边界的物理身份：导体接地时电压被外部电源固定，导体绝缘而带固定电量时被固定的则是总电量。下面先列三类逐点条件，再处理孤立导体“等势但电势值未知”的整体条件。

!!! abstract "定义 2.1（三类边界条件）"
    设 $S=\partial V$，$\hat{\boldsymbol n}$ 为 $V$ 的外法向，$\partial_n\varphi=\nabla\varphi\cdot\hat{\boldsymbol n}$；$f,g,h$ 为 $S$ 上的给定函数，$\alpha,\beta$ 为给定常数。
    
    - **Dirichlet 条件**（Dirichlet boundary condition）：给定 $S$ 上电势的值，$\varphi|_S=f$。导体接地（$f=0$）或接恒压源属此类。
    - **Neumann 条件**（Neumann boundary condition）：给定 $S$ 上法向导数，$\partial_n\varphi|_S=g$。由 $E_n=-\partial_n\varphi$（$E_n=\boldsymbol E\cdot\hat{\boldsymbol n}$）得 $E_n=-g$；若 $S$ 为导体表面（导体在 $V$ 外侧），面电荷密度（surface charge density）为 $\sigma=\varepsilon_0g$，因此它等价于给定面电荷密度。
    - **混合边界条件**（mixed boundary condition）：部分边界给 $\varphi$、其余给 $\partial_n\varphi$，或同一段边界给 $\alpha\varphi+\beta\partial_n\varphi=h$。

!!! abstract "定义 2.2（孤立导体的等势与总电量条件）"
    与外界绝缘、总电量为 $Q_T$ 的导体，其边界条件不是逐点给定：导体面上 $\varphi=C$（$C$ 为待定的导体电势），且
    
    $$\oint_{S_c}\sigma\,dS=Q_T,$$
    
    其中 $S_c$ 为导体表面，$\sigma=\varepsilon_0\partial_n\varphi$（$\hat{\boldsymbol n}$ 仍为 $V$ 的外法向）。看似缺一个条件，其实不缺：常数 $C$ 由总电量定，电荷分布由方程与边界条件定。

三类条件都是边界上的逐点线性约束；孤立导体的总电量条件则是整体约束，把整个导体面的通量捆在一起。实际可控的量决定用哪类：接电源可控电势，绝缘且电荷固定则控总电量。

## 3. Neumann 数据不能随便给

Neumann 数据看似最自由：每个面元的面电荷都可以单独指定。但法向导数沿整张闭曲面的积分与体内总电荷锁在一起，所以纯 Neumann 问题（整张 $S$ 只给 $\partial_n\varphi$）的数据必须与体内源匹配，否则无解。

!!! abstract "定理 3.1（Neumann 数据的相容性条件）"
    设 $V$ 有界、$S=\partial V$ 分段光滑，$V$ 内总自由电荷为 $Q=\int_V\rho\,dV$。若 $\varphi$ 在 $V$ 内满足 $\nabla^2\varphi=-\rho/\varepsilon_0$，则必有
    
    $$\oint_S\frac{\partial\varphi}{\partial n}\,dS=-\frac{Q}{\varepsilon_0}.$$
    
    因此纯 Neumann 问题只有当边界数据满足此式时才有解；数据与体内电荷不匹配时无解。特别地，$\rho=0$ 时 $\oint_Sg\,dS=0$。

??? note "证明"
    **要证**：由 $\nabla^2\varphi=-\rho/\varepsilon_0$ 推出 $\oint_S\partial_n\varphi\,dS=-Q/\varepsilon_0$。
    
    **已知**：Poisson 方程（定义 1.1）；散度定理 $\int_V\nabla\cdot\boldsymbol A\,dV=\oint_S\boldsymbol A\cdot\hat{\boldsymbol n}\,dS$；$Q=\int_V\rho\,dV$。
    
    **第一步**（把体内信息搬到边界）：取 $\boldsymbol A=\nabla\varphi$，则 $\nabla\cdot\boldsymbol A=\nabla^2\varphi$，散度定理给出 $\int_V\nabla^2\varphi\,dV=\oint_S\partial_n\varphi\,dS$。
    
    **第二步**（代入方程）：由定义 1.1 得 $\int_V\nabla^2\varphi\,dV=-Q/\varepsilon_0$，与第一步的右端相等。
    
    **结论**：$\oint_S\partial_n\varphi\,dS=-Q/\varepsilon_0$；边界数据违背此式时问题无解。 $\square$

物理上 $\partial_n\varphi=-E_n$，上式即高斯定理 $\oint_SE_n\,dS=Q/\varepsilon_0$：Neumann 数据可以逐点指定，但总通量由体内电荷唯一决定。

## 4. 第一 Green 恒等式与能量积分

唯一性定理的证明只用两样工具：把两个解相减得到满足 Laplace 方程的函数，再用一个恒等式把体积分化成边界积分。先把恒等式和能量积分单列出来，后面只需检查边界项是否消失。

!!! abstract "定理 4.1（第一 Green 恒等式）"
    设 $V$ 有界、$S$ 分段光滑，$u,v$ 在 $V$ 内二阶连续可微，则
    
    $$\int_V\left(u\nabla^2v+\nabla u\cdot\nabla v\right)dV=\oint_Su\,\frac{\partial v}{\partial n}\,dS,$$
    
    其中 $\hat{\boldsymbol n}$ 为 $V$ 的外法向，$\partial_nv=\nabla v\cdot\hat{\boldsymbol n}$ 沿用定义 1.1 的记号。

??? note "推导"
    **要证**：$\int_V\left(u\nabla^2v+\nabla u\cdot\nabla v\right)dV=\oint_Su\,\partial_nv\,dS$。
    
    **已知**：散度定理；乘积求导法则。
    
    **第一步**（构造矢量场）：取 $\boldsymbol A=u\nabla v$，则 $\nabla\cdot\boldsymbol A=\nabla u\cdot\nabla v+u\nabla^2v$。
    
    **第二步**（代入散度定理）：对 $\boldsymbol A$ 用散度定理，右端化为 $\oint_Su\nabla v\cdot\hat{\boldsymbol n}\,dS=\oint_Su\,\partial_nv\,dS$，左端即定理中的体积分。
    
    **结论**：恒等式成立。 $\square$

在定理 4.1 中取 $u=v=w$ 且 $w$ 在 $V$ 内满足 $\nabla^2w=0$，得能量积分

$$\int_V|\nabla w|^2\,dV=\oint_Sw\,\partial_nw\,dS.$$

右端是边界项：只要 $S$ 上每点 $w=0$ 或 $\partial_nw=0$ 至少一个成立，边界项就为零；左端非负，只能为零，故 $\nabla w=\boldsymbol 0$。唯一性定理的机制在这里全部用完。

## 5. Dirichlet 与 Neumann 唯一性定理

把能量积分用于两个解的差。唯一性定理只保证“解至多一个”，不给算式；这正好把求解变成“构造候选解并检验”。

!!! abstract "定理 5.1（Dirichlet 唯一性定理）"
    设 $V$ 有界、连通、$S=\partial V$ 分段光滑。若 $\varphi_1,\varphi_2$ 在 $V$ 内满足同一 Poisson 方程 $\nabla^2\varphi=-\rho/\varepsilon_0$，且 $\varphi_1|_S=\varphi_2|_S$，则在 $V$ 内 $\varphi_1\equiv\varphi_2$。

??? note "证明"
    **要证**：$w=\varphi_1-\varphi_2$ 在 $V$ 内恒为零。
    
    **已知**：$\varphi_1,\varphi_2$ 满足同一 Poisson 方程，且 $\varphi_1|_S=\varphi_2|_S$；第一 Green 恒等式（定理 4.1）与能量积分。
    
    **第一步**（相减消去未知量）：$w$ 满足 $\nabla^2w=0$，且 $w|_S=0$。
    
    **第二步**（能量积分）：取 $u=v=w$，由定理 4.1 得
    
    $$\int_V|\nabla w|^2\,dV=\oint_Sw\,\partial_nw\,dS=0,$$
    
    右端因 $w|_S=0$ 而为零。
    
    **第三步**（由积分到逐点）：被积函数 $|\nabla w|^2$ 非负连续，积分等于零迫使 $\nabla w=\boldsymbol 0$；$V$ 连通，故 $w$ 为常数；又 $S$ 上 $w=0$，该常数只能是零。
    
    **结论**：$\varphi_1\equiv\varphi_2$，Dirichlet 问题的解至多一个。 $\square$

!!! abstract "定理 5.2（Neumann 情形：只差一个常数）"
    设 $V$ 有界、连通、$S$ 分段光滑。若 $\varphi_1,\varphi_2$ 在 $V$ 内满足同一 Poisson 方程，且 $\partial_n\varphi_1|_S=\partial_n\varphi_2|_S$，则 $\varphi_1-\varphi_2$ 在 $V$ 内为常数；电场唯一，再给定一点的电势，$\varphi$ 就唯一。

??? note "证明"
    **要证**：$w=\varphi_1-\varphi_2$ 在 $V$ 内为常数。
    
    **已知**：$\varphi_1,\varphi_2$ 满足同一 Poisson 方程，且 $\partial_n\varphi_1|_S=\partial_n\varphi_2|_S$；第一 Green 恒等式（定理 4.1）与能量积分。
    
    **第一步**（化为零方程）：方程相减得 $\nabla^2w=0$，边界上 $\partial_nw=0$。
    
    **第二步**（能量积分）：取 $u=v=w$，因 $\partial_nw|_S=0$，边界项消失，故 $\int_V|\nabla w|^2\,dV=0$，从而 $\nabla w=\boldsymbol 0$。
    
    **第三步**（常数与电场）：$V$ 连通，故 $w$ 为常数；$-\nabla w=\boldsymbol 0$，所以两解给出同一电场 $\boldsymbol E$。电势的绝对值没有物理意义，给定一点的电势即可定下常数。
    
    **结论**：$\varphi_1-\varphi_2$ 为常数，Neumann 问题只把电势定到常数。 $\square$

唯一性定理只保证解“至多一个”，不保证存在；存在性需另行验证，纯 Neumann 情形首先要满足定理 3.1 的相容性。

## 6. 唯一性定理的用处

唯一性定理不是装饰，它决定后面每一种构造方法的写法。

- **让“构造 + 检验”合法**：候选表达式只要在 $V$ 内满足方程、在 $S$ 上满足边界条件，由唯一性定理就是真解；镜像法只需验边界，分离变量只需算系数。
- **标定边界数据的信息量**：Dirichlet 数据定解；纯 Neumann 数据只定到常数，且必须满足定理 3.1 的相容性；孤立导体的“等势 + 总电量”（定义 2.2）把未知的导体电势与总电量配对。
- **把解拆成两部分**：方程与边界条件都线性，源与边界数据的贡献可分开处理；这一分裂在[镜像法与 Green 函数](boundary-value-images-green.md) 的 Green 表示定理中写成显式积分。

前两条对两条构造路线通用；第三条是 Green 函数与镜像法的出发点：先处理点源在给定边界下的响应，再用叠加得到一般源与一般边界数据。

## 例题

!!! example "例 1.1（Neumann 数据的相容性核对）"
    半径 $R=0.10\ \mathrm{m}$ 的球内均匀分布体电荷，密度 $\rho_0=1.0\times10^{-6}\ \mathrm{C/m^3}$。若取球面上的法向导数 $g$ 为常数（与球对称源一致），求与体内电荷相容的 $g$；再说明若有人交来 $\partial_n\varphi|_S=0$，问题为什么无解。

??? note "解答"
    **第一步**（体内总电荷）：$Q=\frac43\pi R^3\rho_0=\frac43\pi(0.10)^3(1.0\times10^{-6})=4.19\times10^{-9}\ \mathrm{C}$。
    
    **第二步**（由定理 3.1 定数据）：定理 3.1 给出 $4\pi R^2g=-Q/\varepsilon_0$，故
    
    $$g=-\frac{Q}{4\pi\varepsilon_0R^2}=-\frac{4.19\times10^{-9}}{4\pi(8.854\times10^{-12})(0.010)}=-3.8\times10^{3}\ \mathrm{V/m}.$$
    
    负号表示 $\partial_n\varphi<0$，即外法向场强 $E_n=-\partial_n\varphi>0$，与 $Q>0$ 时场线朝外一致。
    
    **第三步**（不相容数据）：若取 $g=0$，则 $\oint_S\partial_n\varphi\,dS=0$，而定理 3.1 要求左端等于 $-Q/\varepsilon_0=-4.7\times10^{2}\ \mathrm{V\cdot m}$，两者不相等，没有任何 $\varphi$ 能同时满足方程与这组边界数据。
    
    **结论**：相容数据为 $g=-3.8\times10^{3}\ \mathrm{V/m}$；$g=0$ 与体内电荷矛盾。 $\square$

!!! example "例 1.2（平行板区域：Dirichlet 与 Neumann 条件）"
    忽略边缘效应，两平行极板间距 $d=2.0\ \mathrm{mm}$，板间无电荷；下板接地（$\varphi=0$），上板接恒压源 $U=12\ \mathrm{V}$。求板间电势、场强与两板内侧的面电荷密度。若改为给定两板内侧的均匀面电荷密度（下板 $-\sigma_0$、上板 $+\sigma_0$，$\sigma_0=1.0\times10^{-8}\ \mathrm{C/m^2}$），求电势差，并说明两板为何不能同时带同号面电荷。

??? note "解答"
    **第一步**（模型与边界条件）：忽略边缘效应，取 $z$ 轴由下板指向上板、单位矢量为 $\hat{\boldsymbol z}$，区域内电势只依赖 $z$，满足 $d^2\varphi/dz^2=0$；下板 $\varphi(0)=0$，上板 $\varphi(d)=U$，属 Dirichlet 条件。
    
    **第二步**（求解）：设 $\varphi(z)=az+b$，由边界条件得 $b=0$、$a=U/d=6.0\times10^{3}\ \mathrm{V/m}$，故 $\varphi=az$。它满足方程与边界条件，由定理 5.1 是唯一解。
    
    **第三步**（内侧电荷）：下板处 $V$ 的外法向为 $-\hat{\boldsymbol z}$，$\partial_n\varphi=-a$，故 $\sigma_{\text{下}}=\varepsilon_0\partial_n\varphi=-\varepsilon_0a=-5.3\times10^{-8}\ \mathrm{C/m^2}$；上板处外法向为 $+\hat{\boldsymbol z}$，$\partial_n\varphi=+a$，故 $\sigma_{\text{上}}=+\varepsilon_0a=+5.3\times10^{-8}\ \mathrm{C/m^2}$。
    
    **第四步**（改成 Neumann 数据）：由 $\sigma=\varepsilon_0\partial_n\varphi$ 得 $a=\sigma_0/\varepsilon_0$，电势差 $U=ad=(\sigma_0/\varepsilon_0)d=2.3\ \mathrm{V}$。此时只定了电场与电势差，电势整体还可加常数，正是定理 5.2 的常数自由度；要固定绝对电势，还需给一点的电势。
    
    **第五步**（相容性核对）：由定理 3.1（$\rho=0$），$\oint_S\partial_n\varphi\,dS=0$。忽略边缘效应时侧向通量为零，两板内侧的贡献为 $S_0(\sigma_{\text{下}}+\sigma_{\text{上}})/\varepsilon_0$（$S_0$ 为板面积），故两板面电荷必须等量异号；若同号，积分不为零，与定理 3.1 矛盾。 $\square$

## 习题

1. 两块同心球面 $r=R_1<R_2$ 围成区域 $V$，其间均匀分布体电荷，密度 $\rho_0$。取 $V$ 的外法向，记内、外球面上的法向导数分别为 $g_1,g_2$（各在其球面上为常数）；求 $g_1,g_2$ 必须满足的相容关系，并说明这条关系能否定出两者各自的值、电势零点在其中起什么作用。
2. 连通区域 $V$ 内满足 Poisson 方程 $\nabla^2\varphi=-\rho/\varepsilon_0$，边界分成 $S_D$（给 $\varphi$ 的值）与 $S_N$（给 $\partial_n\varphi$），且 $S_D$ 非空。证明解至多一个。

??? note "习题答案"
    **1.** 区域边界由两块球面拼成，$V$ 的外法向在外球面取 $\hat{\boldsymbol r}$、在内球面取 $-\hat{\boldsymbol r}$（$\hat{\boldsymbol r}$ 为径向单位矢量）；体内总电荷 $Q=\frac43\pi(R_2^3-R_1^3)\rho_0$。定理 3.1 给出
    
    $$4\pi R_2^2g_2+4\pi R_1^2g_1=-\frac{Q}{\varepsilon_0}\ \Longrightarrow\ R_2^2g_2+R_1^2g_1=-\frac{\rho_0(R_2^3-R_1^3)}{3\varepsilon_0}.$$
    
    只有一个线性关系，$g_1,g_2$ 仍有一个自由度，不能各自定死；电势零点只把 $\varphi$ 整体平移一个常数（定理 5.2），不改变 $\partial_n\varphi$，因而与 $g_1,g_2$ 无关；要定出两者还需另一条独立条件，例如两球面间的电势差。
    
    **2.** 设 $\varphi_1,\varphi_2$ 都满足条件，取 $w=\varphi_1-\varphi_2$，则 $\nabla^2w=0$ 于 $V$ 内，$w=0$ 于 $S_D$，$\partial_nw=0$ 于 $S_N$。取 $u=v=w$ 代入第一 Green 恒等式（定理 4.1）：边界项 $\oint_Sw\,\partial_nw\,dS$ 在 $S_D$ 上因 $w=0$ 为零、在 $S_N$ 上因 $\partial_nw=0$ 为零，故 $\int_V|\nabla w|^2\,dV=0$，$\nabla w=\boldsymbol 0$，$w$ 为常数；再由 $S_D$ 上 $w=0$ 得 $w\equiv0$。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：本页用到的电势、高斯定理与导体静电平衡。
- [镜像法与 Green 函数](boundary-value-images-green.md)：第一条构造路线，构造后由唯一性定理收尾。
- [分离变量与电容矩阵](boundary-value-separation-capacitance.md)：第二条构造路线，级数展开后逐项定系数。
- [导体、电容与静电场能量](conductors-capacitors-energy.md)：屏蔽论证以本页的唯一性定理为前提。
- [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)：椭圆型方程与定解条件的数学背景。

# 静电场的边值问题：唯一性与镜像法

导体附近的静电场不能"由电荷直接算场"：感应电荷的分布本身就是待求量，手里只有"表面等势""总电量固定"这类边界信息。本页把这类问题写成 Poisson 方程与 Laplace 方程的边值问题，用唯一性定理把"求解"换成"构造并检验"，再依次用镜像法、分离变量与 Green 函数给出构造，最后把多导体系统压缩成电容矩阵。

!!! tip "前置与后续"
    - 前置：[静电场](electrostatics.md)（高斯定理、电势、导体的静电平衡与电容）；[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（Laplace 方程与分离变量）
    - 后续：[稳恒电流与磁场](magnetostatics.md) 的磁场边值问题与此处同构；[麦克斯韦方程组与电磁波](maxwell-waves.md) 把这里的椭圆型方程换成波动方程

## 1. 静电势的边值问题与三类边界条件

把一个带电导体放进外场，电荷会重新分布直到导体内部场强为零。可我们并不知道分布长什么样，只知道"导体是等势体"和"它总共带多少电"。于是求解的对象从"由已知电荷算场"变成"由边界条件倒推未知电荷"——未知的分布必须与边界条件自洽，这正是偏微分方程定解问题的语言。

!!! abstract "定义 1.1（静电边值问题）"
    在区域 $V$ 内求静电势 $\varphi$，使其满足 Poisson 方程

    $$-\nabla^2\varphi=\frac{\rho}{\varepsilon_0},$$

    并在边界 $S=\partial V$ 上满足指定的边界条件。$V$ 内无自由电荷时退化为 Laplace 方程 $\nabla^2\varphi=0$。$\varphi$ 一旦求出，$\boldsymbol E=-\nabla\varphi$ 与面电荷密度 $\sigma=-\varepsilon_0\partial_n\varphi$ 全部随之确定。

!!! abstract "定义 1.2（三类边界条件）"
    - **Dirichlet 条件**：给定 $S$ 上电势的值，$\varphi|_S=f$。导体接地（$f=0$）或接恒压源属此类。
    - **Neumann 条件**：给定 $S$ 上法向导数，$\partial_n\varphi|_S=g$。由 $E_n=\sigma/\varepsilon_0$ 与 $E_n=-\partial_n\varphi$，这等价于给定面电荷密度 $\sigma=-\varepsilon_0g$，而 $\boldsymbol n$ 取 $V$ 的外法向。
    - **混合条件**：部分边界给 $\varphi$、其余给 $\partial_n\varphi$；或同一段边界上给 $\alpha\varphi+\beta\partial_n\varphi=h$。

    实际问题的写法常介于两类之间：孤立导体只知总电量 $Q$，不知分布，此时约束写成"$\varphi$ 在导体上取同一常数（数值待定）且 $\oint_S\sigma\,dS=Q$"。这看似缺一个条件，实际并不缺——定理 2.1 与定理 2.2 说明边界信息正好够用。

!!! abstract "定理 1.1（Neumann 数据的相容性条件）"
    设 $V$ 有界、$S$ 分段光滑，$V$ 内总自由电荷为 $Q$。若 $\varphi$ 在 $V$ 内满足 $\nabla^2\varphi=-\rho/\varepsilon_0$，则必有

    $$\oint_S\frac{\partial\varphi}{\partial n}\,dS=-\frac{Q}{\varepsilon_0}.$$

    因此纯 Neumann 问题只有当边界数据满足此式时才有解；数据与体内电荷不匹配时无解。

??? note "证明"
    **要证**：由 $\nabla^2\varphi=-\rho/\varepsilon_0$ 推出 $\oint_S\partial_n\varphi\,dS=-Q/\varepsilon_0$。

    **已知**：(1) Poisson 方程（定义 1.1）；(2) 散度定理 $\int_V\nabla\cdot\boldsymbol A\,dV=\oint_S\boldsymbol A\cdot\boldsymbol n\,dS$；(3) $Q=\int_V\rho\,dV$。

    **第一步**（把体内信息搬到边界）：取 $\boldsymbol A=\nabla\varphi$，则 $\nabla\cdot\boldsymbol A=\nabla^2\varphi$，散度定理给出 $\int_V\nabla^2\varphi\,dV=\oint_S\partial_n\varphi\,dS$。之所以要这样搬，是因为右端才是给定或可测的边界量，左端无法直接读出。

    **第二步**（代入方程）：由 (1) 得 $\int_V\nabla^2\varphi\,dV=-\frac1{\varepsilon_0}\int_V\rho\,dV=-\frac{Q}{\varepsilon_0}$，与第一步的右端相等。

    **结论**：$\oint_S\partial_n\varphi\,dS=-Q/\varepsilon_0$；边界数据违背此式时问题无解。$\square$

## 2. 唯一性定理及其意义

大多数几何的边值问题积不出来，只能靠"猜一个满足条件的表达式"。唯一性定理就是猜法的许可证：解至多一个，那么任何在 $V$ 内满足方程、在 $S$ 上满足条件的表达式已经是真解，不必再担心还有别的解藏在别处。这条定理也预告了后面所有方法的共同骨架——体内由源决定，边界由边界数据决定。

!!! abstract "定理 2.1（Dirichlet 唯一性定理）"
    设 $V$ 有界、$S$ 分段光滑。若 $\varphi_1,\varphi_2$ 在 $V$ 内满足同一 Poisson 方程 $\nabla^2\varphi=-\rho/\varepsilon_0$，且 $\varphi_1|_S=\varphi_2|_S$，则在 $V$ 内 $\varphi_1\equiv\varphi_2$。

??? note "证明"
    **要证**：$w=\varphi_1-\varphi_2$ 在 $V$ 内恒为零。

    **已知**：(1) $\varphi_1,\varphi_2$ 满足同一 Poisson 方程；(2) 边界上 $\varphi_1|_S=\varphi_2|_S$；(3) 第一 Green 恒等式 $\int_V(u\nabla^2v+\nabla u\cdot\nabla v)\,dV=\oint_Su\,\partial_nv\,dS$。

    **第一步**（相减消去未知量）：$w$ 在 $V$ 内满足 $\nabla^2w=0$，在 $S$ 上满足 $w=0$。方程相减消掉了未知的 $\rho$，边界条件相减消掉了边界数据，问题退化为零数据。这一步是全部唯一性论证的枢纽。

    **第二步**（能量积分）：在 (3) 中取 $u=v=w$，得 $\int_V(w\nabla^2w+|\nabla w|^2)\,dV=\oint_Sw\,\partial_nw\,dS$；左端 $w\nabla^2w=0$，右端因 $w|_S=0$ 而为零，于是

    $$\int_V|\nabla w|^2\,dV=0 .$$

    **第三步**（由积分到逐点）：被积函数非负且连续，积分等于零迫使 $\nabla w=\boldsymbol 0$，$w$ 在连通区域上为常数；而 $S$ 上 $w=0$，该常数只能是零。

    **结论**：$\varphi_1\equiv\varphi_2$，Dirichlet 问题的解唯一。$\square$

!!! abstract "定理 2.2（Neumann 情形：只差一个常数）"
    若 $\varphi_1,\varphi_2$ 在 $V$ 内满足同一 Poisson 方程，且 $\partial_n\varphi_1|_S=\partial_n\varphi_2|_S$，则 $\varphi_1-\varphi_2$ 在 $V$ 内为常数。该常数由电势零点固定，电场 $\boldsymbol E=-\nabla\varphi$ 唯一；补上"某点电势已知"或"总电量已知"后解唯一。

??? note "证明"
    **要证**：$w=\varphi_1-\varphi_2$ 在 $V$ 内为常数。

    **已知**：(1) 两者满足同一 Poisson 方程；(2) $\partial_nw|_S=\partial_n\varphi_1|_S-\partial_n\varphi_2|_S=0$；(3) 第一 Green 恒等式。

    **第一步**（同定理 2.1 的第一步）：$\nabla^2w=0$ 于 $V$ 内。

    **第二步**（能量积分）：取 $u=v=w$，边界项 $\oint_Sw\,\partial_nw\,dS=0$ 因 $\partial_nw|_S=0$ 而消失，故 $\int_V|\nabla w|^2\,dV=0$，从而 $\nabla w=\boldsymbol 0$。

    **结论**：$w$ 为常数，$\boldsymbol E_1\equiv\boldsymbol E_2$；Neumann 数据只定电场，不定电势的零点。$\square$

唯一性定理有三处直接用处。其一，镜像法只需验一个面就收工，分离变量只需算出系数就收工——都是"构造 + 检验"而非"求解"。其二，它说明边界数据的信息量恰到好处：多给一条会与定理 1.1 冲突，少给一条就差一个常数。其三，它把解拆成"体内源的贡献"与"边界数据的贡献"两部分，这个分裂在 Green 函数（定理 5.2）里被写成显式公式。

## 3. 镜像法：接地平面、接地导体球、介质界面

导体表面感应电荷的分布未知，直接积分没有落手处。唯一性定理指了另一条路：在所求区域**之外**放虚拟电荷，让"真实电荷 + 虚拟电荷"的场在边界上恰好满足条件。这样构造出的表达式在区域内满足 Poisson 方程、在边界上满足条件，按定理 2.1 它就是真解——导体上电荷究竟怎样分布，不必知道。虚拟电荷称为镜像电荷（image charge），它没有物理实体，只是边界条件的等效替身。

!!! abstract "定义 3.1（镜像法）"
    设待求区域 $V$ 的边界为导体面或介质界面。在 $V$ 之外（或界面之上）放置若干镜像电荷，使真实电荷与镜像电荷共同的场在边界上满足给定条件：接地导体面上 $\varphi=0$，绝缘导体面上 $\varphi$ 为常数，介质界面上 $\varphi$ 与法向 $D_n$ 连续。由唯一性定理，该场在 $V$ 内即原问题的解；镜像电荷只对 $V$ 内有效，$V$ 外的场必须另行求解，不能拿含镜像电荷的表达式去算导体内部的量。

!!! abstract "定理 3.1（接地无限大导体平面）"
    接地导体面为 $z=0$，$z>0$ 半空间内点电荷 $q$ 位于 $(0,0,d)$，记 $\rho^2=x^2+y^2$。则 $z>0$ 中的电势为

    $$\varphi=\frac{q}{4\pi\varepsilon_0}\left[\frac{1}{\sqrt{\rho^2+(z-d)^2}}-\frac{1}{\sqrt{\rho^2+(z+d)^2}}\right],$$

    感应面电荷密度 $\sigma(\rho)=-\dfrac{qd}{2\pi(\rho^2+d^2)^{3/2}}$，总感应电荷为 $-q$，$q$ 受力 $\boldsymbol F=-\dfrac{q^2}{16\pi\varepsilon_0d^2}\hat{\boldsymbol z}$。

??? note "推导"
    **要证**：上式在 $z=0$ 上取零值、在 $z>0$ 内只有 $(0,0,d)$ 一个奇点，并给出所列的 $\sigma$、总感应电荷与受力。

    **已知**：(1) 点电荷电势 $q/(4\pi\varepsilon_0r)$ 在自身之外满足 Laplace 方程；(2) $E_n=-\partial_n\varphi$，$\sigma=\varepsilon_0E_n$；(3) 叠加原理与唯一性定理 2.1。

    **第一步**（边界条件）：在 $z=0$ 上两项的分母同时等于 $\sqrt{\rho^2+d^2}$，一正一负恰好相消，$\varphi(x,y,0)=0$，接地条件满足。

    **第二步**（方程与唯一性）：$z>0$ 内两项各自是 Laplace 方程的解，叠加仍是；奇点只有 $(0,0,d)$，其邻域行为与 $q/(4\pi\varepsilon_0r)$ 一致，故 Poisson 方程在 $z>0$ 内成立。由定理 2.1，此式即真解，镜像电荷 $-q$ 位于 $(0,0,-d)$。

    **第三步**（面电荷与总电量）：在 $z=0$ 处两项的 $z$ 导数同号相加，$\partial_z\varphi=\dfrac{qd}{2\pi\varepsilon_0(\rho^2+d^2)^{3/2}}$，故 $\sigma=-\varepsilon_0\partial_z\varphi=-\dfrac{qd}{2\pi(\rho^2+d^2)^{3/2}}$。沿平面作面积分，利用 $\int_0^\infty\rho\,d\rho/(\rho^2+d^2)^{3/2}=1/d$，得

    $$Q_{\text{ind}}=-\frac{qd}{2\pi}\cdot2\pi\cdot\frac1d=-q .$$

    **第四步**（受力）：$q$ 所在处只有镜像电荷的场，两者相距 $2d$，故 $F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q(-q)}{(2d)^2}$，方向沿 $-\hat{\boldsymbol z}$，即被平面吸住。

    **结论**：所列 $\varphi,\sigma,Q_{\text{ind}},\boldsymbol F$ 全部成立。$\square$

!!! abstract "定理 3.2（接地导体球外的点电荷）"
    半径 $R$ 的接地导体球心在原点，点电荷 $q$ 位于 $\boldsymbol r_0$，$|\boldsymbol r_0|=a>R$。球外电势为

    $$\varphi(\boldsymbol r)=\frac{1}{4\pi\varepsilon_0}\left[\frac{q}{|\boldsymbol r-\boldsymbol r_0|}-\frac{(R/a)q}{\left|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0\right|}\right],$$

    即镜像电荷 $q_0=-qR/a$ 位于距球心 $R^2/a$ 处（与 $q$ 同侧）；球上总感应电荷为 $q_0$，$q$ 受吸引力 $F=-\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(a^2-R^2)^2}$。

??? note "推导"
    **要证**：$|\boldsymbol r|=R$ 上 $\varphi=0$，球外只有 $\boldsymbol r_0$ 处奇点，且总感应电荷与受力如上。

    **已知**：(1) 叠加原理；(2) 唯一性定理 2.1；(3) 球外紧贴球面的高斯面所围电荷即球上感应电荷。

    **第一步**（几何恒等式）：对 $|\boldsymbol r|=R$ 有

    $$\left|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0\right|^2=R^2-2\frac{R^2}{a^2}\boldsymbol r\cdot\boldsymbol r_0+\frac{R^4}{a^2}=\frac{R^2}{a^2}|\boldsymbol r-\boldsymbol r_0|^2,$$

    因为 $|\boldsymbol r-\boldsymbol r_0|^2=R^2-2\boldsymbol r\cdot\boldsymbol r_0+a^2$。开方得 $|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0|=(R/a)|\boldsymbol r-\boldsymbol r_0|$。

    **第二步**（边界条件）：代入第一步，第二项化为 $\dfrac{(R/a)q}{(R/a)|\boldsymbol r-\boldsymbol r_0|}=\dfrac{q}{|\boldsymbol r-\boldsymbol r_0|}$，与第一项相消，$\varphi=0$ 于球面。

    **第三步**（方程与唯一性）：球外两项都是 Laplace 解，奇点只有 $\boldsymbol r_0$；$|\boldsymbol r|=R$ 是区域边界。由定理 2.1，此式即球外的解。

    **第四步**（感应电荷与受力）：紧贴球外的高斯面内总电荷为 $q_0=-qR/a$，故球上总感应电荷等于 $q_0$；$q$ 处场由镜像电荷单独产生，两者相距 $a-R^2/a=(a^2-R^2)/a$，故 $F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{qq_0}{(a-R^2/a)^2}=-\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(a^2-R^2)^2}$。

    **结论**：所列 $\varphi$、感应电荷与受力成立。$\square$

若球不接地而是孤立且带总电荷 $Q_T$，则在球心再放一个点电荷 $Q_T-q_0$，球面仍等势，只是常数不为零——这正是"等势 + 总电量"条件的用法。当 $a\to\infty$ 时 $q_0\to0$、球心电荷趋于 $Q_T$，回到孤立球的均匀带电状态。

!!! abstract "定理 3.3（平面介质界面上的点电荷）"
    界面 $z=0$ 把空间分成 $z>0$ 的介质 $\varepsilon_1$ 与 $z<0$ 的介质 $\varepsilon_2$；点电荷 $q$ 在 $z>0$ 中、距界面 $d$。设 $r_1,r_2$ 分别是场点到 $(0,0,d)$、$(0,0,-d)$ 的距离，则

    $$\varphi_1=\frac{1}{4\pi\varepsilon_1}\left(\frac{q}{r_1}+\frac{q_0}{r_2}\right),\qquad q_0=\frac{\varepsilon_1-\varepsilon_2}{\varepsilon_1+\varepsilon_2}q,$$
    
    $$\varphi_2=\frac{1}{4\pi\varepsilon_2}\frac{q_1}{r_1},\qquad q_1=\frac{2\varepsilon_2}{\varepsilon_1+\varepsilon_2}q .$$

    注意两侧的"有效电荷"不同：$z>0$ 看到 $q$ 与 $q_0$，$z<0$ 只看到 $q_1$。

??? note "推导"
    **要证**：在 $z=0$ 上 $\varphi_1=\varphi_2$ 且 $\varepsilon_1\partial_z\varphi_1=\varepsilon_2\partial_z\varphi_2$。

    **已知**：(1) 界面无自由电荷时法向 $\boldsymbol D$ 连续，即 $\varepsilon_1\partial_z\varphi_1=\varepsilon_2\partial_z\varphi_2$；(2) 电势处处连续；(3) 每个区域内各自满足 Poisson 方程，源只在 $z>0$。

    **第一步**（电势连续）：$z=0$ 上 $r_1=r_2=r$，故 $\varphi_1=\dfrac{q+q_0}{4\pi\varepsilon_1r}$，$\varphi_2=\dfrac{q_1}{4\pi\varepsilon_2r}$。代入 $q_0,q_1$ 得 $\dfrac{q+q_0}{\varepsilon_1}=\dfrac{2q}{\varepsilon_1+\varepsilon_2}=\dfrac{q_1}{\varepsilon_2}$，两侧相等。

    **第二步**（法向 $\boldsymbol D$ 连续）：$z=0$ 上 $\partial_z(1/r_1)=d/r^3$、$\partial_z(1/r_2)=-d/r^3$，故 $\varepsilon_1\partial_z\varphi_1=\dfrac{d}{4\pi r^3}(q-q_0)$，$\varepsilon_2\partial_z\varphi_2=\dfrac{d}{4\pi r^3}q_1$；由 $q_1=q-q_0$（把两式相减即得）知二者相等。

    **结论**：两组表达式满足全部界面条件，由唯一性定理分别是两区域的解。$\square$

两个极限可作核对：$\varepsilon_2\to\infty$ 时 $q_0\to-q$，回到定理 3.1 的接地导体平面（导体是 $\varepsilon\to\infty$ 的极限）；$\varepsilon_2=\varepsilon_1$ 时 $q_0=0$、$q_1=q$，界面消失。

## 4. 分离变量：直角、圆柱、球坐标

镜像法只对"能反射"的边界奏效：平面、球面、圆柱面。若边界是"一半接地、一半维持在 $V_0$"的槽，反射就无从下手。这时换一条路：Laplace 方程在合适的坐标系中可分离，通解是一族基本解的线性组合，边界条件只用来定系数。构造的原料从镜像电荷换成正弦、Legendre 多项式与 Bessel 函数，路线仍是"构造 + 检验"。

!!! abstract "定理 4.1（直角坐标：分离常数之和为零）"
    若 $\varphi=X(x)Y(y)Z(z)$ 且 $\nabla^2\varphi=0$，则三个商 $X_{xx}/X$、$Y_{yy}/Y$、$Z_{zz}/Z$ 都是常数，记作 $\alpha^2,\beta^2,\gamma^2$，满足

    $$\alpha^2+\beta^2+\gamma^2=0 .$$

    每个方向退化为一维常系数方程：常数为正给振荡解 $\sin$、$\cos$，为负给衰减解 $\sinh$、$\cosh$（或指数）；三方向之积再线性叠加即通解。

??? note "推导"
    **要证**：三个商为常数且和为零。

    **已知**：(1) $\nabla^2\varphi=\varphi_{xx}+\varphi_{yy}+\varphi_{zz}=0$；(2) 若 $f(x)+g(y)+h(z)$ 对一切 $x,y,z$ 为零，则三者分别为常数。

    **第一步**（代入并除以 $\varphi$）：$X_{xx}YZ+XY_{yy}Z+XYZ_{zz}=0$，在 $\varphi\ne0$ 处除以 $XYZ$ 得 $\dfrac{X_{xx}}{X}+\dfrac{Y_{yy}}{Y}+\dfrac{Z_{zz}}{Z}=0$，再延拓到整个区域。除以 $\varphi$ 把乘积耦合变成加法，这是"分离"的全部技巧。

    **第二步**（逐项取常数）：固定 $y,z$ 让 $x$ 变，第一项只随 $x$ 变而总和恒为零，故 $X_{xx}/X$ 必为常数；同理另两项也为常数。

    **结论**：$\alpha^2+\beta^2+\gamma^2=0$，每个方向是一维常系数方程，其解为三角函数或双曲函数。$\square$

圆柱坐标同理：轴对称时分离常数 $k=0$ 给 $\varphi=A+B\ln\rho$（正是圆柱电容的场），$k\ne0$ 时径向方程是 Bessel 方程 $R_{\rho\rho}+\dfrac1\rho R_\rho+k^2R=0$；带方位角时再加 $\Phi_{\phi\phi}/\Phi=-m^2$。基本解的完备性由 Sturm–Liouville 理论保证，因此"展开成级数"不是猜测而是直接推论。

!!! abstract "定理 4.2（球坐标轴对称通解）"
    与方位角无关的 Laplace 方程解可写成

    $$\varphi(r,\theta)=\sum_{l=0}^{\infty}\left(A_lr^l+B_lr^{-(l+1)}\right)P_l(\cos\theta),$$

    其中 $P_l$ 为 Legendre 多项式，分离常数为 $l(l+1)$。系数由边界值按正交性逐项提取，$\int_{-1}^{1}P_lP_k\,dx=\dfrac{2}{2l+1}\delta_{lk}$。

??? note "推导"
    **要证**：径向解为 $r^l$ 与 $r^{-(l+1)}$，角向解为 $P_l(\cos\theta)$，分离常数为 $l(l+1)$。

    **已知**：(1) 轴对称 Laplace 算子 $\nabla^2\varphi=\dfrac1{r^2}\partial_r(r^2\partial_r\varphi)+\dfrac1{r^2\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta\varphi)$；(2) Legendre 方程 $\dfrac{d}{dx}\big[(1-x^2)\dfrac{dP}{dx}\big]+l(l+1)P=0$。

    **第一步**（分离）：令 $\varphi=R(r)\Theta(\theta)$ 代入并乘以 $r^2/(R\Theta)$，$r$ 项与 $\theta$ 项必须各自为常数，取该常数为 $l(l+1)$：$\dfrac{1}{R}\dfrac{d}{dr}\left(r^2\dfrac{dR}{dr}\right)=l(l+1)$，$-\dfrac{1}{\Theta\sin\theta}\dfrac{d}{d\theta}\left(\sin\theta\dfrac{d\Theta}{d\theta}\right)=l(l+1)$。取正的常数是为让 $\theta$ 方向在 $\theta=0,\pi$ 处有界。

    **第二步**（径向）：$r^2R_{rr}+2rR_r-l(l+1)R=0$，试解 $R=r^p$ 得 $p(p+1)=l(l+1)$，即 $p=l$ 或 $p=-(l+1)$。

    **第三步**（角向）：记 $x=\cos\theta$，角向方程化为 (2)；只有 $l$ 为非负整数时解才在 $x=\pm1$ 有界，这族有界解就是 $P_l(x)$。

    **结论**：径向两个幂次与角向 $P_l$ 相乘、按 $l$ 叠加，即为轴对称通解；$l=0$ 项给 $A_0+B_0/r$，是球对称的库仑项。$\square$

展开系数之所以能逐项定出，是因为 $P_l$ 两两正交：把边界值乘上 $P_k$ 再对 $\cos\theta$ 积分，除 $k=l$ 一项外全部消失。这正是例 1.3 里用 $\sin(n\pi y/a)$ 定系数的同一机制。

## 5. Green 函数与点电荷

唯一性定理保证解唯一却不给算式，镜像法给算式却依赖能反射的几何。Green 函数把两者的经验打包成一个核：它记录"在 $\boldsymbol r_0$ 放一个单位点电荷时，边界如何响应"。有了这个核，任意源、任意边界数据的解都只是一次积分，边界形状的差异全部被吸收进核本身。

!!! abstract "定义 5.1（Dirichlet Green 函数）"
    区域 $V$ 的 Green 函数 $G(\boldsymbol r,\boldsymbol r_0)$ 满足

    $$\nabla_0^2G(\boldsymbol r,\boldsymbol r_0)=-\delta(\boldsymbol r-\boldsymbol r_0),\qquad G(\boldsymbol r,\boldsymbol r_0)=0\ ( \boldsymbol r_0\in S,\ \boldsymbol r\in V),$$

    其中 $\nabla_0^2$ 是对源点 $\boldsymbol r_0$ 的 Laplace 算子。它与点电荷电势的关系是 $\varphi_{\text{点}}=qG/\varepsilon_0$：无界空间中 $G=1/(4\pi|\boldsymbol r-\boldsymbol r_0|)$，半空间 $z>0$ 中 $G$ 就是定理 3.1 的两个分母之差，第二项是镜像电荷的贡献。

!!! abstract "定理 5.1（Green 函数的对称性）"
    Dirichlet Green 函数关于两个自变量对称：$G(\boldsymbol r,\boldsymbol r_0)=G(\boldsymbol r_0,\boldsymbol r)$。

??? note "证明"
    **要证**：$G(\boldsymbol r,\boldsymbol r_0)-G(\boldsymbol r_0,\boldsymbol r)=0$。

    **已知**：(1) $\nabla_s^2G(\boldsymbol r,\boldsymbol s)=-\delta(\boldsymbol s-\boldsymbol r)$，且 $G=0$ 当 $\boldsymbol s\in S$；(2) 第二 Green 恒等式 $\int_V(u\nabla^2v-v\nabla^2u)\,dV=\oint_S(u\partial_nv-v\partial_nu)\,dS$。

    **第一步**（选两个都消失的边界）：取 $u(\boldsymbol s)=G(\boldsymbol r,\boldsymbol s)$、$v(\boldsymbol s)=G(\boldsymbol r_0,\boldsymbol s)$，两者在 $S$ 上都为零，故 (2) 的边界项为零。

    **第二步**（用 delta 收积分）：由 (1)，$\nabla_s^2u=-\delta(\boldsymbol s-\boldsymbol r)$、$\nabla_s^2v=-\delta(\boldsymbol s-\boldsymbol r_0)$，左端化为 $-\int_Vu\,\delta(\boldsymbol s-\boldsymbol r_0)\,dV_s+\int_Vv\,\delta(\boldsymbol s-\boldsymbol r)\,dV_s=-G(\boldsymbol r,\boldsymbol r_0)+G(\boldsymbol r_0,\boldsymbol r)$。

    **结论**：左端为零，故 $G(\boldsymbol r,\boldsymbol r_0)=G(\boldsymbol r_0,\boldsymbol r)$；物理上即"$A$ 处电荷在 $B$ 处产生的电势等于 $B$ 处电荷在 $A$ 处产生的电势"。$\square$

!!! abstract "定理 5.2（Green 表示定理）"
    设 $V$ 内充满真空，$\varphi$ 在 $V$ 内满足 $-\nabla^2\varphi=\rho/\varepsilon_0$，$G$ 为定义 5.1 的 Green 函数，则

    $$\varphi(\boldsymbol r)=\frac{1}{\varepsilon_0}\int_V\rho(\boldsymbol r_0)G(\boldsymbol r,\boldsymbol r_0)\,dV_0-\oint_S\varphi(\boldsymbol r_0)\frac{\partial G}{\partial n_0}\,dS_0 .$$

    第一项是体内源的贡献，第二项是边界数据的贡献；$\partial/\partial n_0$ 为对源点的外法向导数。

??? note "推导"
    **要证**：上式右端等于 $\varphi(\boldsymbol r)$。

    **已知**：(1) 第二 Green 恒等式（定理 5.1 的 (2)）；(2) $-\nabla^2\varphi=\rho/\varepsilon_0$；(3) $G=0$ 于 $S$。

    **第一步**（消去边界上的法向导数）：取 $u=G(\boldsymbol r,\boldsymbol s)$、$v=\varphi(\boldsymbol s)$，边界项中 $u|_S=0$ 使 $u\partial_nv$ 消失，只剩 $-\oint_S\varphi\,\partial_{n}G\,dS$。这一步说明 Dirichlet 条件的妙处：它让一个本来未知的法向导数自动消失。

    **第二步**（左端用 delta 化简）：$\int_V(G\nabla^2\varphi-\varphi\nabla^2G)\,dV=-\dfrac1{\varepsilon_0}\int_V\rho G\,dV+\varphi(\boldsymbol r)$。

    **结论**：令两步相等并移项，即得表示公式。$\square$

半空间的 $G$ 给出一个可核对的能量值：把 $q$ 从无穷远搬到距平面 $d$ 处，它在自己位置感受到的电势只来自感应电荷，等于 $q$ 乘上 $G$ 的规则部分（即去掉 $1/(4\pi|\boldsymbol r-\boldsymbol r_0|)$ 之后剩下的那项），在半空间下为 $\varphi_{\text{ind}}=-q/(8\pi\varepsilon_0d)$；于是总静电能 $W=\frac12q\varphi_{\text{ind}}=-q^2/(16\pi\varepsilon_0d)$，与例 1.1 的数值一致。球外区域的 Green 函数则是定理 3.2 的两项，$G$ 的这个"镜像形式"只对平面、球、柱才写得如此简单。

## 6. 导体系统的电容矩阵

单个导体的电容只是一个数；两个以上导体时，每个导体的电量与**所有**导体的电势都有关：导体 1 的电势升高会推开导体 2 上的电荷。边值问题的方程与边界条件都是线性的，所以这个关系只能是线性的——一组数，也就是矩阵。

!!! abstract "定义 6.1（电容矩阵与电势系数矩阵）"
    设 $n$ 个导体带电 $q_i$、电势 $\varphi_i$（取无穷远为零）。线性性保证存在常数矩阵使

    $$q_i=\sum_{j=1}^{n}C_{ij}\varphi_j,\qquad \varphi_i=\sum_{j=1}^{n}P_{ij}q_j,$$

    分别称 $C=(C_{ij})$ 为**电容矩阵**、$P=C^{-1}$ 为**电势系数矩阵**。$C_{11}$ 用于单个导体时就是孤立电容 $4\pi\varepsilon_0R$；$C_{ii}>0$ 而 $C_{ij}\le0$（$i\ne j$），因为升高别的导体的电势会把电荷从本导体上推走。

!!! abstract "定理 6.1（电容矩阵的对称性与正定性）"
    电容矩阵满足 $C_{ij}=C_{ji}$，且正定：只要 $\varphi$ 不全为零，就有 $W=\frac12\sum_{i,j}C_{ij}\varphi_i\varphi_j=\frac12\sum_iq_i\varphi_i>0$。因此 $C$ 可逆，$P=C^{-1}$ 存在且对称正定。

??? note "证明"
    **要证**：(i) $C_{ij}=C_{ji}$；(ii) 二次型在非零 $\varphi$ 上为正。

    **已知**：(1) $q_i=\sum_jC_{ij}\varphi_j$（定义 6.1）；(2) 由 Green 第二恒等式得到的互易定理 $\sum_iq_i\psi_i=\sum_iq_i^{(\psi)}\varphi_i$（两组导体电荷与电势的交换对称）；(3) 静电能 $W=\frac12\sum_iq_i\varphi_i=\frac{\varepsilon_0}{2}\int_V|\boldsymbol E|^2\,dV$。

    **第一步**（对称性）：取状态 A 为"$\varphi_1=1$、其余电势为零"，其电荷 $q_i=C_{i1}$；状态 B 为"$\psi_2=1$、其余为零"，其电荷 $q_i^{(\psi)}=C_{i2}$。代入 (2) 得 $C_{21}=C_{12}$，交换下标即可推广到任意 $i,j$。

    **第二步**（正定性）：若 $\varphi$ 不全为零，则 $\boldsymbol E=-\nabla\varphi$ 不可能恒为零（否则 $\varphi$ 为常数，由无穷远处为零得 $\varphi\equiv0$），故 (3) 中积分严格为正，即 $W>0$。

    **结论**：$C$ 对称正定，$P=C^{-1}$ 亦然。$\square$

!!! abstract "定理 6.2（两导体系统的互电容）"
    只有两个导体、无第三导体与外加电场时，$C_{11}=C_{22}=-C_{12}=:C>0$，于是 $q_1=-q_2=C(\varphi_1-\varphi_2)$；这个 $C$ 就是通常所说的电容 $C=Q/U$。

??? note "证明"
    **要证**：$C_{11}=C_{22}=-C_{12}$。

    **已知**：(1) $q_1=C_{11}\varphi_1+C_{12}\varphi_2$、$q_2=C_{12}\varphi_1+C_{22}\varphi_2$（定义 6.1 与定理 6.1 的对称性）；(2) 系统孤立时总电荷为零，$q_1+q_2=0$。

    **第一步**（电量守恒对一切 $\varphi$ 成立）：$(C_{11}+C_{12})\varphi_1+(C_{12}+C_{22})\varphi_2=0$ 对任意 $\varphi_1,\varphi_2$ 成立，故两个系数分别为零。

    **第二步**（与电容定义对齐）：令 $\varphi_2=0$，则 $q_1=C_{11}\varphi_1$，即 $C_{11}=q_1/\varphi_1=Q/U$，正是两导体间的电容。

    **结论**：$q_1=C(\varphi_1-\varphi_2)=-q_2$，$C=C_{11}=-C_{12}>0$。$\square$

拿同心球壳核对：内球半径 $R_1$、外球内半径 $R_2$，两球间场强 $E=Q/(4\pi\varepsilon_0r^2)$，电压 $U=\dfrac{Q}{4\pi\varepsilon_0}\big(\dfrac1{R_1}-\dfrac1{R_2}\big)$，故

$$C=\frac{4\pi\varepsilon_0R_1R_2}{R_2-R_1},\qquad C=\begin{pmatrix}C&-C\\-C&C\end{pmatrix}.$$

取 $R_2=2R_1=2R$ 得 $C=8\pi\varepsilon_0R$，恰为孤立球 $4\pi\varepsilon_0R$ 的两倍：外球贴近内球时，等量异号电荷被拉近，储能减半而电容加倍。令 $R_2\to\infty$ 回到 $4\pi\varepsilon_0R_1$。

## 例题

!!! example "例 1.1（接地平面：感应电荷、受力与能量）"
    取 $q=1.0\ \mathrm{nC}$ 位于接地导体面 $z=0$ 上方 $d=1.0\ \mathrm{cm}$ 处。求 $\rho=0$ 与 $\rho=d$ 处的感应面电荷密度、$q$ 所受的力，以及把 $q$ 移到无穷远所需的外力功。

??? note "解答"
    **第一步**（面电荷）：由定理 3.1，$\sigma(0)=-\dfrac{q}{2\pi d^2}=-\dfrac{1.0\times10^{-9}}{2\pi\times10^{-4}}=-1.59\times10^{-6}\ \mathrm{C/m^2}$；$\rho=d$ 时 $\sigma=\sigma(0)/2^{3/2}\approx-5.6\times10^{-7}\ \mathrm{C/m^2}$。

    **第二步**（受力）：$F=\dfrac{q^2}{16\pi\varepsilon_0d^2}=\dfrac{8.99\times10^9\times(10^{-9})^2}{4\times10^{-4}}=2.25\times10^{-5}\ \mathrm{N}$，方向指向平面。

    **第三步**（能量）：$W=-\dfrac{q^2}{16\pi\varepsilon_0d}=-Fd=-2.25\times10^{-7}\ \mathrm{J}$，故外力需做功 $+2.25\times10^{-7}\ \mathrm{J}$。

    **第四步**（核对）：$F$ 与 $W$ 共用分母 $16\pi\varepsilon_0$，必有 $W=-Fd$，而 $2.25\times10^{-5}\times10^{-2}$ 正好给出 $2.25\times10^{-7}$；总感应电荷 $-q=-1.0\ \mathrm{nC}$ 也与定理 3.1 一致。$\square$

!!! example "例 1.2（接地导体球：镜像电荷与受力）"
    半径 $R=5.0\ \mathrm{cm}$ 的接地导体球，球外距球心 $a=10\ \mathrm{cm}$ 处有点电荷 $q=1.0\ \mathrm{nC}$。求镜像电荷、球上总感应电荷与 $q$ 所受的力。

??? note "解答"
    **第一步**（镜像）：$q_0=-qR/a=-0.50\ \mathrm{nC}$，位于球心与 $q$ 的连线上、距球心 $R^2/a=2.5\ \mathrm{cm}$ 处。

    **第二步**（总感应电荷）：紧贴球外的高斯面内电荷即 $q_0$，故球上总感应电荷为 $-0.50\ \mathrm{nC}$。

    **第三步**（受力）：$q$ 与镜像相距 $a-R^2/a=7.5\ \mathrm{cm}$，$F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{|qq_0|}{(7.5\times10^{-2})^2}=\dfrac{8.99\times10^9\times5.0\times10^{-19}}{5.6\times10^{-3}}=8.0\times10^{-7}\ \mathrm{N}$，指向球心。

    **第四步**（用定理 3.2 的闭式核对）：$\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(a^2-R^2)^2}=\dfrac{8.99\times10^9\times10^{-18}\times0.005}{5.6\times10^{-5}}=8.0\times10^{-7}\ \mathrm{N}$，两种算法一致。$\square$

!!! example "例 1.3（分离变量：直角槽的电位分布）"
    两块半无限大接地平板位于 $y=0$ 与 $y=a$，张在 $x>0$；用绝缘隔板把 $x=0$ 处两板之间维持在电位 $V_0$。求槽内电位，并算出 $(x,y)=(a,a/2)$ 处的值。

??? note "解答"
    **第一步**（分离）：由定理 4.1，$y$ 方向须在 $y=0,a$ 处为零，故取振荡解；$x$ 方向须随 $x$ 衰减，故取指数解：

    $$\varphi=\sum_{n=1}^{\infty}b_n\sin\frac{n\pi y}{a}\,e^{-n\pi x/a}.$$

    **第二步**（定系数）：$x=0$ 处 $\varphi=V_0$ 的 Fourier 正弦级数为 $\dfrac{4V_0}{\pi}\big(\sin\dfrac{\pi y}{a}+\dfrac13\sin\dfrac{3\pi y}{a}+\cdots\big)$，故 $b_n=4V_0/(n\pi)$（奇数 $n$），偶数 $n$ 的系数为零。

    **第三步**（数值）：在 $x=a$、$y=a/2$ 处 $\sin(n\pi/2)$ 依次为 $1,-1,1,\ldots$，故

    $$\varphi\approx\frac{4V_0}{\pi}\left(e^{-\pi}-\frac13e^{-3\pi}\right)\approx1.273\times(0.04321-0.00003)V_0\approx0.055V_0 .$$

    **第四步**（核对）：级数在 $y=0,a$ 上逐项为零；$x\to\infty$ 时被首项主导，$\varphi\to0$；$x=0$ 处回到 $V_0$ 的 Fourier 级数。三条边界都对上，由定理 2.1 这就是唯一解。$\square$

## 习题

1. 半径 $R$ 的导体球置于均匀外场 $\boldsymbol E_0=E_0\hat{\boldsymbol z}$ 中，球不接地、净电荷为零。用定理 4.2 求球外电势、表面电荷密度与等效偶极矩，并说明球面场强在何处最大。

2. 点电荷 $q$ 位于相对电容率 $\varepsilon_r$ 的介质（$z>0$）中、距真空界面（$z<0$）为 $d$。求 $q$ 所受的力，判断它被推向界面还是远离界面，并取 $\varepsilon_r=4$、$q=1.0\ \mathrm{nC}$、$d=1.0\ \mathrm{cm}$ 给出数值。

3. 半径 $R$ 的接地导体球壳内部（球腔）在距球心 $a<R$ 处有点电荷 $q$。求腔内电势的镜像表达式、$q$ 所受的力，以及腔壁上的总感应电荷。

??? note "习题答案"
    **1.** 远场要求 $\varphi\to-E_0r\cos\theta$，故 $l=1$ 项 $A_1=-E_0$、其余 $A_l=0$；球面 $\varphi(R,\theta)=0$ 迫使 $B_1=E_0R^3$、其余 $B_l=0$。于是

    $$\varphi=-E_0\left(r-\frac{R^3}{r^2}\right)\cos\theta,\qquad \sigma=3\varepsilon_0E_0\cos\theta .$$

    球面场强 $E_r=3E_0\cos\theta$，在两极（$\theta=0,\pi$）最大、为未扰动场的三倍，在赤道等于零；$\oint\sigma\,dS=0$ 与净电荷为零自洽；等效偶极矩 $p=4\pi\varepsilon_0R^3E_0$。

    **2.** 取 $\varepsilon_1=\varepsilon_r\varepsilon_0$、$\varepsilon_2=\varepsilon_0$，由定理 3.3 得 $q_0=q\dfrac{\varepsilon_r-1}{\varepsilon_r+1}>0$，与 $q$ 同号，故互相排斥：电荷被推向介质深处（高 $\varepsilon$ 的一侧）。力的大小为

    $$F=\frac{q^2(\varepsilon_r-1)}{16\pi\varepsilon_r\varepsilon_0(\varepsilon_r+1)d^2}=3.4\times10^{-6}\ \mathrm{N},$$

    与直接代入 $\dfrac{1}{4\pi\varepsilon_r\varepsilon_0}\dfrac{qq_0}{(2d)^2}$ 所得相同。

    **3.** 镜像电荷 $q_0=-qR/a$ 位于距球心 $R^2/a>R$ 处（腔外），腔内电势为

    $$\varphi=\frac{1}{4\pi\varepsilon_0}\left[\frac{q}{|\boldsymbol r-\boldsymbol r_0|}-\frac{(R/a)q}{|\boldsymbol r-\frac{R^2}{a^2}\boldsymbol r_0|}\right],$$

    它与定理 3.2 同源，靠同一几何恒等式在 $r=R$ 上取零。$q$ 与镜像相距 $(R^2-a^2)/a$，力的大小 $\dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2Ra}{(R^2-a^2)^2}$，方向指向最近的腔壁；腔壁总感应电荷为 $-q$，因为导体内部场强为零，腔内电荷的场线必须全部终止在腔壁上。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：本页的前置，给出 $\varphi$、$\boldsymbol E$ 与导体静电平衡。

- [稳恒电流与磁场](magnetostatics.md)：磁场边值问题与这里的标量势问题同构，矢量势的处理可对照阅读。

- [多极展开与电介质](multipoles-dielectrics.md)：偶极矩、极化与介质界面的进一步讨论。

- [电磁学索引](index.md)：本区三个知识点的总览与阅读顺序。
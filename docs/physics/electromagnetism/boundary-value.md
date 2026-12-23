# 静电场的边值问题：唯一性与镜像法

当导体附近的感应电荷分布未知、边界只给「表面等势」「总电量固定」这类信息时，静电场问题不能再由电荷直接积分，而要写成 Poisson 方程与 Laplace 方程的边值问题（boundary value problem）。本页是这条支线的总览：唯一性定理把「求解方程」换成「构造并检验」，镜像/Green 与分离变量两条路线则按边界几何分工。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（高斯定理、电势、导体静电平衡与电容）；[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（Laplace 方程与定解条件）
    - 后续：先读[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) 建立边界条件与唯一性定理，再按[镜像法与 Green 函数](boundary-value-images-green.md)、[分离变量与电容矩阵](boundary-value-separation-capacitance.md) 的阅读顺序展开；两条构造路线都以唯一性定理收尾。

## 本页内容

这条支线的全部工作分三步：写方程与边界条件、证明解至多一个、按几何选一种构造。三页按这个顺序展开：第一页给表述与唯一性定理，后两页各给一条构造路线，最后一页把多导体系统压缩成矩阵。各页的定理与证明都在对应页内展开，这里只交代分工与路线，不重复结论。

| 页面 | 主要内容 |
| :--- | :--- |
| [边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) | Poisson 与 Laplace 方程、Dirichlet（给定电势）/Neumann（给定法向导数）/混合（部分边界给电势、其余给法向导数）边界条件、孤立导体的等势与总电量条件、Neumann 数据的相容性、Dirichlet 与 Neumann 唯一性定理 |
| [镜像法与 Green 函数](boundary-value-images-green.md) | 接地平面、接地导体球、平面介质界面的镜像电荷，Dirichlet Green 函数（边界对单位点源的响应）的对称性，以及 Green 表示定理 |
| [分离变量与电容矩阵](boundary-value-separation-capacitance.md) | 直角、圆柱、球坐标的分离变量与正交性定系数，电容矩阵的对称正定与两导体互电容 |

三页共用一句判据：区域内由源决定，边界上由边界数据决定；任一构造只要在区域内满足方程、奇点位置与强度正确、在边界上满足给定数据，由唯一性定理它就是真解。所以这条支线上的「求解」多半是「先猜一个构造，再检验它」。

全页共用以下记号：

- $\varphi$ 为电势（electric potential），$\boldsymbol E$ 为电场强度（electric field strength），$\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$ 为真空电容率（vacuum permittivity）。
- $V$ 为待求区域，$S=\partial V$ 为其边界，$\hat{\boldsymbol n}$ 为 $S$ 上由 $V$ 指向外部的单位法向，$\partial_n\varphi=\nabla\varphi\cdot\hat{\boldsymbol n}$ 为法向导数；$\nabla^2$ 为 Laplace 算子。
- $\sigma$ 为面电荷密度，$Q$ 为 $V$ 内总自由电荷；$\boldsymbol D$ 为电位移（electric displacement），$D_n=\boldsymbol D\cdot\hat{\boldsymbol n}$。

## 怎么选路线

选路线先回答两个问题：边界是不是规则导体面或介质界面，决定镜像法能不能用；边界给的是电势（Dirichlet 条件）还是法向导数（Neumann 条件），决定唯一性定理以哪种形式出场。纯 Neumann 数据还要先满足相容性条件，通过后解也只差一个常数。

- **能反射就走镜像或 Green**：边界是平面、球面或圆柱面，且存在一组位于待求区域外的虚拟电荷把边界条件精确抵消时，走[镜像法与 Green 函数](boundary-value-images-green.md)。只需验一个面，感应电荷的分布不必算出；球不接地时再补一个球心电荷以满足总电量约束。
- **不能反射就走分离变量**：边界被绝缘缝分成几段、半截接地半截加电压，或几何虽规则、但数据无法由有限个镜像电荷抵消时，走[分离变量与电容矩阵](boundary-value-separation-capacitance.md)。把解展开成基本解的叠加，用正交性逐个定系数。
- **只要通式就走 Green 表示**：边界形状任意时，镜像点电荷推广为 Green 函数，边界形状全部吸收进核，解写成体内源与边界数据的两个积分；核本身仍需按几何求。
- **导体不止一个就打包成矩阵**：每个导体的电量都与其他导体的电势线性相关；把这组关系写成电容矩阵，等效电容再从矩阵元里读出。

| 边界与数据 | 首选路线 | 入口 |
| :--- | :--- | :--- |
| 接地或恒压的平面、球面、圆柱面 | 镜像电荷 + 唯一性定理 | [镜像法与 Green 函数](boundary-value-images-green.md) |
| 两侧电容率不同的平面介质界面（无自由面电荷） | 两侧各配有效电荷，核对 $\varphi$ 与 $D_n$ 连续 | [镜像法与 Green 函数](boundary-value-images-green.md) |
| 分段电位、槽或管内的混合边界 | 按坐标展开，正交性定系数 | [分离变量与电容矩阵](boundary-value-separation-capacitance.md) |
| 多个导体、要求等效电容 | 写电容矩阵 | [分离变量与电容矩阵](boundary-value-separation-capacitance.md) |

两条路线并不互斥：球外的场既能用镜像电荷写出，也能用 Legendre 级数展开，前者更直接，边界只给一段时后者才用得上。选定路线后按三项核对收尾：

- 区域内是否满足方程、奇点是否只有给定的源；
- 边界数据是否逐点满足（介质界面同时核对 $\varphi$ 与 $D_n$）；
- 是否用唯一性定理说明解至多一个，Neumann 数据是否已核对 $\oint_S\partial_n\varphi\,dS=-Q/\varepsilon_0$。

含镜像电荷的表达式只对待求区域内的场有效，不能拿去算导体内部或区域外的场；纯 Neumann 情形解只差一个常数，这两点都不因构造路线而变。

## 例题

!!! example "例 1（唯一性定理：腔内无场，放入电荷后内壁带多少电）"
    接地导体壳内的一个球形空腔 $V$。先设 $V$ 内无自由电荷，说明 $\varphi\equiv0$。再把 $q=1.0\ \mathrm{nC}$ 的点电荷放入腔内，说明零场结论为何失效，并求腔内壁的总感应电荷。

??? note "解答"
    **第一步**（用唯一性定理）：$V$ 内无源，$\nabla^2\varphi=0$；腔壁是接地导体的内表面，$\varphi|_S=0$。常函数 $\varphi\equiv0$ 满足方程与边界条件；由[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) 的定理 5.1（Dirichlet 唯一性定理），解至多一个，故 $V$ 内 $\varphi\equiv0$，$\boldsymbol E=\boldsymbol0$，内表面面电荷密度 $\sigma=\varepsilon_0\partial_n\varphi=0$。
    
    **第二步**（失效的原因）：放入 $q$ 后腔内出现源，零函数不再满足 Poisson 方程；唯一性定理仍然成立，但它的解不再取零。
    
    **第三步**（内表面总电荷）：取导体内紧贴腔壁的闭合面，导体内 $\boldsymbol E=\boldsymbol0$，通过它的电通量为零，故所围的 $q$ 与内表面总感应电荷 $Q_{\text{内}}$ 之和为零，$Q_{\text{内}}=-q=-1.0\ \mathrm{nC}$；这个总电荷与腔内电荷的具体位置无关。
    
    **第四步**（与镜像法衔接）：解这个腔问题时，镜像电荷必须放在腔外，这是[镜像法与 Green 函数](boundary-value-images-green.md) 的定义 1.1 所要求的；镜像电荷只是构造腔内场的虚拟电荷，其电量一般不等于腔壁上的总感应电荷。 $\square$

!!! example "例 2（三种边界信息，三条路线）"
    对同一半径 $R$ 的球面，考虑三种情形：(a) 球接地，球外距球心 $a>R$ 处有点电荷 $q$；(b) 球绝缘，带总电量 $Q_T$；(c) 球面被赤道处一圈绝缘缝分成两个半球，上半球接恒压源 $V_0$，下半球接地，球内无电荷。分别写出边界条件类型，指出唯一性定理以哪条形式出场，并说明该走哪条路线。

??? note "解答"
    (a) 球面电势被外部钉在零，$\varphi|_S=0$，是 Dirichlet 条件；球外给定点电荷 $q$，球上感应电荷待求，应在球内放镜像电荷。用[镜像法与 Green 函数](boundary-value-images-green.md) 的定理 3.1，镜像电量 $-qR/a$ 位于球内、球心与 $q$ 的连线上、距球心 $R^2/a$ 处；验球面电势为零后，由 Dirichlet 唯一性定理收尾。
    
    (b) 球面仍等势，但电势值 $C$ 未知，另加总电量约束 $\oint_{S_c}\sigma\,dS=Q_T$（$S_c$ 为球面），属[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) 定义 2.2 的等势 + 总电量条件。给定 $C$ 后是 Dirichlet 问题，唯一性定理保证解唯一；做法是先按接地球求镜像，再在球心补电荷 $Q_T+qR/a$，使球上总电量等于 $Q_T$，球面电势随之为 $C=(Q_T+qR/a)/(4\pi\varepsilon_0R)$。
    
    (c) 上半球与下半球分别给定电势，是分段 Dirichlet 条件；数据在赤道处跳变，有限个镜像电荷无法表示，镜像法不适用。球内无源，$\varphi$ 满足 Laplace 方程；由 Dirichlet 唯一性定理，只要级数构造在边界上收敛到分段数据，它就是唯一解。用[分离变量与电容矩阵](boundary-value-separation-capacitance.md) 的球坐标展开（定理 2.1）逐项定系数。 $\square$

## 相关页面

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：磁介质界面上磁感应强度法向分量与磁场强度切向分量连续的条件，与这里的 $\varphi$、$D_n$ 条件平行，可对照阅读。
- [多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)：偶极矩、极化与介质界面的进一步讨论，衔接镜像法中的平面介质界面问题。
- [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)：把这里的椭圆型方程换成波动方程，是边值问题思路的时变推广。
- [分离变量法](../../math/math-physics/separation.md)：直角、圆柱、球坐标下分离变量的完整推导，与分离变量路线配套。
- [电磁学](index.md)：本区各页的总览与阅读顺序。

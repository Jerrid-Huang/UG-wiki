# 静电场的边值问题：唯一性与镜像法

本页是「静电场的边值问题」支线的总览：当感应电荷分布未知、边界只给「表面等势」「总电量固定」这类信息时，问题怎样写成 Poisson 方程与 Laplace 方程的边值问题，唯一性定理凭什么把「求解」换成「构造并检验」，以及按边界几何分出的镜像/Green 与分离变量两条构造路线各在哪一页讲透。方程与边界条件的分类、唯一性定理的证明见[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)。

!!! tip "前置与后续"
    - 前置：[静电场](electrostatics.md)（高斯定理、电势、导体的静电平衡与电容）；[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（Laplace 方程与分离变量）
    - 后续：先读[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)，再按[镜像法与 Green 函数](boundary-value-images-green.md)、[分离变量与电容矩阵](boundary-value-separation-capacitance.md) 展开；[稳恒电流与磁场](magnetostatics.md) 的磁场边值问题与此处同构，[麦克斯韦方程组与电磁波](maxwell-waves.md) 把这里的椭圆型方程换成波动方程

## 本页内容

边值问题的全部工作分三步：写方程与边界条件、证明解至多一个、再按几何选一种构造。下面三页按这个顺序展开：第一页给表述与唯一性定理，后两页各给一条构造路线，最后一页把多导体系统压缩成矩阵。

| 页面 | 主要内容 |
| :--- | :--- |
| [边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) | Poisson 与 Laplace 方程、Dirichlet/Neumann/混合条件、Neumann 数据的相容性、Dirichlet 与 Neumann 唯一性定理 |
| [镜像法与 Green 函数](boundary-value-images-green.md) | 接地平面、接地导体球、平面介质界面的镜像电荷，Dirichlet Green 函数的对称性，以及 Green 表示定理 |
| [分离变量与电容矩阵](boundary-value-separation-capacitance.md) | 直角、圆柱、球坐标的分离变量与正交性定系数，电容矩阵的对称正定与两导体互电容 |

三页的共同骨架只有一句：区域内由源决定，边界上由边界数据决定。任何一条路线给出的表达式，只要能同时满足这两件事，就已经是真解。

边界条件的类型决定了信息够不够：Dirichlet 给足了解，纯 Neumann 只定到常数、且数据还要与体内电荷相容。这一点在[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) 一开始就讲清，后面两页的所有构造都默认它成立。

## 怎么选路线

选哪条路线只看一件事：边界能不能"反射"——存在一组虚拟电荷使边界上的条件被精确抵消。

- 边界是平面、球面、圆柱面时，走[镜像法与 Green 函数](boundary-value-images-green.md)：在区域外放虚拟电荷，验一个面就收工，感应电荷的分布根本不用算。
- 边界是"半截接地、半截加电压"的槽或管时，反射无从下手，走[分离变量与电容矩阵](boundary-value-separation-capacitance.md)：把解展开成基本解的叠加，用正交性逐个定系数。
- 边界形状任意、只想要一个通式时，走 [镜像法与 Green 函数](boundary-value-images-green.md)：边界形状全部被吸收进核，解写成体内源与边界数据的两个积分。
- 导体不止一个时，无论用哪条路线，最终都把线性响应打包成[电容矩阵](boundary-value-separation-capacitance.md)，再从中读出等效电容。
- 两条路线并不互斥：球外的场既能用镜像电荷写出，也能用 Legendre 级数展开，前者快、后者在边界只给一半时才用得上。

选路线之前先回答两个问题：边界是不是规则的导体面或介质界面？边界数据是电势还是电荷？第一个问题决定镜像法是否可用，第二个问题决定唯一性定理以 Dirichlet 还是 Neumann 的形式出场。

## 例题

!!! example "例 1（唯一性定理的三行用法：腔内无场）"
    接地导体壳把区域 $V$ 与外界隔开，$V$ 内没有自由电荷。说明 $V$ 内 $\varphi\equiv0$。

??? note "解答"
    常函数 $\varphi\equiv0$ 在 $V$ 内满足 Laplace 方程、在边界 $S$ 上取零；由[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) 中的唯一性定理，解至多一个，故 $V$ 内电势恒为零，于是 $\boldsymbol E=\boldsymbol0$，壳内表面也没有电荷分布。$\square$

    反过来看：把点电荷放进腔内，边界仍是零电位，但体内出现了源，此时零函数不再是解——零场结论依赖"腔内无源"这个前件。这一点正是[镜像法与 Green 函数](boundary-value-images-green.md) 处理腔体问题时把镜像电荷放到腔外去的理由。

!!! example "例 2（边界条件的辨认）"
    三个情境：(a) 半径 $R$ 的球接地；(b) 同一球绝缘，带总电量 $Q_T$；(c) 球外的无穷大平面给定面电荷密度 $\sigma_0$。分别写出对应的边界条件类型。

??? note "解答"
    (a) 电势被外部钉在零，$\varphi|_S=0$，属 Dirichlet 条件。(b) 电势在球面上是待定常数，另加总电量约束 $\oint_S\sigma\,dS=Q_T$，属"等势 + 总电量"，比纯 Dirichlet 多一个待定量、也多一个约束。(c) 由 $E_n=\sigma/\varepsilon_0$ 与 $E_n=-\partial_n\varphi$ 得 $\partial_n\varphi=-\sigma_0/\varepsilon_0$，属 Neumann 条件；它只有与体内电荷相容时才有解。$\square$

    三者的差别不在"哪个量被给定"，而在"被给定的量是否与体内的源自洽"：Dirichlet 数据永远相容，Neumann 数据要先过一遍散度定理这道关。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：$\varphi$、$\boldsymbol E$、导体静电平衡与电容的定义都在该页，本页的前置。

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：磁场边值问题与这里的标量势问题同构，矢量势的处理可对照阅读。

- [多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)：偶极矩、极化与介质界面的进一步讨论，与介质界面上的镜像问题衔接。

- [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)：椭圆型方程、定解条件与分离变量的数学背景。

- [分离变量法](../../math/math-physics/separation.md)：直角、圆柱、球坐标下分离变量的完整推导，本页两条路线的数学工具。

- [电磁学索引](index.md)：本区各页的总览与阅读顺序。

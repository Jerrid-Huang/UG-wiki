# 导体、电容与静电场能量

静电场中的导体与电介质会把外场重新安排：自由电荷移到表面，极化电荷在介质中成对出现。本页关注其中可计算的部分——导体表面电荷与尖端场、空腔屏蔽、典型电容器的电容、串并联与超级电容器、电介质的极化机制与铁电/压电，以及点电荷系统与电场的能量。基础定义、高斯定理与电势见[静电场](electrostatics.md)，这里从那些结论继续。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md) 给出场强、电势、高斯定理和导体平衡的基本结论；[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) 提供屏蔽分析所需的唯一性。
    - 后续：[分离变量与电容矩阵](boundary-value-separation-capacitance.md) 把单个电容推广为多导体的电容矩阵；[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md) 系统处理极化与介质中的宏观方程；[稳恒电流与磁场](magnetostatics.md) 转入电流与磁场。

## 1. 静电平衡与导体表面电荷

金属中有大量可自由移动的电子。带电或置于外电场后，自由电荷迅速重新分布，直到宏观电荷分布不再变化、内部不再有宏观电流，这一状态称为静电平衡。

!!! abstract "定义 1.1（静电平衡）"
    导体中的自由电荷宏观分布不随时间变化，即 $\partial\rho/\partial t\equiv0$，且导体内部 $\boldsymbol E=\boldsymbol 0$；导体整体为等势体，表面为等势面。自由电荷重排的弛豫时间对常见金属约为 $10^{-14}\,\mathrm s$，表面电荷层只有若干原子厚。

孤立导体表面电荷的分布由导体的形状唯一确定。定性上，凸起处的曲率半径小、面电荷密度大，平坦处的曲率半径大、面电荷密度小；但除特殊形状外，$\sigma$ 与曲率半径并没有统一的单值函数关系。

!!! abstract "定理 1.1（椭球导体的面电荷分布）"
    半轴为 $a,b,c$、总电荷为 $Q$ 的椭球导体 $\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$，其表面面电荷密度为

    $$\sigma=\frac{Q}{4\pi abc}\left(\frac{x^2}{a^4}+\frac{y^2}{b^4}+\frac{z^2}{c^4}\right)^{-1/2}.$$

    当 $a=b=c=R$ 时还原为 $\sigma=Q/(4\pi R^2)$；长轴端点 $(a,0,0)$ 处 $\sigma=Q/(4\pi bc)$，轴比越大该处场强越强，这就是尖端效应的几何根源。

导体表面外侧的场强为 $E=\sigma/\varepsilon_0$，方向沿外法向。当此场强足以使空气分子电离时，尖端首先放电：电量较小、尖端较细时多为局域的电晕放电，电量与电压较高时则形成贯穿放电通道的火花放电。避雷针利用的正是尖端强场率先击穿空气，把云地间的电荷引向大地。

## 2. 静电屏蔽与静电应用

把导体挖成空腔，空腔内部可以完全不受外场影响；反过来，腔内的电荷也可以被限制在壳内。这种由导体感应电荷造成的隔离就是静电屏蔽。

!!! abstract "定理 2.1（空腔导体的屏蔽）"
    设导体壳总电荷为 $Q$，壳外没有其他带电体，则：(1) 腔内无电荷时，腔内场强处处为零；(2) 腔内有电荷 $q$ 时，内表面总电荷为 $-q$，外表面总电荷为 $Q+q$；(3) 壳外场只由总电荷 $Q+q$ 与外壳形状决定，与腔内电荷的位置和分布无关；(4) 把壳接地后，外表面电荷为零、壳外场强为零，而腔内场强不变。

??? note "证明"
    **要证**：定理 2.1 的四条结论。
    **已知**：(1) 静电平衡导体的内部场强为零、整体等势（定义 1.1）；(2) 高斯定理；(3) 无电荷区域中 Laplace 方程的解由边界值唯一确定（[唯一性定理](boundary-value-formulation.md)）；(4) 电荷守恒。
    **第一步**（内表面）：在导体内部取包围空腔的闭合曲面，面上 $\boldsymbol E=\boldsymbol 0$；高斯定理给出 $q+q_{\text{内}}=0$，故 $q_{\text{内}}=-q$；腔内无电荷时 $q_{\text{内}}=0$。
    **第二步**（外表面）：由电荷守恒 $q_{\text{内}}+q_{\text{外}}=Q$，得 $q_{\text{外}}=Q+q$。
    **第三步**（腔内屏蔽）：腔内无电荷时，腔壁是等势面且腔内满足 Laplace 方程，边界值为常数；由 (3) 解只能为常数，故腔内 $\boldsymbol E=\boldsymbol 0$。
    **第四步**（接地）：接地令外壳电势与无穷远同为零。壳外无其他带电体，外区域两个边界值全为零，由 (3) 得壳外 $\boldsymbol E=\boldsymbol 0$，于是 $q_{\text{外}}=0$；接地只把腔壁电势平移一个常数，腔内场强不变。
    **结论**：四条结论成立。 $\square$

静电应用大体沿两个方向展开：控制电荷分布以形成需要的电场，或利用尖端强场完成电离和搬运。场致发射（场离子）显微镜把直径约 $100\,\mathrm{nm}$ 的针尖置于含少量氦气的真空泡中，在针尖与荧光屏之间加高压；氦原子在针尖附近被强场电离，正离子沿场线飞向荧光屏，亮点分布给出针尖表面原子的排列。范德格拉夫起电机用传送带把电荷经针尖放电不断送到空心导体球上，球电势可升到约 $10^7\,\mathrm V$；作为静电加速器时，它把注入的带电粒子加速到 $2\text{--}5\,\mathrm{MeV}$，束流约 $10\text{--}100\,\mu\mathrm A$。

静电复印用光导体（如硒薄膜）在暗处高阻、见光后电阻率骤降的特性，把原稿光像转成鼓面上的静电潜像，再由带电墨粉显影并转印。静电除尘使废气中的尘粒带电后移向极性相反的电极；静电喷漆使涂料带负电、工件接地（电压可达 $0\text{--}120\,\mathrm{kV}$），靠电场力均匀附着。静电测量面对高电压、微电流：法拉第圆筒的内外两层绝缘、外层接地，内层电势给出的电量与筒内电荷的位置和分布无关，只测总电荷。高压带电作业使用的金属丝网均压服也是一种可穿戴的屏蔽壳。

## 3. 导体电容与典型电容器

孤立导体的电势与电量成正比；用第二个导体靠近或包围它时，感应电荷会改变电势差，因此把一个导体接地屏蔽起来，才能让 $U$ 只与电量成正比。这正是电容器的基本构造思想。

!!! abstract "定义 3.1（导体与电容器的电容）"
    两个导体分别带 $\pm Q$、电势差为 $U$ 时，定义其电容 $C=Q/U$；孤立导体取无穷远为零电势时同样有 $q=CU$。$C$ 由导体形状、相对位置与介质决定，单位为法拉 $\mathrm F=\mathrm{C/V}$，常用 $\mathrm{pF}=10^{-12}\,\mathrm F$ 与 $\mathrm{\mu F}=10^{-6}\,\mathrm F$。$1\,\mathrm F$ 的孤立导体球半径约为 $9\times10^9\,\mathrm m$，比地球半径 $6.4\times10^6\,\mathrm m$ 大得多。

!!! abstract "定理 3.1（典型电容器的电容）"
    忽略边缘效应或取无穷长近似时：平行板（面积 $S$、间距 $d$）$C=\varepsilon_0\varepsilon_rS/d$；同心球（半径 $R_A<R_B$）$C=4\pi\varepsilon_0\varepsilon_rR_AR_B/(R_B-R_A)$；同轴圆筒（长 $L$、半径 $R_A<R_B$）$C=2\pi\varepsilon_0\varepsilon_rL/\ln(R_B/R_A)$；孤立球（半径 $R$）$C=4\pi\varepsilon_0R$。前三式已把充满其间的介质记为 $\varepsilon_r$；孤立球为真空中的结果。令 $d=R_B-R_A\ll R_A$，同心球与同轴圆筒都退化为平行板公式。

多个导体同时存在时，每个导体的电势是所有导体电量的线性函数：

$$U_i=\sum_j p_{ij}q_j,\qquad q_i=\sum_j C_{ij}U_j,$$

其中 $p_{ij}$ 为电势系数，$C=P^{-1}$ 为电容系数（电容矩阵），两者都对称。也可写成部分电容形式 $q_i=C_{ii}^{(p)}U_i+\sum_{j\ne i}C_{ij}^{(p)}(U_i-U_j)$：$C_{ij}^{(p)}=-C_{ij}\ge0$（$i\ne j$）是导体 $i,j$ 之间的部分电容，$C_{ii}^{(p)}=\sum_j C_{ij}$ 是导体 $i$ 对参考点（如大地）的部分电容。空间任意两个导体之间都有电容，但只有用导体壳完善屏蔽的导体组才有 $U$ 与 $Q$ 的单一比例关系，才便于作电容器使用。对称性与正定性见[分离变量与电容矩阵](boundary-value-separation-capacitance.md)。电容式触摸屏正是利用手指与导电层之间分布电容的变化来定位触摸点的。

## 4. 电容器联结与超级电容器

电容器可以串联或并联。串联时电荷相同而电压相加，因此耐压提高、电容减小；并联时电压相同而电量相加，因此电容增大。

!!! abstract "定理 4.1（串并联等效电容）"
    若 $n$ 个电容器串联，等效电容满足 $\frac1C=\sum_{i=1}^n\frac1{C_i}$；若并联，则 $C=\sum_{i=1}^nC_i$。

串联的优点在于分压，但一只电容器若被击穿短路，其余电容上的电压会突然升高，可能引起连锁击穿，所以串联组要留有足够的耐压裕度。并联不提高耐压，却能获得较大的电容。

超级电容器利用电极与电解液界面上的双电层：外加电压使正、负电荷在厚度不足 $1\,\mathrm{nm}$ 的两个界面层上分开。多孔碳的比表面积可达 $2000\,\mathrm{m^2/g}$，加上极薄的电荷分离距离，使单个器件的电容达到法拉甚至数千法拉；充放电是电荷的物理吸附与脱附，不伴随化学反应，循环性能稳定。电解液在高电压下会分解，因此单体工作电压有限，常将多个单体串联组成数百伏的组件。

## 5. 电介质极化、铁电与压电

电介质不导电，其电荷被束缚在原子或分子范围内。外电场使正负电荷中心相对位移，或使有极分子的偶极矩转向，于是介质表面与内部出现束缚电荷。按微观机制可分为三类：

**取向极化**出现在有极分子（如 $\mathrm{H_2O}$、$\mathrm{HCl}$）中：永久偶极矩受热运动扰乱，在外场中略转向场方向，温度升高会削弱它；**电子位移极化**出现在无极性分子（如 $\mathrm{O_2}$、$\mathrm{N_2}$、$\mathrm{CO_2}$）中：电子云相对原子核偏移而出现沿场的感应电矩，响应很快，在高频场中仍存在；**离子位移极化**则来自离子晶体中正、负离子的相对位移。取向极化通常比电子位移极化强约一个数量级。

极化强度 $\boldsymbol P$ 是单位体积的电偶极矩；线性各向同性介质中 $\boldsymbol P=\varepsilon_0\chi_e\boldsymbol E$，$\varepsilon_r=1+\chi_e$（相对电容率，也常称相对介电常数）。极化电荷产生与外场反向的退极化场，使介质中的总场减弱。对垂直场方向的无限大介质平板，退极化场 $\boldsymbol E'=-\boldsymbol P/\varepsilon_0$，故总场 $E=E_0/\varepsilon_r$；充满介质后电容 $C=\varepsilon_rC_0$。

!!! abstract "定理 5.1（均匀极化球内的退极化场）"
    半径为 $R$、极化强度 $\boldsymbol P$ 均匀的介质球置于真空中，球面束缚电荷密度为 $\sigma_b=\boldsymbol P\cdot\boldsymbol n=P\cos\theta$（$\theta$ 为 $\boldsymbol P$ 与外法向的夹角）。球内的退极化场均匀，为

    $$\boldsymbol E'=-\frac{\boldsymbol P}{3\varepsilon_0}.$$

??? note "推导"
    **要证**：均匀极化球内的退极化场为 $\boldsymbol E'=-\boldsymbol P/(3\varepsilon_0)$。
    **已知**：(1) 极化面电荷密度 $\sigma_b=\boldsymbol P\cdot\boldsymbol n$；(2) 均匀带电球内场 $\boldsymbol E=\rho\boldsymbol r/(3\varepsilon_0)$（球对称与高斯定理）；(3) 场强叠加原理。
    **第一步**（等效为两个带电球）：极化球可看作两个半径 $R$、电荷密度 $\pm\rho$、球心相距 $\boldsymbol d$ 的均匀带电球，令 $\rho\boldsymbol d=\boldsymbol P$ 且 $\boldsymbol d\to\boldsymbol 0$。两球重叠处电荷抵消，只在表面薄层留下 $\sigma_b=\pm\rho d\cos\theta=P\cos\theta$，与极化面电荷等效。
    **第二步**（叠加内场）：取正电球心在 $\boldsymbol d/2$、负电球心在 $-\boldsymbol d/2$，球内一点 $\boldsymbol r$ 处

    $$\boldsymbol E'=\frac{\rho(\boldsymbol r-\boldsymbol d/2)}{3\varepsilon_0}-\frac{\rho(\boldsymbol r+\boldsymbol d/2)}{3\varepsilon_0}=-\frac{\rho\boldsymbol d}{3\varepsilon_0}=-\frac{\boldsymbol P}{3\varepsilon_0}.$$

    **第三步**（均匀性）：结果与 $\boldsymbol r$ 无关，故退极化场在整个球内均匀且反平行于 $\boldsymbol P$。
    **结论**：$\boldsymbol E'=-\boldsymbol P/(3\varepsilon_0)$。 $\square$

实际介质的相对电容率跨度很大：干燥空气约 $1.0006$，聚乙烯 $2.3$，云母 $6$，蒸馏水 $81$，钛酸钡陶瓷可达 $10^3$ 量级；介电强度则限定绝缘电压，例如空气的击穿场强约 $3\text{--}5\,\mathrm{kV/mm}$、云母约 $80\,\mathrm{kV/mm}$。集成电路用低 $K$ 介质（$K<2.2$ 量级）降低层间电容、串扰和功耗，用高 $K$ 介质提高栅电容（$\mathrm{HfO_2}$ 约 $21$、$\mathrm{Ta_2O_5}$ 约 $25\text{--}50$、BST 约 $180$、PZT 约 $400\text{--}800$）。

具有自发极化的电介质是铁电体：其自发极化可随外场反向，在交变场中出现电滞回线，内部形成电畴；温度高于居里点时自发极化消失，材料恢复为普通电介质，钛酸钡的居里点约为 $120^\circ\mathrm C$。某些各向异性晶体在机械力作用下形变并在表面出现极化电荷，称为压电效应，其逆效应为逆压电效应（外加电场使晶体产生形变）；石英（$\mathrm{SiO_2}$ 晶体）是压电体但不是铁电体。压电材料用于传感器、超声换能器、稳频振荡器与隧道显微镜的微位移扫描。

## 6. 静电场的能量

点电荷体系的静电能是把它从无穷远逐个搬到指定位置所需的外力功。先看两个电荷，再推广到多个与连续分布。

!!! abstract "定理 6.1（点电荷系统的相互作用能）"
    $N$ 个静止点电荷 $q_i$ 位于 $\boldsymbol r_i$，$U_i$ 为其余电荷在 $\boldsymbol r_i$ 处产生的电势，则互能为

    $$W_{\text{互}}=\frac12\sum_{i=1}^Nq_iU_i=\frac{1}{8\pi\varepsilon_0}\sum_{i=1}^N\sum_{j\ne i}\frac{q_iq_j}{r_{ij}}.$$

    此式只含相互作用能；点电荷自能发散，不在此定义之中。

??? note "证明"
    **要证**：上述两式。
    **已知**：(1) 点电荷电势 $U=q/(4\pi\varepsilon_0r)$；(2) 静电力做功与路径无关、势能可叠加；(3) 把 $q$ 从无穷远移到电势为 $U$ 处需做功 $qU$。
    **第一步**（两电荷）：先移入 $q_1$ 不做功；再移入 $q_2$ 时需做功 $q_2U_{21}=q_1q_2/(4\pi\varepsilon_0r_{12})$，这就是两电荷的相互作用能。
    **第二步**（对称与次序无关）：由 $q_2U_{21}=q_1U_{12}=q_1q_2/(4\pi\varepsilon_0r_{12})$，它可写成 $\frac12(q_1U_{12}+q_2U_{21})=\frac12(q_1U_1+q_2U_2)$，与先移哪一个无关。
    **第三步**（$N$ 个电荷）：逐个移入时，第 $i$ 个电荷只与已移入的电荷相互作用；把所有这些贡献相加，每一对无序电荷恰被计一次；这与上式右侧的双重求和除 $2$ 相同，故得两式。
    **结论**：互能公式成立。 $\square$

连续分布时把求和换成体积分或面积分，且 $U$ 取总电势：

$$W_e=\frac12\int_V\rho(\boldsymbol r)U(\boldsymbol r)\,dV=\frac12\int_S\sigma(\boldsymbol r)U(\boldsymbol r)\,dS.$$

多个带电体时静电能分成自能与互能，连续带电体两者都有；点电荷模型只保留互能。还要区分静电能与外场中电荷的电势能：前者的能量属于电场本身，后者的变化由外场对给定电荷的作用决定。

!!! abstract "定理 6.2（电容器的储能与场能密度）"
    电容器两板带 $\pm Q$、电压 $U$ 时，$W=\frac12QU=\frac{Q^2}{2C}=\frac12CU^2$；两板带电量不等时改用 $W=\frac12\sum_iU_iQ_i$。电场能量密度为

    $$u=\frac12\boldsymbol D\cdot\boldsymbol E=\frac12\varepsilon_0\varepsilon_rE^2,\qquad W_e=\int_Vu\,dV,$$

    积分遍及电场存在的全部空间。

??? note "推导"
    **要证**：电容器的 $W$ 与 $u$ 两式。
    **已知**：(1) 连续带电体的能量公式（定理 6.1 之后）；(2) 平行板中 $E=U/d$、$D=\varepsilon_0\varepsilon_rE$、$C=\varepsilon_0\varepsilon_rS/d$；(3) $\boldsymbol E=-\nabla\varphi$、$\nabla\cdot\boldsymbol D=\rho$，以及无穷远边界项为零。
    **第一步**（电容储能）：两板为等势面 $U_1,U_2$，电量 $Q_1=Q,Q_2=-Q$，$U_1-U_2=U$；连续公式给 $W=\frac12(QU_1-QU_2)=\frac12QU$，再用 $Q=CU$ 得另两式。
    **第二步**（场能密度）：平行板间 $Q=DS$、$U=Ed$，于是 $W=\frac12(DS)(Ed)=\frac12DE\,Sd=\frac12DE\,V$，故 $u=\frac12\boldsymbol D\cdot\boldsymbol E$。
    **第三步**（一般性）：由 (3) 分部积分，$\frac12\int\rho\varphi\,dV=\frac12\int(\nabla\cdot\boldsymbol D)\varphi\,dV=\frac12\int\boldsymbol D\cdot\boldsymbol E\,dV$（边界项为零），因此密度对任意静电场成立。
    **结论**：两式成立。 $\square$

能量对几何参数的导数给出静电力。孤立平行板电容器电量 $Q$ 不变、间距为 $x$ 时，$W=Q^2x/(2\varepsilon_0S)$，缓慢拉开两板所需外力为 $F=Q^2/(2\varepsilon_0S)=\sigma^2S/(2\varepsilon_0)$；若板间接电池保持电压 $U$，用 $W=\frac12CU^2$ 并计入电源做功，得到同一大小的吸引力 $\varepsilon_0SU^2/(2x^2)$。

静电能究竟在电荷上还是在场中？静态时两者总相伴，$\frac12\int\rho U\,dV$ 与 $\frac12\int\boldsymbol D\cdot\boldsymbol E\,dV$ 等价，无法区分；在时变情形，场可以脱离电荷以电磁波传播，因此场的积分是更普遍的写法。点电荷模型在 $R\to0$ 时自能发散，也提醒我们它只是有限尺寸带电体的近似。

## 例题

!!! example "例 1.1（两块平行导体板的电荷分配）"
    两块面积为 $S$ 的相同导体板平行靠近，电荷分别为 $Q_1,Q_2$，忽略边缘效应。求四个表面的电量，并讨论等量异号与同号两种情形。

??? note "解答"
    **第一步**（标号与高斯面）：自外向内把四表面标为 1、2（第一块板）与 3、4（第二块板）。取贯穿两板内部的扁圆柱高斯面，面内电荷为 $(\sigma_2+\sigma_3)S$，内部无场，故 $\sigma_2+\sigma_3=0$。
    **第二步**（板内场为零）：第一块板内四层面电荷叠加的场为零，$\sigma_1-\sigma_2-\sigma_3-\sigma_4=0$；第二块板内 $\sigma_1+\sigma_2+\sigma_3-\sigma_4=0$。相减、相加得 $\sigma_1=\sigma_4$、$\sigma_2=-\sigma_3$。
    **第三步**（电荷守恒）：$Q_1=(\sigma_1+\sigma_2)S$、$Q_2=(\sigma_3+\sigma_4)S$，解得 $\sigma_1=\sigma_4=\frac{Q_1+Q_2}{2S}$、$\sigma_2=-\sigma_3=\frac{Q_1-Q_2}{2S}$。
    **第四步**（讨论）：若 $Q_1=-Q_2=Q$，则 $\sigma_1=\sigma_4=0$、$\sigma_2=-\sigma_3=Q/S$，电荷全在内侧；若 $Q_1=1\,\mathrm C$、$Q_2=5\,\mathrm C$，四表面电量依次为 $3\,\mathrm C$、$-2\,\mathrm C$、$2\,\mathrm C$、$3\,\mathrm C$。 $\square$

!!! example "例 1.2（两层介质的平行板电容器）"
    平板电容器面积 $S$，两层介质厚度 $d_1,d_2$、相对电容率 $\varepsilon_1,\varepsilon_2$，板间电压 $U$。求电容、各层场强与界面束缚面电荷。

??? note "解答"
    **第一步**（电位移）：极板自由面密度为 $\pm\sigma_0$；板间无自由体电荷，电位移法向连续，$D=\sigma_0$。
    **第二步**（场强与电压）：$E_1=\sigma_0/(\varepsilon_0\varepsilon_1)$、$E_2=\sigma_0/(\varepsilon_0\varepsilon_2)$，故 $U=E_1d_1+E_2d_2=\frac{\sigma_0}{\varepsilon_0}\left(\frac{d_1}{\varepsilon_1}+\frac{d_2}{\varepsilon_2}\right)$。
    **第三步**（电容）：$C=\frac{Q}{U}=\frac{\varepsilon_0S}{d_1/\varepsilon_1+d_2/\varepsilon_2}=\frac{\varepsilon_0S}{d_{\text{eff}}}$，其中 $d_{\text{eff}}=d_1/\varepsilon_1+d_2/\varepsilon_2$。
    **第四步**（界面电荷）：$P_1=(1-1/\varepsilon_1)\sigma_0$、$P_2=(1-1/\varepsilon_2)\sigma_0$，界面法向从层 1 指向层 2，故 $\sigma_b=P_1-P_2=\left(\frac1{\varepsilon_2}-\frac1{\varepsilon_1}\right)\sigma_0=\frac{(\varepsilon_1-\varepsilon_2)\varepsilon_0U}{\varepsilon_2d_1+\varepsilon_1d_2}$。$\varepsilon_1=\varepsilon_2$ 时 $\sigma_b=0$，电容回到 $\varepsilon_1\varepsilon_0S/(d_1+d_2)$，与均匀介质一致。 $\square$

!!! example "例 1.3（均匀带电球体的自能）"
    半径 $R$、电量 $Q$ 均匀分布在球内。求其静电能，并用场能积分核对。

??? note "解答"
    **第一步**（场强）：球内取半径 $r$ 的高斯面，$E_{\text{in}}=\frac{\rho r}{3\varepsilon_0}=\frac{Qr}{4\pi\varepsilon_0R^3}$；球外 $E_{\text{out}}=\frac{Q}{4\pi\varepsilon_0r^2}$。
    **第二步**（电势）：球内电势 $U(r)=U(R)+\int_r^RE_{\text{in}}\,dr'=\frac{Q}{8\pi\varepsilon_0R}\left(3-\frac{r^2}{R^2}\right)=\frac{\rho}{6\varepsilon_0}(3R^2-r^2)$。
    **第三步**（电荷积分）：$W=\frac12\int_0^R\rho U\,4\pi r^2dr=\frac{4\pi\rho^2R^5}{15\varepsilon_0}=\frac{3Q^2}{20\pi\varepsilon_0R}$。
    **第四步**（场积分核对）：$\frac{\varepsilon_0}{2}\int_0^RE_{\text{in}}^2\,4\pi r^2dr=\frac{Q^2}{40\pi\varepsilon_0R}$，$\frac{\varepsilon_0}{2}\int_R^\infty E_{\text{out}}^2\,4\pi r^2dr=\frac{Q^2}{8\pi\varepsilon_0R}$，相加也得 $\frac{3Q^2}{20\pi\varepsilon_0R}$。$R\to0$ 时自能发散，说明点电荷只是有限尺寸带电体的近似。 $\square$

## 习题

1. 一厚导体球壳内半径为 $a$、外半径为 $b$，壳总电荷为 $Q$。球心处有一点电荷 $+q$。求：(1) 内、外表面电荷与 $r<a$、$a<r<b$、$r>b$ 的场强；(2) 若把壳接地，求外表面电荷与壳外场强。

2. 两导体球半径 $a,b$，中心相距 $d\gg a,b$，分别带 $\pm q$。把另一球的电荷对电势的贡献当作点电荷，求两球间的电容，并说明 $d\to\infty$ 时为什么等于两个孤立球电容的串联。

3. 正六边形边长为 $a$，六个顶点依次交替放置 $+Q$、$-Q$ 的固定点电荷。求系统静电能；若缓慢地把一对相邻电荷移到无限远（保持两者距离 $a$，余下四电荷不动），外力做功多少？

??? note "习题答案"
    **1.** (1) 由定理 2.1，内表面为 $-q$、外表面为 $Q+q$。球心电荷的场在 $r<a$ 为 $E=q/(4\pi\varepsilon_0r^2)$（径向）；壳内 $a<r<b$ 为 $0$；壳外 $E=(Q+q)/(4\pi\varepsilon_0r^2)$。电荷分布球对称，内外表面均为均匀面分布。 (2) 接地后外表面电荷为 $0$，壳外场强为零，内表面仍为 $-q$，腔内场不变（接地只是把导体电势平移为 $0$）。
    **2.** $U_a=\frac{q}{4\pi\varepsilon_0}\left(\frac1a-\frac1d\right)$，$U_b=\frac{q}{4\pi\varepsilon_0}\left(-\frac1b+\frac1d\right)$；$\Delta U=\frac{q}{4\pi\varepsilon_0}\left(\frac1a+\frac1b-\frac2d\right)$，故 $C=\frac{4\pi\varepsilon_0}{1/a+1/b-2/d}$。$d\to\infty$ 时 $C\to\frac{4\pi\varepsilon_0ab}{a+b}=\frac{C_1C_2}{C_1+C_2}$，其中 $C_1=4\pi\varepsilon_0a$、$C_2=4\pi\varepsilon_0b$。两个远距等量异号球各自对无穷远的电势差相加就是二者的电势差，因此等效于两个孤立球电容串联。
    **3.** 每个 $+Q$ 处的电势 $U_+=\frac{Q}{4\pi\varepsilon_0a}\left(\frac2{\sqrt3}-\frac52\right)$，$U_-=-U_+$；故 $W=\frac12[3QU_++3(-Q)U_-]=3QU_+=\frac{Q^2}{4\pi\varepsilon_0a}\left(2\sqrt3-\frac{15}2\right)$。移走一对相邻异号电荷后，余下四电荷的互能 $W_1=\frac{Q^2}{4\pi\varepsilon_0a}\left(\frac2{\sqrt3}-\frac72\right)$，被移到远处的这对电荷仍有互能 $W_2=-\frac{Q^2}{4\pi\varepsilon_0a}$；外力做功 $A=W_1+W_2-W=\frac{Q^2}{4\pi\varepsilon_0a}\left(3-\frac{4\sqrt3}{3}\right)\approx0.691\frac{Q^2}{4\pi\varepsilon_0a}>0$。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：场强、电势、高斯定理与导体平衡的基本结论。

- [分离变量与电容矩阵](boundary-value-separation-capacitance.md)：多导体电容矩阵的对称性与两导体互电容。

- [多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)：极化强度、束缚电荷与介质中的宏观方程。

- [稳恒电流与磁场](magnetostatics.md)：电流、磁场与电磁感应。

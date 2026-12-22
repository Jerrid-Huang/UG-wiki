# 导体、电容与静电场能量

导体表面的电荷如何分布，空腔为何能屏蔽外场，电容器与电介质的储能怎样由场的积分给出？本页在[静电场：库仑定律、高斯定理与电势](electrostatics.md)的静电平衡与高斯定理之上，用场强、电势、极化与电位移回答这些问题，并处理电容矩阵、极化机制与点电荷系统的能量。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（静电平衡、导体表面场强、电位移与电容、场能）；[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md)（屏蔽论证用到的唯一性定理）。
    - 后续：[分离变量与电容矩阵](boundary-value-separation-capacitance.md)（多导体电容矩阵的对称正定）；[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)（极化与介质中的宏观方程）；[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)（由静电场转入电流与磁场）。

## 1. 导体表面电荷与尖端效应

静电平衡时导体内部场强为零、表面是等势面，表面外侧 $E=\sigma/\varepsilon_0$，其中 $\sigma$ 为面电荷密度（surface charge density），$\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$。待回答的是：给定形状的导体上，电荷如何分布？

一个可精确求解的例子是半轴为 $a,b,c$、总电荷为 $Q$ 的椭球导体 $\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$，其面电荷密度为

$$\sigma=\frac{Q}{4\pi abc}\left(\frac{x^2}{a^4}+\frac{y^2}{b^4}+\frac{z^2}{c^4}\right)^{-1/2}.$$

$a=b=c=R$ 时还原为均匀球面的 $Q/(4\pi R^2)$；长轴端点 $(a,0,0)$ 处 $\sigma=Q/(4\pi bc)$，轴比越大该点场强越强。除球面等特殊形状外，$\sigma$ 与曲率半径没有统一的单值关系，曲率大处电荷更密只是定性规律。

对一般形状的导体，$\sigma$ 没有闭式解，须由边值问题确定；椭球是少数可精确求解的例子。

当 $E=\sigma/\varepsilon_0$ 达到空气的击穿场强（约 $3\times10^6\ \mathrm{V/m}$）时，尖端附近先电离：电量较小时形成局域的**电晕放电**（corona discharge），电压更高时发展为火花放电。避雷针正是利用尖端强场率先击穿空气，把云地间的电荷引向大地。

## 2. 空腔与静电屏蔽

把导体挖成空腔，腔内与壳外可以彼此隔离。由导体感应电荷造成的这种隔离称为**静电屏蔽**（electrostatic shielding），其结论依赖导体静电平衡与 Dirichlet 唯一性定理。

!!! abstract "定理 2.1（空腔导体的屏蔽）"
    设导体壳总电荷为 $Q$，壳外无其他带电体。则：(1) 腔内无电荷时，腔内 $\boldsymbol E=\boldsymbol 0$；(2) 腔内有电荷 $q$ 时，内表面总电荷为 $-q$，外表面总电荷为 $Q+q$；(3) 壳外场只由总电荷 $Q+q$ 与外壳形状决定，与腔内电荷的位置和分布无关；(4) 把壳接地后，外表面电荷为零、壳外场强为零，而腔内场强不变。

??? note "证明"
    **要证**：定理 2.1 的四条结论。

    **已知**：静电平衡导体的内部 $\boldsymbol E=\boldsymbol 0$ 且整体等势（[静电场：库仑定律、高斯定理与电势](electrostatics.md)）；高斯定理；无电荷区域中 Laplace 方程的解由边界值唯一确定（[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) 中的 Dirichlet 唯一性定理）；电荷守恒。

    **第一步**（内表面）：在导体内部取包围空腔的闭合曲面，面上 $\boldsymbol E=\boldsymbol 0$；高斯定理给出 $q+q_{\text{内}}=0$，故 $q_{\text{内}}=-q$；腔内无电荷时 $q_{\text{内}}=0$。

    **第二步**（外表面）：由电荷守恒 $q_{\text{内}}+q_{\text{外}}=Q$，得 $q_{\text{外}}=Q+q$。

    **第三步**（腔内屏蔽）：腔内无电荷时，腔壁是等势面且腔内满足 Laplace 方程，边界值为常数；由 Dirichlet 唯一性定理，解只能为常数，故腔内 $\boldsymbol E=\boldsymbol 0$。

    **第四步**（接地）：接地令壳电势与无穷远同为零；壳外无其他带电体，外区域两个边界值均为零，由 Dirichlet 唯一性定理得壳外 $\boldsymbol E=\boldsymbol 0$，于是 $q_{\text{外}}=0$。接地只把腔壁电势平移一个常数，腔内场强不变。

    **结论**：四条结论成立。 $\square$

静电屏蔽的应用分为控制电荷分布与利用尖端强场两类。范德格拉夫起电机用传送带把电荷经针尖送到空心导体球，球电势可达约 $10^7\ \mathrm{V}$，作为静电加速器可把带电粒子加速到 $2\text{--}5\ \mathrm{MeV}$；场致发射显微镜把直径约 $100\ \mathrm{nm}$ 的针尖置于低压氦气中，针尖附近的强场电离氦原子，正离子沿场线飞向荧光屏，亮点分布反映针尖表面的原子排列。法拉第圆筒的内层电势只由筒内总电荷决定，与电荷位置无关；高压带电作业的金属丝网均压服则是一种可穿戴的屏蔽壳。静电复印用光导体（暗处高阻、见光后电阻率骤降）把原稿光像转成鼓面静电潜像，再由带电墨粉显影转印；静电除尘使尘粒带电后移向异极电极；静电喷漆使涂料带负电、工件接地，靠电场力均匀附着。

## 3. 电容、电容矩阵与超级电容器

导体储存电荷的能力由电容刻画；多个导体同时存在时，这一能力由电容矩阵概括。

!!! abstract "定义 3.1（电容）"
    两个导体分别带 $\pm Q$、电势差为 $U$ 时，定义其**电容**（capacitance）

    $$C=\frac{Q}{U}.$$

    线性介质中 $C$ 只由导体形状、相对位置与介质决定；孤立导体取无穷远为零电势时同样有 $C=Q/U$（[静电场：库仑定律、高斯定理与电势](electrostatics.md)）。单位法拉 $\mathrm{F}=\mathrm{C/V}$；$1\ \mathrm{F}$ 的孤立导体球半径约为 $9\times10^9\ \mathrm{m}$，远大于地球半径 $6.4\times10^6\ \mathrm{m}$。

!!! abstract "定理 3.1（典型电容器的电容）"
    忽略边缘效应或取无穷长近似，充满相对电容率 $\varepsilon_r$（relative permittivity）的介质时：平行板（面积 $S$、间距 $d$）$C=\varepsilon_0\varepsilon_rS/d$；同心球（半径 $R_A<R_B$）$C=4\pi\varepsilon_0\varepsilon_rR_AR_B/(R_B-R_A)$；同轴圆筒（长 $L$、半径 $R_A<R_B$）$C=2\pi\varepsilon_0\varepsilon_rL/\ln(R_B/R_A)$。真空中孤立球（半径 $R$）为 $C=4\pi\varepsilon_0R$。令 $d=R_B-R_A\ll R_A$，同心球与同轴圆筒都退化为平行板公式。

??? note "推导"
    **要证**：定理 3.1 中的各电容公式。

    **已知**：高斯定理与 $C=Q/U$（[静电场：库仑定律、高斯定理与电势](electrostatics.md)）；导体表面电荷按对称性均匀分布。

    **第一步**（平行板）：忽略边缘效应，板间 $E=Q/(\varepsilon_0\varepsilon_rS)$，于是 $U=Ed=Qd/(\varepsilon_0\varepsilon_rS)$，得 $C=Q/U=\varepsilon_0\varepsilon_rS/d$。

    **第二步**（同心球）：取半径 $r$ 的同心球面作高斯面，$E=Q/(4\pi\varepsilon_0\varepsilon_r r^2)$（$R_A<r<R_B$）；$U=\int_{R_A}^{R_B}E\,dr=\frac{Q}{4\pi\varepsilon_0\varepsilon_r}\left(\frac1{R_A}-\frac1{R_B}\right)$，得 $C=4\pi\varepsilon_0\varepsilon_rR_AR_B/(R_B-R_A)$。

    **第三步**（同轴圆筒）：取半径 $r$、高 $h$ 的同轴圆柱面，$E=\lambda/(2\pi\varepsilon_0\varepsilon_r r)$（$R_A<r<R_B$），$\lambda=Q/L$ 为线电荷密度；$U=\int_{R_A}^{R_B}E\,dr=\frac{\lambda}{2\pi\varepsilon_0\varepsilon_r}\ln\frac{R_B}{R_A}$，得 $C=2\pi\varepsilon_0\varepsilon_rL/\ln(R_B/R_A)$。

    **第四步**（极限）：在真空中（$\varepsilon_r=1$）令 $R_B\to\infty$，同心球公式给出孤立球的 $C=4\pi\varepsilon_0R_A$；令 $d=R_B-R_A\ll R_A$，同心球公式化为 $\varepsilon_0\varepsilon_r(4\pi R_A^2)/d$，同轴圆筒公式化为 $\varepsilon_0\varepsilon_r(2\pi R_AL)/d$，正是相应面积的平行板公式。

    **结论**：各公式成立，且平行板是同心球与同轴圆筒在 $d\ll R_A$ 时的共同极限。 $\square$

!!! abstract "定义 3.2（电势系数与电容矩阵）"
    多个导体同时存在时，第 $i$ 个导体的电势 $\varphi_i$ 是各导体电量 $q_j$ 的线性函数：

    $$\varphi_i=\sum_jp_{ij}q_j,$$

    其中 $p_{ij}=p_{ji}$ 为电势系数（potential coefficient）；矩阵 $(p_{ij})$ 的逆给出电容矩阵（capacitance matrix） $C_{ij}$，满足 $q_i=\sum_jC_{ij}\varphi_j$。写成部分电容形式 $q_i=C_{ii}^{(p)}\varphi_i+\sum_{j\ne i}C_{ij}^{(p)}(\varphi_i-\varphi_j)$ 时，$C_{ij}^{(p)}=-C_{ij}\ge0$（$i\ne j$）是导体 $i,j$ 之间的部分电容，$C_{ii}^{(p)}=\sum_jC_{ij}$ 是导体 $i$ 对参考点（如大地）的部分电容。

空间任意两个导体之间都有电容，但通常只有用导体壳完善屏蔽的导体组才便于作为电容器使用；电容矩阵的对称正定与两导体互电容见[分离变量与电容矩阵](boundary-value-separation-capacitance.md)。

多个电容器串联时 $1/C=\sum_{i=1}^n1/C_i$（等电量、电压相加），并联时 $C=\sum_{i=1}^nC_i$（等电压、电量相加）。**超级电容器**（supercapacitor）利用电极与电解液界面上的双电层：外加电压使正负电荷在厚度不足 $1\ \mathrm{nm}$ 的两个界面层上分开。多孔碳的比表面积可达 $2000\ \mathrm{m^2/g}$，加上极薄的电荷分离距离，单个器件的电容可达数法拉，串联组件可达数百伏。充放电是离子的物理吸附与脱附，不伴随化学反应，循环性能稳定；但电解液在高电压下分解，单体工作电压有限，组件常由多个单体串联而成。串联时若单只击穿短路，其余电容的电压会突然升高，故须留有耐压裕度。电容式触摸屏利用手指与导电层之间分布电容的变化定位触摸点。

## 4. 电介质极化、退极化场与铁电/压电

电介质不导电，电荷束缚在原子或分子范围内。外电场只能让正负电荷中心相对位移，或让有极分子的偶极矩转向，于是介质表面与内部出现束缚电荷。

**取向极化**（orientational polarization）出现在有极分子（如 $\mathrm{H_2O}$、$\mathrm{HCl}$）中：永久偶极矩受热运动扰乱，外场使其略转向场方向，温度升高会削弱它；**电子位移极化**（electronic displacement polarization）出现在无极性分子（如 $\mathrm{O_2}$、$\mathrm{N_2}$、$\mathrm{CO_2}$）中：电子云相对原子核偏移而出现沿场的感应电偶极矩，响应很快，在高频场中仍存在；**离子位移极化**（ionic displacement polarization）来自离子晶体中正、负离子的相对位移。取向极化通常比电子位移极化强约一个数量级。

极化强度 $\boldsymbol P$ 为单位体积的电偶极矩；线性各向同性介质中 $\boldsymbol P=\varepsilon_0\chi_e\boldsymbol E$，$\varepsilon_r=1+\chi_e$（$\chi_e$ 为电极化率，electric susceptibility）。极化电荷产生与外场反向的**退极化场**（depolarization field），使介质中的总场减弱。

!!! abstract "性质 4.1（无限大介质板的退极化场）"
    极化强度 $\boldsymbol P$ 垂直于表面的无限大介质平板置于真空中，内部退极化场为 $E'=-P/\varepsilon_0$（$P=|\boldsymbol P|$）；故总场 $E=E_0/\varepsilon_r$，充满介质后电容 $C=\varepsilon_rC_0$，其中 $E_0$、$C_0$ 为无介质时的场与电容。

??? note "证明"
    **要证**：$E'=-P/\varepsilon_0$，从而 $E=E_0/\varepsilon_r$、$C=\varepsilon_rC_0$。

    **已知**：束缚面电荷密度 $\sigma_b=\boldsymbol P\cdot\hat{\boldsymbol n}$；无限大均匀面电荷的场大小为 $\sigma/(2\varepsilon_0)$、方向背离正电荷面。

    **第一步**（两表面电荷）：取 $\boldsymbol P$ 垂直于板面，两表面的束缚面电荷密度分别为 $+P$ 与 $-P$。

    **第二步**（叠加）：板内两表面产生的场都沿 $-\boldsymbol P$ 方向，大小各为 $P/(2\varepsilon_0)$，叠加得 $\boldsymbol E'=-\boldsymbol P/\varepsilon_0$。

    **结论**：由 $P=\varepsilon_0(\varepsilon_r-1)E$，$E=E_0-P/\varepsilon_0=E_0/\varepsilon_r$，故 $C=\varepsilon_rC_0$。 $\square$

!!! abstract "定理 4.1（均匀极化球内的退极化场）"
    半径为 $R$、极化强度 $\boldsymbol P$ 均匀的介质球置于真空中，球面束缚电荷密度为 $\sigma_b=\boldsymbol P\cdot\hat{\boldsymbol n}=P\cos\theta$（$\theta$ 为 $\boldsymbol P$ 与外法向 $\hat{\boldsymbol n}$ 的夹角）。球内的退极化场均匀，为

    $$\boldsymbol E'=-\frac{\boldsymbol P}{3\varepsilon_0}.$$

??? note "推导"
    **要证**：均匀极化球内的退极化场为 $\boldsymbol E'=-\boldsymbol P/(3\varepsilon_0)$。

    **已知**：束缚面电荷密度 $\sigma_b=\boldsymbol P\cdot\hat{\boldsymbol n}$；均匀带电球内 $\boldsymbol E=\rho\boldsymbol r/(3\varepsilon_0)$（球对称与高斯定理）；场强叠加原理。

    **第一步**（等效为两个带电球）：把极化球看作两个半径 $R$、电荷体密度 $\pm\rho$、球心相距 $\boldsymbol d$（$d=|\boldsymbol d|$）的均匀带电球，令 $\rho\boldsymbol d=\boldsymbol P$ 并取 $\boldsymbol d\to\boldsymbol 0$。两球重叠部分电荷抵消，表面薄层留下 $\sigma_b=\pm\rho d\cos\theta=P\cos\theta$，与极化面电荷等效。

    **第二步**（叠加内场）：取正电球心在 $\boldsymbol d/2$、负电球心在 $-\boldsymbol d/2$，球内一点 $\boldsymbol r$ 处

    $$\boldsymbol E'=\frac{\rho(\boldsymbol r-\boldsymbol d/2)}{3\varepsilon_0}-\frac{\rho(\boldsymbol r+\boldsymbol d/2)}{3\varepsilon_0}=-\frac{\rho\boldsymbol d}{3\varepsilon_0}=-\frac{\boldsymbol P}{3\varepsilon_0}.$$

    **第三步**（均匀性）：结果与 $\boldsymbol r$ 无关，故退极化场在整个球内均匀且反平行于 $\boldsymbol P$。

    **结论**：$\boldsymbol E'=-\boldsymbol P/(3\varepsilon_0)$。 $\square$

实际介质的相对电容率跨度很大：干燥空气约 $1.0006$，聚乙烯 $2.3$，云母 $6$，蒸馏水 $81$，钛酸钡陶瓷可达 $10^3$ 量级；介电强度（dielectric strength）限定绝缘电压，例如空气的击穿场强约 $3\text{--}5\ \mathrm{kV/mm}$、云母约 $80\ \mathrm{kV/mm}$。集成电路用相对电容率小于 $2.2$ 的低 $\varepsilon_r$ 介质降低层间电容、串扰和功耗，用高 $\varepsilon_r$ 介质提高栅电容（$\mathrm{HfO_2}$ 约 $21$、$\mathrm{Ta_2O_5}$ 约 $25\text{--}50$、钛酸锶钡（BST）约 $180$、锆钛酸铅（PZT）约 $400\text{--}800$）。

具有自发极化的电介质是**铁电体**（ferroelectric）：其自发极化可随外场反向，在交变场中出现电滞回线，内部形成电畴；温度高于居里点时自发极化消失，材料恢复为普通电介质，钛酸钡的居里点约为 $120^\circ\mathrm C$。某些各向异性晶体在机械力作用下形变并在表面出现极化电荷，称为**压电效应**（piezoelectric effect），其逆效应（外加电场使晶体产生形变）称为逆压电效应；石英（$\mathrm{SiO_2}$ 晶体）是压电体但不是铁电体。压电材料用于传感器、超声换能器、稳频振荡器与微位移扫描。

## 5. 静电场能量

把带电体系从无穷远逐个搬到指定位置，外力必须做功。

!!! abstract "定义 5.1（自能与互能）"
    把带电体系从无穷远逐个缓慢搬到指定位置所需的外力功称为**静电能**（electrostatic energy）$W_e$。多个带电体或连续分布时，$W_e$ 分成只依赖各带电体自身分布的**自能**（self-energy）与依赖相对位置的**互能**（mutual energy）；点电荷模型只保留互能，其自能在尺寸趋于零时发散。

!!! abstract "定理 5.1（点电荷系统的相互作用能）"
    $N$ 个静止点电荷 $q_i$ 位于 $\boldsymbol r_i$，$\varphi_i$ 为其余电荷在 $\boldsymbol r_i$ 处产生的电势，$r_{ij}=|\boldsymbol r_i-\boldsymbol r_j|$，则互能为

    $$W_{\text{互}}=\frac12\sum_{i=1}^Nq_i\varphi_i=\frac{1}{8\pi\varepsilon_0}\sum_{i=1}^N\sum_{j\ne i}\frac{q_iq_j}{r_{ij}}.$$

    此式只含相互作用能；点电荷自能发散，不在此定义之中。

??? note "证明"
    **要证**：定理 5.1 的两个互能表达式。

    **已知**：点电荷电势 $\varphi=q/(4\pi\varepsilon_0r)$；静电力做功与路径无关、势能可叠加；把 $q$ 从无穷远移到电势为 $\varphi$ 处需做功 $q\varphi$。

    **第一步**（两电荷）：先移入 $q_1$ 不做功；再移入 $q_2$ 时需做功 $q_2\varphi_{21}=q_1q_2/(4\pi\varepsilon_0r_{12})$（$\varphi_{21}$ 为 $q_1$ 在 $q_2$ 所在处产生的电势），这就是两电荷的相互作用能。

    **第二步**（对称与次序无关）：由 $q_2\varphi_{21}=q_1\varphi_{12}$（$\varphi_{12}$ 为 $q_2$ 在 $q_1$ 所在处产生的电势），它可写成 $\frac12(q_1\varphi_{12}+q_2\varphi_{21})=\frac12(q_1\varphi_1+q_2\varphi_2)$，与先移哪一个无关。

    **第三步**（$N$ 个电荷）：逐个移入时，第 $i$ 个电荷只与已移入的电荷相互作用；把全部贡献相加，每一无序对恰被计一次，与上式右侧的双重求和除 $2$ 相同，故得两式。

    **结论**：互能公式成立。 $\square$

连续分布时把求和换成积分，且 $\varphi$ 取总电势：

$$W_e=\frac12\int_V\rho(\boldsymbol r)\varphi(\boldsymbol r)\,dV=\frac12\int_S\sigma(\boldsymbol r)\varphi(\boldsymbol r)\,dS,$$

其中 $V$ 为电荷分布区域、$S$ 为带电面，$\rho$ 为体电荷密度。静态时该式与场能积分

$$W_e=\frac12\int_V\boldsymbol D\cdot\boldsymbol E\,dV,\qquad u=\frac12\boldsymbol D\cdot\boldsymbol E$$

等价（[静电场：库仑定律、高斯定理与电势](electrostatics.md)），其中 $u$ 为场能密度；时变场可以脱离电荷以电磁波传播，因此场能积分是更普遍的写法。

对两板带 $\pm Q$、电压 $U$ 的电容器，该积分给出 $W=\frac12QU=\frac{Q^2}{2C}=\frac12CU^2$。

能量对几何参数的导数给出静电力。与电源断开、电量 $Q$ 不变的平行板电容器，间距为 $x$ 时 $W=Q^2x/(2\varepsilon_0S)$，缓慢拉开两板所需外力为 $F=Q^2/(2\varepsilon_0S)=\sigma^2S/(2\varepsilon_0)$；若板间接电池保持电压 $U$，用 $W=\frac12CU^2$ 并计入电源做功，得到同一大小的吸引力 $\varepsilon_0SU^2/(2x^2)$。

两种做法结果一致：固定电量时能量完全储存在电场中，固定电压时电源也参与能量交换。

点电荷模型的自能发散也提醒我们，它只是有限尺寸带电体的近似。

## 例题

!!! example "例 1.1（两层介质的平行板电容器）"
    平板电容器面积 $S$，两层介质厚度 $d_1,d_2$、相对电容率 $\varepsilon_{r1},\varepsilon_{r2}$，板间电压 $U$。求电容、各层场强与界面束缚面电荷。

??? note "解答"
    **第一步**（电位移）：极板自由面电荷密度为 $\pm\sigma_0$；板间无自由体电荷，电位移法向连续，$D=\sigma_0$。

    **第二步**（场强与电压）：$E_1=\sigma_0/(\varepsilon_0\varepsilon_{r1})$、$E_2=\sigma_0/(\varepsilon_0\varepsilon_{r2})$，故 $U=E_1d_1+E_2d_2=\frac{\sigma_0}{\varepsilon_0}\left(\frac{d_1}{\varepsilon_{r1}}+\frac{d_2}{\varepsilon_{r2}}\right)$。

    **第三步**（电容）：$C=Q/U=\frac{\varepsilon_0S}{d_1/\varepsilon_{r1}+d_2/\varepsilon_{r2}}=\frac{\varepsilon_0S}{d_{\text{eff}}}$，其中 $d_{\text{eff}}=d_1/\varepsilon_{r1}+d_2/\varepsilon_{r2}$。

    **第四步**（界面电荷）：$P_1=(1-1/\varepsilon_{r1})\sigma_0$、$P_2=(1-1/\varepsilon_{r2})\sigma_0$ 为两层的极化强度大小；界面法向从层 1 指向层 2，故 $\sigma_b=P_1-P_2=\left(\frac1{\varepsilon_{r2}}-\frac1{\varepsilon_{r1}}\right)\sigma_0$。$\varepsilon_{r1}=\varepsilon_{r2}$ 时 $\sigma_b=0$，电容回到 $\varepsilon_{r1}\varepsilon_0S/(d_1+d_2)$，与均匀介质一致。 $\square$

!!! example "例 1.2（均匀带电球体的自能）"
    半径 $R$、总电荷 $Q$ 均匀分布在球内。求其静电能，并用场能积分核对。

??? note "解答"
    **第一步**（场强）：球内取半径 $r$ 的高斯面，$E_{\text{in}}=\rho r/(3\varepsilon_0)=Qr/(4\pi\varepsilon_0R^3)$；球外 $E_{\text{out}}=Q/(4\pi\varepsilon_0r^2)$。

    **第二步**（电势）：球内电势 $\varphi(r)=\varphi(R)+\int_r^RE_{\text{in}}\,dr'=\frac{Q}{8\pi\varepsilon_0R}\left(3-\frac{r^2}{R^2}\right)=\frac{\rho}{6\varepsilon_0}(3R^2-r^2)$。

    **第三步**（电荷积分）：$W=\frac12\int_0^R\rho\varphi\,4\pi r^2dr=\frac{4\pi\rho^2R^5}{15\varepsilon_0}=\frac{3Q^2}{20\pi\varepsilon_0R}$。

    **第四步**（场积分核对）：$\frac{\varepsilon_0}{2}\int_0^RE_{\text{in}}^2\,4\pi r^2dr=\frac{Q^2}{40\pi\varepsilon_0R}$，$\frac{\varepsilon_0}{2}\int_R^\infty E_{\text{out}}^2\,4\pi r^2dr=\frac{Q^2}{8\pi\varepsilon_0R}$，相加也得 $\frac{3Q^2}{20\pi\varepsilon_0R}$。$R\to0$ 时自能发散，说明点电荷只是有限尺寸带电体的近似。 $\square$

## 习题

1. 一厚导体球壳内半径为 $a$、外半径为 $b$，壳总电荷为 $Q$，球心处有一点电荷 $+q$。求：(1) 内、外表面电荷与 $r<a$、$a<r<b$、$r>b$ 的场强；(2) 若把壳接地，求外表面电荷与壳外场强。

2. 正六边形边长为 $a$，六个顶点依次交替放置 $+Q$、$-Q$ 的固定点电荷。求系统的相互作用能；若缓慢地把一对相邻异号电荷移到无限远（保持两者距离 $a$，余下四电荷不动），求外力做功。

??? note "习题答案"
    **1.** (1) 由定理 2.1，内表面为 $-q$、外表面为 $Q+q$。球心电荷的场在 $r<a$ 为 $E=q/(4\pi\varepsilon_0r^2)$（径向）；壳内 $a<r<b$ 为 $0$；壳外 $E=(Q+q)/(4\pi\varepsilon_0r^2)$。球对称，内外表面均为均匀面分布。(2) 接地后外表面电荷为 $0$，壳外场强为零，内表面仍为 $-q$，腔内场不变（接地只把导体电势平移为零）。

    **2.** 每个 $+Q$ 处的电势 $\varphi_+=\frac{Q}{4\pi\varepsilon_0a}\left(\frac2{\sqrt3}-\frac52\right)$，$\varphi_-=-\varphi_+$；故 $W=\frac12[3Q\varphi_++3(-Q)\varphi_-]=3Q\varphi_+=\frac{Q^2}{4\pi\varepsilon_0a}\left(2\sqrt3-\frac{15}2\right)$。移走一对相邻异号电荷后，余下四电荷的互能 $W_1=\frac{Q^2}{4\pi\varepsilon_0a}\left(\frac2{\sqrt3}-\frac72\right)$，被移到远处的这对电荷仍有互能 $W_2=-\frac{Q^2}{4\pi\varepsilon_0a}$；外力做功 $A=W_1+W_2-W=\frac{Q^2}{4\pi\varepsilon_0a}\left(3-\frac{4\sqrt3}{3}\right)\approx0.691\frac{Q^2}{4\pi\varepsilon_0a}>0$。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：本页用到的静电平衡、电位移与场能结论。
- [分离变量与电容矩阵](boundary-value-separation-capacitance.md)：多导体电容矩阵的对称正定与两导体互电容。
- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：后续主线，由静电场转入电流与磁场。

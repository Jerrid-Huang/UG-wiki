# 磁介质、磁性材料与磁场能量

磁化介质中的总磁场由传导电流与磁化电流共同产生，直接求总场既要知道介质内部难以观测的分子电流，也要处理自洽的边界条件。本页把磁化电流写成磁化强度 $\boldsymbol M$ 的旋度与表面跃变，引入磁场强度 $\boldsymbol H$ 使环路定理只认传导电流；再用磁化率、磁滞回线等概念概括抗磁、顺磁与铁磁的响应，讨论磁路、磁屏蔽与特殊磁性材料，最后把载流线圈的磁能改写成磁场能量密度的体积分。前置的[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)已给出安培环路定理、磁介质的初步定义与自感，宏观本构关系的系统写法见[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)。

!!! tip "前置与后续"
    - 前置：[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)（安培环路定理、磁介质的初步定义与自感）；[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（矢量分析与场论）
    - 后续：[电磁感应与暂态过程](induction-transients.md)、[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)（介质中的色散与导体趋肤效应）；宏观方程的完整形式见[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)

## 1. 磁化强度与磁化电流

安培的分子电流图像把磁性归因于原子内部的环流：每个分子的磁矩是各电子轨道磁矩与自旋磁矩的矢量和，原子核磁矩约小三个数量级，通常忽略。无外场时分子磁矩取向无规或相互抵消，宏观 $\boldsymbol M=\boldsymbol 0$；外场使它们部分转向或改变轨道，介质才显出磁性。

!!! abstract "定义 1.1（磁化强度）"
    在包含大量分子的体积元 $\Delta V$ 内定义**磁化强度**（magnetization）

    $$\boldsymbol M=\frac{1}{\Delta V}\sum_i\boldsymbol{\mu}_{m,i}=n\boldsymbol{\mu}_a,$$

    其中 $n$ 为分子数密度，$\boldsymbol{\mu}_a$ 为平均分子磁矩，$[\boldsymbol M]=\mathrm{A/m}$。体积元的线度要远大于分子间距、又远小于 $\boldsymbol M$ 的非均匀尺度，统计平均才有意义。

电子轨道磁矩与角动量满足 $\boldsymbol{\mu}_l=-\dfrac{e}{2m_e}\boldsymbol L$，其中 $e$、$m_e$ 为电子电荷与质量，$\boldsymbol L$ 为轨道角动量；氢原子基态的经典圆轨道估算给出 $\mu_l\simeq9.27\times10^{-24}\ \mathrm{A\cdot m^2}$，与玻尔磁子（Bohr magneton）$\mu_B=e\hbar/(2m_e)\approx9.27\times10^{-24}\ \mathrm{A\cdot m^2}$ 同量级（$\hbar$ 为约化普朗克常数）。自旋磁矩同量级，原子磁矩由电子壳层的总角动量与自旋态决定。

!!! abstract "定理 1.1（磁化电流与磁化强度）"
    穿过以回路 $L$ 为边界的曲面的总**磁化电流**（magnetization current，又称束缚电流）为

    $$I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l,$$

    回路正方向与曲面法向按右手螺旋约定。其体密度与面密度分别为

    $$\boldsymbol j_M=\nabla\times\boldsymbol M,\qquad \boldsymbol K_M=(\boldsymbol M_1-\boldsymbol M_2)\times\boldsymbol n,$$

    其中 $\boldsymbol n$ 由介质 1 指向介质 2。单块磁化介质与真空交界时取 $\boldsymbol M_2=\boldsymbol 0$，$\boldsymbol K_M=\boldsymbol M\times\boldsymbol n$（$\boldsymbol n$ 为外法向）。均匀磁化体内 $\boldsymbol j_M=\boldsymbol 0$，只有非均匀磁化或界面才出现宏观磁化电流。

??? note "证明"
    **要证**：$I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l$，以及 $\boldsymbol j_M$、$\boldsymbol K_M$ 的表达式。

    **已知**：(1) 定义 1.1 的 $\boldsymbol M=n\boldsymbol{\mu}_a$，分子环流的磁矩 $\boldsymbol{\mu}_a=I_a\boldsymbol S_a$（$I_a$、$\boldsymbol S_a$ 为其电流与有向面积）；(2) 分子环流只有在被以 $L$ 为边界的曲面截断时才贡献穿过曲面的电流；(3) 斯托克斯定理；(4) 面电流是单位宽度上穿过的电流。

    **第一步**：在 $L$ 上取弧元 $d\boldsymbol l$，能被它扫过的分子环，其中心位于体积为 $\boldsymbol S_a\cdot d\boldsymbol l$ 的斜柱体内；这些环的贡献为 $nI_a\boldsymbol S_a\cdot d\boldsymbol l=\boldsymbol M\cdot d\boldsymbol l$。

    **第二步**：沿 $L$ 积分得 $I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l$；反向穿过的环自然给出负贡献，正负号由右手定则约定。

    **第三步**：由斯托克斯定理 $\oint_L\boldsymbol M\cdot d\boldsymbol l=\int_S(\nabla\times\boldsymbol M)\cdot d\boldsymbol S$，与 $I_M=\int_S\boldsymbol j_M\cdot d\boldsymbol S$ 比较，得 $\boldsymbol j_M=\nabla\times\boldsymbol M$。

    **第四步**：在两种介质的界面取极窄矩形回路，两条长边的贡献为 $(\boldsymbol M_1-\boldsymbol M_2)\cdot d\boldsymbol l$，除以回路宽度即得面电流密度；方向由右手定则给出 $\boldsymbol K_M=(\boldsymbol M_1-\boldsymbol M_2)\times\boldsymbol n$。

    **结论**：磁化电流完全由 $\boldsymbol M$ 的旋度与边界跃变决定，均匀磁化时体电流为零，磁性只体现在表面。 $\square$

## 2. 磁介质中的基本定理与磁场强度

介质中的总场是传导电流场与磁化电流场之和。将磁化电流用 $\boldsymbol M$ 表达后，它可以被并入一个新场量，使环路定理的右端只剩传导电流；但 $\boldsymbol B$ 恒无散，这个新场量一般有散，不能与 $\boldsymbol B$ 混为一谈。

!!! abstract "定义 2.1（磁场强度）"
    定义**磁场强度**（magnetic field strength）

    $$\boldsymbol H=\frac{\boldsymbol B}{\mu_0}-\boldsymbol M,\qquad [\boldsymbol H]=\mathrm{A/m},$$

    其中 $\mu_0=4\pi\times10^{-7}\ \mathrm{H/m}$ 为真空磁导率（permeability of vacuum）。$\boldsymbol H$ 是辅助场量；对运动电荷与电流的磁力仍由 $\boldsymbol B$ 决定。

!!! abstract "定理 2.1（介质中的安培环路定理与磁通连续性）"
    在稳恒情形，$I_{0,\mathrm{内}}$ 与 $\boldsymbol j_0$ 分别为回路所围的传导（自由）电流及其体密度，

    $$\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,\mathrm{内}},\qquad \nabla\times\boldsymbol H=\boldsymbol j_0,$$

    磁通连续性不受介质影响：

    $$\oint_S\boldsymbol B\cdot d\boldsymbol S=0,\qquad \nabla\cdot\boldsymbol B=0,$$

    对任意界面其法向分量连续：$B_{1n}=B_{2n}$。下标 $n$、$t$ 分别表示法向与切向分量。

??? note "证明"
    **要证**：$\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,\mathrm{内}}$、$\nabla\times\boldsymbol H=\boldsymbol j_0$ 与 $B_{1n}=B_{2n}$。

    **已知**：(1) 含总电流的安培环路定理 $\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0(I_{0,\mathrm{内}}+I_M)$；(2) 定理 1.1 的 $I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l$；(3) 定义 2.1 的 $\boldsymbol H=\boldsymbol B/\mu_0-\boldsymbol M$；(4) 磁通连续性 $\nabla\cdot\boldsymbol B=0$（介质不改变它，见[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)）。

    **第一步**：把 (2) 代入 (1)，得 $\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0I_{0,\mathrm{内}}+\mu_0\oint_L\boldsymbol M\cdot d\boldsymbol l$。

    **第二步**：移项并除以 $\mu_0$，得 $\oint_L(\boldsymbol B/\mu_0-\boldsymbol M)\cdot d\boldsymbol l=I_{0,\mathrm{内}}$，由 (3) 即 $\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,\mathrm{内}}$。

    **第三步**：对任意以 $L$ 为边界的曲面用斯托克斯定理，$\int_S(\nabla\times\boldsymbol H)\cdot d\boldsymbol S=\int_S\boldsymbol j_0\cdot d\boldsymbol S$，因曲面任意得 $\nabla\times\boldsymbol H=\boldsymbol j_0$。

    **第四步**：在界面上取高度趋于零的扁盒，由 (4) 得 $B_{1n}=B_{2n}$；对闭合曲面用散度定理即得 $\oint_S\boldsymbol B\cdot d\boldsymbol S=0$。

    **结论**：$\boldsymbol H$ 的环流只由传导电流给出，而 $\boldsymbol B$ 的法向分量在任意界面上连续。 $\square$

由定理 2.1 的 $\nabla\cdot\boldsymbol B=0$ 得 $\nabla\cdot\boldsymbol H=-\nabla\cdot\boldsymbol M$，磁化不均匀处犹如体“磁荷”的源。

!!! abstract "定理 2.2（界面上的磁场切向分量）"
    两种介质的界面上，取 $\boldsymbol n$ 由介质 1 指向介质 2。无自由面电流时

    $$H_{1t}=H_{2t};$$

    有自由面电流密度 $\boldsymbol K_0$ 时

    $$\boldsymbol n\times(\boldsymbol H_2-\boldsymbol H_1)=\boldsymbol K_0.$$

??? note "证明"
    **要证**：上述 $\boldsymbol H$ 的切向衔接条件。

    **已知**：安培环路定理 $\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,\mathrm{内}}$（定理 2.1）；研究对象为稳恒情形；$\boldsymbol n$ 由介质 1 指向介质 2。

    **第一步**（取回路）：在界面上取跨界面窄矩形回路，两条长边平行于界面、长度 $\Delta l$，短边长度趋于零；取回路正方向使其面法向为 $\boldsymbol n\times\Delta\boldsymbol l$，则所围电流只有穿过它的自由面电流。

    **第二步**（取极限）：长边贡献之差为 $(\boldsymbol H_2-\boldsymbol H_1)\cdot\Delta\boldsymbol l$，短边贡献趋于零；有面电流时右端为 $\boldsymbol K_0\cdot(\boldsymbol n\times\Delta\boldsymbol l)$，对任意切向 $\Delta\boldsymbol l$ 成立，于是 $\boldsymbol n\times(\boldsymbol H_2-\boldsymbol H_1)=\boldsymbol K_0$；令 $\boldsymbol K_0=\boldsymbol 0$ 得 $H_{1t}=H_{2t}$。

    **结论**：无自由面电流时 $\boldsymbol H$ 的切向分量连续；有自由面电流时其跃变由 $\boldsymbol K_0$ 决定。 $\square$

## 3. 磁化规律：抗磁、顺磁与铁磁

弱场下各向同性介质的响应近似线性，可用一个无量纲的磁化率概括；抗磁与顺磁的磁化率都只有 $10^{-5}$ 量级，机制却相反，铁磁则出现非线性、磁滞与相变。以下用 $M,B,H$ 表示相应矢量的大小。

!!! abstract "定义 3.1（磁化率与磁导率）"
    各向同性线性介质中

    $$\boldsymbol M=\chi_m\boldsymbol H,\qquad \mu_r=1+\chi_m,\qquad \boldsymbol B=\mu_0\mu_r\boldsymbol H=\mu\boldsymbol H,$$

    $\chi_m$ 为无量纲**磁化率**（magnetic susceptibility），$\mu_r$ 为**相对磁导率**（relative permeability），$\mu=\mu_0\mu_r$ 为**磁导率**（permeability）。顺磁质 $0<\chi_m$，量级 $10^{-5}$ 至 $10^{-4}$；抗磁质 $\chi_m<0$，绝对值 $10^{-5}$ 至 $10^{-6}$；铁磁质 $\chi_m$ 随场强变化，可达 $10^3$ 量级。

!!! abstract "性质 3.1（磁感应线折射）"
    两种线性各向同性介质（磁导率 $\mu_1,\mu_2$）的界面上无自由面电流时，磁感应线与界面法线的夹角 $\theta_1,\theta_2$ 满足

    $$\frac{\tan\theta_1}{\tan\theta_2}=\frac{\mu_1}{\mu_2}.$$

    高 $\mu$ 介质内的磁感应线趋于与界面平行，磁通量集中在高 $\mu$ 材料中。

??? note "证明"
    **要证**：$\tan\theta_1/\tan\theta_2=\mu_1/\mu_2$。

    **已知**：定理 2.1 的 $B_{1n}=B_{2n}$；定理 2.2 的 $H_{1t}=H_{2t}$；线性各向同性介质中 $\boldsymbol B_i=\mu_i\boldsymbol H_i$；$\theta_i$ 为介质 $i$ 中磁感应线与界面法线的夹角。

    **第一步**：由 $\tan\theta_i=B_{it}/B_{in}$ 与 $B_{it}=\mu_iH_{it}$，得 $\dfrac{\tan\theta_1}{\tan\theta_2}=\dfrac{B_{1t}/B_{1n}}{B_{2t}/B_{2n}}=\dfrac{\mu_1H_{1t}/B_{1n}}{\mu_2H_{2t}/B_{2n}}$。

    **第二步**：用 $H_{1t}=H_{2t}$、$B_{1n}=B_{2n}$，上式化为 $\mu_1/\mu_2$。

    **结论**：磁感应线按两介质磁导率之比折射；高 $\mu$ 介质内的磁感应线趋于与界面平行。 $\square$

**抗磁性**（diamagnetism）来自外场感生的附加磁矩：满壳层原子没有固有磁矩，电子在外场中作拉莫尔进动（Larmor precession），附加磁矩与外场反向，对所有轨道平均后 $\Delta\boldsymbol{\mu}_e=-\dfrac{e^2\langle r^2\rangle}{6m_e}\boldsymbol B$，其中 $\langle r^2\rangle$ 为电子轨道半径平方的平均。因此 $\chi_m<0$、$\mu_r<1$，且一般几乎不随温度变化；抗磁性是所有物质都有的背景，只在顺磁或铁磁响应更强时被掩盖。

**顺磁性**（paramagnetism）来自固有磁矩：分子磁矩受力矩 $\boldsymbol{\mu}_m\times\boldsymbol B$ 而取向，热运动与之竞争。小场下按玻尔兹曼分布展开可得居里定律 $\chi_m\propto1/T$；强场或低温下磁化强度趋于饱和。

!!! abstract "定理 3.1（顺磁性的居里定律）"
    固有磁矩为 $\mu_m$、数密度为 $n$ 的各向同性顺磁质，在 $|\mu_mB|\ll kT$ 时

    $$\chi_m=\frac{\mu_0n\mu_m^2}{3kT}=\frac{C}{T},$$

    其中 $k$ 为玻尔兹曼常数（$k=1.38\times10^{-23}\ \mathrm{J/K}$），$T$ 为绝对温度，$C=\mu_0n\mu_m^2/(3k)$ 为居里常数。

??? note "推导"
    **要证**：上述 $\chi_m$ 表达式。

    **已知**：(1) 磁矩在外场中的势能 $\varepsilon_p=-\mu_mB\cos\theta$，$\theta$ 为磁矩与外场夹角；(2) 热平衡取向服从玻尔兹曼分布 $dn\propto e^{-\varepsilon_p/kT}\sin\theta\,d\theta$；(3) $|\mu_mB|\ll kT$；(4) 顺磁质 $\mu_r\simeq1$，取 $B=\mu_0H$。

    **第一步**：把 (1) 代入 (2) 并取一级近似，$dn=\dfrac{n}{2}\left(1+\dfrac{\mu_mB\cos\theta}{kT}\right)\sin\theta\,d\theta$，常数由 $\int_0^\pi dn=n$ 定出。

    **第二步**：磁化强度 $M=\int\mu_m\cos\theta\,dn=\dfrac{n\mu_m^2B}{kT}\cdot\dfrac12\int_0^\pi\cos^2\theta\sin\theta\,d\theta$，而 $\int_0^\pi\cos^2\theta\sin\theta\,d\theta=\dfrac23$，故 $M=\dfrac{n\mu_m^2B}{3kT}$。

    **第三步**：用 $B=\mu_0H$ 得 $M=\dfrac{\mu_0n\mu_m^2}{3kT}H$，与 $\chi_mH$ 比较得 $\chi_m=\dfrac{\mu_0n\mu_m^2}{3kT}=\dfrac CT$。

    **结论**：小场下 $\chi_m$ 与 $T$ 成反比，即居里定律；温度升高使取向更困难，强场或极低温下一级展开失效，磁化趋于饱和。 $\square$

**铁磁性**（ferromagnetism）要求原子自旋通过交换作用强耦合，在微小区域内自发同向排列，形成**磁畴**（magnetic domain）。无外场时各磁畴取向相消，宏观 $\boldsymbol M=\boldsymbol 0$；外场下畴壁移动与磁畴转向使 $\boldsymbol M$ 急剧增大，直至饱和。外场撤去后磁畴不能完全复原，出现剩磁（remanence）与磁滞（hysteresis）：以 $H_c$ 为矫顽力（coercivity，使磁化强度回到零的反向磁场强度），以 $B_r$ 为剩磁的磁感应强度，以 $T_C$ 为居里温度（Curie temperature，超过后转为顺磁）。软磁材料追求窄回线与低 $H_c$，硬磁材料追求宽回线与高 $H_c$。

## 4. 磁路定律与磁屏蔽

高磁导率材料把磁通量约束在铁芯内，形成**磁路**（magnetic circuit）。仿照电路可以写出串联磁阻关系；但 $\mu$ 非线性使这种“欧姆定律”只宜作定性估算，不能代替磁场方程。

!!! abstract "定义 4.1（磁动势、磁位差与磁阻）"
    线圈匝数为 $N$、电流为 $I$ 时，**磁动势**（magnetomotive force）为

    $$F_m=NI,\qquad [F_m]=\mathrm{A},$$

    一段长为 $l$、截面积为 $S$、磁导率为 $\mu$ 的均匀磁路的**磁位差**（magnetic potential difference）与**磁阻**（magnetic reluctance）分别为

    $$U_m=Hl,\qquad R_m=\frac{l}{\mu S},$$

    其中 $H$ 为该段内的磁场强度，$[U_m]=\mathrm{A}$、$[R_m]=\mathrm{A/Wb}$。忽略漏磁时磁通量连续，节点处 $\sum_i\Phi_i=0$，串联磁路的磁位差满足 $\sum_iH_il_i=\sum_jN_jI_j$，$\Phi_i$ 为各段磁通量。

!!! abstract "定理 4.1（含气隙磁路的磁通量与磁感应强度）"
    铁芯平均长度为 $l$、相对磁导率为 $\mu_r$，气隙长为 $l_0$，截面积同为 $S$，线圈匝数为 $N$、电流为 $I$；忽略漏磁时

    $$\Phi=\frac{NI}{\dfrac{l}{\mu_0\mu_rS}+\dfrac{l_0}{\mu_0S}},\qquad B=\frac{\mu_0\mu_rNI}{l+\mu_rl_0}.$$

    其中 $\Phi$ 为磁通量（magnetic flux），$B$ 为铁芯与气隙中相同的磁感应强度（magnetic induction）。

??? note "推导"
    **要证**：$\Phi$ 与 $B$ 的上述表达式。

    **已知**：(1) 安培环路定理在无自由面电流磁路上积分为 $\oint\boldsymbol H\cdot d\boldsymbol l=\sum NI$（定理 2.1）；(2) 忽略漏磁，铁芯与气隙中 $\Phi$ 相同；(3) 线性介质中 $H=\Phi/(\mu S)$。

    **第一步**：沿磁路积分，$Hl+H_0l_0=NI$，其中 $H$、$H_0$ 分别为铁芯与气隙中的磁场强度。

    **第二步**：由 (3) 得 $H=\dfrac{\Phi}{\mu_0\mu_rS}$、$H_0=\dfrac{\Phi}{\mu_0S}$，代入得 $\Phi\left(\dfrac{l}{\mu_0\mu_rS}+\dfrac{l_0}{\mu_0S}\right)=NI$。

    **第三步**：解出 $\Phi$，再用 $B=\Phi/S$ 得 $B=\dfrac{\mu_0\mu_rNI}{l+\mu_rl_0}$。

    **结论**：两个表达式成立；忽略漏磁与均匀截面是推导的关键条件。 $\square$

当 $l_0\to0$ 时还原为无气隙磁路 $\Phi=\mu_0\mu_rSNI/l$；当气隙磁阻远大于铁芯磁阻（$l_0\gg l/\mu_r$）时，磁动势几乎全降在气隙上，很小的 $l_0$ 变化就能显著改变 $B$。

磁路与电路只是形式类比：$\mu$ 随 $H$ 变化，且 $F_m=0$ 时因剩磁仍有 $\Phi\ne0$，不能把磁路欧姆定律当作线性精确公式。**电磁铁吸力**由气隙磁压给出：$F=\dfrac{B_0^2S_0}{2\mu_0}$；交流励磁时 $B_0=B_m\sin\omega t$，平均吸力为 $\dfrac{B_m^2S_0}{4\mu_0}$，频率为电源的两倍，衔铁会颤动。其中 $B_0$、$S_0$ 为气隙中的磁感应强度与截面积，$B_m$ 为其幅值，$\omega$ 为电源角频率。

**磁屏蔽**（magnetic shielding）：静磁场与低频磁场用高 $\mu$ 铁磁材料（软铁、硅钢、坡莫合金）做成闭合罩，磁感应线优先走低磁阻的壳层，罩内场被分流；效果取决于 $\mu$、壁厚、开孔与几何。高频时铁磁材料的 $\mu$ 随频率变化，改用良导体并依靠涡流与趋肤深度屏蔽，见[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)。

## 5. 特殊与新型磁性材料

铁磁、反铁磁与亚铁磁都是自旋有序态，区别在于次晶格磁矩如何排列；低维与微结构材料又引入超顺磁、巨磁电阻与超导抗磁等新现象。

!!! abstract "定义 5.1（反铁磁性与亚铁磁性）"
    除铁磁性外，自旋有序态还有**反铁磁性**（antiferromagnetism）与**亚铁磁性**（ferrimagnetism）：前者两个等价次晶格的自旋反平行、大小相等，净自发磁化为零；后者反平行次晶格磁矩大小不等，抵消不完，有净自发磁矩。

反铁磁体的磁化率与弱磁质相当，在奈尔温度 $T_N$（Néel temperature）处出现尖峰，高于 $T_N$ 变为顺磁，MnO、MnF$_2$ 为典型材料；亚铁磁体的宏观磁化曲线与铁磁相似，也伴磁滞与居里温度。铁氧体（ferrite）$\mathrm{MO\cdot Fe_2O_3}$（M 为二价金属）与磁铁矿 $\mathrm{Fe_3O_4}$ 属亚铁磁，电阻率高，适合高频磁芯。

**纳米磁性**（nanomagnetism）：粒径在 $1$–$100\ \mathrm{nm}$ 的超细粉、纤维或薄膜，比表面积与表面各向异性大；颗粒尺寸降到约 $20\ \mathrm{nm}$ 以下时矫顽力可比块体提高约三个数量级，继续降到约 $6\ \mathrm{nm}$ 以下则矫顽力与剩磁趋于零，进入**超顺磁**（superparamagnetism）态：无磁滞回线，不同温度下的 $M$-$H/T$ 曲线重合。纳米颗粒用于高密度磁记录与磁流体。

**巨磁电阻**（giant magnetoresistance, GMR）：磁电阻（magnetoresistance）定义为 $\mathrm{MR}=(\rho_H-\rho_0)/\rho_0$，其中 $\rho_H$、$\rho_0$ 分别为有、无外场时的电阻率。Fe/Cr 等铁磁/非磁多层膜中相邻铁层反平行时自旋相关散射强、电阻大，外场使磁矩平行时电阻显著减小，变化率比普通磁电阻高一个数量级以上；以绝缘层 $\mathrm{Al_2O_3}$ 隔开的结构出现**隧道磁电阻**（tunnel magnetoresistance, TMR）。读出磁头与磁性随机存储器（MRAM）利用的正是电阻随磁化状态改变。

**超导体磁性**：超导体在**迈斯纳效应**（Meissner effect）下内部 $\boldsymbol B=\boldsymbol 0$，且与加场历史无关，等效为完全抗磁体；第 I 类超导体的临界磁场随温度按 $H_c(T)=H_c(0)[1-(T/T_c)^2]$ 下降，磁场只在伦敦穿透深度 $\lambda_L$ 内指数衰减。第 II 类超导体在 $H_{c1}$ 与 $H_{c2}$ 之间有混合态，磁通量以量子化涡旋穿入，磁通量子 $\Phi_0=h/(2e)\approx2.07\times10^{-15}\ \mathrm{Wb}$。其中 $H_c(0)$、$T_c$ 为零温临界磁场与临界温度，$H_{c1}$、$H_{c2}$ 为下、上临界场，$h$ 为普朗克常数，$e$ 为元电荷。

## 6. 磁场能量与磁能密度

稳恒电流建立磁场时，电源对抗自感电动势做功，能量储存在磁场中；撤去电源后，这部分能量通过感应电流在电阻上耗散。先把能量写成线圈系统形式，再换成场量。

!!! abstract "定理 6.1（载流线圈系统的磁能）"
    线性介质中，$N$ 个自身电感为 $L_i$、互感为 $M_{ik}$、电流为 $I_i$ 的线圈系统，总磁能为

    $$W_m=\frac12\sum_iL_iI_i^2+\sum_{i<k}M_{ik}I_iI_k=\frac12\sum_{i,k}M_{ik}I_iI_k,$$

    其中约定 $M_{ii}=L_i$。$L_i$ 为自感（self-inductance），$M_{ik}$ 为互感（mutual inductance）；$W_m$ 的单位为 J。

??? note "推导"
    **要证**：上述单线圈与多线圈的磁能表达式。

    **已知**：线圈 $i$ 的磁链 $\Psi_i=\sum_kM_{ik}I_k$（$\Psi_i$ 为磁链，flux linkage；$M_{ii}=L_i$，$M_{ik}=M_{ki}$）与 $\mathcal E_i=-d\Psi_i/dt$（[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)）；线性介质中 $L_i$、$M_{ik}$ 不随电流变化；电源克服感应电动势的功率为 $\sum_iI_i\,d\Psi_i/dt$。

    **第一步**：电流从零缓慢增至终值 $I_i$，磁能增量为 $dW_m=\sum_iI_i\,d\Psi_i=\sum_{i,k}M_{ik}I_i\,dI_k$。

    **第二步**：由 $M_{ik}=M_{ki}$，$\sum_{i,k}M_{ik}I_i\,dI_k=\frac12\,d\big(\sum_{i,k}M_{ik}I_iI_k\big)$；从零积分得 $W_m=\frac12\sum_{i,k}M_{ik}I_iI_k=\frac12\sum_iL_iI_i^2+\sum_{i<k}M_{ik}I_iI_k$。

    **结论**：磁能是电流的二次型，由自感与互感完全确定；互感项的正负由两线圈电流的相对绕向吸收进 $M_{ik}$ 的符号。 $\square$

两个线圈的互感能 $W_{12}=M_{12}I_1I_2$ 可写成小线圈磁矩与外场的点积：小线圈 2 的磁矩 $\boldsymbol{\mu}_2=I_2\boldsymbol S_2$（$\boldsymbol S_2$ 为有向面积），则 $W_{12}=\boldsymbol{\mu}_2\cdot\boldsymbol B_1$。若保持线圈 1 的电流固定、只考察线圈 2 的机械势能，则势能为 $-\boldsymbol{\mu}_2\cdot\boldsymbol B_1$，受力 $\boldsymbol F=\nabla(\boldsymbol{\mu}_2\cdot\boldsymbol B_1)$；符号差来自外源在移动线圈 2 时所做的功。

!!! abstract "定理 6.2（磁场能量密度与场能积分）"
    线性各向同性介质中，磁场能量密度（magnetic energy density）与总磁能为

    $$w_m=\frac12\boldsymbol B\cdot\boldsymbol H=\frac{B^2}{2\mu}=\frac12\mu H^2,\qquad W_m=\int_Vw_m\,dV.$$

    对非线性介质，$\frac12BH$ 不再成立，需沿实际磁化过程积分；磁滞回线所围面积就是单位体积每周期的磁滞损耗。

??? note "推导"
    **要证**：$W_m=\frac12\int_V\boldsymbol B\cdot\boldsymbol H\,dV$，从而 $w_m=\frac12\boldsymbol B\cdot\boldsymbol H$。

    **已知**：定理 2.1 的 $\nabla\times\boldsymbol H=\boldsymbol j_0$；磁矢势（vector potential）$\boldsymbol A$ 满足 $\nabla\times\boldsymbol A=\boldsymbol B$，且线性介质中 $W_m=\frac12\int\boldsymbol A\cdot\boldsymbol j_0\,dV$（[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)）；电流局域分布，无穷远边界项为零。

    **第一步**：把 $\boldsymbol j_0=\nabla\times\boldsymbol H$ 代入并用恒等式 $\boldsymbol A\cdot(\nabla\times\boldsymbol H)=\boldsymbol H\cdot(\nabla\times\boldsymbol A)-\nabla\cdot(\boldsymbol A\times\boldsymbol H)$，边界项积分为零，得 $W_m=\frac12\int\boldsymbol H\cdot(\nabla\times\boldsymbol A)\,dV=\frac12\int\boldsymbol H\cdot\boldsymbol B\,dV$。

    **第二步**：由 $\boldsymbol B=\mu\boldsymbol H$（各向同性线性介质）得 $w_m=\frac12\boldsymbol B\cdot\boldsymbol H=\frac12\mu H^2=\dfrac{B^2}{2\mu}$；$W_m=\int_Vw_m\,dV$ 即场能积分。

    **结论**：磁场能量以密度 $\frac12\boldsymbol B\cdot\boldsymbol H$ 分布在磁场所在空间，而非集中在电流上。 $\square$

## 例题

!!! example "例 1.1（均匀磁化圆柱棒的表面磁化电流）"
    一根很长的圆柱形磁介质沿轴向均匀磁化，磁化强度为 $\boldsymbol M=M\hat{\boldsymbol z}$。求侧面的磁化面电流密度及棒中心、端面中心处的磁感应强度。

??? note "解答"
    **第一步**（面电流）：取外法向 $\hat{\boldsymbol n}=\hat{\boldsymbol r}$，由定理 1.1 的 $\boldsymbol K_M=\boldsymbol M\times\hat{\boldsymbol n}=M\hat{\boldsymbol z}\times\hat{\boldsymbol r}=M\hat{\boldsymbol\varphi}$，即绕轴环流，其中 $\hat{\boldsymbol\varphi}$ 为绕轴方位单位矢量；端面外法向沿轴、与 $\boldsymbol M$ 共线，$\boldsymbol K_M=\boldsymbol 0$。

    **第二步**（等效螺线管）：面电流密度 $M$ 相当于单位长度安匝数为 $M$ 的密绕螺线管，故棒内部中心 $B_C=\mu_0M$。

    **第三步**（端面中心）：半无限长螺线管端口轴向场为内部场的一半，故端面中心 $B_{\mathrm{end}}=\frac12\mu_0M$。

    **第四步**（方向）：磁感应线在棒内沿 $+\hat{\boldsymbol z}$、在外部绕回，与环流方向符合右手定则；磁化体电流为零，所有磁性来自侧面磁化电流。 $\square$

!!! example "例 1.2（同轴电缆单位长度的磁场能量与自感）"
    同轴电缆内导体半径为 $a=1\ \mathrm{mm}$、电流 $I$ 均匀分布，外导体为半径 $b=5\ \mathrm{mm}$ 的薄壁圆筒，电流 $I$ 反向；两导体间充满相对磁导率 $\mu_r=2$ 的介质，内导体中 $\mu_r=1$。求单位长度磁能并由此得单位长度自感。

??? note "解答"
    **第一步**（求场）：由轴对称性，取半径为 $r$ 的同轴圆为安培环路，由安培环路定理，$r<a$ 时 $H_1=\dfrac{Ir}{2\pi a^2}$；$a<r<b$ 时 $H_2=\dfrac{I}{2\pi r}$；$r>b$ 时包围电流为零，$H=0$。

    **第二步**（能量密度）：$w_1=\dfrac{\mu_0H_1^2}{2}=\dfrac{\mu_0I^2r^2}{8\pi^2a^4}$，$w_2=\dfrac{\mu_0\mu_rH_2^2}{2}=\dfrac{\mu_0\mu_rI^2}{8\pi^2r^2}$。

    **第三步**（积分）：单位长度 $W_1=\int_0^aw_1\,2\pi r\,dr=\dfrac{\mu_0I^2}{16\pi}$，$W_2=\int_a^bw_2\,2\pi r\,dr=\dfrac{\mu_0\mu_rI^2}{4\pi}\ln\dfrac ba$。

    **第四步**（自感）：$W=W_1+W_2=\frac12L'I^2$，故单位长度自感 $L'=\dfrac{\mu_0}{8\pi}+\dfrac{\mu_0\mu_r}{2\pi}\ln\dfrac ba$。代入上述数值，得 $L'\approx0.694\ \mu\mathrm{H/m}$。 $\square$

## 习题

1. 抗磁性与顺磁性的磁化率都很小，为什么前者几乎不随温度变化，而后者近似服从 $1/T$？

2. 某磁路铁芯的 $\mu_r=2000$，平均长度 $l=20\ \mathrm{cm}$，气隙 $l_0=1\ \mathrm{mm}$，截面积同为 $S=1\ \mathrm{cm^2}$。忽略漏磁，求气隙磁阻与铁芯磁阻之比及总磁阻。

??? note "习题答案"
    **1.** 抗磁性来自外场感生的电子轨道附加磁矩，其大小正比于 $\langle r^2\rangle$ 与外场，与热运动无关，故 $\chi_m$ 几乎不依赖 $T$；顺磁性来自固有磁矩的取向，热运动阻止取向，小场下 $\chi_m\propto1/T$。

    **2.** 记气隙与铁芯磁阻为 $R_{m0}$、$R_{m1}$。$R_{m0}/R_{m1}=\dfrac{l_0/(\mu_0S)}{l/(\mu_0\mu_rS)}=\dfrac{\mu_rl_0}{l}=\dfrac{2000\times10^{-3}}{0.2}=10$。$R_{m1}=\dfrac{0.2}{4\pi\times10^{-7}\times2000\times10^{-4}}\approx7.96\times10^5\ \mathrm{A/Wb}$，故总磁阻 $(1+10)R_{m1}\approx8.75\times10^6\ \mathrm{A/Wb}$。

## 相关页面

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：安培环路定理、磁介质初步与自感磁能。
- [多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)：磁化强度与 $\boldsymbol H$ 的引入、宏观麦克斯韦方程组。
- [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)：介质中的色散、导体趋肤效应与波的能量输运。
- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：静电能的场积分，可与磁能类比。
- [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)：矢量分析与场论的数学工具。

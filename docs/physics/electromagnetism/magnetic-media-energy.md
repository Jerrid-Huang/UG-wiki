# 磁介质、磁性材料与磁场能量

磁化介质中的总磁场由传导电流与磁化电流共同产生，直接求总场既要知道介质内部难以观测的分子电流，也要处理自洽的边界条件。本页先把磁化电流写成磁化强度 $\boldsymbol M$ 的旋度与表面跃变，引入磁场强度 $\boldsymbol H$ 使环路定理只认传导电流；再用磁化率、磁滞回线等概念概括抗磁、顺磁与铁磁的响应，讨论磁路与磁屏蔽，以及特殊和新型磁性材料。最后从载流线圈系统出发，把磁能改写成磁场能量密度的体积分。

!!! tip "前置与后续"
    - 前置：[稳恒电流与磁场](magnetostatics.md)（安培环路定理、磁通量与自感）、[多极展开与电介质](multipoles-dielectrics.md)（$\boldsymbol H$ 与宏观 Maxwell 方程组）
    - 后续：[麦克斯韦方程组与电磁波](maxwell-waves.md)（介质中的色散与导体趋肤效应）

## 1. 磁化强度与磁化电流

安培的分子电流图像把磁性归因于原子内部的环流：每个分子的磁矩是各电子轨道磁矩与自旋磁矩的矢量和，原子核磁矩约小三个数量级，通常忽略。无外场时分子磁矩取向无规或相互抵消，宏观 $\boldsymbol M=0$；外场使它们部分转向或改变轨道，介质才显出磁性。

!!! abstract "定义 1.1（磁化强度）"
    在包含大量分子的体积元 $\Delta V$ 内定义**磁化强度**

    $$\boldsymbol M=\frac{1}{\Delta V}\sum_i\boldsymbol{\mu}_{m,i}=n\boldsymbol{\mu}_a,$$

    其中 $n$ 为分子数密度，$\boldsymbol{\mu}_a$ 为平均分子磁矩，$[\boldsymbol M]=\mathrm{A/m}$。体积元的线度要远大于分子间距、又远小于 $\boldsymbol M$ 的非均匀尺度，统计平均才有意义。

电子轨道磁矩与角动量满足 $\boldsymbol{\mu}_l=-\dfrac{e}{2m_e}\boldsymbol L$；氢原子经典圆轨道估算给出 $\mu_l\simeq9.27\times10^{-24}\,\mathrm{A\cdot m^2}$，与玻尔磁子 $\mu_B=e\hbar/(2m_e)\approx9.27\times10^{-24}\,\mathrm{A\cdot m^2}$ 同量级。自旋磁矩同量级，原子磁矩由电子壳层的总角动量与自旋态决定。

!!! abstract "定理 1.1（磁化电流与磁化强度）"
    穿过以回路 $L$ 为边界的曲面的总磁化电流为

    $$I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l,$$

    其体密度与面密度分别为

    $$\boldsymbol j_M=\nabla\times\boldsymbol M,\qquad \boldsymbol K_M=(\boldsymbol M_1-\boldsymbol M_2)\times\boldsymbol n,$$

    其中 $\boldsymbol n$ 由介质 1 指向介质 2。单块磁化介质与真空交界时取 $\boldsymbol M_2=0$，$\boldsymbol K_M=\boldsymbol M\times\boldsymbol n$（$\boldsymbol n$ 为外法向）。均匀磁化体内 $\boldsymbol j_M=0$，只有非均匀磁化或界面才出现宏观磁化电流。

??? note "证明"
    **要证**：$I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l$，以及 $\boldsymbol j_M$、$\boldsymbol K_M$ 的表达式。

    **已知**：(1) 定义 1.1 的 $\boldsymbol M=nI_a\boldsymbol S_a$；(2) 分子环流只有在被以 $L$ 为边界的曲面截断时才贡献穿过曲面的电流；(3) 斯托克斯定理；(4) 面电流是单位宽度上穿过的电流。

    **第一步**：在 $L$ 上取弧元 $d\boldsymbol l$，能被它扫过的分子环，其中心位于截面积为 $\boldsymbol S_a\cdot d\boldsymbol l$ 的柱体内；这些环的贡献为 $nI_a\boldsymbol S_a\cdot d\boldsymbol l=\boldsymbol M\cdot d\boldsymbol l$。

    **第二步**：沿 $L$ 积分得 $I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l$；反向穿过的环自然给出负贡献，正负号由右手定则约定。

    **第三步**：由斯托克斯定理 $\oint_L\boldsymbol M\cdot d\boldsymbol l=\int_S(\nabla\times\boldsymbol M)\cdot d\boldsymbol S$，与 $I_M=\int_S\boldsymbol j_M\cdot d\boldsymbol S$ 比较，得 $\boldsymbol j_M=\nabla\times\boldsymbol M$。

    **第四步**：在两种介质的界面取极窄矩形回路，两条长边的贡献为 $(\boldsymbol M_1-\boldsymbol M_2)\cdot d\boldsymbol l$，除以回路宽度即得面电流密度；方向由右手定则给出 $\boldsymbol K_M=(\boldsymbol M_1-\boldsymbol M_2)\times\boldsymbol n$。

    **结论**：磁化电流完全由 $\boldsymbol M$ 的旋度与边界跃变决定，均匀磁化时体电流为零，磁性只体现在表面。$\square$

## 2. 磁介质中的基本定理与磁场强度

介质中的总场是传导电流场与磁化电流场之和。将磁化电流用 $\boldsymbol M$ 表达后，它可以被并入一个新场量，使环路定理的右端只剩传导电流；但 $\boldsymbol B$ 恒无散，这个新场量一般有散，不能与 $\boldsymbol B$ 混为一谈。

!!! abstract "定义 2.1（磁场强度）"
    定义**磁场强度**

    $$\boldsymbol H=\frac{\boldsymbol B}{\mu_0}-\boldsymbol M,\qquad [\boldsymbol H]=\mathrm{A/m}.$$

    $\boldsymbol H$ 是辅助场量；对运动电荷与电流的磁力仍由 $\boldsymbol B$ 决定。由 $\nabla\cdot\boldsymbol B=0$ 得 $\nabla\cdot\boldsymbol H=-\nabla\cdot\boldsymbol M\ne0$，磁化不均匀处犹如体“磁荷”的源。

!!! abstract "定理 2.1（介质中的环路定理与高斯定理）"
    在稳恒情形

    $$\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,\mathrm{内}},\qquad \nabla\times\boldsymbol H=\boldsymbol j_0,$$

    磁通连续性不受介质影响：

    $$\oint_S\boldsymbol B\cdot d\boldsymbol S=0,\qquad \nabla\cdot\boldsymbol B=0,$$

    对任意界面其法向分量连续：$B_{1n}=B_{2n}$。

??? note "证明"
    **要证**：$\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,\mathrm{内}}$ 与 $\nabla\times\boldsymbol H=\boldsymbol j_0$。

    **已知**：(1) 真空中含全部电流的安培环路定理 $\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0(I_{0,\mathrm{内}}+I_M)$；(2) 定理 1.1 的 $I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l$；(3) 定义 2.1 的 $\boldsymbol H=\boldsymbol B/\mu_0-\boldsymbol M$。

    **第一步**：把 (2) 代入 (1)，得 $\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0I_{0,\mathrm{内}}+\mu_0\oint_L\boldsymbol M\cdot d\boldsymbol l$。

    **第二步**：移项并除以 $\mu_0$，得 $\oint_L(\boldsymbol B/\mu_0-\boldsymbol M)\cdot d\boldsymbol l=I_{0,\mathrm{内}}$，由 (3) 即 $\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,\mathrm{内}}$。

    **第三步**：对任意以 $L$ 为边界的曲面用斯托克斯定理，$\int_S(\nabla\times\boldsymbol H)\cdot d\boldsymbol S=\int_S\boldsymbol j_0\cdot d\boldsymbol S$，因曲面任意得 $\nabla\times\boldsymbol H=\boldsymbol j_0$。

    **第四步**：对 $\boldsymbol B$ 的闭合曲面通量应用散度定理，得 $\nabla\cdot\boldsymbol B=0$；在界面上取高度趋于零的扁盒即得 $B_{1n}=B_{2n}$。

    **结论**：$\boldsymbol H$ 的环流只由传导电流给出，而 $\boldsymbol B$ 的法向分量在任意界面上连续。$\square$

!!! abstract "定理 2.2（边值关系与磁感应线折射）"
    两种介质的界面上，无自由面电流时

    $$B_{1n}=B_{2n},\qquad H_{1t}=H_{2t},\qquad \frac{\tan\theta_1}{\tan\theta_2}=\frac{\mu_1}{\mu_2},$$

    其中 $\theta$ 为磁感应线（或 $\boldsymbol H$ 线）与界面法线的夹角。若界面有自由面电流 $\boldsymbol K_0$，则 $\boldsymbol n\times(\boldsymbol H_1-\boldsymbol H_2)=\boldsymbol K_0$；高磁导率介质内部的磁感应线趋于与界面平行，磁通集中在高 $\mu$ 材料中。

## 3. 磁化规律：抗磁、顺磁与铁磁

弱场下各向同性介质的响应近似线性，可用一个无量纲的磁化率概括；抗磁与顺磁的磁化率都只有 $10^{-5}$ 量级，机制却相反，铁磁则出现非线性、磁滞与相变。

!!! abstract "定义 3.1（磁化率与磁导率）"
    各向同性线性介质中

    $$\boldsymbol M=\chi_m\boldsymbol H,\qquad \mu_r=1+\chi_m,\qquad \boldsymbol B=\mu_0\mu_r\boldsymbol H=\mu\boldsymbol H,$$

    $\chi_m$ 为无量纲**磁化率**，$\mu_r$ 为**相对磁导率**，$\mu=\mu_0\mu_r$ 为**磁导率**。顺磁质 $0<\chi_m$，量级 $10^{-5}$ 至 $10^{-4}$；抗磁质 $\chi_m<0$，量级 $10^{-5}$ 至 $10^{-6}$；铁磁质 $\chi_m$ 随场强变化，可达 $10^3$ 量级。

**抗磁性**来自外场感生的附加磁矩：满壳层原子没有固有磁矩，电子在外场中作拉莫尔进动，附加磁矩与外场反向，对所有轨道平均后 $\Delta\boldsymbol{\mu}_e=-\dfrac{e^2\langle r^2\rangle}{6m_e}\boldsymbol B$。因此 $\chi_m<0$、$\mu_r<1$，且一般几乎不随温度变化；抗磁性是所有物质都有的背景，只在顺磁或铁磁响应更强时被掩盖。

**顺磁性**来自固有磁矩：分子磁矩受力矩 $\boldsymbol{\mu}_m\times\boldsymbol B$ 而取向，热运动与之竞争。小场下按玻尔兹曼分布展开可得居里定律 $\chi_m=C/T$；更一般地以居里-外斯定律 $\chi_m=C/(T-T_C)$ 描写相互作用（$T_C$ 为顺磁居里温度），强场或低温下磁化强度趋于饱和。

!!! abstract "定理 3.1（顺磁性的居里定律）"
    固有磁矩为 $\mu_m$、数密度为 $n$ 的顺磁质，在 $|\mu_mB|\ll kT$ 时

    $$\chi_m=\frac{\mu_0n\mu_m^2}{3kT}=\frac{C}{T}.$$

??? note "推导"
    **要证**：上述 $\chi_m$ 表达式。

    **已知**：(1) 磁矩在外场中的势能 $\varepsilon_p=-\mu_mB\cos\theta$；(2) 热平衡取向服从玻尔兹曼分布 $dn\propto e^{-\varepsilon_p/kT}\sin\theta\,d\theta$；(3) $|\mu_mB|\ll kT$；(4) 线性介质中 $B=\mu_0H$。

    **第一步**：把 (1) 代入 (2) 并取一级近似，$dn=\dfrac{n}{2}\left(1+\dfrac{\mu_mB\cos\theta}{kT}\right)\sin\theta\,d\theta$，常数由 $\int_0^\pi dn=n$ 定出。

    **第二步**：磁化强度 $M=\int\mu_m\cos\theta\,dn=\dfrac{n\mu_m^2B}{kT}\cdot\dfrac12\int_0^\pi\cos^2\theta\sin\theta\,d\theta$，而 $\int_0^\pi\cos^2\theta\sin\theta\,d\theta=\dfrac23$，故 $M=\dfrac{n\mu_m^2B}{3kT}$。

    **第三步**：用 $B=\mu_0H$ 得 $M=\dfrac{\mu_0n\mu_m^2}{3kT}H$，与 $\chi_mH$ 比较得 $\chi_m=\dfrac{\mu_0n\mu_m^2}{3kT}=\dfrac CT$。

    **结论**：小场下 $\chi_m$ 与 $T$ 成反比，即居里定律；温度升高使取向更困难，强场或极低温下一级展开失效，磁化趋于饱和。$\square$

**铁磁性**要求原子自旋通过交换作用强耦合，在微小区域内自发同向排列，形成**磁畴**。无外场时各磁畴取向相消，宏观 $\boldsymbol M=0$；外场下畴壁移动与磁畴转向使 $\boldsymbol M$ 急剧增大，直至饱和。退场后磁畴不能完全复原，出现剩磁与磁滞：以 $H_c$ 为矫顽力（使 $M$ 回到零的反向磁场强度），以 $B_r$ 为剩磁，以 $T_C$ 为居里温度（超过后转为顺磁）。磁滞回线所围面积给出单位体积每周期的磁滞损耗，软磁材料追求窄回线与低 $H_c$，硬磁材料追求宽回线与高 $H_c$。环形样品测磁化曲线时用 $H=NI/(2\pi R)$、$B=\Phi/S$，改变 $I$ 即得 $B$-$H$ 曲线。

## 4. 磁路定律与磁屏蔽

高磁导率材料把磁通约束在铁芯内，形成磁路。仿照电路可以写出串联磁阻关系；但 $\mu$ 非线性使这种“欧姆定律”只宜作定性估算，不能代替磁场方程。

!!! abstract "定义 4.1（磁动势、磁位差与磁阻）"
    线圈匝数为 $N$、电流为 $I$ 时，**磁动势**为

    $$F_m=NI,\qquad U_m=Hl,\qquad R_m=\frac{l}{\mu S},$$

    其中 $l$ 为磁路段长度、$S$ 为截面。忽略漏磁时磁通连续给出 $\sum_i\Phi_i=0$，串联磁路的磁位差满足 $\sum_iH_il_i=\sum_jN_jI_j$。

!!! abstract "定理 4.1（含气隙磁路的磁通与磁感应强度）"
    铁芯平均长度为 $l$、相对磁导率为 $\mu_r$，气隙长为 $l_0$，截面积同为 $S$，忽略漏磁时

    $$\Phi_m=\frac{NI}{\dfrac{l}{\mu_0\mu_rS}+\dfrac{l_0}{\mu_0S}},\qquad B=\frac{\mu_0\mu_rNI}{l+\mu_rl_0}.$$

??? note "推导"
    **要证**：$\Phi_m$ 与 $B$ 的上述表达式。

    **已知**：(1) 安培环路定理在无自由面电流的磁路上积分为 $\oint\boldsymbol H\cdot d\boldsymbol l=\sum NI$；(2) 忽略漏磁，铁芯与气隙中 $\Phi_m$ 相同；(3) 线性介质中 $H=\Phi_m/(\mu S)$。

    **第一步**：沿磁路积分，$Hl+H_0l_0=NI$，其中 $H$、$H_0$ 分别为铁芯与气隙中的磁场强度。

    **第二步**：由 (3) 得 $H=\dfrac{\Phi_m}{\mu_0\mu_rS}$、$H_0=\dfrac{\Phi_m}{\mu_0S}$，代入得 $\Phi_m\left(\dfrac{l}{\mu_0\mu_rS}+\dfrac{l_0}{\mu_0S}\right)=NI$。

    **第三步**：解出 $\Phi_m$，再用 $B=\Phi_m/S$ 得 $B=\dfrac{\mu_0\mu_rNI}{l+\mu_rl_0}$。

    **结论**：气隙磁阻远大于同长度铁芯的磁阻时，磁动势几乎全降在气隙上，因此很小的 $l_0$ 变化就能显著改变 $B$。$\square$

磁路与电路只是形式类比：$\mu$ 随 $H$ 变化，且 $F_m=0$ 时因剩磁仍有 $\Phi_m\ne0$，不能把磁路欧姆定律当作线性精确公式。**电磁铁吸力**由气隙磁压给出：$F=\dfrac{B_0^2S_0}{2\mu_0}$；交流励磁时 $B_0=B_m\sin\omega t$，平均吸力为 $\dfrac{B_m^2S_0}{4\mu_0}$，频率为电源的两倍，衔铁会颤动。

**磁屏蔽**：静磁场与低频磁场用高 $\mu$ 铁磁材料（软铁、硅钢、坡莫合金）做成闭合罩，磁力线优先走低磁阻的壳层，罩内场被分流；效果取决于 $\mu$、壁厚、开孔与几何。高频时铁磁材料的 $\mu$ 随频率变化，改用良导体并依靠涡流与趋肤深度屏蔽，见[麦克斯韦方程组与电磁波](maxwell-waves.md)。

## 5. 特殊与新型磁性材料

铁磁、反铁磁与亚铁磁都是自旋有序态，区别在于次晶格磁矩如何排列；低维与微结构材料又引入超顺磁、磁电阻与超导抗磁等新现象。

**反铁磁性**：两个等价次晶格的自旋反平行、大小相等，净自发磁化为零；外场下自旋偏转很小，故 $\chi_m$ 与弱磁质相当，通常随温度升高而增大，在奈尔温度 $T_N$ 处出现尖峰，高于 $T_N$ 变为顺磁体。MnO、MnF$_2$ 等过渡金属化合物是典型例子。

**亚铁磁性**：反平行次晶格磁矩大小不等，抵消不完，故有净自发磁矩；宏观磁化曲线与铁磁相似，也伴磁滞与居里温度。铁氧体 $\mathrm{MO\cdot Fe_2O_3}$（M 为二价金属）与磁铁矿 $\mathrm{Fe_3O_4}$ 属此类；其电阻率高，适合高频磁芯。

**纳米磁性**：粒径在 $1$–$100$ nm 的超细粉、纤维或薄膜，比表面积与表面各向异性大；颗粒尺寸降到约 $20$ nm 以下时矫顽力可比块体提高约三个数量级，继续降到约 $6$ nm 以下则矫顽力与剩磁趋于零，进入超顺磁态：不同温度下的 $M$-$H/T$ 曲线重合且无磁滞回线，磁化率不再服从居里-外斯定律。纳米颗粒还表现出居里温度随尺寸下降、表面自旋无序等小尺寸效应，用于高密度磁记录与磁流体。

**巨磁电阻**：磁电阻定义为 $\mathrm{MR}=(\rho_H-\rho_0)/\rho_0$，其中 $\rho_H$、$\rho_0$ 分别为有、无外场时的电阻率。Fe/Cr 等铁磁/非磁多层膜中相邻铁层反平行时自旋相关散射强、电阻大，外场使磁矩平行时电阻显著减小，变化率比普通磁电阻高一个数量级以上，称巨磁电阻效应（GMR）；以绝缘层 $\mathrm{Al_2O_3}$ 隔开的结构出现隧道磁电阻（TMR）。读出磁头与磁性随机存储器（MRAM）利用的正是电阻随磁化状态改变。

**超导体磁性**：超导体在迈斯纳效应下内部 $\boldsymbol B=0$，与加场历史无关，等效为完全抗磁体 $\boldsymbol M=-\boldsymbol H_a$；临界磁场随温度按 $H_c(T)=H_c(0)[1-(T/T_c)^2]$ 下降。磁场并非在表面突变到零，而是按伦敦穿透深度 $\lambda_L=\sqrt{m^*/(\mu_0n_se^2)}$ 指数衰减 $B=B_0e^{-x/\lambda_L}$，对宏观样品其穿透层厚可近似忽略。第 II 类超导体在下临界场 $H_{c1}$ 与上临界场 $H_{c2}$ 之间有混合态，磁通以量子化涡旋穿入，磁通量子 $\Phi_0=h/(2e)\approx2.07\times10^{-15}\,\mathrm{Wb}$；其高临界场使其比第 I 类更有实用价值。

## 6. 磁场能量与磁能密度

稳恒电流建立磁场时，电源对抗自感电动势做功，能量储存在磁场中；撤去电源后，这部分能量通过感应电流在电阻上耗散。先把能量写成线圈系统形式，再换成场量。

!!! abstract "定理 6.1（载流线圈系统的磁能）"
    线性介质中，$N$ 个自身电感为 $L_i$、互感为 $M_{ik}$ 的线圈系统，总磁能为

    $$W_m=\frac12\sum_iL_iI_i^2+\sum_{i<k}M_{ik}I_iI_k=\frac12\sum_{i,k}M_{ik}I_iI_k,$$

    其中约定 $M_{ii}=L_i$。$I_i$ 的单位为 A，$L_i$、$M_{ik}$ 的单位为 H，故 $W_m$ 的单位为 J。

??? note "推导"
    **要证**：单线圈 $W_m=\frac12LI^2$ 与多线圈求和式。

    **已知**：(1) RL 回路在接通电源时满足 $\mathcal E=IR+L\,dI/dt$；(2) 自感电动势 $\mathcal E_L=-L\,dI/dt$；(3) 互感电动势 $\mathcal E_{1}=-M\,dI_2/dt$；(4) 线性介质中 $L$、$M$ 不随电流变化。

    **第一步**：电源功率 $I\mathcal E=I^2R+LI\,dI/dt=I^2R+\dfrac{d}{dt}\left(\dfrac12LI^2\right)$；第一项是焦耳热，第二项是磁场能的变化。

    **第二步**：把 $I$ 从 $0$ 增至 $I_0$ 积分，磁场能增加 $W_m=\int_0^{I_0}LI\,dI=\dfrac12LI_0^2$；撤去电源后这部分能量正以焦耳热放出。

    **第三步**：两线圈时 $I_2$ 在回路 1 中激起互感电动势 $M\,di_2/dt$，电源多做功 $\int_0^{I_2}I_1M\,di_2=MI_1I_2$；同理 $I_1$ 对回路 2 的贡献相同，且 $M_{12}=M_{21}$，只需计一次。

    **第四步**：三部分相加，并用 $M_{ii}=L_i$ 与对称求和，即得 $W_m=\frac12\sum_iL_iI_i^2+\sum_{i<k}M_{ik}I_iI_k=\frac12\sum_{i,k}M_{ik}I_iI_k$。

    **结论**：磁能是电流的二次型，由自感与互感系数完全确定；互感项的正负由两线圈电流的相对绕向吸收进 $M_{ik}$ 的符号。$\square$

把一个线圈放在另一线圈产生的均匀外场中，互感项就是两者共有的磁能 $W_{12}=MI_1I_2=I_2\int_{S_2}\boldsymbol B_1\cdot d\boldsymbol S_2=\boldsymbol{\mu}_2\cdot\boldsymbol B_1$。多个小线圈在均匀外场中 $W=\boldsymbol{\mu}_{\mathrm{tot}}\cdot\boldsymbol B$。要区分两种语言：这是外源与线圈共同维持电流时**总场能**中的交叉项；若外源电流固定、只考察线圈的机械势能，则为 $-\boldsymbol{\mu}\cdot\boldsymbol B$，受力 $\boldsymbol F=\nabla(\boldsymbol{\mu}\cdot\boldsymbol B)$，符号差来自外源在移动线圈时做的功。

!!! abstract "定理 6.2（磁场能量密度与场能积分）"
    线性各向同性介质中，磁场能量密度与总磁能为

    $$w_m=\frac12\boldsymbol B\cdot\boldsymbol H=\frac{B^2}{2\mu}=\frac12\mu H^2,\qquad W_m=\int_Vw_m\,dV.$$

    对非线性介质，上式的 $\frac12BH$ 不再成立，需沿实际磁化过程积分；磁滞回线所围面积就是单位体积每周期的磁滞损耗。

以长直螺线管为例，$H=nI$、$B=\mu nI$、$L=\mu n^2V$，立即得到 $W_m=\frac12LI^2=\frac12VBH$，说明能量储存在场所在的空间而非导线上。

## 例题

!!! example "例 1.1（均匀磁化圆柱棒的表面磁化电流）"
    一根很长的圆柱形磁介质沿轴向均匀磁化，磁化强度为 $\boldsymbol M=M\hat{\boldsymbol z}$。求侧面的磁化面电流密度及棒中心、端面中心处的磁感应强度。

??? note "解答"
    **第一步**（面电流）：取外法向 $\hat{\boldsymbol n}=\hat{\boldsymbol r}$，$\boldsymbol K_M=\boldsymbol M\times\hat{\boldsymbol n}=M\hat{\boldsymbol z}\times\hat{\boldsymbol r}=M\hat{\boldsymbol\varphi}$，即绕轴环流；端面外法向沿轴、与 $\boldsymbol M$ 共线，$\boldsymbol K_M=0$。

    **第二步**（等效螺线管）：面电流密度 $M$ 相当于单位长度安匝数 $nI=M$ 的密绕螺线管，故棒内部中心 $B_C=\mu_0M$。

    **第三步**（端面中心）：半无限长螺线管端口轴向场为内部场的一半，故端面中心 $B_{\rm end}=\frac12\mu_0M$。

    **第四步**（方向）：磁感线在棒内沿 $+z$、在外部绕回，与环流方向符合右手定则；磁化体电流为零，所有磁性来自侧面束缚电流。$\square$

!!! example "例 1.2（含气隙环形铁芯的励磁匝数）"
    环形铁芯平均直径 $12.5\,\mathrm{cm}$，截面积均匀，开有 $0.2\,\mathrm{cm}$ 的气隙；铁芯在 $B=0.9\,\mathrm{T}$ 时 $H=500\,\mathrm{A/m}$。通以 $1\,\mathrm{A}$ 励磁电流，求获得 $0.9\,\mathrm{T}$ 所需的匝数。

??? note "解答"
    **第一步**（平均磁路）：平均周长 $l=\pi\times12.5=39.27\,\mathrm{cm}$，铁芯部分 $l_1=l-l_0=39.07\,\mathrm{cm}$。

    **第二步**（各段磁位差）：气隙 $H_0=B/\mu_0=0.9/(4\pi\times10^{-7})=7.16\times10^5\,\mathrm{A/m}$，故 $H_0l_0=7.16\times10^5\times2.0\times10^{-3}=1.432\times10^3\,\mathrm{A}$；铁芯 $H_1l_1=500\times0.3907=195\,\mathrm{A}$。

    **第三步**（总磁动势）：忽略漏磁，$NI=H_0l_0+H_1l_1=(1.432\times10^3+195)\,\mathrm{A}=1.628\times10^3\,\mathrm{A}$。

    **第四步**（匝数）：$N=NI/I=1.628\times10^3$，取整约 $1.63\times10^3$ 匝。气隙虽只占约 $0.5\%$ 的长度，却承担约 $88\%$ 的磁动势。$\square$

!!! example "例 1.3（同轴电缆单位长度的磁场能量与自感）"
    同轴电缆内导体半径为 $a$、电流 $I$ 均匀分布，外导体为半径 $b$ 的薄壁圆筒，电流 $I$ 反向；两导体间充满相对磁导率 $\mu_r$ 的介质，内导体中 $\mu_r=1$。求单位长度磁能并由此得单位长度自感。

??? note "解答"
    **第一步**（求场）：$r<a$ 时 $H_1=\dfrac{Ir}{2\pi a^2}$；$a<r<b$ 时 $H_2=\dfrac{I}{2\pi r}$；$r>b$ 时包围电流为零，$H=0$。

    **第二步**（能量密度）：$w_1=\dfrac{\mu_0H_1^2}{2}=\dfrac{\mu_0I^2r^2}{8\pi^2a^4}$，$w_2=\dfrac{\mu_0\mu_rH_2^2}{2}=\dfrac{\mu_0\mu_rI^2}{8\pi^2r^2}$。

    **第三步**（积分）：单位长度 $W_1=\int_0^aw_1\,2\pi r\,dr=\dfrac{\mu_0I^2}{16\pi}$，$W_2=\int_a^bw_2\,2\pi r\,dr=\dfrac{\mu_0\mu_rI^2}{4\pi}\ln\dfrac ba$。

    **第四步**（自感）：$W=\frac12L'I^2$，故 $L'=\dfrac{\mu_0}{8\pi}+\dfrac{\mu_0\mu_r}{2\pi}\ln\dfrac ba$。取 $a=1\,\mathrm{mm}$、$b=5\,\mathrm{mm}$、$\mu_r=2$，得 $L'\approx0.694\,\mu\mathrm{H/m}$。$\square$

## 习题

1. 抗磁性与顺磁性的磁化率都很小，为什么前者几乎不随温度变化，而后者近似服从 $1/T$？

2. 某磁路铁芯的 $\mu_r=2000$，平均长度 $l=20\,\mathrm{cm}$，气隙 $l_0=1\,\mathrm{mm}$，截面积同为 $S=1\,\mathrm{cm^2}$。忽略漏磁，求气隙磁阻与铁芯磁阻之比及总磁阻。

3. 一个 $N=50$ 匝、截面积 $S=4\,\mathrm{cm^2}$、平均长度 $l=20\,\mathrm{cm}$ 的环形线圈绕在 $\mu_r=1000$ 的铁芯上，通以 $1\,\mathrm{A}$ 电流。忽略漏磁，求铁芯中的 $B$ 与储存的磁场能。

??? note "习题答案"
    **1.** 抗磁性来自外场感生的电子轨道附加磁矩，其大小正比于 $\langle r^2\rangle$ 与外场，与热运动无关，故 $\chi_m$ 几乎不依赖 $T$；顺磁性来自固有磁矩的取向，热运动阻止取向，小场下 $\chi_m\propto1/T$。

    **2.** $R_{m0}/R_{m1}=\dfrac{l_0/(\mu_0S)}{l/(\mu_0\mu_rS)}=\dfrac{\mu_rl_0}{l}=\dfrac{2000\times10^{-3}}{0.2}=10$。$R_{m1}=\dfrac{0.2}{4\pi\times10^{-7}\times2000\times10^{-4}}\approx7.96\times10^5\,\mathrm{A/Wb}$，故总磁阻 $(1+10)R_{m1}\approx8.75\times10^6\,\mathrm{A/Wb}$。

    **3.** $H=NI/l=50/0.2=250\,\mathrm{A/m}$，$B=\mu_0\mu_rH=4\pi\times10^{-7}\times1000\times250\approx0.314\,\mathrm{T}$。体积 $V=Sl=4\times10^{-4}\times0.2=8\times10^{-5}\,\mathrm{m^3}$，能量密度 $w=\frac12BH\approx39.3\,\mathrm{J/m^3}$，故 $W=wV\approx3.14\times10^{-3}\,\mathrm{J}$。

## 相关页面

- [稳恒电流与磁场](magnetostatics.md)：安培环路定理、磁介质初步与自感磁能。

- [多极展开与电介质](multipoles-dielectrics.md)：磁化强度与 $\boldsymbol H$ 的引入、宏观 Maxwell 方程组。

- [麦克斯韦方程组与电磁波](maxwell-waves.md)：介质中的色散、导体趋肤效应与波的能量输运。

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：静电能的场积分，可与磁能类比。

# 稳恒电流与电路

电荷的定向运动形成电流，但电流不只是导线中的总流量，更是空间每一点的矢量场。本页从电流密度与连续性方程出发，说明稳恒条件，建立欧姆定律的微观与宏观形式及电功率，再讨论导体界面、导电介质与欧姆定律的限度，并由电源与电动势过渡到基尔霍夫定律、叠加原理和 RC 暂态。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（电势、导体静电平衡与电容），[稳恒电流与磁场](magnetostatics.md)（其中只把电流作为磁场源）
    - 后续：[电路的暂态分析](../circuits/transient-analysis.md)（RC/RL 一阶电路的一般解法），[电阻网络](../circuits/resistive-networks.md)（节点法、网孔法），[模拟电路](../../electronics/analog/index.md)（二极管与晶体管的非线性特性）

## 1. 电流密度与连续性方程

电流是大量载流子的定向运动。金属的载流子是自由电子，电解液是正负离子，半导体是电子与空穴，电离气体是电子与正负离子；真空中则可靠热电子发射或隧道效应形成微弱电流。要维持定向运动，必须用非静电力（电场、化学作用、机械作用等）克服导体的阻碍。

!!! abstract "定义 1.1（电流强度与电流密度）"
    单位时间内通过某截面的电荷量称为**电流强度** $I=dQ/dt$，单位安培 $\mathrm{A}$；方向规定为正电荷定向运动的方向。导体中每一点用**电流密度** $\boldsymbol{j}$ 描述：方向沿该点电流方向，大小等于单位时间穿过垂直方向的单位面积电荷量，二者由

    $$I=\int_S\boldsymbol{j}\cdot d\boldsymbol{S}$$

    联系。载流子电荷为 $q$、数密度为 $n$、漂移速度为 $\boldsymbol{v}$ 时，$\boldsymbol{j}=nq\boldsymbol{v}$。金属中 $n$ 可达 $10^{28}\,\mathrm{m^{-3}}$，而漂移速度只有 $10^{-4}\,\mathrm{m\cdot s^{-1}}$ 量级，电子的无规热运动速度则可达 $10^{6}\,\mathrm{m\cdot s^{-1}}$：热运动不产生宏观电流，定向漂移才产生电流。

!!! abstract "定理 1.1（连续性方程与稳恒条件）"
    电荷守恒要求任意闭合面 $S$ 内电荷的减少率等于流出 $S$ 的净电流，即

    $$\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}=-\frac{d}{dt}\int_V\rho\,dV,\qquad \nabla\cdot\boldsymbol{j}=-\frac{\partial\rho}{\partial t}.$$

    稳恒时各处 $\rho$ 不随时间变化，故

    $$\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}=0,\qquad \nabla\cdot\boldsymbol{j}=0.$$

    这就是稳恒条件：电流线无起点也无终点，只能闭合；此时的电场不随时间变化，称为稳恒电场，满足 $\oint_L\boldsymbol{E}\cdot d\boldsymbol{l}=0$，电势仍然适用。

??? note "证明"
    **要证**：$\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}=-\dfrac{d}{dt}\int_V\rho\,dV$，稳恒时 $\nabla\cdot\boldsymbol{j}=0$。

    **已知**：(1) 电荷守恒；(2) $I=\int_S\boldsymbol{j}\cdot d\boldsymbol{S}$（定义 1.1）。

    **第一步**：取固定区域 $V$，边界 $S$ 取外法向。单位时间流出 $S$ 的电荷为 $\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}$，$V$ 内电荷的减少率为 $-\dfrac{d}{dt}\int_V\rho\,dV$，两者相等。

    **第二步**：由散度定理，左端等于 $\int_V\nabla\cdot\boldsymbol{j}\,dV$，它与 $-\int_V\partial\rho/\partial t\,dV$ 相等；$V$ 任意，故逐点有 $\nabla\cdot\boldsymbol{j}+\partial\rho/\partial t=0$。

    **第三步**：稳恒时 $\partial\rho/\partial t=0$，于是 $\nabla\cdot\boldsymbol{j}=0$，闭合面通量为零，电流线闭合。

    **结论**：连续性方程成立，稳恒电流是无源无汇的闭合电流。$\square$

从连续性方程看，若某处有电流线发出或汇聚，那里就会持续积累电荷、增强电场并反过来阻碍电流；因此真正的稳恒必须处处无源无汇。电流密度在空间构成矢量场，其切线称为电流线，一束电流线围成的管状区域称为电流管。

## 2. 欧姆定律的微观机制与电功率

实验表明，温度恒定时，金属中电流密度与电场强度成正比；这个线性关系既能从微观碰撞图像导出，也能把杂乱的电子运动整理成宏观的电阻与功率。

!!! abstract "定义 2.1（欧姆定律的微分形式）"
    各向同性线性导体中，电流密度与该点电场强度成正比：

    $$\boldsymbol{j}=\sigma\boldsymbol{E},\qquad \rho_e=\frac{1}{\sigma},$$

    $\sigma$ 为**电导率**、$\rho_e$ 为**电阻率**，单位分别为 $\Omega^{-1}\cdot\mathrm{m^{-1}}$ 与 $\Omega\cdot\mathrm{m}$。均匀导体的 $\sigma$ 为常数，非均匀导体的 $\sigma$ 是位置的函数；若 $\sigma$ 还依赖场强，应写成 $\boldsymbol{j}=\sigma(\boldsymbol{E})\boldsymbol{E}$。

!!! abstract "定理 2.1（一段导体的欧姆定律）"
    截面 $S$、长 $l$、电导率均匀为 $\sigma$ 的导体，两端电势差 $U$ 与电流 $I$ 满足

    $$U=IR,\qquad R=\frac{\rho_el}{S}=\frac{l}{\sigma S}.$$

    截面积或电导率沿导线变化时 $R=\int_0^l\rho_e(l)\,\mathrm dl/S(l)$。电阻率只由材料决定，电阻还取决于几何形状与电流的流动方式。温度变化不大时，金属的电阻率可近似写成 $\rho_e=\rho_{e0}(1+\alpha T)$，$T$ 为摄氏温度；半导体和绝缘体常有负的电阻温度系数。

??? note "推导"
    **要证**：$U=IR$，$R=\rho_el/S$。

    **已知**：(1) $\boldsymbol{j}=\sigma\boldsymbol{E}$（定义 2.1）；(2) 稳恒时同一导体各截面电流相同，均匀导体中各截面为等势面；(3) $I=jS$。

    **第一步**：在均匀导体中 $\boldsymbol{j}$ 垂直于截面，$\boldsymbol{E}=\rho_e\boldsymbol{j}$，沿电流方向积分得 $U=\int_0^l\rho_e j\,dl$。

    **第二步**：把 $I=jS$ 代入，得 $U=I\int_0^l\rho_e\,dl/S=IR$，其中 $R=\int_0^l\rho_e\,dl/S$。

    **第三步**：$\rho_e$ 为常数时 $R=\rho_el/S$。

    **结论**：$U=IR$，且电阻由材料与几何共同决定。$\square$

将稳恒条件与欧姆定律合用：在 $\sigma$ 为常数的均匀导体中，$\nabla\cdot\boldsymbol{j}=0$ 给出 $\nabla\cdot\boldsymbol{E}=0$，故体电荷密度为零，净电荷只能分布在导体表面或电导率不均匀处。

!!! abstract "命题 2.1（德鲁特模型的电导率）"
    把金属看成固定在晶格上的原子实与自由电子，电子在两次碰撞间受电场加速、碰撞后速度无规，自由时间按 $e^{-t/\tau}dt$ 分布。设电子数密度为 $n$、电荷为 $q$、质量为 $m$、平均自由时间为 $\tau$，则

    $$\sigma=n\frac{q^2}{m}\tau,\qquad \boldsymbol{j}=\sigma\boldsymbol{E}.$$

    该模型在漂移速度远小于热运动速度、$n$ 与 $\tau$ 不随电场变化的范围内成立。

由 $\langle t^2\rangle=2\tau^2$ 得漂移速度，再取平均自由程 $\lambda=\langle u\rangle\tau$：若 $\lambda$ 与温度无关而热运动速率 $\langle u\rangle\propto\sqrt T$，模型会给出 $\sigma\propto T^{-1/2}$，与金属电导率随温度升高而下降的实际规律不符。经典模型能给出线性关系，却给不出正确的温度依赖，定量解释需要量子理论。

!!! abstract "定理 2.2（电流的功率与焦耳定律）"
    电流通过电压为 $U$ 的一段导体时，电场做功的功率为

    $$P=IU.$$

    对纯电阻，由 $U=IR$ 得

    $$P=I^2R=\frac{U^2}{R},\qquad Q=I^2R\Delta t.$$

    单位体积内的电功率密度为

    $$p=\frac{P}{\Delta V}=\boldsymbol{j}\cdot\boldsymbol{E}=\frac{j^2}{\sigma}.$$

    当导体不是纯电阻（如电动机、蓄电池充电）时，$P=IU$ 仍表示输入的电功率，但输入电能只有一部分转为焦耳热，剩余部分转为机械能或化学能；$Q=I^2R\Delta t$ 只适用于纯电阻。

## 3. 导体界面、导电介质与欧姆定律的限度

当电流从一种导体进入另一种导体，或介质既导电又极化时，单靠欧姆定律不够，必须同时使用稳恒连续性方程与静电学边界条件。界面和介质的行为也暴露出欧姆定律并非普遍成立。

取 $\boldsymbol{n}$ 由区域 1 指向区域 2，稳恒时界面两侧满足

$$\boldsymbol{n}\times(\boldsymbol{E}_2-\boldsymbol{E}_1)=0,\qquad \boldsymbol{n}\cdot(\boldsymbol{j}_2-\boldsymbol{j}_1)=0,\qquad \boldsymbol{n}\cdot(\boldsymbol{D}_2-\boldsymbol{D}_1)=\sigma_f,$$

其中 $\sigma_f$ 是界面自由电荷面密度。第一式来自 $\oint\boldsymbol{E}\cdot d\boldsymbol{l}=0$，第二式来自连续性方程，第三式是介质中的高斯定理。

!!! abstract "定理 3.1（导体分界面上的面电荷）"
    两种金属导体接触，电导率为 $\sigma_1,\sigma_2$、电阻率为 $\rho_{e1},\rho_{e2}$；稳恒时 $j_{1n}=j_{2n}=j_n$。取两侧 $\varepsilon_r\approx1$，则界面出现自由电荷

    $$\sigma_f=\varepsilon_0\left(\frac{j_{2n}}{\sigma_2}-\frac{j_{1n}}{\sigma_1}\right)=\varepsilon_0j_n(\rho_{e2}-\rho_{e1}).$$

    截面积同为 $S$ 时，面上总电荷 $Q_f=\sigma_fS=\varepsilon_0I(\rho_{e2}-\rho_{e1})$。

按铜的 $\rho_e\approx1.7\times10^{-8}\,\Omega\cdot\mathrm m$、铁的 $\rho_e\approx9.7\times10^{-8}\,\Omega\cdot\mathrm m$ 估算，$1\,\mathrm A$ 电流穿过铜–铁界面时 $Q_f\approx7\times10^{-19}\,\mathrm C$，只相当于几个元电荷。这一电荷极小且在稳恒时不变，只负责调整界面两侧的场强，不破坏电流的连续性。

!!! abstract "定理 3.2（导电介质的电阻–电容关系）"
    两导体嵌入均匀各向同性导电介质，电导率 $\sigma$、电容率 $\varepsilon$ 均为常数。同一几何下，两导体间的电阻 $R$ 与电容 $C$ 满足

    $$RC=\frac{\varepsilon}{\sigma}=\rho_e\varepsilon.$$

    乘积 $RC$ 具有时间量纲，是介质的电荷弛豫时间；它只由材料决定，与电极形状无关。若 $\sigma\to0$，$RC\to\infty$，介质趋于理想绝缘。

在载流导电介质中，稳恒电流分布由 $\nabla\cdot(\sigma\boldsymbol{E})=0$ 与边界条件决定，只依赖电导率；求出 $\boldsymbol{E}$ 后，$\boldsymbol{D}=\varepsilon\boldsymbol{E}$ 才决定自由电荷与极化电荷如何分配。因此电导率控制电流与场，电容率控制电荷的分配。铜的弛豫时间 $\rho_e\varepsilon_0\sim10^{-19}\,\mathrm s$，远短于通常电路的时间尺度，故金属内部可视为瞬时中和；玻璃等绝缘体的对应时间则可达秒到千秒量级。

**导电介质。** 电解液靠正负离子导电，电流伴随质量迁移与电极反应；等离子体靠电子与正负离子导电，需要电离源维持；半导体在本征激发下产生电子–空穴对，掺杂后分别形成以电子为主的 N 型和以空穴为主的 P 型，PN 结具有单向导电性。这些介质的电导率依赖于浓度、温度、光照、电场或频率。

**欧姆定律的失效。** 下列情形 $\boldsymbol{j}$ 与 $\boldsymbol{E}$ 不再成线性关系：(1) 金属中 $\boldsymbol{E}>10^3\sim10^4\,\mathrm{V\cdot m^{-1}}$ 时漂移速度可与热运动速度比拟，$\tau$ 随场强变化；(2) 低气压电离气体中分子平均自由程很长，即使在不太强的场下也偏离欧姆定律；(3) 晶体管、电子管、PN 结等器件的 $I$–$U$ 关系非线性；(4) 超导体中 $\boldsymbol{E}=0$ 而电流可长期维持，不能简单视为 $\sigma=\infty$ 的欧姆导体；(5) 各向异性晶体与磁化等离子体中 $\sigma$ 为张量。

应用上，雷电是雷雨云与云、地之间的瞬态大电流放电，通道被强电场击穿成高温等离子体，温度可达 $1.5\times10^4$–$3\times10^4\,{}^\circ\mathrm C$，不满足准稳与欧姆条件；安全用电则用欧姆定律估算人体电流：干燥皮肤小面积接触电阻可达 $10^5\,\Omega$，潮湿或大面积接触时降到 $10^3\,\Omega$；$50\,\mathrm{Hz}$ 交流 $10\,\mathrm{mA}$ 已引起肌肉挛缩，$20\,\mathrm{mA}$ 可致呼吸困难，$100$–$300\,\mathrm{mA}$ 可引发心室颤动。工程上常取 $36\,\mathrm V$ 交流为安全电压，并强调先切断电源再施救。

## 4. 电源与电动势

闭合的稳恒电流要求电荷沿回路绕行一周后回到原处；仅靠静电力无法把正电荷从低电势搬到高电势，因此回路中必须有非静电力。电源就是提供这种非静电力的装置。

!!! abstract "定义 4.1（非静电力场强与电动势）"
    单位正电荷所受的非静电力称为非静电力场强 $\boldsymbol{K}$，电荷 $q$ 所受合力为 $q(\boldsymbol{E}+\boldsymbol{K})$。有非静电力处的欧姆定律推广为

    $$\boldsymbol{j}=\sigma(\boldsymbol{E}+\boldsymbol{K}).$$

    电源内部把单位正电荷从负极移到正极时非静电力做的功定义为**电动势**

    $$\mathcal E=\int_{\text{电源内部}}\boldsymbol{K}\cdot d\boldsymbol{l},$$

    若无法区分电源内外，则取沿闭合回路的积分 $\mathcal E=\oint_L\boldsymbol{K}\cdot d\boldsymbol{l}$。电动势的单位为伏特，由电源本身决定，与外电路是否接通无关。

!!! abstract "定理 4.1（全电路欧姆定律）"
    电动势为 $\mathcal E$、内阻为 $r$ 的电源与外电阻 $R$ 组成闭合回路，稳恒时

    $$\mathcal E=I(R+r),\qquad U=\mathcal E-Ir=IR,$$

    其中 $U$ 是电源两极间（外电路两端）的电压。断路时 $I=0$、$U=\mathcal E$；短路时 $I=\mathcal E/r$。

??? note "证明"
    **要证**：$\mathcal E=I(R+r)$。

    **已知**：(1) $\boldsymbol{j}=\sigma(\boldsymbol{E}+\boldsymbol{K})$（定义 4.1）；(2) 稳恒电场保守，$\oint\boldsymbol{E}\cdot d\boldsymbol{l}=0$；(3) $\mathcal E=\oint\boldsymbol{K}\cdot d\boldsymbol{l}$（定义 4.1）；(4) 外电路 $\boldsymbol{K}=0$，一段均匀导线的电阻 $R=\int dl/(\sigma S)$。

    **第一步**：把 (1) 写成 $\boldsymbol{E}+\boldsymbol{K}=\boldsymbol{j}/\sigma$，沿闭合回路积分，得 $\oint\boldsymbol{E}\cdot d\boldsymbol{l}+\oint\boldsymbol{K}\cdot d\boldsymbol{l}=\oint(\boldsymbol{j}/\sigma)\cdot d\boldsymbol{l}$。

    **第二步**：左端第一项为 $0$、第二项为 $\mathcal E$；右端外电路为 $IR$、内电路为 $Ir$。

    **第三步**：故 $\mathcal E=I(R+r)$。

    **结论**：全电路欧姆定律成立。$\square$

常见的稳恒电源有化学电池（干电池约 $1.5\,\mathrm V$、丹聂耳电池约 $1.1\,\mathrm V$），温差电源（塞贝克效应，$\mathcal E=(S_B-S_A)(T_2-T_1)$，金属 $0$–$80\,\mathrm{\mu V/K}$、半导体 $50$–$1000\,\mathrm{\mu V/K}$），光电池与放射性同位素电池（效率约 $10\%$–$20\%$）。温差电源还可制成热电偶测温：保持一个接点温度固定，测量电动势即可求另一接点温度，接入第三种金属时只要其两端温度相同，电动势不变。

## 5. 直流电路：基尔霍夫定律与叠加原理

欧姆定律与串并联只能解简单回路。多回路网络中不同支路电流不同，需要按节点和回路列方程。基尔霍夫定律实质上是稳恒条件与静电场保守性的集总形式；由线性方程组还可得到叠加原理。

!!! abstract "定义 5.1（节点、支路与独立回路）"
    三条或更多导线交汇处称为**节点**；两个相邻节点之间由电源和电阻串联、不含其他节点的通路称为**支路**；首尾相接于节点的闭合路径称为**回路**。线性无关的回路称为**独立回路**；对平面网络，每个网孔就是一个独立回路。

!!! abstract "定理 5.1（基尔霍夫第一定律）"
    对电路中任一节点，各支路电流的代数和为零：

    $$\sum_i I_i=0,$$

    约定流入取正、流出取负。把任一闭合面内的整个子网络视为广义节点，结论同样成立。适用条件：稳恒或准稳（电路几何尺度远小于工作频率对应的电磁波波长），且元件为集中参数。

??? note "证明"
    **要证**：节点处 $\sum_i I_i=0$。

    **已知**：(1) 稳恒条件 $\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}=0$（定理 1.1）；(2) $I=\int_S\boldsymbol{j}\cdot d\boldsymbol{S}$（定义 1.1）。

    **第一步**：围绕节点作闭合面，使穿过该面的只有各支路导线；节点内部电荷不随时间变化，由稳恒条件得 $\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}=0$。

    **第二步**：各导线上的电流沿其方向流入或流出闭合面；按流入取正、流出取负，面积分为各支路电流的代数和，故 $\sum_i I_i=0$。

    **结论**：基尔霍夫第一定律是稳恒条件下的电荷守恒。$\square$

!!! abstract "定理 5.2（基尔霍夫第二定律）"
    沿任一闭合回路绕行一周，电动势的代数和等于各段电阻上电压降的代数和：

    $$\sum_i(\pm\mathcal E_i)=\sum_j(\pm I_jR_j).$$

    约定：沿绕行方向从电源负极到正极时 $\mathcal E$ 取正；绕行方向与支路电流方向一致时 $IR$ 取正。电源内阻 $r$ 作为该支路的电阻并入 $R$。

??? note "证明"
    **要证**：$\sum_i(\pm\mathcal E_i)=\sum_j(\pm I_jR_j)$。

    **已知**：(1) 稳恒电场保守，$\oint\boldsymbol{E}\cdot d\boldsymbol{l}=0$；(2) $\boldsymbol{j}=\sigma(\boldsymbol{E}+\boldsymbol{K})$（定义 4.1）；(3) $\mathcal E=\oint\boldsymbol{K}\cdot d\boldsymbol{l}$（定义 4.1）；(4) 支路内 $I=jS$，$R=\int dl/(\sigma S)$。

    **第一步**：沿回路积分 (2)，得 $\oint\boldsymbol{E}\cdot d\boldsymbol{l}=\oint(\boldsymbol{j}/\sigma-\boldsymbol{K})\cdot d\boldsymbol{l}=0$。

    **第二步**：移项并用 (3)，得 $\oint(\boldsymbol{j}/\sigma)\cdot d\boldsymbol{l}=\oint\boldsymbol{K}\cdot d\boldsymbol{l}$；左端各段为 $\pm I_jR_j$，右端为 $\pm\mathcal E_i$。

    **第三步**：即得 $\sum_i(\pm\mathcal E_i)=\sum_j(\pm I_jR_j)$。

    **结论**：基尔霍夫第二定律是静电场保守性的集总形式。$\square$

!!! abstract "性质 5.1（独立方程的数目）"
    连通网络有 $n$ 个节点、$k$ 条支路时，独立 KCL 方程有 $n-1$ 个，独立 KVL 方程有 $k-n+1$ 个，合计 $k$ 个，正好等于未知支路电流的数目，因此方程组完备。

!!! abstract "定理 5.3（叠加原理）"
    线性电阻网络中，多个电动势共同在某一支路产生的电流（或电压），等于各电动势单独存在时在该支路产生的电流（或电压）的代数和。单独作用时，其余理想电压源置零（短路），但它们的**内阻保留**在电路中；理想电流源置零则相当于开路。叠加只对线性元件成立；功率与电流的平方成正比，一般不能叠加，总功率还需计入交叉项。

??? note "证明"
    **要证**：线性网络的支路电流可写成各电动势单独作用贡献之和。

    **已知**：(1) KCL 与 KVL 方程组（定理 5.1、5.2）；(2) 各支路电阻为常数，方程组关于电流与电动势是线性的。

    **第一步**：KVL 可写成线性方程组 $A\boldsymbol{I}=\boldsymbol{b}$，其中 $\boldsymbol{b}$ 的分量与各电动势成正比；KCL 是齐次线性约束。

    **第二步**：设 $\boldsymbol{I}^{(m)}$ 是仅第 $m$ 个电动势作用（其余电动势为零、内阻保留）时的解，由线性方程组的叠加性，$\boldsymbol{I}=\sum_m\boldsymbol{I}^{(m)}$ 满足全部方程。

    **第三步**：每个电动势单独作用时其余电压源短路、内阻不变，故对应网络与原网络有相同拓扑。

    **结论**：线性网络中电流、电压可按电动势叠加；功率不满足叠加。$\square$

## 6. 电容的充电与放电

当电路含电容时，电荷的积累使电压成为状态变量，回路方程成为一阶微分方程。RC 电路的充放电是暂态过程，其时间尺度由 $\tau=RC$ 决定。

!!! abstract "定理 6.1（RC 充放电规律）"
    恒定电动势 $\mathcal E$、电阻 $R$、电容 $C$ 串联。设 $t=0$ 时电容未充电，接通电源后

    $$q(t)=C\mathcal E(1-e^{-t/\tau}),\qquad I(t)=\frac{\mathcal E}{R}e^{-t/\tau},\qquad \tau=RC.$$

    若移去电动势并闭合放电回路，取放电电流沿使 $q$ 减少的方向为正，则

    $$q(t)=q_0e^{-t/\tau},\qquad I(t)=\frac{q_0}{\tau}e^{-t/\tau}=\frac{U_0}{R}e^{-t/\tau}.$$

    $t=\tau$ 时充电电荷达到终值的 $1-e^{-1}\approx63.2\%$，电流降到初值的 $e^{-1}\approx36.8\%$；经过几个 $\tau$ 过程基本结束。

??? note "推导"
    **要证**：充电时 $q=C\mathcal E(1-e^{-t/\tau})$，$I=(\mathcal E/R)e^{-t/\tau}$。

    **已知**：(1) 充电回路 $IR+q/C=\mathcal E$（定理 5.2）；(2) $I=dq/dt$；(3) 初始 $q(0)=0$。

    **第一步**：代入 $I=dq/dt$ 得 $R\dot q+q/C=\mathcal E$，即 $\dot q+q/(RC)=\mathcal E/R$。

    **第二步**：通解为 $q=C\mathcal E+Ae^{-t/\tau}$；由 $q(0)=0$ 得 $A=-C\mathcal E$，故 $q=C\mathcal E(1-e^{-t/\tau})$。

    **第三步**：求导得 $I=(\mathcal E/R)e^{-t/\tau}$；放电时方程变为 $R\dot q+q/C=0$（取 $I=-dq/dt$），同法得 $q=q_0e^{-t/\tau}$。

    **结论**：充放电均按指数律进行，$\tau=RC$ 越大越慢。$\square$

充电全过程中电源供能 $W_{\mathcal E}=\int_0^\infty\mathcal E I\,dt=C\mathcal E^2$，其中电容储能 $W_C=\frac12C\mathcal E^2$、电阻耗散 $W_R=\frac12C\mathcal E^2$；电容只获得电源供能的一半，且这一结论要求电动势恒定。

## 例题

!!! example "例 1.1（旋转均匀带电球体的电流密度）"
    电荷 $Q$ 均匀分布在半径 $R$ 的球体内，球绕一条固定直径以角速度 $\omega$ 匀速旋转。求离转轴距离为 $r$ 处的电流密度。

??? note "解答"
    **第一步**（电荷密度）：$\rho=\dfrac{Q}{\frac43\pi R^3}=\dfrac{3Q}{4\pi R^3}$。

    **第二步**（取环带）：在含转轴的平面内取面积元 $\Delta S$，它绕轴一周扫出体积 $2\pi r\Delta S$，其中电荷 $\Delta Q=\rho\,2\pi r\Delta S$。

    **第三步**（电流）：周期 $T=2\pi/\omega$，故通过该环带的电流 $I=\Delta Q/T=\rho\omega r\Delta S$，从而 $j=I/\Delta S=\rho\omega r$。

    **第四步**（方向与矢量式）：方向沿所在点的圆周切向，$\boldsymbol{j}=\rho\,\boldsymbol{\omega}\times\boldsymbol{r}=\dfrac{3Q}{4\pi R^3}\boldsymbol{\omega}\times\boldsymbol{r}$，其中 $\boldsymbol{r}$ 为自轴上任一点到场点的位矢，大小为 $\rho\omega r$（$r$ 为到轴的距离）。$\square$

!!! example "例 1.2（电桥的平衡条件）"
    四电阻 $R_1,R_2,R_3,R_4$ 构成电桥：$R_1$ 与 $R_2$ 串联成一支路，$R_3$ 与 $R_4$ 串联成另一支路，两支路并联接在电源两端，两中点之间接内阻为 $R_g$ 的检测器。求通过 $R_g$ 的电流为零的条件。

??? note "解答"
    **第一步**（电流为零的含义）：$I_g=0$ 时两中点等势，且 $R_1,R_2$ 中电流相同记为 $I_1$，$R_3,R_4$ 中电流相同记为 $I_3$。

    **第二步**（两条支路的电压分配）：设电源正端接在 $R_1,R_3$ 的公共端，负端接在 $R_2,R_4$ 的公共端。两中点等势要求

    $$I_1R_1=I_3R_3,\qquad I_1R_2=I_3R_4.$$

    **第三步**（平衡条件）：两式相除得 $\dfrac{R_1}{R_2}=\dfrac{R_3}{R_4}$，等价于 $\dfrac{R_1}{R_3}=\dfrac{R_2}{R_4}$。

    **第四步**（应用）：固定 $R_2/R_4$，调节 $R_3$ 使 $I_g=0$，即可由平衡条件求出未知电阻 $R_1$；这正是电桥测电阻的原理。$\square$

## 习题

1. 半径 $1.0\,\mathrm{mm}$ 的铜导线中通有 $1.0\,\mathrm A$ 的稳恒电流。已知铜中自由电子数密度 $n=8.5\times10^{28}\,\mathrm{m^{-3}}$、电子电荷量值 $e=1.6\times10^{-19}\,\mathrm C$。求电流密度和电子的漂移速度，并说明为什么电子热运动速度大得多却不形成宏观电流。

2. 电容 $C=1.0\,\mathrm{\mu F}$ 已充电到 $U_0=100\,\mathrm V$，通过 $R=1.0\,\mathrm{k\Omega}$ 的电阻放电。求时间常数、初始放电电流，以及电容电压降到初始值 $1\%$ 所需的时间；并求放电过程中电阻消耗的总能量。

3. 公共负端与节点 N 之间接有两条含源支路：支路 1 为电动势 $E_1=6\,\mathrm V$（正极朝向 N）与 $r_1=1\,\Omega$ 串联，支路 2 为 $E_2=3\,\mathrm V$（正极朝向 N）与 $r_2=1\,\Omega$ 串联；节点 N 再经 $R=2\,\Omega$ 接回公共负端。(1) 用叠加原理求 $R$ 中的电流；(2) 能否用叠加原理求 $R$ 上的功率？为什么？

??? note "习题答案"
    **1.** 截面积 $S=\pi(1.0\times10^{-3})^2\approx3.14\times10^{-6}\,\mathrm{m^2}$，故 $j=I/S\approx3.2\times10^5\,\mathrm{A/m^2}$；漂移速度 $v=j/(ne)\approx3.2\times10^5/(8.5\times10^{28}\times1.6\times10^{-19})\approx2.3\times10^{-5}\,\mathrm{m/s}$。热运动速度约 $10^6\,\mathrm{m/s}$，但各方向无规、平均为零，不产生宏观电流；漂移是在热运动上叠加的微小定向速度。

    **2.** $\tau=RC=1.0\times10^{-3}\,\mathrm s$，$I_0=U_0/R=0.10\,\mathrm A$；由 $q=q_0e^{-t/\tau}$，电压降到 $1\%$ 即 $e^{-t/\tau}=0.01$，故 $t=\tau\ln100\approx4.6\times10^{-3}\,\mathrm s$。电容内能 $W=\frac12CU_0^2=5.0\times10^{-3}\,\mathrm J$，放电时全部转化为电阻的焦耳热。

    **3.** 设节点电压为 $V_N$。$E_1$ 单独作用时 $E_2$ 短路（$r_2$ 保留），$r_2$ 与 $R$ 并联，$1\Omega\parallel2\Omega=2/3\Omega$，故 $V_{N1}=6\times\dfrac{2/3}{1+2/3}=2.4\,\mathrm V$，$R$ 中贡献 $1.2\,\mathrm A$；$E_2$ 单独作用时 $V_{N2}=3\times\dfrac{2/3}{1+2/3}=1.2\,\mathrm V$，贡献 $0.6\,\mathrm A$；合计 $I_R=1.8\,\mathrm A$。功率不能叠加：$P_R=I_R^2R=6.48\,\mathrm W$，而两个分响应功率之和为 $1.2^2\times2+0.6^2\times2=3.60\,\mathrm W$，交叉项 $2\times1.2\times0.6\times2=2.88\,\mathrm W$ 不为零。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：电势、导体静电平衡与电容，为欧姆定律与 RC 电路提供场论基础。
- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：电流的磁效应、电磁感应与自感。
- [电路的暂态分析](../circuits/transient-analysis.md)：RC/RL 一阶电路与一般暂态解法。
- [电阻网络](../circuits/resistive-networks.md)：节点法、网孔法与等效电阻。
- [模拟电路](../../electronics/analog/index.md)：二极管、晶体管与放大器。

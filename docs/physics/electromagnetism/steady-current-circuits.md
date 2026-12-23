# 稳恒电流与电路

电荷的定向运动形成电流，空间分布由电流密度刻画。本页从连续性方程与稳恒条件出发，建立欧姆定律的微分与宏观形式，讨论导体界面和导电介质，再由电动势过渡到基尔霍夫定律与 RC 暂态。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（电势、导体静电平衡与电容）
    - 后续：[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)（把稳恒电流作为磁场源），[一阶与二阶电路的暂态分析](../../electronics/circuits/transient-analysis.md)（RC/RL 一阶电路的一般解法）

## 1. 电流密度与连续性方程

载流子的定向运动形成电流；为描述电流在空间中的分布，引入电流密度。

!!! abstract "定义 1.1（电流强度与电流密度）"
    单位时间内通过某截面的电荷量称为**电流强度**（electric current）$I=dQ/dt$，方向为正电荷运动方向，单位安培 $\mathrm{A}$。导体内每点的**电流密度**（current density）$\boldsymbol{j}$ 沿电流方向，大小等于单位时间穿过垂直单位面积的电荷量；穿过截面 $S$ 的电流为
    
    $$I=\int_S\boldsymbol{j}\cdot d\boldsymbol{S}.$$
    
    载流子电荷 $q$、数密度 $n$、漂移速度 $\boldsymbol{v}$ 时 $\boldsymbol{j}=nq\boldsymbol{v}$。金属中 $n\sim10^{28}\ \mathrm{m^{-3}}$，漂移速度仅约 $10^{-4}\ \mathrm{m/s}$，热运动速度约 $10^{6}\ \mathrm{m/s}$；热运动各向无规，不产生宏观电流。

!!! abstract "定理 1.1（连续性方程与稳恒条件）"
    电荷守恒要求任意闭合面 $S$（外法向）所围区域 $V$ 内电荷的减少率等于流出 $S$ 的净电流：
    
    $$\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}=-\frac{d}{dt}\int_V\rho\,dV,\qquad \nabla\cdot\boldsymbol{j}=-\frac{\partial\rho}{\partial t},$$
    
    其中 $\rho$ 为电荷体密度。稳恒时 $\partial\rho/\partial t=0$，故
    
    $$\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}=0,\qquad \nabla\cdot\boldsymbol{j}=0.$$
    
    稳恒电流线闭合，无起点与终点；稳恒电场不随时间变化，满足 $\oint_L\boldsymbol{E}\cdot d\boldsymbol{l}=0$，电势仍适用。

??? note "证明"
    **要证**：连续性方程、稳恒条件 $\nabla\cdot\boldsymbol{j}=0$ 与稳恒电场的保守性。
    
    **已知**：电荷守恒；$I=\int_S\boldsymbol{j}\cdot d\boldsymbol{S}$（定义 1.1）；散度定理；静电场环路定理。
    
    **第一步**（积分形式）：$V$ 内电荷减少率为 $-\dfrac{d}{dt}\int_V\rho\,dV$，它等于流出 $S$ 的净电流 $\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}$。
    
    **第二步**（微分形式）：由散度定理，左端为 $\int_V\nabla\cdot\boldsymbol{j}\,dV$；$V$ 任意，故 $\nabla\cdot\boldsymbol{j}+\partial\rho/\partial t=0$。
    
    **第三步**（稳恒）：$\partial\rho/\partial t=0$ 得 $\nabla\cdot\boldsymbol{j}=0$，闭合面通量为零，电流线闭合；稳恒时场源不随时间变化，由静电场环路定理得 $\oint_L\boldsymbol{E}\cdot d\boldsymbol{l}=0$。
    
    **结论**：连续性方程与稳恒条件成立；稳恒电场为保守场，电势仍适用。 $\square$

## 2. 欧姆定律与焦耳定律

温度恒定时，金属中的电流密度与电场强度成正比；这个线性关系可整理为宏观电阻与功率。

!!! abstract "定义 2.1（欧姆定律的微分形式）"
    各向同性线性导体中，电流密度与该点电场强度成正比：
    
    $$\boldsymbol{j}=\sigma\boldsymbol{E},\qquad \rho_e=\frac{1}{\sigma},$$
    
    $\sigma$ 为**电导率**（conductivity），$\rho_e$ 为**电阻率**（resistivity），单位分别为 $\Omega^{-1}\cdot\mathrm{m}^{-1}$ 与 $\Omega\cdot\mathrm{m}$。非均匀导体的 $\sigma$ 依赖位置；非线性导体写成 $\boldsymbol{j}=\sigma(\boldsymbol{E})\boldsymbol{E}$。

!!! abstract "定理 2.1（一段导体的欧姆定律）"
    截面 $S$、长 $l$、电导率均匀为 $\sigma$ 的导体，两端电势差 $U$ 与电流 $I$ 满足
    
    $$U=IR,\qquad R=\frac{\rho_e l}{S}=\frac{l}{\sigma S}.$$
    
    其中 $R$ 为电阻（resistance）；若截面或电导率沿导线变化，$R=\int_0^l\rho_e(l)\,dl/S(l)$。温度变化不大时金属的 $\rho_e=\rho_{e0}(1+\alpha t)$，$t$ 为摄氏温度，$\alpha$ 为电阻温度系数；半导体和绝缘体的电阻温度系数常为负。

??? note "推导"
    **要证**：$U=IR$，$R=\rho_e l/S$。
    
    **已知**：$\boldsymbol{j}=\sigma\boldsymbol{E}$（定义 2.1）；稳恒时同一导体各截面电流相同（定理 1.1）。
    
    **第一步**：均匀导体中 $\boldsymbol{j}$ 垂直于截面，$E=\rho_ej$；沿电流方向积分得 $U=\int_0^l\rho_ej\,dl$。
    
    **第二步**：代入 $I=jS$，得 $U=I\int_0^l\rho_e\,dl/S=IR$；$\rho_e$ 为常数时 $R=\rho_e l/S$。
    
    **结论**：$U=IR$，均匀导体的 $R=\rho_e l/S$。 $\square$

**微观图像.** 设电子数密度 $n$、电荷 $q$、质量 $m$、平均自由时间 $\tau$，稳态动量平衡给出 $\sigma=nq^2\tau/m$，要求 $n$ 与 $\tau$ 不随场强变化。若取平均自由程 $\lambda$ 与温度无关、热运动速度 $\propto\sqrt{T}$，则得 $\sigma\propto T^{-1/2}$；实验上金属在高温下电阻率近似与 $T$ 成正比，即 $\sigma\propto T^{-1}$，定量解释需量子理论。

!!! abstract "定理 2.2（电流的功率与焦耳定律）"
    电流通过电压为 $U$ 的导体段时，电场做功的功率为 $P=IU$。对纯电阻，由 $U=IR$ 得
    
    $$P=I^2R=\frac{U^2}{R},\qquad Q=I^2R\Delta t,$$
    
    单位体积的功率密度为 $p=\boldsymbol{j}\cdot\boldsymbol{E}=j^2/\sigma$；时间 $\Delta t$ 内的焦耳热为 $Q=I^2R\Delta t$。对电动机、蓄电池充电等非纯电阻情形，$P=IU$ 仍为输入电功率，但只有一部分转为焦耳热，$Q=I^2R\Delta t$ 只适用于纯电阻。

??? note "推导"
    **要证**：$P=IU$ 与 $p=\boldsymbol{j}\cdot\boldsymbol{E}$。
    
    **已知**：$U=\int_l\boldsymbol{E}\cdot d\boldsymbol{l}$；$I=\int_S\boldsymbol{j}\cdot d\boldsymbol{S}$（定义 1.1）；稳恒时同一导体各截面电流相同（定理 1.1）。
    
    **第一步**：对截面积 $S$、长 $l$ 的细导体段，$P=IU=\int_l\boldsymbol{E}\cdot d\boldsymbol{l}\int_S\boldsymbol{j}\cdot d\boldsymbol{S}=\int_V\boldsymbol{j}\cdot\boldsymbol{E}\,dV$。
    
    **第二步**：$dV=S\,dl$，故 $p=\boldsymbol{j}\cdot\boldsymbol{E}$；由定义 2.1 得 $p=j^2/\sigma$，纯电阻上积分得 $P=I^2R$。
    
    **结论**：$P=IU$，$p=\boldsymbol{j}\cdot\boldsymbol{E}$，纯电阻上 $P=I^2R$。 $\square$

## 3. 导体界面与导电介质

电流从一种导体进入另一种导体，或介质既导电又极化时，需同时使用稳恒条件与静电学界面条件。取单位法向 $\hat{\boldsymbol{n}}$ 由区域 1 指向区域 2，稳恒时界面两侧满足

$$\hat{\boldsymbol{n}}\times(\boldsymbol{E}_2-\boldsymbol{E}_1)=\boldsymbol 0,\qquad \hat{\boldsymbol{n}}\cdot(\boldsymbol{j}_2-\boldsymbol{j}_1)=0,\qquad \hat{\boldsymbol{n}}\cdot(\boldsymbol{D}_2-\boldsymbol{D}_1)=\sigma_f,$$

其中 $\sigma_f$ 为界面自由电荷面密度（与电导率 $\sigma$ 区分），$\boldsymbol{D}=\varepsilon\boldsymbol{E}$ 为电位移（electric displacement），$\varepsilon=\varepsilon_0\varepsilon_r$ 为电容率（permittivity），$\varepsilon_r$ 为相对电容率（relative permittivity），$\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$；三式分别来自静电场环路定理、稳恒条件与电介质中的高斯定理。

!!! abstract "定理 3.1（导体分界面上的面电荷）"
    两种金属导体接触，电导率分别为 $\sigma_1,\sigma_2$、电阻率为 $\rho_{e1},\rho_{e2}$；稳恒时 $j_{1n}=j_{2n}=j_n$。取两侧 $\varepsilon_r\approx1$，界面出现面电荷
    
    $$\sigma_f=\varepsilon_0\left(\frac{j_{2n}}{\sigma_2}-\frac{j_{1n}}{\sigma_1}\right)=\varepsilon_0j_n(\rho_{e2}-\rho_{e1}),$$
    
    截面积同为 $S$ 时面上总电荷 $Q_f=\sigma_fS=\varepsilon_0I(\rho_{e2}-\rho_{e1})$。

??? note "推导"
    **要证**：$\sigma_f=\varepsilon_0j_n(\rho_{e2}-\rho_{e1})$。
    
    **已知**：界面条件 $\hat{\boldsymbol{n}}\cdot(\boldsymbol{D}_2-\boldsymbol{D}_1)=\sigma_f$、$\hat{\boldsymbol{n}}\cdot(\boldsymbol{j}_2-\boldsymbol{j}_1)=0$；$\boldsymbol{j}=\sigma\boldsymbol{E}$（定义 2.1）。
    
    **第一步**：由 $j_{1n}=j_{2n}=j_n$，$E_{2n}-E_{1n}=j_n/\sigma_2-j_n/\sigma_1$。
    
    **第二步**：取 $\varepsilon_r\approx1$，$D_n=\varepsilon_0E_n$，代入界面条件得 $\sigma_f=\varepsilon_0j_n(\rho_{e2}-\rho_{e1})$；$Q_f=\sigma_fS$ 且 $I=j_nS$。
    
    **结论**：界面面电荷如式，总电荷 $Q_f=\sigma_fS$。 $\square$

按铜的 $\rho_e\approx1.7\times10^{-8}\ \Omega\cdot\mathrm{m}$、铁的 $\rho_e\approx9.7\times10^{-8}\ \Omega\cdot\mathrm{m}$ 估算，$1\ \mathrm{A}$ 电流穿过铜与铁界面时 $Q_f\approx7\times10^{-19}\ \mathrm{C}$，仅相当于几个元电荷；这一电荷在稳恒时不变，只负责调整界面两侧的场强。

!!! abstract "定理 3.2（导电介质的电阻–电容关系）"
    两导体嵌入均匀各向同性导电介质，电导率 $\sigma$、电容率 $\varepsilon$ 为常数。同一几何下两导体间电阻 $R$ 与电容 $C=Q/U$（$Q$ 为一导体所带电荷）满足
    
    $$RC=\frac{\varepsilon}{\sigma}=\rho_e\varepsilon.$$
    
    $RC$ 具有时间量纲，是介质的电荷弛豫时间，只由材料决定；$\sigma\to0$ 时 $RC\to\infty$。

??? note "推导"
    **要证**：$RC=\varepsilon/\sigma$。
    
    **已知**：两导体间加电势差时，导电介质中的稳恒电势与同一几何静电场的电势都满足 Laplace 方程及相同边界值，故电场分布相同。
    
    **第一步**：对同一电势差 $U$，电场 $\boldsymbol{E}$ 相同，故 $C=Q/U=\varepsilon\int_S\boldsymbol{E}\cdot d\boldsymbol{S}/U$，$R=U/I=U/[\sigma\int_S\boldsymbol{E}\cdot d\boldsymbol{S}]$。
    
    **第二步**：两式相乘，$\int_S\boldsymbol{E}\cdot d\boldsymbol{S}$ 与 $U$ 消去，得 $RC=\varepsilon/\sigma=\rho_e\varepsilon$。
    
    **结论**：$RC=\varepsilon/\sigma$，$RC$ 只由材料决定。 $\square$

铜的弛豫时间 $\rho_e\varepsilon_0\approx1.5\times10^{-19}\ \mathrm{s}$，远短于通常电路的时间尺度，故金属内部可视为瞬时中和；玻璃等绝缘体的对应时间可达秒到千秒量级。

**导电介质与欧姆定律的限度.** 电解液靠正负离子导电，电流伴随质量迁移与电极反应；半导体掺杂后形成 N 型或 P 型；等离子体靠电子与离子导电。金属中 $E>10^3$–$10^4\ \mathrm{V/m}$ 时漂移速度可与热运动速度比拟，$\sigma$ 随场强变化；低气压电离气体、晶体管与 PN 结（见[模拟电子技术](../../electronics/analog/index.md)）的 $I$–$U$ 关系非线性；超导体中 $\boldsymbol{E}=0$ 而电流可长期维持；各向异性晶体与磁化等离子体中 $\sigma$ 为张量。故 $\boldsymbol{j}=\sigma\boldsymbol{E}$ 是线性、各向同性、弱场条件下的近似。

## 4. 电源与电动势

闭合的稳恒电流要求电荷沿回路绕行一周后回到原处；仅靠静电力无法把正电荷从低电势搬到高电势，因此回路中必须有非静电力。电源就是提供这种非静电力的装置。

!!! abstract "定义 4.1（非静电力场强与电动势）"
    单位正电荷所受的非静电力称为非静电力场强 $\boldsymbol{K}$，电荷 $q$ 所受合力为 $q(\boldsymbol{E}+\boldsymbol{K})$；有非静电力处欧姆定律推广为
    
    $$\boldsymbol{j}=\sigma(\boldsymbol{E}+\boldsymbol{K}).$$
    
    电源内部把单位正电荷从负极移到正极时非静电力做的功定义为**电动势**（electromotive force）
    
    $$\mathcal{E}=\int_{\text{电源内部}}\boldsymbol{K}\cdot d\boldsymbol{l},$$
    
    若无法区分电源内外，则取沿闭合回路的积分 $\mathcal{E}=\oint_L\boldsymbol{K}\cdot d\boldsymbol{l}$。电动势的单位为伏特 $\mathrm{V}$，由电源本身决定，与外电路是否接通无关。

!!! abstract "定理 4.1（全电路欧姆定律）"
    电动势为 $\mathcal{E}$、内阻为 $r$ 的电源与外电阻 $R$ 组成闭合回路，稳恒时
    
    $$\mathcal{E}=I(R+r),\qquad U=\mathcal{E}-Ir=IR,$$
    
    其中 $U$ 是电源两极间（外电路两端）的电压。断路时 $I=0$、$U=\mathcal{E}$；短路时 $I=\mathcal{E}/r$。

??? note "证明"
    **要证**：$\mathcal{E}=I(R+r)$。
    
    **已知**：$\boldsymbol{j}=\sigma(\boldsymbol{E}+\boldsymbol{K})$（定义 4.1）；稳恒电场保守，$\oint_L\boldsymbol{E}\cdot d\boldsymbol{l}=0$（定理 1.1）；$\mathcal{E}=\oint_L\boldsymbol{K}\cdot d\boldsymbol{l}$（定义 4.1）；$R=\int dl/(\sigma S)$（定理 2.1）。
    
    **第一步**：把 $\boldsymbol{E}+\boldsymbol{K}=\boldsymbol{j}/\sigma$ 沿闭合回路积分，得 $\oint_L\boldsymbol{E}\cdot d\boldsymbol{l}+\oint_L\boldsymbol{K}\cdot d\boldsymbol{l}=\oint_L(\boldsymbol{j}/\sigma)\cdot d\boldsymbol{l}$。
    
    **第二步**：左端第一项为零、第二项为 $\mathcal{E}$；右端外电路为 $IR$、内电路为 $Ir$，故 $\mathcal{E}=I(R+r)$。
    
    **结论**：$\mathcal{E}=I(R+r)$，断路电压等于电动势。 $\square$

## 5. 直流电路：基尔霍夫定律与叠加原理

欧姆定律与串并联只能解简单回路；多回路网络中不同支路的电流需按节点与回路列方程（节点法与网孔法见[电阻电路与网络定理](../../electronics/circuits/resistive-networks.md)）。基尔霍夫定律是稳恒条件与静电场保守性的集总形式。

!!! abstract "定义 5.1（节点、支路与独立回路）"
    三条或更多导线交汇处称为**节点**（node）；两个相邻节点之间由电源和电阻串联、不含其他节点的通路称为**支路**（branch）；首尾相接的闭合路径称为**回路**（loop）。线性无关的回路称为**独立回路**；平面网络中内部不含支路的回路（网孔）就是独立回路。

!!! abstract "定理 5.1（基尔霍夫第一定律）"
    对电路中任一节点，各支路电流的代数和为零（基尔霍夫电流定律，KCL）：
    
    $$\sum_iI_i=0,$$
    
    约定流入取正、流出取负。把任一闭合面内的整个子网络视为广义节点，结论同样成立。适用条件：稳恒或准稳（电路尺度远小于工作频率对应的电磁波波长），且元件为集中参数。

??? note "证明"
    **要证**：节点处 $\sum_iI_i=0$。
    
    **已知**：稳恒条件 $\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}=0$（定理 1.1）；$I=\int_S\boldsymbol{j}\cdot d\boldsymbol{S}$（定义 1.1）。
    
    **第一步**：围绕节点作闭合面，使只有各支路导线穿过；节点内部电荷不随时间变化，由稳恒条件得 $\oint_S\boldsymbol{j}\cdot d\boldsymbol{S}=0$。
    
    **第二步**：各导线电流流入或流出；按流入取正、流出取负，面积分为 $\sum_iI_i$，故 $\sum_iI_i=0$。
    
    **结论**：节点处电流的代数和为零。 $\square$

!!! abstract "定理 5.2（基尔霍夫第二定律）"
    沿任一闭合回路绕行一周，电动势的代数和等于各段电阻上电压降的代数和（基尔霍夫电压定律，KVL）：
    
    $$\sum_i(\pm\mathcal{E}_i)=\sum_j(\pm I_jR_j).$$
    
    约定：绕行方向从电源负极到正极时 $\mathcal{E}$ 取正；绕行方向与支路电流方向一致时 $IR$ 取正。电源内阻 $r$ 并入该支路电阻。

??? note "证明"
    **要证**：$\sum_i(\pm\mathcal{E}_i)=\sum_j(\pm I_jR_j)$。
    
    **已知**：$\oint_L\boldsymbol{E}\cdot d\boldsymbol{l}=0$（定理 1.1）；$\boldsymbol{j}=\sigma(\boldsymbol{E}+\boldsymbol{K})$（定义 4.1）；$\mathcal{E}=\oint_L\boldsymbol{K}\cdot d\boldsymbol{l}$（定义 4.1）；$R=\int dl/(\sigma S)$（定理 2.1）。
    
    **第一步**：沿回路积分 $\boldsymbol{E}+\boldsymbol{K}=\boldsymbol{j}/\sigma$，得 $\oint_L(\boldsymbol{j}/\sigma)\cdot d\boldsymbol{l}=\oint_L\boldsymbol{K}\cdot d\boldsymbol{l}$。
    
    **第二步**：左端各段为 $\pm I_jR_j$，右端为 $\pm\mathcal{E}_i$，即得结论。
    
    **结论**：电动势代数和等于电阻电压降代数和。 $\square$

连通网络有 $n$ 个节点、$k$ 条支路时，独立 KCL 方程有 $n-1$ 个，独立 KVL 方程有 $k-n+1$ 个，合计 $k$ 个，正好等于未知支路电流数，方程组完备。

!!! abstract "定理 5.3（叠加原理）"
    线性电阻网络中，多个电动势共同在某一支路产生的电流（或电压），等于各电动势单独存在时在该支路产生的电流（或电压）的代数和。单独作用时，其余理想电压源置零（短路），但**内阻保留**；理想电流源置零相当于开路。叠加只对线性元件成立；功率与电流的平方成正比，一般不能叠加，总功率还需计入交叉项。

??? note "证明"
    **要证**：线性网络的支路电流可写成各电动势单独作用贡献之和。
    
    **已知**：KCL 与 KVL 方程组（定理 5.1、5.2）；各支路电阻为常数，方程组关于电流与电动势是线性的。
    
    **第一步**：KVL 可写成线性方程组 $A\boldsymbol{I}=\boldsymbol{b}$，其中 $\boldsymbol{b}$ 的分量与各电动势成正比；KCL 是齐次线性约束。
    
    **第二步**：设 $\boldsymbol{I}^{(m)}$ 是仅第 $m$ 个电动势作用（其余电动势为零、内阻保留）时的解，由线性方程组的叠加性，$\boldsymbol{I}=\sum_m\boldsymbol{I}^{(m)}$ 满足全部方程。
    
    **结论**：各电动势的贡献可线性叠加。 $\square$

## 6. 电容的充电与放电

电路含电容时，电荷的积累使电压成为状态变量，回路方程成为一阶微分方程；RC 暂态的时间尺度由 $\tau=RC$ 决定。

!!! abstract "定理 6.1（RC 充放电规律）"
    恒定电动势 $\mathcal{E}$、电阻 $R$、电容 $C$ 串联。设 $t=0$ 时电容未充电，电荷为 $q(t)$，接通电源后
    
    $$q(t)=C\mathcal{E}(1-e^{-t/\tau}),\qquad I(t)=\frac{\mathcal{E}}{R}e^{-t/\tau},\qquad \tau=RC.$$
    
    若移去电动势并闭合放电回路，设放电开始时电荷为 $q_0$，取放电电流沿使 $q$ 减少的方向为正，则
    
    $$q(t)=q_0e^{-t/\tau},\qquad I(t)=\frac{q_0}{\tau}e^{-t/\tau}.$$
    
    $t=\tau$ 时充电电荷达到终值的 $1-e^{-1}\approx63.2\%$，电流降到初值的 $e^{-1}\approx36.8\%$；经过几个 $\tau$ 过程基本结束。

??? note "推导"
    **要证**：充电时 $q=C\mathcal{E}(1-e^{-t/\tau})$，$I=(\mathcal{E}/R)e^{-t/\tau}$。
    
    **已知**：充电回路 $IR+q/C=\mathcal{E}$（定理 5.2）；$I=dq/dt$；初始 $q(0)=0$。
    
    **第一步**：代入 $I=dq/dt$ 得 $R\dot q+q/C=\mathcal{E}$，即 $\dot q+q/(RC)=\mathcal{E}/R$。
    
    **第二步**：通解为 $q=C\mathcal{E}+Ae^{-t/\tau}$；由 $q(0)=0$ 得 $A=-C\mathcal{E}$，故 $q=C\mathcal{E}(1-e^{-t/\tau})$。
    
    **第三步**：求导得 $I=(\mathcal{E}/R)e^{-t/\tau}$；放电时 $R\dot q+q/C=0$，同法得 $q=q_0e^{-t/\tau}$。
    
    **结论**：充放电均按时间常数 $\tau=RC$ 指数变化。 $\square$

充电全过程中电源供能 $W_{\mathcal{E}}=\int_0^\infty\mathcal{E}I\,dt=C\mathcal{E}^2$，其中电容储能 $W_C=\frac12C\mathcal{E}^2$、电阻耗散 $W_R=\frac12C\mathcal{E}^2$；电容只获得电源供能的一半，且该结论要求电动势恒定。

## 例题

!!! example "例 1.1（旋转均匀带电球体的电流密度）"
    电荷 $Q$ 均匀分布在半径 $R$ 的球体内，球绕一条固定直径以角速度 $\omega$ 匀速旋转。求离转轴距离为 $r$ 处的电流密度。

??? note "解答"
    **第一步**（电荷密度）：$\rho=\dfrac{Q}{\frac43\pi R^3}=\dfrac{3Q}{4\pi R^3}$。
    
    **第二步**（取环带）：在含转轴的平面内取面积元 $\Delta S$，它绕轴一周扫出体积 $2\pi r\Delta S$，其中电荷 $\Delta Q=\rho\,2\pi r\Delta S$。
    
    **第三步**（电流与核对）：周期 $T=2\pi/\omega$，通过该环带的电流 $I=\Delta Q/T=\rho\omega r\Delta S$，$j=I/\Delta S=\rho\omega r$，方向沿圆周切向，
    
    $$\boldsymbol{j}=\rho\,\boldsymbol{\omega}\times\boldsymbol{r}=\frac{3Q}{4\pi R^3}\boldsymbol{\omega}\times\boldsymbol{r},$$
    
    其中 $\boldsymbol{r}$ 为自轴上任一点到场点的位矢（$r$ 为到轴距离）。量纲 $\mathrm{C\cdot m^{-3}}\cdot\mathrm{s^{-1}}\cdot\mathrm{m}=\mathrm{A\cdot m^{-2}}$，正确。 $\square$

!!! example "例 1.2（电桥的平衡条件）"
    电阻 $R_1,R_2,R_3,R_4$ 构成电桥：$R_1$ 与 $R_2$ 串联成一支路，$R_3$ 与 $R_4$ 串联成另一支路，两支路并联接在电源两端，两中点之间接内阻为 $R_g$ 的检测器，通过它的电流记为 $I_g$。求 $I_g=0$ 的条件。

??? note "解答"
    **第一步**（等势）：$I_g=0$ 时两中点等势；$R_1,R_2$ 中电流相同记为 $I_1$，$R_3,R_4$ 中电流相同记为 $I_3$。
    
    **第二步**（电压分配）：设电源正端接在 $R_1,R_3$ 公共端、负端接在 $R_2,R_4$ 公共端，则
    
    $$I_1R_1=I_3R_3,\qquad I_1R_2=I_3R_4.$$
    
    **第三步**（平衡条件与核对）：两式相除得 $\dfrac{R_1}{R_2}=\dfrac{R_3}{R_4}$；取 $R_1=R_3$、$R_2=R_4$ 时两中点等势，符合对称性。固定 $R_2/R_4$，调节 $R_3$ 使 $I_g=0$，即可由平衡条件求出未知电阻。 $\square$

## 习题

1. 半径 $1.0\ \mathrm{mm}$ 的铜导线中通有 $1.0\ \mathrm{A}$ 的稳恒电流。已知铜中自由电子数密度 $n=8.5\times10^{28}\ \mathrm{m^{-3}}$、电子电荷量值 $e=1.6\times10^{-19}\ \mathrm{C}$。求电流密度和电子的漂移速度，并说明电子热运动速度大得多却不形成宏观电流的原因。

2. 电容 $C=1.0\ \mathrm{\mu F}$ 已充电到 $U_0=100\ \mathrm{V}$，通过 $R=1.0\ \mathrm{k\Omega}$ 的电阻放电。求时间常数、初始放电电流、电容电压降到初值 $1\%$ 所需的时间，以及电阻消耗的总能量。

??? note "习题答案"
    **1.** 截面积 $S=\pi(1.0\times10^{-3}\ \mathrm{m})^2\approx3.14\times10^{-6}\ \mathrm{m^2}$，故 $j=I/S\approx3.2\times10^5\ \mathrm{A/m^2}$；漂移速度 $v=j/(ne)\approx3.2\times10^5/(8.5\times10^{28}\times1.6\times10^{-19})\approx2.3\times10^{-5}\ \mathrm{m/s}$。热运动速度约 $10^6\ \mathrm{m/s}$，但各方向无规、平均为零，不产生宏观电流；漂移是叠加在热运动上的微小定向速度。
    
    **2.** $\tau=RC=1.0\times10^{-3}\ \mathrm{s}$，$I_0=U_0/R=0.10\ \mathrm{A}$；由 $U=U_0e^{-t/\tau}$，电压降到 $1\%$ 即 $e^{-t/\tau}=0.01$，故 $t=\tau\ln100\approx4.6\times10^{-3}\ \mathrm{s}$。电容储能 $W=\frac12CU_0^2=5.0\times10^{-3}\ \mathrm{J}$，放电时全部转化为电阻的焦耳热。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：前置：电势、导体静电平衡与电容。
- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：后续：把稳恒电流作为磁场源。
- [一阶与二阶电路的暂态分析](../../electronics/circuits/transient-analysis.md)：跨课程：RC/RL 一阶电路的一般解法。

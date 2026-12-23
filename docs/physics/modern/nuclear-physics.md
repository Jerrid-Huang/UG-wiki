# 原子核物理

原子核仅约 $10^{-15}\ \mathrm m$ 大小，却集中了原子几乎全部质量；质子与中子统称核子，二者的质量分别为 $938.272\ \mathrm{MeV}/c^2$ 与 $939.565\ \mathrm{MeV}/c^2$，原子质量单位 $1\ \mathrm{u}=931.494\ \mathrm{MeV}/c^2$。本页从核的组成、尺度与量子数出发，建立结合能、液滴模型与壳层图像，再讨论放射性衰变、核反应及裂变与聚变，核心是 MeV 量级的能量条件、衰变律与选择定则；本页只讨论核的结构、衰变与反应，不涉及原子能级与凝聚态。

!!! tip "前置与后续"
    前置：[原子模型的发展](atomic-models.md)（α 散射与核式模型）、[氢原子与角动量](../quantum/hydrogen.md)（中心力场与角动量量子化）、[自旋与泡利矩阵](../quantum/spin.md)（核子自旋、磁矩与自旋–轨道耦合）。
    后续：[粒子物理与标准模型](particle-physics.md)（弱作用与 β 衰变）、[量子技术：通信、计算与测量](../quantum/quantum-tech.md)（核能与核技术）、[热力学定律与循环](../thermal/thermodynamics-laws.md)（反应堆与聚变等离子体循环）。

## 1. 原子核的组成、尺度与量子性质

原子核带正电 $Ze$，由 $Z$ 个质子与 $N$ 个中子组成，$A=Z+N$ 为质量数；核的尺度、自旋与磁矩都直接反映核内的量子结构。

!!! abstract "定义 1.1（核素与质量数）"
    具有确定质子数 $Z$ 与中子数 $N$ 的一类原子核称为核素，记作 $^{A}_{Z}\mathrm{X}_{N}$（质量数 $A$ 前置），$A=Z+N$。$Z$ 同而 $N$ 异为同位素，$N$ 同而 $Z$ 异为同中子素，$A$ 同而 $(Z,N)$ 异为同量异位素，能态不同而 $(Z,N)$ 相同为同质异能素。

!!! abstract "命题 1.2（核半径与核密度）"
    核近似为半径 $R=r_0A^{1/3}$ 的球（$r_0\approx1.2\ \mathrm{fm}$），核物质密度为
    
    $$\rho=\frac{3u}{4\pi r_0^3}\approx2.3\times10^{17}\ \mathrm{kg\,m^{-3}},$$
    
    与 $A$ 近似无关，约为铁的 $10^{13}$ 倍。电子散射与 μ 子原子 X 射线给出 $r_0\approx1.20\ \mathrm{fm}$，核力方法给出约 $1.4\ \mathrm{fm}$。

??? note "推导"
    **要证**：$V=\frac43\pi R^3\propto A$，且核密度 $\rho\approx3u/(4\pi r_0^3)$ 与 $A$ 无关。
    
    **已知**：（1）定义 1.1 中 $A$ 等于核子数；（2）$R=r_0A^{1/3}$，$r_0\approx1.2\ \mathrm{fm}$；（3）核质量约 $Au$，$u=1.66054\times10^{-27}\ \mathrm{kg}$。
    
    **第一步**：$V=\frac43\pi r_0^3A$，故每个核子平均占据体积 $V/A=\frac43\pi r_0^3$ 为常量。
    
    **第二步**：$\rho\approx\frac{Au}{V}=\frac{3u}{4\pi r_0^3}$。
    
    **第三步**：代入数值得 $\rho\approx\frac{3\times1.66054\times10^{-27}}{4\pi(1.2\times10^{-15})^3}\ \mathrm{kg\,m^{-3}}\approx2.3\times10^{17}\ \mathrm{kg\,m^{-3}}$。
    
    **结论**：核体积与 $A$ 成正比、密度与 $A$ 无关，$R\propto A^{1/3}$ 是核尺度的基本标度。$\square$

!!! abstract "定义 1.3（核自旋、磁矩与电四极矩）"
    核内所有核子的轨道角动量与自旋角动量之和为核总角动量，量子数记为 $I$；核宇称 $P=(-1)^{\sum_i l_i}$（$l_i$ 为第 $i$ 个核子的轨道角量子数，核子内禀宇称为正），基态常记作 $I^P$。偶偶核基态 $I^P=0^+$，奇 $A$ 核 $I$ 为半整数，奇奇核为整数；质量数 $A$ 为偶数的核是玻色子、为奇数的核是费米子。核磁矩 $\boldsymbol\mu_I=g_I\mu_N\boldsymbol I/\hbar$（$g_I$ 为核的 g 因子），核磁子 $\mu_N=e\hbar/(2m_p)=3.152\times10^{-8}\ \mathrm{eV\,T^{-1}}\approx\mu_B/1836$（$m_p$、$m_e$ 为质子、电子质量，$\mu_B=e\hbar/(2m_e)$ 为玻尔磁子）；质子、中子的磁矩分别为 $2.793\mu_N$、$-1.913\mu_N$，中子磁矩不为零说明其有内部电荷结构。形变核的电荷密度 $\rho_q$ 给出电四极矩 $Q=\frac1e\int\rho_q(3z^2-r^2)\mathrm dV=\frac25Z(c^2-a^2)$（$c$、$a$ 为旋转椭球的半轴）：长旋转椭球 $c>a$ 时 $Q>0$，$c<a$ 时 $Q<0$，$I=0$ 或 $1/2$ 时 $Q=0$。例如 $^{17}_{8}\mathrm{O}$ 的基态为 $5/2^+$。

## 2. 结合能、液滴模型与半经验质量公式

自由核子结合成核时总质量减少，差值对应结合能；结合能随 $A$ 近似线性增长，而平均每个核子的结合能衡量稳定性。比结合能曲线在中等质量区 $A\approx40$–$120$ 最高（约 $8.6\ \mathrm{MeV}$），因此重核裂变与轻核聚变都向中等质量核方向放能。

!!! abstract "定义 2.1（结合能与比结合能）"
    核质量小于组成它的自由核子质量之和，差值 $\Delta m$ 称为质量亏损。用中性原子质量 $M$（含 $Z$ 个核外电子）表示时，
    
    $$B(Z,A)=[ZM(^{1}\mathrm H)+(A-Z)m_n-M(Z,A)]c^2,\qquad \varepsilon=\frac BA,$$
    
    其中 $M(^{1}\mathrm H)$ 为氢原子质量、$m_n$ 为中子质量；$ZM(^{1}\mathrm H)$ 中的 $Z$ 个电子与 $M(Z,A)$ 中的 $Z$ 个电子相消，故用原子质量时无需再加减电子。用核质量 $m(Z,A)$ 时 $B=[Zm_p+(A-Z)m_n-m(Z,A)]c^2$；比结合能 $\varepsilon$ 表示平均拆散每个核子所需能量。

!!! abstract "定理 2.2（液滴模型与半经验质量公式）"
    核可视为不可压缩的带电液滴，结合能写成半经验质量公式
    
    $$B(Z,A)=a_VA-a_SA^{2/3}-a_CZ^2A^{-1/3}-a_a\left(\frac A2-Z\right)^2A^{-1}+a_p\delta A^{-1/2},$$
    
    其中 $\delta=+1,0,-1$ 分别对应偶偶核、奇 $A$ 核与奇奇核；常用系数 $a_V=15.8$、$a_S=18.3$、$a_C=0.720$、$a_a=92.8$、$a_p=11.2\ \mathrm{MeV}$。体积能来自核力饱和，表面能来自表面核子束缚较少，库仑能来自质子排斥，对称能反映 $N=Z$ 时最稳定，对能反映同类核子配对。

??? note "推导"
    **要证**：均匀带电球（电荷 $Ze$、半径 $R$）的库仑自能为 $U_C=3Z^2e^2/(5\cdot4\pi\varepsilon_0R)$，从而 $B$ 中含 $-a_CZ^2A^{-1/3}$，$a_C\approx0.72\ \mathrm{MeV}$。
    
    **已知**：（1）质子电荷均匀分布在半径 $R=r_0A^{1/3}$ 的球内；（2）半径 $r$ 内电荷 $q(r)=Ze\,r^3/R^3$；（3）$e^2/(4\pi\varepsilon_0)=1.44\ \mathrm{MeV\,fm}$，$r_0=1.2\ \mathrm{fm}$。
    
    **第一步**：把半径 $r\to r+\mathrm dr$ 的薄壳从无穷远移入，需做功 $\mathrm dU=q(r)\mathrm dq/(4\pi\varepsilon_0r)$，其中 $\mathrm dq=3Ze\,r^2\mathrm dr/R^3$。
    
    **第二步**：积分得 $U_C=\frac{3Z^2e^2}{4\pi\varepsilon_0R^6}\int_0^Rr^4\mathrm dr=\frac{3Z^2e^2}{5\cdot4\pi\varepsilon_0R}$。
    
    **第三步**：代入 $R=r_0A^{1/3}$ 得 $a_C=\frac{3e^2}{5\cdot4\pi\varepsilon_0r_0}=\frac{3\times1.44}{5\times1.2}\ \mathrm{MeV}\approx0.72\ \mathrm{MeV}$。
    
    **结论**：库仑能按 $Z^2A^{-1/3}$ 减少结合能，是重核比结合能下降的结构原因。$\square$

固定 $A$、略去对能项的近似下，β 稳定核满足

$$Z\approx\frac{A/2}{1+(a_C/a_a)A^{2/3}}.$$

轻核趋于 $N=Z$，重核因库仑项偏向 $N>Z$；$A=208$ 时 $(a_C/a_a)A^{2/3}=0.272$，得 $Z\approx81.7$，与 $^{208}\mathrm{Pb}$ 的 $Z=82$ 相符。

## 3. 核力与核结构模型

两质子相距约 $1\ \mathrm{fm}$ 时库仑能约 $1.44\ \mathrm{MeV}$，而重核每核子结合能约 $8\ \mathrm{MeV}$，可见核力远强于电磁力，且具有短程与饱和特征，并在更短距离出现排斥芯。核子间的这种相互作用与核内平均场共同决定壳层结构与集体运动。

!!! abstract "定义 3.1（核力的性质）"
    核子间的强相互作用具有：（1）强度比电磁力大约两个数量级；（2）短程性，力程约 $2\ \mathrm{fm}$；（3）饱和性，每个核子只与邻近核子作用；（4）电荷无关性，$pp$、$pn$、$nn$ 核力相同；（5）距离小于约 $0.5\ \mathrm{fm}$ 时有强排斥芯；（6）以中心力为主，含非中心力。长程部分可由交换 $\pi$ 介子描述，由不确定性关系 $m_\pi c^2\sim\hbar c/\Delta x$，$\Delta x\approx2\ \mathrm{fm}$ 给出 $m_\pi c^2\sim100\ \mathrm{MeV}$。

氘核是最简单的束缚核，$I^P=1^+$；其磁矩 $0.857\mu_N$ 与纯 $S$ 波自旋三重态的理论值 $0.880\mu_N$ 之差，说明基态混有约 $4\%$ 的 $D$ 波，即存在非中心力。实验上不存在双中子或双质子束缚核：全同核子对 $nn$、$pp$ 只允许自旋单态配偶数轨道角动量或自旋三重态配奇数轨道角动量，而两种情形都未形成束缚态（$pp$ 还受库仑排斥）。

!!! abstract "定义 3.2（壳层模型与幻数）"
    在球对称平均势中按单粒子能级填充核子，并加入强自旋–轨道耦合 $V_{ls}=C\boldsymbol l\cdot\boldsymbol s$（$C<0$；$l$、$s$、$j$ 分别为轨道、自旋与总角动量量子数），使 $j=l+1/2$ 态显著下降、$j=l-1/2$ 态相对上升。质子与中子各占一套能级，每个 $j$ 支壳层最多容纳 $2j+1$ 个同类核子；填满时得到幻数 $2,8,20,28,50,82,126$，单粒子能级依次为 $1s_{1/2},1p_{3/2},1p_{1/2},1d_{5/2},2s_{1/2},1d_{3/2},\dots$。偶偶核基态 $I^P=0^+$，奇 $A$ 核的 $I^P$ 近似由最后未配对核子的 $l,j$ 决定。液滴模型与壳层模型互补而非互斥：前者给结合能的光滑趋势与形变，后者给幻数与单核子结构。

形变偶偶核的转动能级 $E_I=\frac{\hbar^2}{2\mathcal J}I(I+1)$（$I=0,2,4,\dots$，$\mathcal J$ 为转动惯量），近球形核的四极振动能级 $E_v=(n+\frac52)\hbar\omega$（$n$ 为声子数，$\omega$ 为振动频率）；$(E_2-E_0):(E_4-E_0):(E_6-E_0)=6:20:42$，第一激发态为 $2^+$，两声子态为 $0^+,2^+,4^+$。

## 4. 放射性衰变规律

不稳定核自发放出 $\alpha$、$\beta$、$\gamma$ 射线或发生裂变。单个核何时衰变不可预测，但大量同种核服从统计规律，且几乎不受温度、压强和化学环境的影响。

!!! abstract "定义 4.1（衰变常数、平均寿命与半衰期）"
    设 $t$ 时刻有 $N(t)$ 个放射性核，单位时间衰变数 $-\mathrm dN/\mathrm dt=\lambda N$，$\lambda$ 为衰变常数，平均寿命 $\tau=1/\lambda$，半衰期 $T_{1/2}=\ln2/\lambda$。活度 $A=\lambda N$，单位 Bq（$1\ \mathrm{Bq}=1$ 次衰变每秒）；$1\ \mathrm{Ci}=3.7\times10^{10}\ \mathrm{Bq}$。

!!! abstract "定理 4.2（指数衰变律）"
    大量同种核的数目与活度都按同一指数律衰减：
    
    $$N(t)=N_0e^{-\lambda t},\qquad A(t)=A_0e^{-\lambda t}.$$
    
    其中 $N_0=N(0)$、$A_0=A(0)$。

??? note "推导"
    **要证**：$N(t)=N_0e^{-\lambda t}$，且 $A(t)=A_0e^{-\lambda t}$。
    
    **已知**：（1）定义 4.1 中 $\mathrm dN/\mathrm dt=-\lambda N$，$\lambda$ 为常量；（2）$N(0)=N_0$；（3）$A=\lambda N$。
    
    **第一步**：分离变量 $\frac{\mathrm dN}{N}=-\lambda\mathrm dt$，积分得 $\ln N=-\lambda t+C$。
    
    **第二步**：由初值 $N(0)=N_0$ 得 $C=\ln N_0$，故 $N=N_0e^{-\lambda t}$。
    
    **第三步**：$A=\lambda N=\lambda N_0e^{-\lambda t}=A_0e^{-\lambda t}$；令 $N=N_0/2$ 得 $T_{1/2}=\ln2/\lambda$。
    
    **结论**：指数衰变律只依赖 $\lambda$ 与初值；$\lambda$ 越大半衰期越短。$\square$

!!! abstract "定理 4.3（两代级联衰变）"
    若 $P\to D\to S$（$P$ 为母核、$D$ 为子核、$S$ 为稳定核），且 $t=0$ 时只有母核 $P$，则
    
    $$N_D(t)=\frac{\lambda_P}{\lambda_D-\lambda_P}N_{P0}\left(e^{-\lambda_Pt}-e^{-\lambda_Dt}\right),$$
    
    子核活度在 $t_m=\frac{1}{\lambda_D-\lambda_P}\ln\frac{\lambda_D}{\lambda_P}$ 达极大；当 $\lambda_P\ll\lambda_D$ 且 $t>5T_{1/2,D}$ 时 $A_D\approx A_P$，达到长期平衡。

??? note "推导"
    **要证**：$N_D(t)$ 及 $A_D$ 极大时刻 $t_m$ 的表达式。
    
    **已知**：（1）母核 $N_P=N_{P0}e^{-\lambda_Pt}$；（2）单位时间 $D$ 由 $P$ 生成 $\lambda_PN_P$、自身衰变 $\lambda_DN_D$；（3）$N_D(0)=0$。
    
    **第一步**：$\frac{\mathrm dN_D}{\mathrm dt}+\lambda_DN_D=\lambda_PN_{P0}e^{-\lambda_Pt}$；两边乘 $e^{\lambda_Dt}$ 得 $\frac{\mathrm d}{\mathrm dt}(N_De^{\lambda_Dt})=\lambda_PN_{P0}e^{(\lambda_D-\lambda_P)t}$。
    
    **第二步**：积分并代入 $N_D(0)=0$ 定常数，得 $N_D=\frac{\lambda_PN_{P0}}{\lambda_D-\lambda_P}(e^{-\lambda_Pt}-e^{-\lambda_Dt})$。
    
    **第三步**：$A_D=\lambda_DN_D$，令 $\mathrm dA_D/\mathrm dt=0$ 得 $\lambda_DN_D=\lambda_PN_P=A_P$，解得 $t_m=\frac{1}{\lambda_D-\lambda_P}\ln\frac{\lambda_D}{\lambda_P}$。
    
    **结论**：极大时子核活度等于母核活度；$\lambda_P\ll\lambda_D$ 且 $t>5T_{1/2,D}$ 时 $e^{-\lambda_Dt}$ 可忽略、$\lambda_D-\lambda_P\approx\lambda_D$，故 $A_D\approx A_P$。$\square$

长寿命母核与短寿命子核的平衡用于核素发生器，例如 $^{99}\mathrm{Mo}$（$T_{1/2}=66\ \mathrm h$）生成 $^{99m}\mathrm{Tc}$（$T_{1/2}=6.02\ \mathrm h$）。用产生率 $P$ 生产核素时活度 $A(t)=P(1-e^{-\lambda t})$，经 3–5 个半衰期趋于饱和；$^{14}\mathrm{C}$ 测年利用 $T_{1/2}=5730\ \mathrm a$ 的指数衰减，由样品中 $^{14}\mathrm{C}/^{12}\mathrm{C}$ 比值反推死亡年代。

## 5. α、β、γ 衰变与跃迁

三种主要衰变分别由强、弱、电磁相互作用驱动，能量条件与选择定则各不相同：$\alpha$ 衰变改变 $Z$ 与 $A$，$\beta$ 衰变只改变 $Z$，$\gamma$ 跃迁只改变能态。

!!! abstract "定义 5.1（α 衰变与 Q 值）"
    $^{A}_{Z}\mathrm X\to{}^{A-4}_{Z-2}\mathrm Y+\alpha$，衰变能
    
    $$Q_\alpha=[M(A,Z)-M(A-4,Z-2)-M(^{4}\mathrm{He})]c^2>0,$$
    
    其中 $M$ 为中性原子质量（两边电子数自动配平）；只有 $Q_\alpha>0$ 才可能自发衰变。非相对论下，α 粒子动能 $T_\alpha\approx\frac{A-4}{A}Q_\alpha$，子核反冲能 $T_Y\approx\frac{4}{A-4}T_\alpha$。

!!! abstract "定理 5.2（α 隧穿与 Geiger–Nuttall 关系）"
    α 粒子穿过子核的库仑势垒 $V(r)=2(Z-2)e^2/(4\pi\varepsilon_0r)$ 时，WKB 穿透概率 $P_{\mathrm t}\propto e^{-G}$，其中
    
    $$G=\frac{2}{\hbar}\int_R^{R_C}\sqrt{2\mu(V(r)-Q_\alpha)}\,\mathrm dr,\qquad R_C=\frac{2(Z-2)e^2}{4\pi\varepsilon_0Q_\alpha},$$
    
    $R$ 为核半径、$R_C$ 为外转折点、$\mu$ 为 α 粒子与子核的约化质量。在 $R\ll R_C$ 下 $G\approx\frac{2\pi(Z-2)e^2}{4\pi\varepsilon_0\hbar}\sqrt{\frac{2\mu}{Q_\alpha}}$，故同一元素 $\ln T_{1/2}\propto(Z-2)Q_\alpha^{-1/2}$。经验的 Geiger–Nuttall 关系写成 $\ln T_{1/2}=C(Z-2)Q_\alpha^{-1/2}+D$（$C,D$ 由拟合给出）；WKB 只解释其标度形式而给不出绝对常数，因此它仍是半经验规律。$Q_\alpha$ 越大，半衰期越短。

??? note "推导"
    **要证**：在 $R\ll R_C$ 下 $G\approx\frac{\pi R_C}{\hbar}\sqrt{2\mu Q_\alpha}$，从而 $\ln T_{1/2}\propto(Z-2)Q_\alpha^{-1/2}$。
    
    **已知**：（1）$R_C=\frac{2(Z-2)e^2}{4\pi\varepsilon_0Q_\alpha}$；（2）WKB 穿透概率 $P_{\mathrm t}\propto e^{-G}$；（3）核内 α 粒子以速度 $v$ 往返，单位时间碰撞次数为 $v/(2R)$，故衰变常数 $\lambda\propto P_{\mathrm t}$、$T_{1/2}=\ln2/\lambda$。
    
    **第一步**（无量纲化）：令 $r=R_C\cos^2\theta$，积分化为 $R_C[\arccos\sqrt{R/R_C}-\sqrt{(R/R_C)(1-R/R_C)}]$。
    
    **第二步**（取极限）：$R\ll R_C$ 时上式趋于 $(\pi/2)R_C$，故 $G\approx\frac{\pi R_C}{\hbar}\sqrt{2\mu Q_\alpha}$。
    
    **第三步**（代入）：$R_C\propto Q_\alpha^{-1}$ 与 $\sqrt{Q_\alpha}$ 合并得 $G\approx\frac{2\pi(Z-2)e^2}{4\pi\varepsilon_0\hbar}\sqrt{\frac{2\mu}{Q_\alpha}}$；由 $T_{1/2}\propto1/\lambda\propto e^{G}$，取对数得 $\ln T_{1/2}\propto(Z-2)Q_\alpha^{-1/2}$。
    
    **结论**：$Q_\alpha$ 增大时 $G$ 减小，半衰期指数缩短，这正是 Geiger–Nuttall 关系的半经典基础；$R\ll R_C$ 对重核 α 衰变通常成立。$\square$

例如 $^{210}\mathrm{Po}$ 的 $Q_\alpha=5.41\ \mathrm{MeV}$，而库仑势垒高度约 $26\ \mathrm{MeV}$，经典力学不允许 α 粒子逸出，量子隧穿才使衰变成为可能；缺中子核还可能发生质子放射性等罕见模式。

$\beta$ 衰变由弱相互作用引起，有三种：$\beta^-$ 为 $n\to p+e^-+\bar\nu_e$，$\beta^+$ 为 $p\to n+e^++\nu_e$，电子俘获（EC）为 $e^-+p\to n+\nu_e$，其中 $\nu_e$ 为电子中微子、$\bar\nu_e$ 为反中微子。中微子不带电、自旋 $1/2$、质量极小；β 电子谱从 0 到端点连续，因为衰变能在电子、中微子与反冲核之间分配。

!!! abstract "命题 5.3（β 衰变与电子俘获的能量条件）"
    以中性原子质量 $M_Z$（核电荷 $Z$）表示（忽略反冲与中微子质量），
    
    $$Q_{\beta^-}=(M_Z-M_{Z+1})c^2,\qquad Q_{\beta^+}=(M_Z-M_{Z-1}-2m_e)c^2,\qquad Q_{\mathrm{EC}}=(M_Z-M_{Z-1})c^2-E_{bi},$$
    
    其中 $E_{bi}$ 为被俘获电子的结合能。只有 $Q>0$ 才可能自发；$Q_{\beta^+}>0$ 必允许 EC，反之不一定；EC 留下的内壳层空位产生特征 X 射线或俄歇电子（见 [X 射线谱与 Moseley 定律](x-rays.md)），$\beta^+$ 正电子与电子湮灭产生两个 $511\ \mathrm{keV}$ 光子。

??? note "推导"
    **要证**：以中性原子质量表示的上述三式，以及 $Q_{\beta^+}>0$ 蕴含 $Q_{\mathrm{EC}}>0$。
    
    **已知**：（1）$M_Z$ 含 $Z$ 个核外电子；（2）$\beta^-$：$n\to p+e^-+\bar\nu_e$，$Z\to Z+1$；（3）$\beta^+$：$p\to n+e^++\nu_e$，$Z\to Z-1$；（4）EC：$e^-+p\to n+\nu_e$，$Z\to Z-1$，$E_{bi}$ 为被俘获电子结合能；（5）中微子质量与反冲能可忽略。
    
    **第一步**：$\beta^-$ 末态中性原子比初态多一个电子，原子质量差 $M_Z-M_{Z+1}$ 恰等于核质量差减去一个电子质量，故 $Q_{\beta^-}=(M_Z-M_{Z+1})c^2$。
    
    **第二步**：$\beta^+$ 初态原子比末态原子多一个电子，且还要放出正电子，故需从原子质量差中扣除 $2m_e$，即 $Q_{\beta^+}=(M_Z-M_{Z-1}-2m_e)c^2$。
    
    **第三步**：EC 中初态原子被俘获一个内壳层电子，末态原子比初态少一个电子，但其结合能 $E_{bi}$ 不被释放，故 $Q_{\mathrm{EC}}=(M_Z-M_{Z-1})c^2-E_{bi}$。
    
    **结论**：三式均以同一中性原子质量表出；因 $E_{bi}<2m_ec^2$，$Q_{\beta^+}>0$ 时 $Q_{\mathrm{EC}}=Q_{\beta^+}+2m_ec^2-E_{bi}>0$，反之 $Q_{\mathrm{EC}}>0$ 时 $Q_{\beta^+}$ 可小于零。$\square$

按电子–中微子带走的轨道角动量 $L$ 分类，宇称变化 $\Delta P=(-1)^L$（$\Delta P=P_f/P_i$）；$L=0$ 为允许跃迁（$\Delta I=0,\pm1$，$\Delta P=+1$）：轻子总自旋 $S=0$ 为 Fermi 型（$\Delta I=0$），$S=1$ 为 Gamow–Teller 型（$\Delta I=0,\pm1$，$0\to0$ 除外）；$L\ge1$ 为禁戒跃迁。跃迁速率的微观计算见 [定态微扰与散射](../qm/perturbation-scattering.md) 与 [形式体系与态矢量](../qm/formalism.md)。

激发态退激可发射 $\gamma$ 光子，或把能量直接交给核外电子（内转换）。$\gamma$ 能量 $E_\gamma=E_i-E_f$（忽略反冲），光子带走角动量 $j$ 满足 $|I_i-I_f|\le j\le I_i+I_f$ 且 $j\ge1$；$j=1,2,3$ 分别称电/磁偶极、四极、八极辐射，记作 $Ej$、$Mj$。对 $Ej$ 辐射 $\Delta P=(-1)^j$，对 $Mj$ 辐射 $\Delta P=(-1)^{j+1}$；给定 $I_i,I_f$ 时最低允许的多极主导：$\Delta P=+1$ 以 $M1$、$E2$ 为主，$\Delta P=-1$ 以 $E1$、$M2$ 为主；$0\to0$ 单光子跃迁禁戒。多极次每升高一级，跃迁概率约下降 $(kR)^2\sim10^{-3}$（$k=E_\gamma/(\hbar c)$ 为光子波数、$R$ 为核半径），同极次磁跃迁比电跃迁弱约 $10^{-3}$，故 $Mj$ 的跃迁率约与 $E(j+1)$ 相当。

内转换系数 $\alpha=N_e/N_\gamma$（$N_e$、$N_\gamma$ 为内转换电子与 $\gamma$ 光子数），内转换电子能量 $E_e=E_i-E_f-E_{bi}$（忽略反冲）；高极次、低能量、重核的 $\alpha$ 大：$^{137}\mathrm{Ba}$ 的 $661.7\ \mathrm{keV}$ 跃迁（$11/2^-\to3/2^+$，主为 $M4$）$\alpha\approx0.11$，而 $^{60}\mathrm{Ni}$ 的 $1.17\ \mathrm{MeV}$ $E2$ 跃迁仅约 $1.7\times10^{-4}$。半衰期大于 $0.1\ \mathrm s$ 的激发态为同质异能素，如 $^{60m}\mathrm{Co}$ 的 $T_{1/2}=10.5\ \mathrm{min}$，而 $^{60}\mathrm{Co}$ 基态为 $5.27\ \mathrm a$。

穆斯堡尔效应：自由核发射 $\gamma$ 时反冲能 $E_R=E_\gamma^2/(2Mc^2)$（$M$ 为核质量），发射光子能量比核能级差少 $E_R$，吸收则多 $E_R$；当 $2E_R$ 超过能级宽度 $\Gamma=\hbar/\tau$（$\tau$ 为该激发态寿命）时共振吸收消失。$^{57}\mathrm{Fe}$ 的 $14.4\ \mathrm{keV}$ 跃迁 $E_R\approx1.9\times10^{-3}\ \mathrm{eV}$，而 $\Gamma\approx4.7\times10^{-9}\ \mathrm{eV}$，正属此情；把源与吸收体嵌入晶格，反冲由整块晶体承担，$E_R\to0$，实现无反冲共振吸收。用速度 $v$ 调制多普勒能移 $\Delta E=E_\gamma v/c$，分辨率可达 $10^{-11}$ 量级。

## 6. 核反应、裂变与聚变

核反应由入射粒子轰击靶核引起，反应道受电荷、核子数、能量、动量、角动量与宇称守恒约束；强相互作用中还守恒同位旋，弱相互作用中宇称不守恒。裂变与聚变放能的根源是比结合能曲线。

!!! abstract "定义 6.1（反应能与 Q 值）"
    核反应 $a+A\to b+B+Q$ 的反应能
    
    $$Q=(T_b+T_B)-(T_a+T_A)=[(m_a+m_A)-(m_b+m_B)]c^2,$$
    
    其中 $a$、$A$ 为入射粒子与靶核，$b$、$B$ 为出射粒子与余核，$T$ 为动能、$m$ 为核质量。用中性原子质量时 $Q_0=[(M_a+M_A)-(M_b+M_B)]c^2$；若余核处于激发态 $E^*$，则 $Q=Q_0-E^*$。$Q>0$ 为放能反应、$Q<0$ 为吸能反应，自发核过程必须 $Q>0$。

核反应截面量级 $\sigma\approx\pi R^2\approx\pi r_0^2A^{2/3}$，取 $r_0\approx1.4\ \mathrm{fm}$、$A\approx125$ 得约 $1.5\ \mathrm b$（$1\ \mathrm b=10^{-28}\ \mathrm{m^2}$）；实际截面随反应道和能量变化，可从 mb 到 $10^4\ \mathrm b$，并可能出现共振峰。入射粒子与靶核经过多次碰撞形成复合核后再出射的为复合核反应，只与少数核子作用的为直接反应（如削裂与拾取）；重离子带电量高、角动量大，可形成高激发复合核，是合成超重元素与远离 β 稳定线核素的主要手段。

!!! abstract "定理 6.2（吸能反应的阈能）"
    靶核静止、非相对论能区下，吸能反应 $a+A\to b+B$ 的实验室阈能为
    
    $$T_{\mathrm{th}}=|Q|\frac{m_a+m_A}{m_A}.$$

??? note "推导"
    **要证**：实验室系中入射粒子的最小动能为 $(1+m_a/m_A)|Q|$。
    
    **已知**：（1）靶核 $A$ 静止；（2）反应吸能，$Q<0$；（3）非相对论能区，质心系动能 $T^*=\frac{m_A}{m_a+m_A}T_a$。
    
    **第一步**：质心系总动量为零；阈值时末态粒子在质心系相对静止，可用动能全部用于补足 $|Q|$，故 $T^*_{\mathrm{th}}=|Q|$。
    
    **第二步**：由 $T^*=\frac{m_A}{m_a+m_A}T_a$ 解得 $T_{\mathrm{th}}=\frac{m_a+m_A}{m_A}|Q|$。
    
    **第三步**：展开得 $T_{\mathrm{th}}=|Q|(1+m_a/m_A)$，多出的 $|Q|m_a/m_A$ 用于维持总动量守恒所必需的质心平动；$m_A\gg m_a$ 时 $T_{\mathrm{th}}\approx|Q|$。
    
    **结论**：实验室阈能大于 $|Q|$，差值对应质心平动动能；靶核越重、入射粒子越轻，阈值越接近 $|Q|$。$\square$

重核裂变：$^{235}\mathrm{U}$ 吸收热中子后平均放出约 $2.4$ 个中子、释放约 $200\ \mathrm{MeV}$，热中子裂变截面约 $582\ \mathrm b$（$^{239}\mathrm{Pu}$ 约 $742\ \mathrm b$、$^{233}\mathrm{U}$ 约 $533\ \mathrm b$）；能量来自裂变产物比结合能更高（约由 $7.6$ 升至 $8.6\ \mathrm{MeV}$/核子）。有效增殖因数 $k\ge1$ 才能自持；反应堆用慢化剂（水、重水、石墨）降低中子能量、用镉或硼控制棒吸收中子，并利用约占 $1\%$ 的缓发中子实现可控调节；天然铀中 $^{235}\mathrm{U}$ 仅约 $0.72\%$，多数堆型需要浓缩。$^{238}\mathrm{U}$ 吸收中子后可经两次 β 衰变生成 $^{239}\mathrm{Pu}$，用于增殖核燃料。

轻核聚变：$d+t\to\alpha+n$ 放出 $17.6\ \mathrm{MeV}$（$d$、$t$ 分别为 $^{2}\mathrm H$、$^{3}\mathrm H$ 核），$d+d$ 的两支路分别放出 $3.27$ 与 $4.03\ \mathrm{MeV}$，循环 $6d\to2\alpha+2p+2n+43.2\ \mathrm{MeV}$，平均每核子约 $3.6\ \mathrm{MeV}$，高于裂变的约 $0.8\ \mathrm{MeV}$，能量同样来自比结合能曲线（$^{4}\mathrm{He}$ 的 $\varepsilon=7.07\ \mathrm{MeV}$ 高于 $d$ 的 $1.11\ \mathrm{MeV}$）。聚变需要高温等离子体：$d$–$t$ 临界温度约 $10^8\ \mathrm K$（约 $8.6\ \mathrm{keV}$），$d$–$d$ 约 $2.4\times10^8\ \mathrm K$；劳森判据在 $T\approx10\ \mathrm{keV}$ 时要求 $n\tau\gtrsim8\times10^{19}\ \mathrm{m^{-3}\,s}$（$n$ 为密度、$\tau$ 为约束时间）。磁约束（托卡马克）与惯性约束（激光压缩靶丸）是两条主要路线；太阳内部以质子–质子链为主：$4p\to\alpha+2e^++2\nu_e+26.7\ \mathrm{MeV}$，中心温度约 $1.5\times10^7\ \mathrm K$。氢弹以 $^{6}\mathrm{Li}D$ 为燃料，先用裂变弹提供高温高压与中子，$n+{}^{6}\mathrm{Li}\to t+\alpha+4.8\ \mathrm{MeV}$ 生成氚，随后由 $d$–$t$ 聚变释放能量。

## 例题

!!! example "例 7.1（氦-4 的结合能与比结合能）"
    用中性原子质量计算 $^{4}\mathrm{He}$ 的结合能与比结合能。已知 $M(^{4}\mathrm{He})=4.002603\ \mathrm u$，$M(^{1}\mathrm H)=1.007825\ \mathrm u$，$m_n=1.008665\ \mathrm u$，$1\ \mathrm u=931.494\ \mathrm{MeV}/c^2$。

??? note "解答"
    由 $B=[ZM(^{1}\mathrm H)+(A-Z)m_n-M]c^2$，代入 $Z=2$、$A=4$：
    
    $$B=(2\times1.007825+2\times1.008665-4.002603)\times931.494\ \mathrm{MeV}.$$
    
    括号内为 $0.030377\ \mathrm u$，故 $B\approx28.30\ \mathrm{MeV}$，比结合能 $\varepsilon=B/A\approx7.07\ \mathrm{MeV}$；这高于 $d$ 的 $1.11$ 与 $t$ 的 $2.83\ \mathrm{MeV}$，解释了 $^{4}\mathrm{He}$ 的稳定性与 α 衰变的普遍性。

!!! example "例 7.2（指数衰变与活度）"
    $^{131}\mathrm I$ 的半衰期为 $8.02\ \mathrm d$。某源初始活度为 $100\ \mathrm{MBq}$，求经过 $24.06\ \mathrm d$ 后的活度与剩余核数之比。

??? note "解答"
    经过 $t/T_{1/2}=3$ 个半衰期，由 $A=A_0e^{-\lambda t}=A_0 2^{-t/T_{1/2}}$ 得 $A=100/2^3=12.5\ \mathrm{MBq}$，剩余核数同样为初始值的 $1/8=12.5\%$。结果只依赖半衰期与经过时间；若已知活度，可用 $N=A/\lambda$ 反推核数。

!!! example "例 7.3（核反应 Q 值与阈能）"
    已知 $M(^{14}\mathrm N)=14.003074\ \mathrm u$、$M(^{4}\mathrm{He})=4.002603\ \mathrm u$、$M(^{17}\mathrm O)=16.999132\ \mathrm u$、$M(^{1}\mathrm H)=1.007825\ \mathrm u$，求 $^{14}\mathrm N+\alpha\to{}^{17}\mathrm O+p$ 的 $Q$ 值，并估算阈能。

??? note "解答"
    用中性原子质量计算：
    
    $$Q=(14.003074+4.002603-16.999132-1.007825)\times931.494\ \mathrm{MeV}\approx-1.19\ \mathrm{MeV}.$$
    
    反应为吸能反应。取 $m_A\approx14\ \mathrm u$、$m_a\approx4\ \mathrm u$，阈能 $T_{\mathrm{th}}\approx1.19\times\frac{4+14}{14}\ \mathrm{MeV}\approx1.53\ \mathrm{MeV}$。这是忽略库仑势垒的纯运动学下限；用 α 粒子轰击时还需克服核间库仑排斥，截面在接近势垒时才显著增大。

## 习题

1. 用液滴模型半经验公式计算 $^{56}\mathrm{Fe}$ 的结合能与比结合能，并与实验值约 $8.79\ \mathrm{MeV}$ 比较。
2. $1.0\ \mathrm g$ 的 $^{226}\mathrm{Ra}$ 半衰期为 $1600\ \mathrm a$，求其活度（以 Bq 和 Ci 表示）。
3. 已知 $^{210}\mathrm{Po}$ 的 $Q_\alpha=5.41\ \mathrm{MeV}$、$T_{1/2}=138\ \mathrm d$，$^{214}\mathrm{Po}$ 的 $Q_\alpha=7.84\ \mathrm{MeV}$，利用 Geiger–Nuttall 关系估算后者的半衰期数量级。

??? note "习题答案"
    **1.** 取 $A=56$、$Z=26$、$\delta=+1$：$B=15.8\times56-18.3\times56^{2/3}-0.72\times26^2\times56^{-1/3}-92.8\times(28-26)^2/56+11.2\times56^{-1/2}\approx484.6\ \mathrm{MeV}$，比结合能约 $8.65\ \mathrm{MeV}$，与实验值相差约 $1.6\%$，误差来自液滴模型的唯象性。
    
    **2.** $N=(1.0/226)\times6.022\times10^{23}=2.66\times10^{21}$，$\lambda=\ln2/(1600\times3.156\times10^7\ \mathrm s)=1.37\times10^{-11}\ \mathrm{s^{-1}}$，故 $A=\lambda N\approx3.66\times10^{10}\ \mathrm{Bq}\approx0.99\ \mathrm{Ci}$。
    
    **3.** 对同一元素 $\ln T_{1/2}\propto Q_\alpha^{-1/2}$，$Q_\alpha$ 由 $5.41$ 增至 $7.84\ \mathrm{MeV}$ 使 $\Delta G\approx23$，于是 $T_{214}/T_{210}\approx e^{-23}\sim10^{-10}$，$T_{214}$ 约在 $10^{-3}\ \mathrm s$ 量级，与实验值 $1.64\times10^{-4}\ \mathrm s$ 相差数倍（WKB 近似只给量级）。

## 相关页面

- 先修：[单电子原子与光谱](one-electron-atoms.md)：奇特原子与核尺度。
- 相关：[原子物理](../quantum/atomic-physics.md)：原子能级、精细结构与光谱，是核外电子层次的对照。
- 相关：[交换对称性与多电子原子](../quantum/many-electron.md)：全同粒子与 Pauli 原理，对应核内配对与统计性。
- 相关：[X 射线谱与 Moseley 定律](x-rays.md)：内壳层跃迁与核外电子。
- 本区：[固体物理初步](solid-state.md)：核与凝聚态的尺度对照。

# 原子核物理

原子核物理研究原子核的组成、性质、结构及其转化规律。本页从核的尺度、自旋与磁矩出发，建立结合能与液滴模型，说明核力与壳层结构，并系统讨论放射性衰变、核反应以及裂变与聚变。它把量子力学的基本工具用于 MeV 量级的核现象，也是理解核能、核技术与核天体物理的起点。

!!! tip "前置与后续"
    前置：[原子模型的发展](atomic-models.md)（α 散射与核式模型）、[单电子原子与光谱](one-electron-atoms.md)（奇特原子与核尺度）、[原子物理](../quantum/atomic-physics.md)、[氢原子与角动量](../quantum/hydrogen.md)、[自旋与泡利矩阵](../quantum/spin.md)、[交换对称性与多电子原子](../quantum/many-electron.md)。
    后续：[粒子物理与标准模型](particle-physics.md)（夸克、弱作用与 β 衰变）、[量子力学·形式体系](../qm/formalism.md)、[量子力学·微扰与散射](../qm/perturbation-scattering.md)、[热力学定律](../thermal/thermodynamics-laws.md)、[量子技术](../quantum/quantum-tech.md)。

## 1. 原子核的组成、尺度与量子性质

原子核带正电荷 $Ze$，由 $Z$ 个质子和 $N$ 个中子组成，$A=Z+N$ 为质量数。质子与中子的质量分别为 $938.272\ \mathrm{MeV}/c^2$ 与 $939.565\ \mathrm{MeV}/c^2$，原子质量单位 $1u=931.494\ \mathrm{MeV}/c^2$。

!!! abstract "定义 1.1（核素与质量数）"
    具有确定质子数 $Z$ 和中子数 $N$ 的一类原子核称为核素，记作 $^{A}_{Z}\mathrm{X}_{N}$，其中 $A=Z+N$ 为质量数。质子数相同而中子数不同的是同位素，中子数相同而质子数不同的是同中子素，质量数相同而 $(Z,N)$ 不同的是同量异位素，能量状态不同的是同质异能素。

核的尺度由半径描述：$R=r_0A^{1/3}$。电子散射与 $\mu$ 原子 X 射线给出 $r_0\approx1.20\ \mathrm{fm}$，核力方法给出约 $1.4\ \mathrm{fm}$。核近似有清晰边界，体积 $V=\frac43\pi R^3\propto A$，故密度与 $A$ 无关。

!!! abstract "命题 1.2（核半径与核密度）"
    原子核半径 $R=r_0A^{1/3}$（$r_0\approx1.2\ \mathrm{fm}$），密度

    $$\rho=\frac{3u}{4\pi r_0^3}\approx2.3\times10^{17}\ \mathrm{kg\,m^{-3}},$$

    与质量数无关，约为铁的密度的 $10^{13}$ 倍。

核的自旋是核内所有核子轨道角动量与自旋角动量之和，总角动量量子数记为 $I$。偶偶核基态 $I^P=0^+$，奇 $A$ 核为半整数，奇奇核为整数；$A$ 为偶数的核是玻色子，$A$ 为奇数的核是费米子。核磁矩 $\boldsymbol\mu_I=g_I\mu_N\boldsymbol I/\hbar$，核磁子 $\mu_N=e\hbar/(2m_p)=3.152\times10^{-8}\ \mathrm{eV\,T^{-1}}$，约为玻尔磁子的 $1/1836$。质子与中子的磁矩分别为 $2.793\mu_N$ 与 $-1.913\mu_N$，中子磁矩不为零说明其内部存在电荷结构。

核形变时出现电四极矩 $Q=\frac1e\int\rho(3z^2-r^2)\mathrm dV=\frac25Z(c^2-a^2)$：旋转椭球 $c>a$ 时 $Q>0$，$c<a$ 时 $Q<0$；$I=0$ 或 $1/2$ 时 $Q=0$。核的宇称 $P=(-1)^{\sum_i l_i}$，因为质子与中子的内禀宇称为正；$I^P$ 常用来标记核基态，例如 $^{17}_8\mathrm O$ 为 $5/2^+$。

## 2. 结合能、液滴模型与半经验质量公式

核的质量小于自由核子质量之和，差值对应结合能。结合能随 $A$ 近似线性增长，这体现核力的饱和性；平均到每个核子的比结合能则衡量核的稳定性。

!!! abstract "定义 2.1（结合能与比结合能）"
    原子核的质量小于组成它的自由核子质量之和，其差值 $\Delta m$ 称为质量亏损。结合能 $B(Z,A)=[Zm_p+(A-Z)m_n-m(Z,A)]c^2$。用原子质量 $M$ 表示时为 $B=[ZM_{\mathrm H}+(A-Z)m_n-M(Z,A)]c^2$，其中 $M_{\mathrm H}$ 为 $^{1}\mathrm H$ 原子质量；比结合能 $\varepsilon=B/A$，表示拆散每个核子平均需做的功。

比结合能曲线在中等质量区 $A\approx40\text{--}120$ 最高，约 $8.6\ \mathrm{MeV}$；$^{4}\mathrm{He}$ 为 $7.07\ \mathrm{MeV}$，$^{2}\mathrm H$ 仅为 $1.11\ \mathrm{MeV}$，$^{235}\mathrm U$ 约为 $7.59\ \mathrm{MeV}$。因此重核裂变与轻核聚变都能放出能量。

!!! abstract "定理 2.2（液滴模型与半经验质量公式）"

    $$B(Z,A)=a_VA-a_SA^{2/3}-a_CZ^2A^{-1/3}-a_a\left(\frac A2-Z\right)^2A^{-1}+a_p\delta A^{-1/2},$$

    其中 $\delta=+1,0,-1$ 分别对应偶偶核、奇 $A$ 核与奇奇核；体积能来自核力饱和，表面能来自表面核子受束缚较少，库仑能来自质子间排斥，对称能反映 $N=Z$ 时最稳定，对能反映同类核子配对。常用系数为 $a_V=15.8\ \mathrm{MeV}$、$a_S=18.3\ \mathrm{MeV}$、$a_C=0.720\ \mathrm{MeV}$、$a_a=92.8\ \mathrm{MeV}$、$a_p=11.2\ \mathrm{MeV}$。

??? note "推导"
    **要证**：均匀带电球（电荷 $Ze$、半径 $R$）的库仑能为 $U_C=\dfrac{3Z^2e^2}{5\cdot4\pi\varepsilon_0R}$，从而 $B$ 中含 $-a_CZ^2A^{-1/3}$，$a_C\approx0.72\ \mathrm{MeV}$。

    **已知**：(1) 核内质子电荷均匀分布；(2) 半径为 $r$ 的球内已含电荷 $q(r)=Ze\,r^3/R^3$；(3) $R=r_0A^{1/3}$，$r_0=1.2\ \mathrm{fm}$。

    **第一步**（壳层组装）：把半径 $r\to r+\mathrm dr$ 的薄球壳从无穷远移入，需做功 $\mathrm dU=\dfrac{q(r)}{4\pi\varepsilon_0r}\mathrm dq$，其中 $\mathrm dq=3Ze\,r^2\mathrm dr/R^3$。

    **第二步**（积分）：$U_C=\dfrac{3Z^2e^2}{4\pi\varepsilon_0R^6}\displaystyle\int_0^Rr^4\mathrm dr=\dfrac{3Z^2e^2}{5\cdot4\pi\varepsilon_0R}$。

    **第三步**（系数）：代入 $R=r_0A^{1/3}$，得 $a_C=\dfrac{3e^2}{5\cdot4\pi\varepsilon_0r_0}=\dfrac{3\times1.44\ \mathrm{MeV\,fm}}{5\times1.2\ \mathrm{fm}}\approx0.72\ \mathrm{MeV}$。

    **结论**：库仑排斥使结合能按 $Z^2A^{-1/3}$ 减少，这是重核比结合能下降与裂变放能的结构原因。$\square$

!!! abstract "命题 2.3（β 稳定线的近似）"
    固定 $A$ 时由半经验公式对 $Z$ 取极大，稳定核满足

    $$Z\approx\frac{A/2}{1+(a_C/a_a)A^{2/3}}.$$

    轻核 $A^{2/3}$ 小，趋于 $N=Z$；重核库仑项使稳定核偏向 $N>Z$。对 $A=208$，$(a_C/a_a)A^{2/3}=0.272$，得 $Z\approx81.7$，与 $^{208}\mathrm{Pb}$ 的 $Z=82$ 相符。

## 3. 核力与核结构模型

两质子相距约 $1\ \mathrm{fm}$ 时库仑能约 $1.44\ \mathrm{MeV}$，而重核每核子结合能约 $8\ \mathrm{MeV}$，可见核力远强于电磁力，且必须具有短程与饱和的特征。

!!! abstract "定义 3.1（核力的性质）"
    核力是核子间的强相互作用，具有：(1) 强度约比电磁力大两个数量级；(2) 短程性，力程约 $2\ \mathrm{fm}$；(3) 饱和性，每个核子只与邻近核子作用；(4) 电荷无关性，$pp$、$pn$、$nn$ 核力相同；(5) 排斥芯，距离小于约 $0.5\ \mathrm{fm}$ 时表现为强排斥；(6) 以中心力为主，含有非中心力。核力可通过交换 $\pi$ 介子描述，力程 $\Delta x$ 与介子质量满足 $mc^2\sim\hbar c/\Delta x$，$\Delta x\approx2\ \mathrm{fm}$ 给出约 $100\ \mathrm{MeV}$。

氘核是最简单的束缚核，$I^P=1^+$，磁矩 $0.857\mu_N$ 与纯 $^{3}\mathrm S_1$ 值 $0.880\mu_N$ 的差说明基态混有约 $4\%$ 的 $^{3}\mathrm D_1$，即存在非中心力。由于核力的单态不足以束缚，全同核子的 $nn$ 与 $pp$ 只能形成自旋反平行的单态，因此不存在双中子或双质子束缚核（$pp$ 还受库仑排斥）。

!!! abstract "定理 3.2（壳层模型与幻数）"
    在球对称平均势中填充核子，并加入强自旋–轨道耦合 $V_{ls}=C\boldsymbol l\cdot\boldsymbol s$（$C<0$），能级劈裂为 $j=l\pm1/2$，其中 $j=l+1/2$ 态显著下降；由此得到幻数 $2,8,20,28,50,82,126$。偶偶核基态 $I^P=0^+$，奇 $A$ 核的 $I^P$ 由最后一个奇核子的 $l,j$ 决定。

单粒子能级依次为 $1s_{1/2},1p_{3/2},1p_{1/2},1d_{5/2},2s_{1/2},1d_{3/2},\dots$，每个 $j$ 支壳层最多容纳 $2j+1$ 个同类核子；中子与质子各有一套能级。重核中质子受库仑排斥能级较高，因此稳定核的中子数多于质子数。

!!! abstract "命题 3.3（集体模型：转动与振动）"
    形变偶偶核的转动能级 $E_I=\dfrac{\hbar^2}{2J}I(I+1)$，$I=0,2,4,\dots$，故 $E_2:E_4:E_6=6:20:42=1:3\tfrac13:7$；近球形核的四极振动能级 $E_v=(N+\tfrac52)\hbar\omega$，第一激发态为 $2^+$，两声子态为 $0^+,2^+,4^+$。

## 4. 放射性衰变规律

不稳定核自发放出 $\alpha$、$\beta$、$\gamma$ 射线或发生裂变。单个核何时衰变不可预测，但大量同种核的衰变服从统计规律，且几乎不受温度、压强和化学环境的影响。

!!! abstract "定义 4.1（衰变常数、寿命与半衰期）"
    设 $t$ 时刻有 $N(t)$ 个放射性核，单位时间衰变数为 $-\mathrm dN/\mathrm dt=\lambda N$，$\lambda$ 为衰变常数，$\tau=1/\lambda$ 为平均寿命；半衰期 $T=\ln2/\lambda$。活度 $A=\lambda N$，单位 Bq（$1\ \mathrm{Bq}=1$ 次衰变每秒），又有 $1\ \mathrm{Ci}=3.7\times10^{10}\ \mathrm{Bq}$。

!!! abstract "定理 4.2（指数衰变律）"

    $$N(t)=N_0e^{-\lambda t},\qquad A(t)=A_0e^{-\lambda t}.$$

??? note "推导"
    **要证**：大量同种核的数目按 $N=N_0e^{-\lambda t}$ 衰减，活度也按同一指数规律衰减。

    **已知**：(1) 每个核在单位时间内衰变的概率为常数 $\lambda$；(2) $t$ 时刻核数为 $N(t)$；(3) 初始核数 $N(0)=N_0$。

    **第一步**（列方程）：在 $t\to t+\mathrm dt$ 内衰变数为 $\lambda N\mathrm dt$，故 $\mathrm dN=-\lambda N\mathrm dt$。

    **第二步**（分离变量积分）：$\dfrac{\mathrm dN}{N}=-\lambda\mathrm dt$，积分得 $\ln N=-\lambda t+C$，由初值得 $C=\ln N_0$。

    **结论**：$N(t)=N_0e^{-\lambda t}$；于是 $A=-\mathrm dN/\mathrm dt=\lambda N_0e^{-\lambda t}=A_0e^{-\lambda t}$，且 $N=N_0/2$ 给出 $T=\ln2/\lambda$。$\square$

!!! abstract "定理 4.3（两代级联衰变）"
    若 $A\to B\to C$，$t=0$ 时只有 $A$，则

    $$N_B(t)=\frac{\lambda_A}{\lambda_B-\lambda_A}N_{A0}\left(e^{-\lambda_At}-e^{-\lambda_Bt}\right),$$

    其活度在 $t_m=\dfrac{1}{\lambda_B-\lambda_A}\ln\dfrac{\lambda_B}{\lambda_A}$ 达极大。当 $\lambda_A\ll\lambda_B$ 且 $t>5T_B$ 时，$A_B\approx A_A$，达到长期平衡。

??? note "推导"
    **要证**：$N_B(t)$ 如上式，且其活度极大时刻为 $t_m$。

    **已知**：(1) $A$、$B$ 的衰变常数分别为 $\lambda_A$、$\lambda_B$；(2) $N_A=N_{A0}e^{-\lambda_At}$；(3) $N_B(0)=0$。

    **第一步**（生长方程）：$B$ 的产生率为 $\lambda_AN_A$、衰变率为 $\lambda_BN_B$，故 $\mathrm dN_B/\mathrm dt+\lambda_BN_B=\lambda_AN_{A0}e^{-\lambda_At}$。

    **第二步**（积分因子）：两边乘 $e^{\lambda_Bt}$，得 $\dfrac{\mathrm d}{\mathrm dt}(N_Be^{\lambda_Bt})=\lambda_AN_{A0}e^{(\lambda_B-\lambda_A)t}$，积分并用 $N_B(0)=0$ 定常数，即得上式。

    **第三步**（求极大）：由 $\mathrm dA_B/\mathrm dt=0$ 得 $\lambda_BN_B=\lambda_AN_A$，解出 $t_m$。

    **结论**：$N_B=\dfrac{\lambda_A}{\lambda_B-\lambda_A}N_{A0}(e^{-\lambda_At}-e^{-\lambda_Bt})$，极大时 $A_B=A_A$；$\lambda_A\ll\lambda_B$ 的长时间极限下 $A_B\approx A_A$。$\square$

长寿命母核与短寿命子核的平衡被用于医用核素发生器，例如 $^{99}\mathrm{Mo}$（$T=66\ \mathrm h$）衰变生成的 $^{99m}\mathrm{Tc}$（$T=6.02\ \mathrm h$）。用反应堆或加速器生产核素时，$A(t)=P(1-e^{-\lambda t})$ 经 $3\text{--}5$ 个半衰期趋于饱和。$^{14}\mathrm C$ 测年则利用 $T=5730\ \mathrm a$ 的指数衰减，由古生物遗骸中 $^{14}\mathrm C/{}^{12}\mathrm C$ 比值反推死亡年代。

## 5. α、β、γ 衰变与跃迁

三种主要衰变分别由强、弱、电磁相互作用驱动，其能量条件、选择定则和辐射机制各不相同。$\alpha$ 衰变改变 $Z$ 与 $A$，$\beta$ 衰变只改变 $Z$，$\gamma$ 跃迁只改变能态。

!!! abstract "定义 5.1（α 衰变条件）"
    $^{A}_{Z}\mathrm X\to{}^{A-4}_{Z-2}\mathrm Y+\alpha$，衰变能

    $$Q_\alpha=[M(A,Z)-M(A-4,Z-2)-M(^4\mathrm{He})]c^2>0,$$

    α 粒子动能 $T_\alpha\approx\frac{A-4}{A}Q_\alpha$，子核反冲动能 $T_Y\approx\frac{4}{A-4}T_\alpha$。

!!! abstract "定理 5.2（α 隧穿与 Geiger–Nuttall 关系）"
    α 粒子穿过库仑势垒的穿透概率 $P\propto e^{-G}$，其中

    $$G=\frac{2}{\hbar}\int_R^{R_C}\sqrt{2\mu(V(r)-Q_\alpha)}\,\mathrm dr,\qquad V(r)=\frac{2(Z-2)e^2}{4\pi\varepsilon_0r}.$$

    在 $R\ll R_C$ 下 $G\approx\dfrac{2\pi(Z-2)e^2}{4\pi\varepsilon_0\hbar}\sqrt{\dfrac{2\mu}{Q_\alpha}}$，故 $\ln T=\ln(\ln2/\lambda)\approx G+\text{const}$，即对同一元素 $\ln T=A Q_\alpha^{-1/2}+B$：衰变能越大，半衰期越短。

??? note "推导"
    **要证**：半经典近似下 $G$ 正比于 $(Z-2)\sqrt{\mu/Q_\alpha}$，从而 $\ln T\propto Q_\alpha^{-1/2}$。

    **已知**：(1) 势垒外为库仑势 $V(r)=2(Z-2)e^2/(4\pi\varepsilon_0r)$，转折点 $R_C=2(Z-2)e^2/(4\pi\varepsilon_0Q_\alpha)$；(2) WKB 穿透概率 $P\propto e^{-G}$，$G=\frac2\hbar\int_R^{R_C}\sqrt{2\mu(V-Q_\alpha)}\mathrm dr$；(3) 核内 α 粒子以速度 $v$ 往返，撞击频率为 $v/(2R)$，故 $\lambda\propto P$。

    **第一步**（无量纲化）：作代换 $r=R_C\cos^2\theta$，积分化为 $R_C[\arccos\sqrt{R/R_C}-\sqrt{(R/R_C)(1-R/R_C)}]$。

    **第二步**（取 $R\ll R_C$ 极限）：积分趋于 $(\pi/2)R_C$，于是 $G\approx\dfrac{\pi R_C}{\hbar}\sqrt{2\mu Q_\alpha}$。

    **第三步**（代入 $R_C$）：$G\approx\dfrac{2\pi(Z-2)e^2}{4\pi\varepsilon_0\hbar}\sqrt{\dfrac{2\mu}{Q_\alpha}}$；因 $T\propto1/\lambda\propto e^{G}$，取对数即得 $\ln T\propto(Z-2)Q_\alpha^{-1/2}$。

    **结论**：$Q_\alpha$ 增大时 $G$ 减小，半衰期对 $Q_\alpha$ 极敏感，这正是 Geiger–Nuttall 关系。$\square$

例如 $^{210}\mathrm{Po}$ 的 $Q_\alpha=5.41\ \mathrm{MeV}$，而库仑势垒高度约 $26\ \mathrm{MeV}$，经典力学不允许 α 粒子逸出，量子隧穿才使衰变成为可能。除 α 衰变外，缺中子核还可能发生质子放射性、$^{14}\mathrm C$ 放射性等罕见模式。

β 衰变由弱相互作用引起，有三种类型：$\beta^-$ 为 $n\to p+e^-+\bar\nu_e$，$\beta^+$ 为 $p\to n+e^++\nu_e$，电子俘获（EC）为 $e^-+p\to n+\nu_e$，并伴随特征 X 射线或 Auger 电子。中微子不带电、自旋为 $1/2$、质量极小；β 电子能谱从 0 到端点连续分布，因为衰变能在电子、中微子和反冲核之间分配。

!!! abstract "命题 5.3（β 衰变能量条件）"
    以原子质量 $M$ 表示，

    $$Q_{\beta^-}=(M_Z-M_{Z+1})c^2,\quad Q_{\beta^+}=(M_Z-M_{Z-1}-2m_e)c^2,\quad Q_{\mathrm{EC}}=(M_Z-M_{Z-1})c^2-E_{bi}.$$

    故 $Q_{\beta^+}>0$ 必然允许 EC，反之不一定；电子俘获后的内壳层空位产生特征 X 射线或 Auger 电子，$\beta^+$ 产生的正电子与电子湮灭放出两个 $511\ \mathrm{keV}$ 光子。

!!! abstract "命题 5.4（β 跃迁分类与选择定则）"
    按电子–中微子带走的轨道角动量 $L$ 分类，$\Delta P=(-1)^L$。$L=0$ 为允许跃迁，$\Delta I=0,\pm1$，$\Delta P=+1$；其中两轻子自旋反平行（$S=0$、$\Delta I=0$）为 Fermi 型，自旋平行（$S=1$、$\Delta I=0,\pm1$，$0\to0$ 除外）为 Gamow–Teller 型。$L\ge1$ 为禁戒跃迁。

激发态退激可发射 γ 光子，也可把能量直接交给核外电子（内转换）。γ 能量 $E_\gamma=E_i-E_f$，光子带走的角动量 $j$ 满足 $|I_i-I_f|\le j\le I_i+I_f$ 且 $j\ge1$；按 $j=1,2,3$ 分别称电/磁偶极、四极、八极辐射，记作 $E j$、$M j$。

!!! abstract "定理 5.5（γ 多极性与选择定则）"
    对 $E j$ 辐射，$\Delta P=(-1)^j$；对 $M j$ 辐射，$\Delta P=(-1)^{j+1}$。给定 $I_i,I_f$ 时，允许的最低多极决定跃迁概率：$\Delta P=+1$ 以 $M1$、$E2$ 为主，$\Delta P=-1$ 以 $E1$、$M2$ 为主；$0\to0$ 的单光子跃迁禁戒。

多极次每升高一级，跃迁概率约下降 $(kR)^2\sim10^{-3}$，同极次的磁跃迁约比电跃迁弱 $10^{-3}$，因此 $\lambda_M(j)\approx\lambda_E(j+1)$。内转换系数 $\alpha=N_e/N_\gamma=\sum_i\alpha_i$，内转换电子能量 $E_e=E_i-E_f-E_{bi}$。高极次、低能量、重核的 $\alpha$ 大：$^{137}\mathrm{Ba}$ 的 $661.7\ \mathrm{keV}$ 跃迁（$11/2^-\to3/2^+$，主要为 $M4$）的 $\alpha\approx0.11$，而 $^{60}\mathrm{Ni}$ 的 $1.17\ \mathrm{MeV}$ $E2$ 跃迁仅约 $1.7\times10^{-4}$。半衰期大于 $0.1\ \mathrm s$ 的激发态称为同质异能素，如 $^{60m}\mathrm{Co}$ 的半衰期为 $10.5\ \mathrm{min}$，而 $^{60}\mathrm{Co}$ 基态为 $5.27\ \mathrm a$。

穆斯堡尔效应：自由核发射 γ 时反冲能 $E_R=E_\gamma^2/(2Mc^2)$，发射光子比能级差少 $E_R$，吸收则需多 $E_R$；当 $2E_R$ 超过能级宽度 $\Gamma=\hbar/\tau$ 时就不能共振吸收。$^{57}\mathrm{Fe}$ 的 $14.4\ \mathrm{keV}$ 跃迁 $E_R\approx1.9\times10^{-3}\ \mathrm{eV}$，而 $\Gamma\approx4.7\times10^{-9}\ \mathrm{eV}$，恰好属于这种情况。把源与吸收体嵌入晶格，反冲由整块晶体承担，$M$ 极大使 $E_R\to0$，便可实现无反冲共振吸收。用速度 $v$ 调制多普勒能移 $\Delta E=E_\gamma v/c$，分辨率可达 $10^{-11}$ 量级。

## 6. 核反应、裂变与聚变

核反应由入射粒子轰击靶核引起，反应道受电荷、核子数、能量、动量、角动量和宇称守恒约束；强相互作用中还守恒同位旋。裂变与聚变通过改变结合能释放核能，但需要满足相应的能量和增殖条件。

!!! abstract "定义 6.1（反应能与 Q 值）"
    核反应 $a+A\to b+B+Q$ 的反应能

    $$Q=(T_b+T_B)-(T_a+T_A)=[(m_a+m_A)-(m_b+m_B)]c^2.$$

    用原子质量时 $Q_0=[(M_a+M_A)-(M_b+M_B)]c^2$；若余核处于激发态 $E^*$，则 $Q=Q_0-E^*$。$Q>0$ 为放能反应，$Q<0$ 为吸能反应。

核反应截面量级为 $\sigma\approx\pi R^2\approx\pi r_0^2A^{2/3}$，取 $r_0\approx1.4\ \mathrm{fm}$、$A\approx125$ 得约 $1.5\ \mathrm b$（$1\ \mathrm b=10^{-28}\ \mathrm{m^2}$）；实际截面随反应道与能量变化，可从 mb 到 $10^4\ \mathrm b$，并可能出现共振峰。入射粒子与靶核经过多次碰撞形成复合核后出射的是复合核反应；只与少数核子作用的为直接反应（如削裂与拾取）。重离子反应中，重离子带电量高、角动量大，可形成高激发复合核，是合成超重元素和远离 β 稳定线核素的主要手段。

!!! abstract "定理 6.2（吸能反应的阈能）"
    靶核静止时，吸能反应 $a+A\to b+B$ 的入射粒子实验室阈能为

    $$T_{\mathrm{th}}=|Q|\frac{m_a+m_A}{m_A}.$$

??? note "推导"
    **要证**：实验室系中入射粒子的最小动能为 $(1+m_a/m_A)|Q|$。

    **已知**：(1) 靶核 $A$ 静止；(2) 反应吸能，$Q<0$；(3) 非相对论能区，质心速度 $v_c=m_av_a/(m_a+m_A)$，质心系动能 $T^*=\frac{m_A}{m_a+m_A}T_a$。

    **第一步**（质心系能量条件）：质心系总动量为零，反应阈值时全部可用动能用于补足 $|Q|$，故 $T^*_{\mathrm{th}}=|Q|$。

    **第二步**（换回实验室系）：$T_{\mathrm{th}}=\dfrac{m_a+m_A}{m_A}T^*_{\mathrm{th}}=\dfrac{m_a+m_A}{m_A}|Q|$。

    **结论**：阈能大于 $|Q|$，多出的部分用于维持总动量守恒所必需的质心平动；$m_A\gg m_a$ 时 $T_{\mathrm{th}}\approx|Q|$。$\square$

重核裂变：$^{235}\mathrm U$ 吸收热中子后平均放出约 $2.4$ 个中子，单次释放约 $200\ \mathrm{MeV}$；$^{235}\mathrm U$、$^{239}\mathrm{Pu}$ 与 $^{233}\mathrm U$ 的热中子裂变截面分别约 $582\ \mathrm b$、$742\ \mathrm b$ 与 $533\ \mathrm b$。若每次裂变至少有一个次级中子再引起裂变（有效增殖因数 $k\ge1$），便形成自持链式反应；$k>1$ 为超临界。反应堆用慢化剂（水、重水、石墨）降低中子能量，用镉或硼控制棒吸收中子，并利用约占 $1\%$ 的缓发中子实现可控调节；天然铀中 $^{235}\mathrm U$ 仅占约 $0.72\%$，多数堆型需要浓缩。$^{238}\mathrm U$ 吸收中子后可经两次 β 衰变生成 $^{239}\mathrm{Pu}$，这一过程可用于增殖核燃料。

轻核聚变：$d+t\to\alpha+n$ 放出 $17.6\ \mathrm{MeV}$，$d+d$ 的两条支路分别放出 $3.27\ \mathrm{MeV}$ 与 $4.03\ \mathrm{MeV}$，整个反应循环总效果为 $6d\to2\alpha+2p+2n+43.2\ \mathrm{MeV}$，平均每个核子约释放 $3.6\ \mathrm{MeV}$，高于裂变的约 $0.8\ \mathrm{MeV}$。实现聚变需要高温等离子体：$d$–$t$ 反应的临界温度约 $10^8\ \mathrm K$（约 $8.6\ \mathrm{keV}$），$d$–$d$ 约 $2.4\times10^8\ \mathrm K$；劳森判据要求 $T\approx10\ \mathrm{keV}$ 时 $n\tau\gtrsim8\times10^{19}\ \mathrm{m^{-3}\,s}$。磁约束（托卡马克）与惯性约束（多束强激光压缩靶丸）是两条主要路线。太阳内部以质子–质子链为主：$4p\to\alpha+2e^++2\nu_e+26.7\ \mathrm{MeV}$，中心温度约 $1.5\times10^7\ \mathrm K$，温度更高时碳氮循环占比增大。氢弹以 $^{6}\mathrm{Li}D$ 为燃料，先用裂变弹提供高温高压与中子，$n+{}^{6}\mathrm{Li}\to t+\alpha+4.8\ \mathrm{MeV}$ 生成氚，随后 $d+t$ 聚变在瞬间释放巨大能量。

## 例题

!!! example "例 7.1（氦-4 的结合能与比结合能）"
    用原子质量计算 $^{4}\mathrm{He}$ 的结合能与比结合能。已知 $M(^{4}\mathrm{He})=4.002603\ \mathrm u$，$M(^{1}\mathrm H)=1.007825\ \mathrm u$，$m_n=1.008665\ \mathrm u$，$1\ \mathrm u=931.494\ \mathrm{MeV}/c^2$。

??? note "解答"
    由 $B=[ZM_{\mathrm H}+(A-Z)m_n-M]c^2$，代入 $Z=2$、$A=4$：

    $$B=(2\times1.007825+2\times1.008665-4.002603)\times931.494\ \mathrm{MeV}.$$

    括号内为 $0.030377\ \mathrm u$，故 $B\approx28.30\ \mathrm{MeV}$，比结合能 $\varepsilon=B/A\approx7.07\ \mathrm{MeV}$。$^4$He 的比结合能明显高于 $^2$H 的 $1.11\ \mathrm{MeV}$ 与 $^3$H 的 $2.83\ \mathrm{MeV}$，这解释了 α 粒子作为衰变产物的普遍性与稳定性。

!!! example "例 7.2（指数衰变与活度）"
    $^{131}\mathrm I$ 的半衰期为 $8.02\ \mathrm d$。某源的初始活度为 $100\ \mathrm{MBq}$，求经过 $24.06\ \mathrm d$ 后的活度与剩余核数之比。

??? note "解答"
    经过 $t/T=3$ 个半衰期，由 $A=A_0e^{-\lambda t}=A_02^{-t/T}$ 得 $A=100/2^3=12.5\ \mathrm{MBq}$，剩余核数同样为初始值的 $1/8=12.5\%$。这一结果只依赖半衰期与经过时间，与源中核素的总量无关；若已知活度，还可用 $N=A/\lambda$ 反推核数。

!!! example "例 7.3（核反应 Q 值与阈能）"
    已知 $M(^{14}\mathrm N)=14.003074\ \mathrm u$、$M(^{4}\mathrm{He})=4.002603\ \mathrm u$、$M(^{17}\mathrm O)=16.999132\ \mathrm u$、$M(^{1}\mathrm H)=1.007825\ \mathrm u$，求 $^{14}\mathrm N+\alpha\to{}^{17}\mathrm O+p$ 的 Q 值，并估算阈能。

??? note "解答"

    $$Q=(14.003074+4.002603-16.999132-1.007825)\times931.494\ \mathrm{MeV}\approx-1.19\ \mathrm{MeV}.$$

    反应为吸能反应。取 $m_A=14$、$m_a=4$，实验室阈能 $T_{\mathrm{th}}\approx1.19\times\dfrac{4+14}{14}\ \mathrm{MeV}\approx1.53\ \mathrm{MeV}$。这是忽略库仑势垒的纯运动学下限；实际用 α 粒子轰击时还需克服核间库仑排斥，截面在接近势垒时才显著增大。

## 习题

1. 用液滴模型半经验公式计算 $^{56}\mathrm{Fe}$ 的结合能与比结合能，并与实验值约 $8.79\ \mathrm{MeV}$ 比较。
2. $1.0\ \mathrm g$ 的 $^{226}\mathrm{Ra}$ 的半衰期为 $1600\ \mathrm a$，求其活度（以 Bq 和 Ci 表示）。
3. 已知 $^{210}\mathrm{Po}$ 的 $Q_\alpha=5.41\ \mathrm{MeV}$、$T=138\ \mathrm d$，$^{214}\mathrm{Po}$ 的 $Q_\alpha=7.84\ \mathrm{MeV}$，利用 Geiger–Nuttall 关系估算后者的半衰期数量级。

??? note "习题答案"
    1. 取 $A=56$、$Z=26$、$\delta=+1$：$B=15.8\times56-18.3\times56^{2/3}-0.72\times26^2\times56^{-1/3}-92.8\times(28-26)^2/56+11.2\times56^{-1/2}\approx484.6\ \mathrm{MeV}$，比结合能约 $8.65\ \mathrm{MeV}$，与实验值相差约 $1.6\%$，误差来自液滴模型的唯象性。
    2. $N=(1.0/226)\times6.022\times10^{23}=2.66\times10^{21}$，$\lambda=\ln2/(1600\times3.156\times10^7\ \mathrm s)=1.37\times10^{-11}\ \mathrm{s^{-1}}$，故 $A=\lambda N\approx3.66\times10^{10}\ \mathrm{Bq}\approx0.99\ \mathrm{Ci}$。
    3. 对同一元素 $\ln T\propto Q_\alpha^{-1/2}$，$Q_\alpha$ 从 $5.41$ 增至 $7.84\ \mathrm{MeV}$ 使 $(Z-2)Q_\alpha^{-1/2}$ 项的差值对应 $\Delta G\approx24$，故 $T_{214}\sim T_{210}e^{-24}\ \mathrm s\sim10^{-4}\ \mathrm s$ 量级，与 $1.64\times10^{-4}\ \mathrm s$ 相符。

## 相关页面

- [原子物理](../quantum/atomic-physics.md)：原子能级、精细结构与光谱，是核外电子层次的对照。
- [氢原子与角动量](../quantum/hydrogen.md)：中心力场与角动量量子化。
- [自旋与泡利矩阵](../quantum/spin.md)：核子自旋、磁矩与自旋–轨道耦合的基础。
- [交换对称性与多电子原子](../quantum/many-electron.md)：全同粒子与 Pauli 原理，对应核内的配对与统计性。
- [量子力学·微扰与散射](../qm/perturbation-scattering.md)：β 衰变速率与核反应截面的理论工具。
- [热力学定律](../thermal/thermodynamics-laws.md)：聚变等离子体与核反应堆热循环的背景。
- 本区：[粒子物理与标准模型](particle-physics.md)（夸克、弱作用与 $\beta$ 衰变）、[X 射线谱与 Moseley 定律](x-rays.md)（内壳层跃迁与核外电子）、[固体物理初步](solid-state.md)（核与凝聚态的尺度对照）

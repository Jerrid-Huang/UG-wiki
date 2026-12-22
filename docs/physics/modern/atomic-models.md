# 原子模型的发展

原子是什么？这个问题从哲学思辨变成实验科学，靠的是一连串可判定的实验：阴极射线的荷质比、α 粒子的大角散射、氢光谱的谱线规律与弗兰克–赫兹实验。本页沿这条证据链梳理原子模型的演化，重点推导卢瑟福散射公式与玻尔能级，并说明每个模型解释了什么、又在何处失效。

!!! tip "前置与后续"
    前置：[中心力场与开普勒问题](../mechanics/central-force.md)（库仑散射的轨道与角动量守恒）、[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)（光子能量 $h\nu$）、[量子论的起源：黑体辐射、光电效应与原子模型](../quantum/origins.md)（旧量子论与氢原子能级）。
    后续：[单电子原子与光谱](one-electron-atoms.md)（玻尔能级的定量展开、类氢标度与量子亏损）、[氢原子与角动量](../quantum/hydrogen.md)（薛定谔方程给出的氢原子解）、[原子物理](../quantum/atomic-physics.md)（多电子原子与选择定则）。

## 1. 道尔顿原子论与原子的一般性质

19 世纪初，化学反应中的定比定律与倍比定律要求物质由具有确定质量的单元组成。道尔顿把这些化学事实提炼为原子论，使原子从哲学假说变成可检验的科学假设；此后阿伏伽德罗定律、电解定律与周期表都为它提供了支持。

!!! abstract "定义 1.1（道尔顿原子论与原子量）"
    物质由少数几种原子组成；同种元素的原子质量和性质相同，不同元素不同；原子在化学变化中不可再分，化合物由原子按整数比结合。原子记作 $^{A}_{Z}\mathrm{X}$，$A=Z+N$ 为质量数、$Z$ 为质子数、$N$ 为中子数，$Z$ 相同而 $N$ 不同的是同位素；原子质量用 $1\,\mathrm u=1.660539\times10^{-27}\,\mathrm{kg}$（取 $^{12}\mathrm C$ 原子质量的 $1/12$）计量，其数值即原子量；$N_{\mathrm A}=6.02214076\times10^{23}\,\mathrm{mol^{-1}}$。

结合密度和原子量便能估算原子半径，这是不依赖内部结构的第一个定量结论。

!!! abstract "命题 1.2（原子半径的数量级）"
    若把固体看成原子球密堆积，则原子半径由密度 $\rho$ 和摩尔质量 $M_{\mathrm m}$ 决定：$R=(3M_{\mathrm m}/4\pi\rho N_{\mathrm A})^{1/3}$，量级为 $10^{-10}\,\mathrm m$（常见金属为 $0.1$–$0.2\,\mathrm{nm}$）。

??? note "推导"
    **要证**：原子半径满足 $R=(3M_{\mathrm m}/4\pi\rho N_{\mathrm A})^{1/3}$，量级为 $10^{-10}\,\mathrm m$。

    **已知**：(1) 每个原子平均占据体积 $V=M_{\mathrm m}/(\rho N_{\mathrm A})$；(2) 原子近似为半径 $R$ 的球，$V=\frac43\pi R^3$；(3) 铜的 $M_{\mathrm m}=0.0635\,\mathrm{kg\,mol^{-1}}$、$\rho=8.96\times10^3\,\mathrm{kg\,m^{-3}}$。

    **第一步**：对铜，$V=0.0635/(8.96\times10^3\times6.022\times10^{23})\,\mathrm{m^3}\approx1.18\times10^{-29}\,\mathrm{m^3}$。

    **第二步**：由 (2) 得 $R=(3V/4\pi)^{1/3}\approx1.4\times10^{-10}\,\mathrm m$。

    **第三步**：把 $V=M_{\mathrm m}/(\rho N_{\mathrm A})$ 代回，即得一般公式 $R=(3M_{\mathrm m}/4\pi\rho N_{\mathrm A})^{1/3}$，量级为 $10^{-10}\,\mathrm m$。

    **结论**：$R\propto M_{\mathrm m}^{1/3}$，量级为 $10^{-10}\,\mathrm m$，与常见金属的 $0.1$–$0.2\,\mathrm{nm}$ 相符。 $\square$

从氢到铀质量数相差约 $238$ 倍而半径只增长约 $6$ 倍，$A/Z$ 也从 $1$ 变到约 $2.5$；道尔顿原子论只把原子当作不可分的硬球，无法解释这些规律，也不涉及内部结构。

## 2. 电子的发现：阴极射线、荷质比与基元电荷

稀薄气体放电时从阴极发出的射线会受磁场偏转，且其性质与所充气体、阴极材料无关。1897 年汤姆孙用正交电磁场把这项研究定量化，证明阴极射线由比氢原子轻得多的带负电粒子组成，这种粒子后来被称为电子。

!!! abstract "命题 2.1（电子荷质比的偏转法测量）"
    电荷 $q$、质量 $m$ 的粒子以速率 $v$ 沿板轴入射；板长 $l$、板距 $d$、电压 $V$、极板中心到屏距离 $D$ 时，屏上偏转 $y=qVlD/(mdv^2)$；再加垂直磁场 $B$ 使射线回到屏心，$v=V/(dB)$，于是 $q/m=yV/(dlDB^2)$。

??? note "推导"
    **要证**：$y=qVlD/(mdv^2)$，$v=V/(dB)$，从而 $q/m=yV/(dlDB^2)$。

    **已知**：(1) 板间匀强电场 $E=V/d$，横向加速度 $a=qE/m$；(2) 电子以速率 $v$ 通过板区，时间 $l/v$，出板时横向位移 $\frac12a(l/v)^2$、横向速度 $a l/v$；(3) 屏到极板中心距离为 $D$，出板后漂移 $D-l/2$，偏转足够小使纵向速度近似不变；(4) 正交电磁场下电场力与磁场力平衡时 $qE=qvB$。

    **第一步**：出板后到屏的横向位移为 $(al/v)(D-l/2)/v=al(D-l/2)/v^2$。

    **第二步**：总偏转 $y=\frac12a(l/v)^2+al(D-l/2)/v^2=alD/v^2$，代入 $a=qV/(md)$ 得 $y=qVlD/(mdv^2)$。

    **第三步**：由 (4) 得 $v=V/(dB)$；代入第二步并整理得 $q/m=yV/(dlDB^2)$。

    **结论**：偏转法把宏观可测量 $y,l,D,d,V,B$ 与微观比荷 $q/m$ 直接联系起来。 $\square$

汤姆孙测得 $q/m\approx7.6\times10^{10}\,\mathrm{C\,kg^{-1}}$，比氢离子的 $q/m\approx9.6\times10^7\,\mathrm{C\,kg^{-1}}$ 约大三个数量级。他随后证明阴极射线粒子的电荷与氢离子相同，排除了“电荷极大”的可能；1911 年密立根用油滴实验发现单个油滴的电荷总是 $e$ 的整数倍：无电场时半径为 $r$ 的油滴以收尾速度 $v_g$ 匀速下降，两板间加电压 $V$ 后以 $v_e$ 匀速上升；由空气黏滞系数 $\eta$、油与空气密度 $\rho,\rho_0$、极板间距 $d$ 得 $r=\sqrt{9\eta v_g/[2(\rho-\rho_0)g]}$、$e_k=6\pi\eta rd(v_e+v_g)/V$（$e_k$ 为油滴电荷），从而 $e=1.602176634\times10^{-19}\,\mathrm C$。电子质量 $m_e=9.1093837\times10^{-31}\,\mathrm{kg}=0.51099895\,\mathrm{MeV}/c^2\approx m_{\mathrm H}/1837$。

电子的发现宣告原子可分；比荷大三个数量级、质量只有氢原子的 $1/1837$，说明原子内还有更轻的组分，但阴极射线只给出负电部分，正电部分如何分布仍待回答。

## 3. 汤姆孙原子模型及其困难

既然原子中有电子，就必须有带正电的部分与之平衡。汤姆孙在 1904 年提出正电荷均匀分布在整个原子内的模型，电子像葡萄干一样镶嵌其中。

!!! abstract "定义 3.1（汤姆孙原子模型）"
    原子是半径 $R\sim10^{-10}\,\mathrm m$ 的正电球，总电荷 $+Ze$ 均匀分布在整个球内，$Z$ 个电子镶嵌在球内平衡位置上。模型给出原子的电中性和 $10^{-10}\,\mathrm m$ 的尺度，并把原子质量主要归给正电部分；电子的振动被用来解释辐射。

电子偏离球心时受到指向球心的恢复力，正比于偏离距离，因此做简谐振动。

!!! abstract "命题 3.2（汤姆孙原子内的简谐振动）"
    均匀正电球内距中心 $r$ 处的电场为 $E=Zer/(4\pi\varepsilon_0R^3)$，质量 $m$ 的电子受力 $F=Ze^2r/(4\pi\varepsilon_0R^3)$（指向球心），故以 $\omega=\sqrt{Ze^2/(4\pi\varepsilon_0mR^3)}$ 做简谐振动；$Z=1$、$R=1.0\times10^{-10}\,\mathrm m$ 时 $\omega\approx1.6\times10^{16}\,\mathrm{s^{-1}}$，对应波长约 $120\,\mathrm{nm}$。

??? note "推导"
    **要证**：电子在均匀正电球内做角频率 $\omega=\sqrt{Ze^2/(4\pi\varepsilon_0mR^3)}$ 的简谐振动。

    **已知**：(1) 半径 $R$、总电荷 $+Ze$ 的均匀带电球，内部电场 $E=Zer/(4\pi\varepsilon_0R^3)$；(2) 电子电荷 $-e$、质量 $m$；(3) 正电部分近似固定。

    **第一步**：电子受力 $F=-eE=-Ze^2r/(4\pi\varepsilon_0R^3)$，与位移 $r$ 成正比且方向相反。

    **第二步**：与 $F=-m\omega^2r$ 比较得 $\omega=\sqrt{Ze^2/(4\pi\varepsilon_0mR^3)}$。

    **第三步**：代入 $Z=1$、$R=1.0\times10^{-10}\,\mathrm m$ 得 $\omega\approx1.6\times10^{16}\,\mathrm{s^{-1}}$，$\lambda=2\pi c/\omega\approx1.2\times10^{-7}\,\mathrm m=120\,\mathrm{nm}$。

    **结论**：振动频率只由 $Z,R,m$ 决定，与振幅无关。 $\square$

这一机制只能给出由 $Z,R$ 决定的少数频率，无法产生大量分立谱线及其规律（例如巴耳末公式），也不能解释连续谱与线状谱并存。散射上的失败更直接：α 粒子（电荷 $2e$、质量 $m_\alpha$、速率 $v_\alpha$、动能 $E_\alpha=\frac12m_\alpha v_\alpha^2$）穿过半径 $R$ 的均匀正电球时，受最大力 $F_{\max}=2Ze^2/(4\pi\varepsilon_0R^2)$，穿过球的时间约 $2R/v_\alpha$；取最大力与最长作用时间估算，最大偏转角 $\theta_{\max}\simeq 4Ze^2/(4\pi\varepsilon_0Rm_\alpha v_\alpha^2)=2Ze^2/(4\pi\varepsilon_0RE_\alpha)\simeq2.9\times10^{-5}Z/E_\alpha$ rad（$E_\alpha$ 以 MeV 计）。对 $Z=79$、$E_\alpha=5\,\mathrm{MeV}$ 得 $\theta_{\max}\approx4.6\times10^{-4}\,\mathrm{rad}=0.026^\circ$；金箔约 $10^4$ 层原子，多次散射的均方根角仅 $\sqrt{10^4}\,\theta_{\max}\approx2.6^\circ$，高斯尾给出偏转大于 $90^\circ$ 的概率小于 $10^{-260}$，而 1909 年盖革与马斯登观察到约 $1/8000$ 的 α 粒子偏转大于 $90^\circ$，二者相差约 $10^{256}$ 倍。

## 4. α 粒子散射与卢瑟福核式模型

上节的估算与盖革–马斯登观测相差 $10^{256}$ 倍，唯一出路是缩小正电区域的尺度。卢瑟福提出核式模型：正电荷和几乎全部质量集中在 $10^{-15}$–$10^{-14}\,\mathrm m$ 的核内，电子在 $10^{-10}\,\mathrm m$ 的核外空间运动。

!!! abstract "定义 4.1（瞄准距离、截面与微分散射截面）"
    入射粒子速度方向与靶核的垂直距离称为瞄准距离 $b$。通过 $b\sim b+\mathrm db$ 圆环的粒子必散射到 $\theta\sim\theta+\mathrm d\theta$，圆环面积 $\mathrm d\sigma=2\pi b|\mathrm db|$ 是一个靶核提供的有效面积。微分散射截面定义为
    $\dfrac{\mathrm d\sigma}{\mathrm d\Omega}=\dfrac{\mathrm dn}{n_0N_{\mathrm t}t\,\mathrm d\Omega}$，其中 $n_0$ 为入射粒子数、$N_{\mathrm t}$ 为单位体积靶核数、$t$ 为靶厚、$\mathrm dn$ 为 $\mathrm d\Omega$ 内计数；积分截面 $\sigma=\int(\mathrm d\sigma/\mathrm d\Omega)\mathrm d\Omega$。常用单位 $1\,\mathrm b=10^{-24}\,\mathrm{cm^2}=10^{-28}\,\mathrm{m^2}$。

截面把宏观计数率与单个粒子的微观机理分开：$N_{\mathrm t}t$ 只描述靶的厚薄，$\mathrm d\sigma/\mathrm d\Omega$ 只由入射粒子、靶核及相互作用决定。

!!! abstract "定理 4.2（卢瑟福散射公式）"
    电荷 $ze$、动能 $E_0$ 的入射粒子被电荷 $Ze$ 的点核库仑散射，在核固定（靶核质量远大于入射粒子）近似下

    $$\frac{\mathrm d\sigma}{\mathrm d\Omega}=\left(\frac{1}{4\pi\varepsilon_0}\right)^2\left(\frac{zZe^2}{4E_0}\right)^2\frac{1}{\sin^4(\theta/2)}=\frac{a^2}{16\sin^4(\theta/2)},\qquad a=\frac{zZe^2}{4\pi\varepsilon_0E_0},$$

    且瞄准距离与散射角满足 $b=\dfrac a2\cot\dfrac\theta2$。

??? note "推导"
    **要证**：$b=\frac a2\cot\frac\theta2$，且 $\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{a^2}{16\sin^4(\theta/2)}$。

    **已知**：(1) 靶核质量远大于入射粒子质量 $m$，核近似静止，散射弹性，无穷远速率为 $v_0$；(2) 库仑斥力是有心力，角动量 $L=mv_0b$ 守恒；(3) 动能 $E_0=\frac12mv_0^2$，记 $k=\frac{zZe^2}{4\pi\varepsilon_0}$、$a=k/E_0$。

    **第一步**：垂直入射方向的动量变化等于库仑力的冲量。取极角 $\varphi$ 使入射时 $\varphi=0$、出射时 $\varphi=\pi-\theta$，则 $v_0\sin\theta=\frac{k}{m}\int\frac{\sin\varphi}{r^2}\,\mathrm dt$。

    **第二步**：由 $L=mr^2\dot\varphi=mv_0b$ 得 $\mathrm dt/r^2=\mathrm d\varphi/(v_0b)$，故

    $$v_0\sin\theta=\frac{k}{mv_0b}\int_0^{\pi-\theta}\sin\varphi\,\mathrm d\varphi=\frac{k}{mv_0b}(1+\cos\theta).$$

    **第三步**：用 $1+\cos\theta=2\cos^2(\theta/2)$、$\sin\theta=2\sin(\theta/2)\cos(\theta/2)$ 及 $mv_0^2=2E_0$，得 $\tan\frac\theta2=\frac{k}{mv_0^2b}=\frac{a}{2b}$，即 $b=\frac a2\cot\frac\theta2$。

    **第四步**：对 $b$ 求导得 $|\mathrm db/\mathrm d\theta|=\frac a4\csc^2(\theta/2)$，代入 $\mathrm d\sigma=2\pi b|\mathrm db|$：

    $$\mathrm d\sigma=\frac{\pi a^2}{4}\frac{\cos(\theta/2)}{\sin^3(\theta/2)}\,\mathrm d\theta.$$

    **第五步**：由 $\mathrm d\Omega=2\pi\sin\theta\,\mathrm d\theta=4\pi\sin(\theta/2)\cos(\theta/2)\,\mathrm d\theta$，相除即

    $$\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{a^2}{16\sin^4(\theta/2)}=\left(\frac{1}{4\pi\varepsilon_0}\right)^2\left(\frac{zZe^2}{4E_0}\right)^2\frac{1}{\sin^4(\theta/2)}.$$

    **结论**：$\mathrm d\sigma/\mathrm d\Omega$ 只依赖 $z,Z,E_0$ 与 $\theta$，与靶厚无关；这正是实验可直接检验的形式。 $\square$

!!! abstract "命题 4.3（卢瑟福公式的适用范围与核半径上限）"
    卢瑟福公式要求点核库仑势、非相对论、核固定（有限质量时用约化质量 $\mu=mM/(m+M)$ 并在质心系计算，$m$、$M$ 为入射粒子与靶核质量）、薄靶单散射，且小角处由电子屏蔽截断。对心碰撞的最短距离 $r_{\min}=a=zZe^2/(4\pi\varepsilon_0E_0)$ 是核半径的上限：$5.3\,\mathrm{MeV}$ 的 α 粒子打铜给出 $r_{\min}<1.58\times10^{-14}\,\mathrm m$，提高能量可把金核上限压到约 $9\,\mathrm{fm}$。

??? note "推导"
    **要证**：对心碰撞的最近距离 $r_{\min}=a$，它在点核库仑公式成立的前提下给出核半径上限。

    **已知**：(1) 定理 4.2 的点核库仑势 $V(r)=k/r$，$k=zZe^2/(4\pi\varepsilon_0)$，$a=k/E_0$；(2) 对心碰撞 $b=0$，角动量为零，最近距离处径向速度为零；(3) 总能量守恒，入射动能为 $E_0$。

    **第一步**：在 $r=r_{\min}$ 处动能全部转化为势能，$E_0=k/r_{\min}$。

    **第二步**：故 $r_{\min}=k/E_0=a$；若该能量下仍观察到卢瑟福公式成立，则核半径必须小于 $r_{\min}$。

    **第三步**：取 $z=2$、$Z=29$、$E_0=5.3\,\mathrm{MeV}$，用 $e^2/(4\pi\varepsilon_0)=1.44\,\mathrm{MeV\,fm}$ 得 $k=2\times29\times1.44=83.5\,\mathrm{MeV\,fm}$，于是 $r_{\min}=83.5/5.3\,\mathrm{fm}=15.8\,\mathrm{fm}=1.58\times10^{-14}\,\mathrm m$。

    **结论**：$r_{\min}\propto1/E_0$，能量越高上限越紧；小角发散则对应 $b\to\infty$ 时靶原子的电子屏蔽。 $\square$

卢瑟福据此提出核式模型：正电荷和几乎全部质量集中在 $10^{-14}\,\mathrm m$ 量级的核内，电子在 $10^{-10}\,\mathrm m$ 的核外空间运动。这解释了散射的大角尾巴、电中性和原子尺度，却立刻带来经典物理的灾难。

!!! abstract "命题 4.4（卢瑟福模型的经典困难）"
    核式模型中电子绕核运动有向心加速度，按经典电动力学必须持续辐射电磁波、损失能量并螺旋落入核内。取氢原子基态半径 $5.3\times10^{-11}\,\mathrm m$、电子速率 $2.2\times10^6\,\mathrm{m\,s^{-1}}$，向心加速度约 $9.1\times10^{22}\,\mathrm{m\,s^{-2}}$，辐射功率约 $5\times10^{-8}\,\mathrm W$，原子在约 $4\times10^{-11}\,\mathrm s$ 内塌缩；加速度连续变化使辐射谱为连续谱，与原子的稳定存在及分立线状光谱矛盾。

??? note "推导"
    **要证**：经典辐射使氢原子在约 $10^{-10}\,\mathrm s$ 内塌缩，且辐射为连续谱。

    **已知**：(1) 氢原子基态半径约 $5.3\times10^{-11}\,\mathrm m$、电子速率约 $2.2\times10^6\,\mathrm{m\,s^{-1}}$，总能量 $E=-13.6\,\mathrm{eV}$；(2) 经典电动力学拉莫尔公式 $P=e^2a^2/(6\pi\varepsilon_0c^3)$，$a=v^2/r$。

    **第一步**：$a=(2.19\times10^6)^2/(5.29\times10^{-11})\approx9.1\times10^{22}\,\mathrm{m\,s^{-2}}$。

    **第二步**：$P\approx\dfrac{(1.6\times10^{-19})^2(9.1\times10^{22})^2}{6\pi(8.85\times10^{-12})(3.0\times10^8)^3}\,\mathrm W\approx5\times10^{-8}\,\mathrm W$。

    **第三步**：$t\approx|E|/P\approx(13.6\times1.6\times10^{-19})/(5\times10^{-8})\,\mathrm s\approx4\times10^{-11}\,\mathrm s$。

    **结论**：$t$ 远小于宏观时间，原子不能稳定存在；轨道连续收缩使辐射频率连续变化，无法给出线状光谱。 $\square$

## 5. 玻尔原子模型与氢光谱

本页保留与原子模型演化直接相关的玻尔模型推导；同一体系的完整定量处理（约化质量、类氢标度、能级图与碱金属量子亏损）见[单电子原子与光谱](one-electron-atoms.md)。

解决问题的线索来自光谱。氢原子在可见光区有一组分立谱线，其波数可用两个正整数（$n>m$）与氢的里德伯常数 $R_{\mathrm H}=1.0967758\times10^7\,\mathrm{m^{-1}}$ 写成里德伯公式

$$\tilde\nu=\frac1\lambda=R_{\mathrm H}\left(\frac1{m^2}-\frac1{n^2}\right),\qquad n=m+1,m+2,\dots$$

$m=1,2,3$ 分别给出赖曼系（紫外）、巴耳末系（可见）和帕邢系（红外）。玻尔把核式模型、光量子与这些光谱项结合起来，提出三条假设。

!!! abstract "定义 5.1（玻尔假设）"
    (1) 定态假设：电子只能在一组分立的圆轨道上运动，每个轨道对应稳定能量 $E_n$，处于定态时不辐射；(2) 频率条件：电子在定态 $n,m$ 间跃迁时辐射或吸收光子，$h\nu=E_n-E_m$；(3) 角动量量子化：$m_evr=n\hbar$，$n=1,2,3,\dots$。

!!! abstract "定理 5.2（氢原子能级与轨道半径）"
    对核电荷 $Z$ 的类氢两体系统（核固定），

    $$E_n=-\frac{m_eZ^2e^4}{2(4\pi\varepsilon_0)^2\hbar^2n^2}=-\frac{Z^2}{n^2}Ry,\qquad r_n=\frac{4\pi\varepsilon_0\hbar^2}{m_eZe^2}n^2=\frac{n^2}{Z}a_0,$$

    其中 $Ry=\frac{m_ec^2\alpha^2}{2}\approx13.6\,\mathrm{eV}$，$a_0\approx0.0529\,\mathrm{nm}$，$v_n=\frac{Z\alpha c}{n}$，$\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac1{137}$。

??? note "推导"
    **要证**：$E_n=-Z^2Ry/n^2$、$r_n=n^2a_0/Z$、$v_n=Z\alpha c/n$。

    **已知**：(1) 核电荷 $+Ze$ 固定，电子在半径 $r$ 的圆轨道上，库仑力提供向心力；(2) 角动量量子化 $m_evr=n\hbar$；(3) 势能 $V=-Ze^2/(4\pi\varepsilon_0r)$，总能量 $E=\frac12m_ev^2+V$。

    **第一步**：由 $\frac{m_ev^2}{r}=\frac{Ze^2}{4\pi\varepsilon_0r^2}$ 得 $m_ev^2=\frac{Ze^2}{4\pi\varepsilon_0r}$。

    **第二步**：将 $v=n\hbar/(m_er)$ 代入上式：

    $$\frac{n^2\hbar^2}{m_er^2}=\frac{Ze^2}{4\pi\varepsilon_0r}\quad\Longrightarrow\quad r_n=\frac{4\pi\varepsilon_0\hbar^2}{m_eZe^2}n^2=\frac{n^2}{Z}a_0.$$

    **第三步**：速度 $v_n=\frac{n\hbar}{m_er_n}=\frac{Z\alpha c}{n}$，其中 $\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac1{137}$。

    **第四步**：能量

    $$E_n=\frac12m_ev_n^2-\frac{Ze^2}{4\pi\varepsilon_0r_n}=-\frac{Ze^2}{8\pi\varepsilon_0r_n}=-\frac{m_eZ^2e^4}{2(4\pi\varepsilon_0)^2\hbar^2n^2}=-\frac{Z^2}{n^2}Ry.$$

    **结论**：代入 $n=1,Z=1$ 得 $r_1=a_0\approx0.0529\,\mathrm{nm}$、$E_1=-13.6\,\mathrm{eV}$、$v_1=\alpha c\approx2.19\times10^6\,\mathrm{m\,s^{-1}}$；能级以 $1/n^2$ 收敛于 $0$。 $\square$

由频率条件与能级公式，里德伯常数不再是经验拟合：$R_\infty=\frac{m_ec\alpha^2}{2h}=\frac{m_ee^4}{(4\pi\varepsilon_0)^2\,4\pi\hbar^3c}=1.0973732\times10^7\,\mathrm{m^{-1}}$。核固定（$M\to\infty$）时氢的常数即 $R_\infty$；考虑核的有限质量，用约化质量 $\mu=m_eM/(m_e+M)$（$M$ 为核质量）代替 $m_e$，得 $R_A=R_\infty/(1+m_e/M)$，氢的 $R_{\mathrm H}=1.0967758\times10^7\,\mathrm{m^{-1}}$，与谱线测量吻合；氘与氢的 $R$ 差导致的同位素位移正是发现氘的依据。

能级按 $-Ry/n^2$ 从下往上升高，相邻间隔 $\Delta E_{n+1,n}=Ry\left(\frac1{n^2}-\frac1{(n+1)^2}\right)\approx\frac{2Ry}{n^3}$，越往上越密，在 $E_\infty=0$ 处汇入连续谱；轨道半径 $r_n=n^2a_0$，相邻间距 $(2n+1)a_0$。线系对应不同末态 $m$；室温下原子多在基态，故氢的吸收光谱只有赖曼系，发射光谱因级联而出现多个线系。

前几个能级与轨道的位置如下表：

| $n$ | 1 | 2 | 3 | 4 | $\infty$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $E_n/\mathrm{eV}$ | $-13.6$ | $-3.40$ | $-1.51$ | $-0.85$ | $0$ |
| $r_n/a_0$ | 1 | 4 | 9 | 16 | — |

玻尔模型自洽地解决了两个核心困难：定态假设禁止连续辐射，使原子不会塌缩；频率条件把分立谱线归约为能级差，自动给出巴耳末公式及其极限。$Z^2$ 标度解释了类氢离子的光谱，约化质量解释了同位素位移。但模型无法处理多电子体系，也给不出谱线强度、选择定则与碱金属光谱的量子亏损和双线结构；这些边界是下一节的主题。

## 6. 弗兰克–赫兹实验、玻尔模型的局限与向量子力学的过渡

玻尔理论给出分立能级，但有没有不依赖光谱的独立检验？1914 年弗兰克与赫兹用电子碰撞汞蒸气：热阴极发射的电子经电压 $U$ 加速，阳极相对栅极加 $0.5\,\mathrm V$ 的反偏压，测阳极电流随 $U$ 的变化。

!!! abstract "命题 6.1（弗兰克–赫兹实验与汞的第一激发能）"
    电流随加速电压呈周期为 $4.9\,\mathrm V$ 的振荡：$U<4.9\,\mathrm V$ 时电子只发生弹性碰撞，能到达阳极；$U=4.9\,\mathrm V$ 时电子与汞原子发生非弹性碰撞，把 $4.9\,\mathrm{eV}$ 交给汞原子使其从基态跃迁到第一激发态，剩余动能不足以克服 $0.5\,\mathrm V$ 反偏压，电流骤降；继续升高电压，电子可再次加速并再次碰撞，在 $9.8\,\mathrm V$、$14.7\,\mathrm V$ 等处出现后续峰谷。结论：汞原子存在间隔 $4.9\,\mathrm{eV}$ 的分立能级，能级量子化不依赖于光谱。

??? note "推导"
    **要证**：弗兰克–赫兹曲线的峰谷间距给出汞原子第一激发能 $\Delta E=4.9\,\mathrm{eV}$，从而证明能级量子化。

    **已知**：(1) 电子经电压 $U$ 加速获得动能 $eU$；(2) 与汞原子碰撞时，弹性碰撞几乎不损失动能，非弹性碰撞至少把 $\Delta E$ 交给原子；(3) 阳极反偏压 $0.5\,\mathrm V$ 使动能低于 $0.5\,\mathrm{eV}$ 的电子不能到达阳极。

    **第一步**：当 $eU<\Delta E$ 时电子只能弹性碰撞，到达阳极的电流随 $U$ 上升。

    **第二步**：当 $eU=\Delta E$ 时电子在非弹性碰撞中损失 $\Delta E$，剩余动能接近零，不足以克服反偏压，电流骤降。

    **第三步**：当 $eU\approx2\Delta E$ 时电子可激发两个原子后耗尽动能，故在 $9.8\,\mathrm V$ 处出现下一个峰谷；峰谷间隔 $\Delta U=4.9\,\mathrm V$ 即 $\Delta E/e=4.9\,\mathrm{eV}$。

    **结论**：峰谷间距直接给出分立能级间距，实验证明的是能级量子化，而不是圆轨道图像。 $\square$

实验分辨率受热阴极电子能量分散（约 $0.5\,\mathrm{eV}$）限制，最初只能分辨第一激发能；改进装置把加速区与碰撞区分开后也能测量更高激发能。现代电子能量损失谱把分辨率提高到几十毫电子伏，成为研究原子激发态的常用手段。

玻尔模型的限度同样清楚：

- 只适用于单电子两体体系，无法处理氦原子等多电子系统，也不能推导周期表；把类氢公式直接代入中性氦（$Z=2$）得电离能 $54.4\,\mathrm{eV}$，实测第一电离能仅 $24.6\,\mathrm{eV}$，差 $2.2$ 倍，电子屏蔽使有效核电荷降至约 $1.34$。
- 只给能级位置，不能给谱线强度、选择定则与跃迁速率；电子自旋与精细结构也在模型之外。
- 定态与角动量量子化是人为附加的假设，与经典力学和电动力学不自洽；固定圆轨道违反不确定关系，基态角动量 $n\hbar$ 也与后来量子力学给出的 $l=0$ 基态不符。

向量子力学过渡的第一步，是德布罗意把电子也赋予波动性。若电子在圆轨道上形成稳定驻波，角动量量子化便不再是凭空假设。

!!! abstract "命题 6.2（驻波条件与角动量量子化）"
    若电子沿半径 $r$ 的圆轨道运动，其德布罗意波长 $\lambda=h/(m_ev)$，稳定驻波要求 $2\pi r=n\lambda$；代入即得 $m_evr=n\hbar$，与玻尔角动量量子化一致。

??? note "推导"
    **要证**：驻波条件 $2\pi r=n\lambda$ 等价于 $m_evr=n\hbar$。

    **已知**：(1) 德布罗意关系 $\lambda=h/(m_ev)$；(2) 稳定驻波要求周长含整数个波长 $2\pi r=n\lambda$；(3) $\hbar=h/2\pi$。

    **第一步**：把 (1) 代入 (2) 得 $2\pi r=nh/(m_ev)$。

    **第二步**：两边乘 $m_ev/(2\pi)$，得 $m_evr=nh/(2\pi)$。

    **第三步**：由 (3) 即得 $m_evr=n\hbar$，这正是定义 5.1 中的角动量量子化条件。

    **结论**：驻波条件自动给出玻尔量子化条件。 $\square$

驻波条件仍是半经典论证：轨道概念在量子力学中不再严格存在，电子的状态由波函数描述。薛定谔方程给出氢原子能级 $E_n=-13.6\,\mathrm{eV}/n^2$ 与玻尔一致，却自然给出三个量子数 $n,l,m_l$（$l$ 为轨道角量子数、$m_l$ 为磁量子数）、角动量取值 $\sqrt{l(l+1)}\hbar$（基态 $l=0$）以及跃迁选择定则；大 $n$ 时辐射频率趋于经典轨道频率（对应原理），说明玻尔模型是量子力学在大量子数下的极限。自旋与多电子结构则要等到相对论量子力学和泡利原理才被完整纳入。

## 例题

!!! example "例 7.1（卢瑟福散射与计数）"
    动能为 $4.78\,\mathrm{MeV}$ 的 α 粒子垂直入射到厚 $1\,\mu\mathrm m$ 的金箔（$Z=79$，$A=197$，$\rho=1.93\times10^4\,\mathrm{kg\,m^{-3}}$）。求 $\theta=60^\circ$ 的微分散射截面，以及散射角大于 $90^\circ$ 的粒子占入射粒子的比例。

??? note "解答"
    取 $z=2$，$k=zZe^2/(4\pi\varepsilon_0)=2\times79\times1.44\,\mathrm{MeV\,fm}=227.5\,\mathrm{MeV\,fm}$，于是 $a=k/E_0=47.6\,\mathrm{fm}$。

    (1) $\mathrm d\sigma/\mathrm d\Omega=a^2/(16\sin^4 30^\circ)=a^2=2.27\times10^3\,\mathrm{fm^2}=22.7\,\mathrm b$。

    (2) 取 $M_{\mathrm m}=0.197\,\mathrm{kg\,mol^{-1}}$，$N_{\mathrm t}=\rho N_{\mathrm A}/M_{\mathrm m}=5.90\times10^{28}\,\mathrm{m^{-3}}$，$N_{\mathrm t}t=5.90\times10^{22}\,\mathrm{m^{-2}}$；积分得 $\sigma(>90^\circ)=\pi a^2/4=1.78\times10^{-27}\,\mathrm{m^2}$，故比例 $P=N_{\mathrm t}t\,\sigma\approx1.05\times10^{-4}$，与实验的 $1/8000$ 同数量级。

!!! example "例 7.2（氢的巴耳末线与能级）"
    求氢原子 $n=3\to2$ 跃迁的波长、$n=2$ 轨道的半径与电子速率，以及从 $n=2$ 电离所需的能量。

??? note "解答"
    $E_3-E_2=13.6\left(\frac14-\frac19\right)=1.89\,\mathrm{eV}$，$\lambda=hc/\Delta E=1240/1.89=656\,\mathrm{nm}$。

    $r_2=4a_0=0.212\,\mathrm{nm}$，$v_2=\alpha c/2\approx1.10\times10^6\,\mathrm{m\,s^{-1}}$；$E_2=-3.40\,\mathrm{eV}$，故从 $n=2$ 电离需 $3.40\,\mathrm{eV}$。

## 习题

1. 估算铁的原子半径，已知摩尔质量 $M_{\mathrm m}=55.85\,\mathrm{g\,mol^{-1}}$、$\rho=7.87\times10^3\,\mathrm{kg\,m^{-3}}$。
2. 判断并说明：为什么卢瑟福散射公式在 $\theta\to0$ 处发散，而实验截面并不发散？有限核质量与薄靶条件各修正什么？
3. 对 $\mathrm{He}^+$（$Z=2$），求电离能、$n=2$ 轨道半径与 $n=3\to2$ 跃迁的波长。

??? note "习题答案"
    **1.** 每个原子平均占据 $V=M_{\mathrm m}/(\rho N_{\mathrm A})=1.18\times10^{-29}\,\mathrm{m^3}$（$M_{\mathrm m}=0.05585\,\mathrm{kg\,mol^{-1}}$）。球模型 $R=(3V/4\pi)^{1/3}=1.41\times10^{-10}\,\mathrm m$；简单立方模型 $R=\frac12V^{1/3}=1.14\times10^{-10}\,\mathrm m$，两者都在 $0.1\,\mathrm{nm}$ 量级。

    **2.** $\theta\to0$ 对应 $b\to\infty$，α 粒子在原子外通过，核被电子屏蔽，原子呈电中性，库仑公式失效；小角截断即由此产生。有限核质量不很小时需把 $E,\theta,\mathrm d\sigma/\mathrm d\Omega$ 换成质心系的值并用约化质量，再变换回实验室系；$m\ll M$ 时修正可忽略。单次散射要求薄靶，否则需计入多次散射。

    **3.** 电离能 $13.6\times Z^2=54.4\,\mathrm{eV}$；$r_2=4a_0/2=0.106\,\mathrm{nm}$；$\Delta E=54.4(1/4-1/9)=7.56\,\mathrm{eV}$，$\lambda=1240/7.56=164\,\mathrm{nm}$。

## 相关页面

- [波粒二象性与不确定关系](../quantum/wave-particle.md)：德布罗意驻波条件与定态轨道概念的失效。
- [薛定谔方程与一维定态问题](../quantum/schrodinger.md)：波动力学对能级与驻波的定量处理。
- [形式体系与态矢量](../qm/formalism.md)：量子力学形式体系。
- 本区：[电子自旋与原子能级的精细结构](fine-structure.md)（自旋–轨道耦合与精细结构）、[X 射线谱与 Moseley 定律](x-rays.md)（内壳层能级与特征谱）。

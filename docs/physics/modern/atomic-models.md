# 原子模型的发展

原子是什么？这个问题从哲学思辨变成实验科学，靠的是一连串可判定的实验：阴极射线的荷质比、α 粒子的大角散射、氢光谱的谱线规律与弗兰克–赫兹实验。本页沿这条证据链梳理原子模型的演化，重点推导卢瑟福散射公式与玻尔能级，并说明每个模型解释了什么、又在何处失效。

!!! tip "前置与后续"
    前置：[经典力学的中心力问题](../mechanics/central-force.md)、[光的本性](../quantum/light.md)、[旧量子论与氢原子](../quantum/origins.md)。
    后续：[氢原子与角动量](../quantum/hydrogen.md)、[波粒二象性](../quantum/wave-particle.md)、[薛定谔方程](../quantum/schrodinger.md)、[原子物理](../quantum/atomic-physics.md)。

## 1. 道尔顿原子论与原子的一般性质

19 世纪初，化学反应中的定比定律与倍比定律要求物质由具有确定质量的单元组成。道尔顿把这些化学事实提炼为原子论，使原子从哲学假说变成可检验的科学假设；此后阿伏伽德罗定律、电解定律与周期表都为它提供了支持。

!!! abstract "定义 1.1（道尔顿原子论与原子量）"
    物质由少数几种原子组成；同种元素的原子质量和性质相同，不同元素不同；原子在化学变化中不可再分，化合物由原子按整数比结合。原子记作 $^{A}_{Z}\mathrm{X}$，$A=Z+N$，$Z$ 相同而 $N$ 不同的是同位素；以 $^{12}\mathrm{C}$ 原子质量的 $1/12$ 为 $1\,\mathrm u=1.660539\times10^{-27}\,\mathrm{kg}$，原子量 $A$ 满足 $m=A\,\mathrm u=A/N_{\mathrm A}\,\mathrm g$，$N_{\mathrm A}=6.02214076\times10^{23}\,\mathrm{mol^{-1}}$。

结合密度和原子量便能估算原子半径，这是不依赖内部结构的第一个定量结论。

!!! abstract "命题 1.2（原子半径的数量级）"
    若把固体看成原子球密堆积，则原子半径由密度 $\rho$ 和原子量 $A$ 决定：$R=(3A/4\pi\rho N_{\mathrm A})^{1/3}$，量级为 $10^{-10}\,\mathrm m$（常见金属为 $0.1$–$0.2\,\mathrm{nm}$）。

例如铜（$A=0.0635\,\mathrm{kg\,mol^{-1}}$、$\rho=8.96\times10^3\,\mathrm{kg\,m^{-3}}$）给出 $V=A/(\rho N_{\mathrm A})\approx1.18\times10^{-29}\,\mathrm{m^3}$、$R\approx1.4\times10^{-10}\,\mathrm m$；若按简单立方取 $R=\frac12V^{1/3}$，结果仍在同一数量级。$N_{\mathrm A}$ 因此成为连接宏观与微观的桥梁：$A=N_{\mathrm A}m$、$F=N_{\mathrm A}e$、$R=N_{\mathrm A}k$。但原子为何有相近的大小、$A$ 与 $Z$ 为何不成正比，原子论本身回答不了。

## 2. 电子的发现：阴极射线、荷质比与基元电荷

稀薄气体放电时从阴极发出的射线会受磁场偏转，且其性质与所充气体、阴极材料无关。1897 年汤姆孙用正交电磁场把这项研究定量化，证明阴极射线由比氢原子轻得多的带负电粒子组成，这种粒子后来被称为电子。

!!! abstract "命题 2.1（电子荷质比的偏转法测量）"
    板长 $l$、板距 $d$、电压 $V$、极板中心到屏距离 $L$ 时，屏上偏转 $y=qVlL/(mdv^2)$；再加垂直磁场 $B$ 使射线回到屏心，$v=V/(dB)$，于是 $q/m=yV/(dlLB^2)$。

汤姆孙测得 $q/m\approx7.6\times10^{10}\,\mathrm{C\,kg^{-1}}$，比氢离子的 $q/m\approx9.6\times10^7\,\mathrm{C\,kg^{-1}}$ 约大三个数量级，表明要么电荷极大、要么质量极小。他随后用云室证明阴极射线粒子的电荷与氢离子相同，排除了前者；1911 年密立根用油滴实验直接测出单个油滴的电荷，确认电荷取 $e$ 的整数倍。

!!! abstract "命题 2.2（油滴实验与电荷量子化）"
    无电场时油滴以收尾速度 $v_g$ 匀速下降，有电场时以 $v_e$ 匀速上升（$\eta$ 为空气黏滞系数，$\rho,\rho_0$ 为油与空气密度，$l$ 为极板间距）：$r=\sqrt{9\eta v_g/[2(\rho-\rho_0)g]}$，$e_k=\dfrac{6\pi\eta rl}{V}(v_e+v_g)$。实验发现 $e_k$ 总是 $e=1.602176634\times10^{-19}\,\mathrm C$ 的整数倍。

电子质量 $m_e=9.1093837\times10^{-31}\,\mathrm{kg}=0.51099895\,\mathrm{MeV}/c^2\approx m_H/1837$。电子的发现宣告原子可分，但带负电的电子与电中性的原子如何共存，成为下一个模型要回答的问题。

## 3. 汤姆孙原子模型及其困难

既然原子中有电子，就必须有带正电的部分与之平衡。汤姆孙在 1904 年提出正电荷均匀分布在整个原子内的模型，电子像葡萄干一样镶嵌其中。

!!! abstract "定义 3.1（汤姆孙原子模型）"
    原子是半径 $R\sim10^{-10}\,\mathrm m$ 的正电球，总电荷 $+Ze$ 均匀分布在整个球内，$Z$ 个电子镶嵌在球内平衡位置上。模型给出原子的电中性和 $10^{-10}\,\mathrm m$ 的尺度，并把原子质量主要归给正电部分；电子的振动被用来解释辐射。

电子偏离球心时受到指向球心的恢复力，正比于偏离距离，因此做简谐振动。

!!! abstract "命题 3.2（汤姆孙原子内的简谐振动）"
    均匀正电球内距中心 $r$ 处的电场为 $E=Ze r/(4\pi\varepsilon_0R^3)$，电子受力 $F=Ze^2r/(4\pi\varepsilon_0R^3)$，故以 $\omega=\sqrt{Ze^2/(4\pi\varepsilon_0mR^3)}$ 做简谐振动；$Z=1$、$R=1.0\times10^{-10}\,\mathrm m$ 时 $\omega\approx1.6\times10^{16}\,\mathrm{s^{-1}}$，频率 $\nu\approx2.5\times10^{15}\,\mathrm{Hz}$，波长约 $120\,\mathrm{nm}$。

这一机制只能给出由 $Z,R$ 决定的少数频率，无法产生大量分立谱线及其规律（例如巴耳末公式），也不能解释连续谱与线状谱并存。更致命的是散射：正电球若稀疏地充满原子，α 粒子穿过时受力很弱，大角偏转在数量上完全不可能。

## 4. α 粒子散射与卢瑟福核式模型

1909 年盖革与马斯登发现，α 粒子穿过金箔后绝大多数偏转小于 $2^\circ$，却有约 $1/8000$ 的粒子偏转大于 $90^\circ$。按汤姆孙模型，α 粒子只在正电球内部受力，取最大力与最长作用时间估算，

$$\theta_{\max}\approx\frac{2Ze^2}{4\pi\varepsilon_0RE}\approx2.9\times10^{-5}\frac{Z}{E}\,(\mathrm{rad}),$$

其中 $E$ 以 $\mathrm{MeV}$ 为单位。对 $Z=79$、$E=5\,\mathrm{MeV}$，$\theta_{\max}\approx4.6\times10^{-4}\,\mathrm{rad}=0.026^\circ$。即使金箔有约 $10^4$ 层原子，多次散射的均方根角只有 $\sqrt{N}\theta_{\max}\approx2.6^\circ$，高斯尾给出大于 $90^\circ$ 的概率小于 $10^{-260}$，与观测的 $1/8000$ 相差悬殊。问题只能出在正电区域的尺度：把正电荷与几乎全部质量压缩到 $10^{-15}$–$10^{-14}\,\mathrm m$，作用距离缩小 $10^4$–$10^5$ 倍，大角偏转才成为可能。

!!! abstract "定义 4.1（瞄准距离、截面与微分散射截面）"
    入射粒子速度方向与靶核的垂直距离称为瞄准距离 $b$。通过 $b\sim b+\mathrm db$ 圆环的粒子必散射到 $\theta\sim\theta+\mathrm d\theta$，圆环面积 $\mathrm d\sigma=2\pi b|\mathrm db|$ 是一个靶核提供的有效面积。微分散射截面定义为
    $\dfrac{\mathrm d\sigma}{\mathrm d\Omega}=\dfrac{\mathrm dn}{n_0Nt\,\mathrm d\Omega}$，其中 $n_0$ 为入射粒子数、$N$ 为单位体积靶核数、$t$ 为靶厚、$\mathrm dn$ 为 $\mathrm d\Omega$ 内计数；积分截面 $\sigma=\int(\mathrm d\sigma/\mathrm d\Omega)\mathrm d\Omega$。常用单位 $1\,\mathrm b=10^{-24}\,\mathrm{cm^2}=10^{-28}\,\mathrm{m^2}$。

截面把宏观计数率与单个粒子的微观机理分开：$Nt$ 只描述靶的厚薄，$\mathrm d\sigma/\mathrm d\Omega$ 只由入射粒子、靶核及相互作用决定。

!!! abstract "定理 4.2（卢瑟福散射公式）"
    电荷 $ze$、动能 $E_0$ 的入射粒子被电荷 $Ze$ 的点核库仑散射，在核静止近似下

    $$\frac{\mathrm d\sigma}{\mathrm d\Omega}=\left(\frac{1}{4\pi\varepsilon_0}\right)^2\left(\frac{zZe^2}{4E_0}\right)^2\frac{1}{\sin^4(\theta/2)}=\frac{a^2}{16\sin^4(\theta/2)},\qquad a=\frac{zZe^2}{4\pi\varepsilon_0E_0},$$

    且瞄准距离与散射角满足 $b=\dfrac a2\cot\dfrac\theta2$。

??? note "推导"
    **要证**：$b=\frac a2\cot\frac\theta2$，且 $\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{a^2}{16\sin^4(\theta/2)}$。
    **已知**：(1) 靶核质量远大于入射粒子，核近似静止，散射弹性，入射与出射无穷远速率均为 $v_0$；(2) 库仑斥力是有心力，角动量 $L=mv_0b$ 守恒；(3) 动能 $E_0=\frac12mv_0^2$，记 $k=\frac{zZe^2}{4\pi\varepsilon_0}$、$a=k/E_0$。
    **第一步**：垂直入射方向的动量变化等于库仑力的冲量。取极角 $\varphi$ 使入射时 $\varphi=0$、出射时 $\varphi=\pi-\theta$，则 $v_0\sin\theta=\frac{k}{m}\int\frac{\sin\varphi}{r^2}\,\mathrm dt$。
    **第二步**：由 $L=mr^2\dot\varphi=mv_0b$ 得 $\mathrm dt/r^2=\mathrm d\varphi/(v_0b)$，故

    $$v_0\sin\theta=\frac{k}{mv_0b}\int_0^{\pi-\theta}\sin\varphi\,\mathrm d\varphi=\frac{k}{mv_0b}(1+\cos\theta).$$

    **第三步**：用 $1+\cos\theta=2\cos^2(\theta/2)$、$\sin\theta=2\sin(\theta/2)\cos(\theta/2)$ 及 $mv_0^2=2E_0$，得 $\tan\frac\theta2=\frac{k}{mv_0^2b}=\frac{a}{2b}$，即 $b=\frac a2\cot\frac\theta2$。
    **第四步**：对 $b$ 求导得 $|\mathrm db/\mathrm d\theta|=\frac a4\csc^2(\theta/2)$，代入 $\mathrm d\sigma=2\pi b|\mathrm db|$：

    $$\mathrm d\sigma=\frac{\pi a^2}{4}\frac{\cos(\theta/2)}{\sin^3(\theta/2)}\,\mathrm d\theta.$$

    **第五步**：由 $\mathrm d\Omega=2\pi\sin\theta\,\mathrm d\theta=4\pi\sin(\theta/2)\cos(\theta/2)\,\mathrm d\theta$，相除即

    $$\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{a^2}{16\sin^4(\theta/2)}=\left(\frac{1}{4\pi\varepsilon_0}\right)^2\left(\frac{zZe^2}{4E_0}\right)^2\frac{1}{\sin^4(\theta/2)}.$$

    **结论**：$\mathrm d\sigma/\mathrm d\Omega$ 只依赖 $z,Z,E_0$ 与 $\theta$，与靶厚无关；这正是实验可直接检验的形式。$\square$

公式在小角处发散：$\theta\to0$ 对应 $b\to\infty$，此时 α 粒子在原子外通过，核被电子屏蔽、原子呈电中性，库仑公式失效，这就是小角截断。有限核质量的反冲在 $m/M$ 不很小时需把 $E,\theta,\mathrm d\sigma/\mathrm d\Omega$ 换成质心系的值再变换回实验室系；对 $m\ll M$ 修正可忽略，背散射附近十分之几度内仍有实验偏离。

!!! abstract "命题 4.3（卢瑟福公式的适用范围与核半径上限）"
    小角需电子屏蔽截断；有限质量用折合质量 $\mu=mM/(m+M)$ 并在质心系使用公式，$m\ll M$ 时可忽略；单次散射要求薄靶。对心碰撞的最短距离 $r_{\min}=a=zZe^2/(4\pi\varepsilon_0E_0)$ 是核半径的上限：$5.3\,\mathrm{MeV}$ 的 α 粒子打铜给出 $r_{\min}<1.58\times10^{-14}\,\mathrm m$，提高能量可把金核上限压到约 $9\,\mathrm{fm}$。

卢瑟福据此提出核式模型：正电荷和几乎全部质量集中在 $10^{-14}\,\mathrm m$ 量级的核内，电子在 $10^{-10}\,\mathrm m$ 的核外空间运动。这解释了散射的大角尾巴、电中性和原子尺度，却立刻带来经典物理的灾难。

!!! abstract "命题 4.4（卢瑟福模型的经典困难）"
    电子绕核运动有向心加速度，按经典电动力学必须持续辐射电磁波、损失能量并螺旋落入核内，估算塌缩时间仅约 $10^{-10}\,\mathrm s$ 量级；加速度连续变化又使辐射谱为连续谱。这与原子的稳定存在及分立的线状光谱直接矛盾。

## 5. 玻尔原子模型与氢光谱

解决问题的线索来自光谱。氢原子在可见光区有一组分立谱线，巴耳末拟合出 $\lambda=Bn^2/(n^2-4)$，里德伯改写为波数形式

$$\tilde\nu=\frac1\lambda=R\left(\frac1{m^2}-\frac1{n^2}\right),\qquad n=m+1,m+2,\dots$$

$m=1,2,3$ 分别给出赖曼系（紫外）、巴耳末系（可见）和帕邢系（红外）。玻尔把核式模型、光量子与这些光谱项结合起来，提出三条假设。

!!! abstract "定义 5.1（玻尔假设）"
    (1) 定态假设：电子只能在一组分立的圆轨道上运动，每个轨道对应稳定能量 $E_n$，处于定态时不辐射；(2) 频率条件：电子在定态 $n,m$ 间跃迁时辐射或吸收光子，$h\nu=E_n-E_m$；(3) 角动量量子化：$m_evr=n\hbar$，$n=1,2,3,\dots$。

!!! abstract "定理 5.2（氢原子能级与轨道半径）"
    对核电荷 $Z$ 的类氢两体系统（核固定），

    $$E_n=-\frac{m_eZ^2e^4}{2(4\pi\varepsilon_0)^2\hbar^2n^2}=-\frac{Z^2}{n^2}Ry,\qquad r_n=\frac{4\pi\varepsilon_0\hbar^2}{m_eZe^2}n^2=\frac{n^2}{Z}a_0,$$

    其中 $Ry=\frac{m_ec^2\alpha^2}{2}\approx13.6\,\mathrm{eV}$，$a_0\approx0.0529\,\mathrm{nm}$，$v_n=\frac{Z\alpha c}{n}$。

??? note "推导"
    **要证**：$E_n=-Z^2Ry/n^2$、$r_n=n^2a_0/Z$、$v_n=Z\alpha c/n$。
    **已知**：(1) 核电荷 $+Ze$ 固定，电子在半径 $r$ 的圆轨道上，库仑力提供向心力；(2) 角动量量子化 $m_evr=n\hbar$；(3) 势能 $V=-Ze^2/(4\pi\varepsilon_0r)$，总能量 $E=\frac12m_ev^2+V$。
    **第一步**：由 $\frac{m_ev^2}{r}=\frac{Ze^2}{4\pi\varepsilon_0r^2}$ 得 $m_ev^2=\frac{Ze^2}{4\pi\varepsilon_0r}$。
    **第二步**：将 $v=n\hbar/(m_er)$ 代入上式：

    $$\frac{n^2\hbar^2}{m_er^2}=\frac{Ze^2}{4\pi\varepsilon_0r}\quad\Longrightarrow\quad r_n=\frac{4\pi\varepsilon_0\hbar^2}{m_eZe^2}n^2=\frac{n^2}{Z}a_0.$$

    **第三步**：速度 $v_n=\frac{n\hbar}{m_er_n}=\frac{Z\alpha c}{n}$，其中 $\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac1{137}$。
    **第四步**：能量

    $$E_n=\frac12m_ev_n^2-\frac{Ze^2}{4\pi\varepsilon_0r_n}=-\frac{Ze^2}{8\pi\varepsilon_0r_n}=-\frac{m_eZ^2e^4}{2(4\pi\varepsilon_0)^2\hbar^2n^2}=-\frac{Z^2}{n^2}Ry.$$

    **结论**：代入 $n=1,Z=1$ 得 $r_1=a_0\approx0.0529\,\mathrm{nm}$、$E_1=-13.6\,\mathrm{eV}$、$v_1=\alpha c\approx2.19\times10^6\,\mathrm{m\,s^{-1}}$；能级以 $1/n^2$ 收敛于 $0$。$\square$

由频率条件与能级公式，里德伯常数不再是经验拟合：$R_\infty=\frac{m_ec^2\alpha^2}{2hc}=\frac{m_ee^4}{(4\pi\varepsilon_0)^24\pi\hbar^3c}=1.0973732\times10^7\,\mathrm{m^{-1}}$。考虑核的有限质量，用折合质量 $\mu$ 代替 $m_e$，得 $R_A=R_\infty/(1+m_e/M)$，氢的 $R_H=1.0967758\times10^7\,\mathrm{m^{-1}}$，与谱线测量吻合；氘与氢的 $R$ 差导致的同位素位移正是发现氘的依据。

轨道图与能级图是同一内容的两种图像：轨道半径按 $r_n=n^2a_0$ 增长，相邻间距 $(2n+1)a_0$；能级按 $-Ry/n^2$ 从下往上升高，相邻间隔 $\Delta E_{n+1,n}=Ry\left(\frac1{n^2}-\frac1{(n+1)^2}\right)\approx\frac{2Ry}{n^3}$，越往上越密，在 $E_\infty=0$ 处汇入连续谱。线系对应不同末态 $m$；室温下原子多在基态，故氢的吸收光谱只有赖曼系，发射光谱则因级联而出现多个线系。

前几个能级与轨道的位置如下表，能级图把 $n$ 画成向上越密的横线，轨道图则把半径按 $n^2$ 逐圈放大，跃迁用能级间的竖线表示。

| $n$ | 1 | 2 | 3 | 4 | $\infty$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $E_n/\mathrm{eV}$ | $-13.6$ | $-3.40$ | $-1.51$ | $-0.85$ | $0$ |
| $r_n/a_0$ | 1 | 4 | 9 | 16 | — |

玻尔模型自洽地解决了两个核心困难：定态假设禁止连续辐射，使原子不会塌缩；频率条件把分立谱线归约为能级差，自动给出巴耳末公式及其极限。$Z^2$ 标度解释了类氢离子的光谱，折合质量解释了同位素位移；同一框架还可描述里德伯原子、奇特原子、电子偶素等特殊氢体系（具体处理留给[氢原子与角动量](../quantum/hydrogen.md)）。

## 6. 弗兰克–赫兹实验、玻尔模型的局限与向量子力学的过渡

玻尔理论给出分立能级，但有没有不依赖光谱的独立检验？1914 年弗兰克与赫兹用电子碰撞汞蒸气：热阴极发射的电子经栅极加速，阳极相对栅极加 $0.5\,\mathrm V$ 的反偏压，测阳极电流随加速电压的变化。

!!! abstract "命题 6.1（弗兰克–赫兹实验与汞的第一激发能）"
    电流随加速电压呈周期为 $4.9\,\mathrm V$ 的振荡：电压低于 $4.9\,\mathrm V$ 时电子只发生弹性碰撞，能到达阳极；达到 $4.9\,\mathrm V$ 时电子与汞原子发生非弹性碰撞，把 $4.9\,\mathrm{eV}$ 交给汞原子使其从基态跃迁到第一激发态，剩余动能不足以克服 $0.5\,\mathrm V$ 反偏压，电流骤降；电压继续升高，电子可再次加速、再次碰撞，在 $9.8\,\mathrm V$、$14.7\,\mathrm V$ 等处出现后续峰谷。结论：汞原子存在间隔 $4.9\,\mathrm{eV}$ 的分立能级，原子能量量子化不依赖于光谱。

实验分辨率受热阴极电子能量分散（约 $0.5\,\mathrm{eV}$）限制，最初只能分辨第一激发能；改进装置把加速区与碰撞区分开后也能测量更高激发能。现代电子能量损失谱把分辨率提高到几十毫电子伏，成为研究原子激发态的常用手段。

!!! abstract "命题 6.2（玻尔模型的局限）"
    (1) 只适用于单电子两体体系，无法处理氦原子等多电子系统，也不能推导周期表；(2) 只能给出能级位置，不能给出谱线强度、选择定则与跃迁速率；(3) 定态与轨道量子化是人为附加的假设，与经典力学和电动力学的结合不自洽；(4) 固定圆轨道违反不确定关系，基态角动量 $n\hbar$ 也与后来观测到的 $l=0$ 基态不符；(5) 未包含电子自旋这一内禀自由度。它是一座半经典的桥梁，而不是完整的理论。

向量子力学过渡的第一步，是德布罗意把电子也赋予波动性。若电子在圆轨道上形成稳定驻波，角动量量子化便不再是凭空假设。

!!! abstract "命题 6.3（驻波条件与角动量量子化）"
    若电子沿半径 $r$ 的圆轨道运动，其德布罗意波长 $\lambda=h/(m_ev)$，稳定驻波要求 $2\pi r=n\lambda$；代入即得 $m_evr=n\hbar$，与玻尔角动量量子化一致。

驻波条件仍是半经典论证：轨道概念在量子力学中不再严格存在，电子的状态由波函数描述。薛定谔方程给出氢原子能级 $E_n=-13.6\,\mathrm{eV}/n^2$ 与玻尔一致，却自然给出三个量子数 $n,l,m$、角动量取值 $\sqrt{l(l+1)}\hbar$（基态 $l=0$）以及跃迁选择定则；大 $n$ 时辐射频率趋于经典轨道频率（对应原理），说明玻尔模型是量子力学在大量子数下的极限。自旋与多电子结构则要等到相对论量子力学和泡利原理才被完整纳入。

## 例题

!!! example "例 1.1（卢瑟福散射与计数）"
    动能为 $4.78\,\mathrm{MeV}$ 的 α 粒子垂直入射到厚 $1\,\mu\mathrm m$ 的金箔（$Z=79$，$A=197$，$\rho=1.93\times10^4\,\mathrm{kg\,m^{-3}}$）。求 $\theta=60^\circ$ 的微分散射截面，以及散射角大于 $90^\circ$ 的粒子占入射粒子的比例。

??? note "解答"
    取 $z=2$，$k=zZe^2/(4\pi\varepsilon_0)=2\times79\times1.44\,\mathrm{MeV\,fm}=227.5\,\mathrm{MeV\,fm}$，于是 $a=k/E_0=47.6\,\mathrm{fm}$。
    (1) $\mathrm d\sigma/\mathrm d\Omega=a^2/(16\sin^4 30^\circ)=a^2=2.27\times10^3\,\mathrm{fm^2}=22.7\,\mathrm b$。
    (2) $N=\rho N_{\mathrm A}/A=5.90\times10^{28}\,\mathrm{m^{-3}}$，$Nt=5.90\times10^{22}\,\mathrm{m^{-2}}$；积分得 $\sigma(>90^\circ)=\pi a^2/4=1.78\times10^{-27}\,\mathrm{m^2}$，故比例 $P=Nt\,\sigma\approx1.05\times10^{-4}$，与实验的 $1/8000$ 同数量级。

!!! example "例 2.1（氢的巴耳末线与能级）"
    求氢原子 $n=3\to2$ 跃迁的波长、$n=2$ 轨道的半径与电子速率，以及从 $n=2$ 电离所需的能量。

??? note "解答"
    $E_3-E_2=13.6\left(\frac14-\frac19\right)=1.89\,\mathrm{eV}$，$\lambda=hc/\Delta E=1240/1.89=656\,\mathrm{nm}$。
    $r_2=4a_0=0.212\,\mathrm{nm}$，$v_2=\alpha c/2\approx1.10\times10^6\,\mathrm{m\,s^{-1}}$；$E_2=-3.40\,\mathrm{eV}$，故从 $n=2$ 电离需 $3.40\,\mathrm{eV}$。

## 习题

1. 估算铁的原子半径，已知 $A=55.85$、$\rho=7.87\times10^3\,\mathrm{kg\,m^{-3}}$。

??? note "习题答案"
    每个原子平均占据 $V=A/(\rho N_{\mathrm A})=1.18\times10^{-29}\,\mathrm{m^3}$。球模型 $R=(3V/4\pi)^{1/3}=1.41\times10^{-10}\,\mathrm m$；简单立方模型 $R=\frac12V^{1/3}=1.14\times10^{-10}\,\mathrm m$，两者都在 $0.1\,\mathrm{nm}$ 量级。

2. 动能为 $5.0\,\mathrm{MeV}$ 的 α 粒子被金核散射到 $60^\circ$。求瞄准距离与微分散射截面。

??? note "习题答案"
    $a=2\times79\times1.44/5.0=45.5\,\mathrm{fm}$；$b=(a/2)\cot30^\circ=39.4\,\mathrm{fm}$；$\mathrm d\sigma/\mathrm d\Omega=a^2=2.07\times10^3\,\mathrm{fm^2}=20.7\,\mathrm b$。

3. 对 $\mathrm{He}^+$（$Z=2$），求电离能、$n=2$ 轨道半径与 $n=3\to2$ 跃迁的波长。

??? note "习题答案"
    电离能 $13.6\times Z^2=54.4\,\mathrm{eV}$；$r_2=4a_0/2=0.106\,\mathrm{nm}$；$\Delta E=54.4(1/4-1/9)=7.56\,\mathrm{eV}$，$\lambda=1240/7.56=164\,\mathrm{nm}$。

## 相关页面

- [旧量子论与氢原子](../quantum/origins.md)
- [原子物理](../quantum/atomic-physics.md)
- [氢原子与角动量](../quantum/hydrogen.md)
- [波粒二象性](../quantum/wave-particle.md)
- [薛定谔方程](../quantum/schrodinger.md)
- [光的本性](../quantum/light.md)
- [经典力学的中心力问题](../mechanics/central-force.md)
- [量子力学·形式体系](../qm/formalism.md)
- 本区：[单电子原子与光谱](one-electron-atoms.md)（玻尔能级的定量推导与碱金属光谱）、[电子自旋与原子能级的精细结构](fine-structure.md)（自旋–轨道耦合与精细结构）、[X 射线谱与 Moseley 定律](x-rays.md)（内壳层能级与特征谱）

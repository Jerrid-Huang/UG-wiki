# 半导体基础与 PN 结

模拟电路的全部非线性行为都来自半导体中的两种载流子：自由电子与空穴。本页从本征半导体与杂质半导体出发，建立漂移与扩散两种电流机制，推出 PN 结的内建电势与伏安特性，并讨论决定器件频率上限与耐压的结电容与击穿。二极管、三极管与场效应管，都可以看作这一页所描述物理现象的封装。

!!! tip "前置与后续"
    前置：电路分析中的欧姆定律与基尔霍夫定律、电场强度与电势的关系。后续：[二极管及其应用电路](diode.md)、[双极型晶体管](bjt.md)、[场效应管](mosfet.md)；数字电路中的器件基础见 [数制、编码与逻辑代数](../digital/number-systems.md)。

## 1. 半导体与载流子

### 1.1 本征半导体

!!! abstract "定义 1.1（本征半导体与本征激发）"
    纯净且晶格完整的四价元素晶体（硅 Si、锗 Ge）称为**本征半导体**（intrinsic semiconductor）。热运动使共价键中的电子挣脱束缚成为**自由电子**（free electron），原位留下带正电的**空穴**（hole），二者成对产生，这一过程称为**本征激发**。
    
    本征半导体中自由电子浓度与空穴浓度相等，记作 $n=p=n_i$，$n_i$ 称为**本征载流子浓度**（intrinsic carrier concentration）。硅在 $T=300\ \text{K}$ 时 $n_i\approx 1.5\times10^{10}\ \text{cm}^{-3}$。

纯硅几乎不导电：硅原子密度约 $5\times10^{22}\ \text{cm}^{-3}$，而 $n_i$ 比它小 12 个数量级。掺杂的作用是把电导率人为提高若干个数量级，温度的作用则相反——它让 $n_i$ 按指数规律增长：

$$n_i^2=A_0T^3e^{-E_g/(kT)},$$

其中硅的禁带宽度 $E_g\approx1.12\ \text{eV}$，锗 $E_g\approx0.67\ \text{eV}$。工程上常用经验规律：温度每升高 $10\ ^\circ\text{C}$，$n_i$ 约增大一倍。**半导体器件对温度敏感这一全部麻烦的根源，就在这个指数因子上。**

空穴的行为需要一点想象：它是共价键中少了一个电子的空位，邻近键上的电子跳来填补，空位便向相反方向移动，因此可以把空穴看成带正电、有确定有效质量的准粒子。它的迁移率比自由电子低（硅中约为电子的三分之一），这正是同类掺杂浓度下 P 型材料电阻更大的原因。

### 1.2 杂质半导体

!!! abstract "定义 1.2（N 型与 P 型半导体）"
    掺入五价元素（磷 P、砷 As）的硅晶体称为 **N 型半导体**（n-type semiconductor）：五价原子提供一个多余电子，称为**施主杂质**（donor）。N 型中自由电子是**多数载流子**（majority carrier，简称多子），空穴是**少数载流子**（minority carrier，少子）。
    
    掺入三价元素（硼 B、铝 Al）的硅晶体称为 **P 型半导体**：三价原子缺少一个价电子，等效提供一个空穴，称为**受主杂质**（acceptor）。P 型中空穴是多子、自由电子是少子。
    
    掺杂浓度 $N_D$、$N_A$ 一般在 $10^{14}\sim10^{20}\ \text{cm}^{-3}$ 之间。掺杂只改变两种载流子的比例，不改变 $n_i$ 本身。

热平衡下，无论掺杂浓度如何，两种载流子的浓度乘积恒等于本征浓度的平方，这一结论称为**质量作用定律**（mass-action law）。于是 N 型中 $n_0\approx N_D$、$p_0\approx n_i^2/N_D$；P 型中 $p_0\approx N_A$、$n_0\approx n_i^2/N_A$：掺杂只改变两种载流子的比例，并不改变它们的乘积。

!!! abstract "命题 1.3（质量作用定律）"
    设半导体处于热平衡，$n$、$p$ 分别为热平衡电子浓度与空穴浓度，$n_i$ 为本征载流子浓度（定义 1.1），则
    
    $$np=n_i^2,$$
    
    右端只由温度决定，与掺杂浓度 $N_A$、$N_D$ 无关。

??? note "证明"
    **要证**：热平衡下 $np=n_i^2$，且该乘积只由温度决定、与掺杂浓度 $N_A$、$N_D$ 无关。
    
    **已知**：热平衡即产生与复合两个过程的速率相等；**产生率** $G$ 只由温度与材料决定，样品无论本征还是掺杂都一样；电子与空穴的复合是双分子过程，**复合率** $R=\gamma np$，$\gamma$ 也只由温度与材料决定；本征半导体中 $n=p=n_i$（定义 1.1）。
    
    **第一步：把“平衡”写成可以消元的一对方程，并交代为什么要两种样品。** 平衡条件 $G=R$ 在本征样品与掺杂样品里都必须成立，于是同一对未知常数 $(G,\gamma)$ 给出两个等式；只写掺杂样品那一个等式时，$G$ 与 $\gamma$ 都测不到，$np$ 解不出来。两个等式相除可以把它们一起消掉——这是整段证明的关键，也是“产生率与复合系数都与掺杂无关”这一物理假设的唯一用处。
    
    **第二步：本征样品定出 $G$ 与 $\gamma$ 的组合。** 本征情形 $n=p=n_i$，代入 $G=\gamma np$ 得 $G=\gamma n_i^2$，即 $n_i^2=G/\gamma$：本征载流子浓度的平方由产生与复合这对过程的常数决定。
    
    **第三步：掺杂样品给出同一个组合。** 掺杂不改变 $G$ 与 $\gamma$，平衡仍要求 $G=\gamma np$。把它与第二步的等式相除（$G>0$、$\gamma n_i^2>0$，除法合法）：
    
    $$\frac{G}{G}=\frac{\gamma np}{\gamma n_i^2}\quad\Longrightarrow\quad np=n_i^2.$$
    
    **第四步：右端为什么不含掺杂浓度。** $n_i^2=G/\gamma$ 里只有与温度（及材料）有关的量。从费米能级 $E_F$ 也可以直接看出这件事：$n=N_Ce^{-(E_C-E_F)/(kT)}$、$p=N_Ve^{-(E_F-E_V)/(kT)}$，其中 $E_C$、$E_V$ 为导带底与价带顶的能量，$N_C$、$N_V$ 为两者的有效状态密度；两式相乘时 $E_F$ 被消去，只剩 $N_CN_Ve^{-E_g/(kT)}$。掺杂的唯一作用是移动 $E_F$，它改变 $n$ 与 $p$ 的**比例**，不改变它们的**乘积**。
    
    **结论**：$np=n_i^2$，右端只由温度决定，与掺杂浓度无关。$\square$

这个结论解释了一个反复出现的现象：**多子浓度由掺杂决定、几乎不随温度变化，少子浓度按 $n_i^2/N$ 变化、对温度极其敏感**。后面讨论三极管的 $I_{CBO}$ 与场效应管的温漂时，用的都是这一句话。

## 2. 漂移与扩散

!!! abstract "定义 2.1（漂移与扩散）"
    **漂移**（drift）是载流子在电场 $\mathcal{E}$ 作用下的定向运动，漂移速度 $v=\mu\mathcal{E}$，比例系数 $\mu$ 称为**迁移率**（mobility）。硅中 $\mu_n\approx1350$、$\mu_p\approx480\ \text{cm}^2/(\text{V}\cdot\text{s})$。
    
    **扩散**（diffusion）是载流子由高浓度处向低浓度处的运动，扩散电流正比于浓度梯度 $\mathrm{d}n/\mathrm{d}x$。

电场与浓度梯度可以同时存在，两种机制叠加给出总电流密度：

$$J_n=qn\mu_n\mathcal{E}+qD_n\frac{\mathrm{d}n}{\mathrm{d}x},\qquad J_p=qp\mu_p\mathcal{E}-qD_p\frac{\mathrm{d}p}{\mathrm{d}x}.$$

扩散系数 $D$ 与迁移率 $\mu$ 并不独立——它们由同一套散射机制决定，因此比值只与温度有关。这一结论称为**爱因斯坦关系**（Einstein relation）。室温 $T=300\ \text{K}$ 时 $V_T\approx26\ \text{mV}$，它是模拟电路中最常用的一个常数。

!!! abstract "命题 2.2（爱因斯坦关系）"
    设电子、空穴的扩散系数为 $D_n$、$D_p$，迁移率为 $\mu_n$、$\mu_p$，$T$ 为热力学温度，$q$ 为元电荷，$k$ 为玻尔兹曼常数，则
    
    $$\frac{D_n}{\mu_n}=\frac{D_p}{\mu_p}=\frac{kT}{q}\equiv V_T,$$
    
    即比值只由温度决定，与掺杂浓度和半导体材料无关。

??? note "推导"
    **目标**：由热平衡时净电流为零，导出 $\dfrac{D_n}{\mu_n}=\dfrac{D_p}{\mu_p}=\dfrac{kT}{q}\equiv V_T$，电子与空穴各自的比值都给出过程。
    
    **已知**：总电流密度 $J_n=qn\mu_n\mathcal{E}+qD_n\dfrac{\mathrm{d}n}{\mathrm{d}x}$ 与 $J_p=qp\mu_p\mathcal{E}-qD_p\dfrac{\mathrm{d}p}{\mathrm{d}x}$（定义 2.1 之后的两式）；热平衡时两种载流子的净电流处处为零；平衡态载流子按玻尔兹曼分布排布，$n(x)=n_0e^{qV(x)/(kT)}$；电场与电势满足 $\mathcal{E}=-\dfrac{\mathrm{d}V}{\mathrm{d}x}$。
    
    **第一步：写出“净电流为零”，并说明它在做什么。** 热平衡下漂移与扩散不是“都没有”，而是“恰好抵消”，于是
    
    $$qn\mu_n\mathcal{E}+qD_n\frac{\mathrm{d}n}{\mathrm{d}x}=0.$$
    
    **第二步：对玻尔兹曼分布求导，把浓度梯度换成电场。** 由 $n=n_0e^{qV/(kT)}$ 与链式法则
    
    $$\frac{\mathrm{d}n}{\mathrm{d}x}=n_0e^{qV/(kT)}\cdot\frac{q}{kT}\frac{\mathrm{d}V}{\mathrm{d}x}=\frac{q}{kT}n\frac{\mathrm{d}V}{\mathrm{d}x}=-\frac{q}{kT}n\mathcal{E},$$
    
    末一步用了 $\mathcal{E}=-\dfrac{\mathrm{d}V}{\mathrm{d}x}$。这一步是整段推导的枢纽：它把“浓度差”与“电势差”这两个本来独立的驱动因素绑成同一个量，也解释了为什么两者的比值会由温度唯一决定。
    
    **第三步：代入第一式，约去公因子。** 把第二步的结果乘以 $qD_n$ 后代入：
    
    $$qn\mu_n\mathcal{E}+qD_n\left(-\frac{q}{kT}n\mathcal{E}\right)=0\quad\Longrightarrow\quad qn\mathcal{E}\left(\mu_n-\frac{qD_n}{kT}\right)=0.$$
    
    $qn\mathcal{E}\neq0$：这里 $n>0$，而 $\mathcal{E}=0$ 处该式恒为零、不提供任何信息，故只需考察 $\mathcal{E}\neq0$ 的一般点。两边约去就得到 $\mu_n=\dfrac{qD_n}{kT}$，也就是 $\dfrac{D_n}{\mu_n}=\dfrac{kT}{q}$。
    
    **第四步：空穴要重算，不能只写“同理”。** 对空穴写 $qp\mu_p\mathcal{E}-qD_p\dfrac{\mathrm{d}p}{\mathrm{d}x}=0$，其平衡分布为 $p=p_0e^{-qV/(kT)}$（空穴带正电，指数符号与电子相反），求导得
    
    $$\frac{\mathrm{d}p}{\mathrm{d}x}=-\frac{q}{kT}p\frac{\mathrm{d}V}{\mathrm{d}x}=\frac{q}{kT}p\mathcal{E}.$$
    
    代入后是 $qp\mathcal{E}\left(\mu_p-\dfrac{qD_p}{kT}\right)=0$，故 $\dfrac{D_p}{\mu_p}=\dfrac{kT}{q}$。注意扩散项前的负号与梯度里的负号相互抵消：若照抄电子的式子省掉这一步，会得到 $D_p/\mu_p=-kT/q$ 的错误符号。
    
    **结论**：$\dfrac{D_n}{\mu_n}=\dfrac{D_p}{\mu_p}=\dfrac{kT}{q}=V_T$；右端只含 $k$、$q$、$T$，故与掺杂浓度和材料都无关（材料只改变 $D$ 与 $\mu$ 各自的大小，不改变它们的比值）。$\square$

宏观上，漂移电流可以写成欧姆定律的形式：

$$J=\sigma\mathcal{E},\qquad \sigma=q(n\mu_n+p\mu_p).$$

!!! example "例 2.1（电导率与漂移电流）"
    N 型硅 $N_D=10^{16}\ \text{cm}^{-3}$，$T=300\ \text{K}$，$n_i=1.5\times10^{10}\ \text{cm}^{-3}$。求电导率，并求 $\mathcal{E}=100\ \text{V/cm}$ 时的漂移电流密度。

??? note "解答"
    多子浓度 $n_0\approx N_D=10^{16}\ \text{cm}^{-3}$，少子 $p_0=n_i^2/N_D\approx2.25\times10^{4}\ \text{cm}^{-3}$，比多子小 12 个数量级，对电导的贡献可以忽略。于是

    $$\sigma=q(n\mu_n+p\mu_p)\approx1.6\times10^{-19}\times10^{16}\times1350\approx2.16\ (\Omega\cdot\text{cm})^{-1}.$$

    对应电阻率约 $0.46\ \Omega\cdot\text{cm}$。再乘电场得 $J=\sigma\mathcal{E}\approx216\ \text{A/cm}^2$，即 $2.16\ \text{A/mm}^2$。

## 3. PN 结的形成

!!! abstract "定义 3.1（PN 结与势垒）"
    将 P 型与 N 型半导体结合，交界处两侧的多子相互扩散并复合，留下不能移动的受主负离子与施主正离子，形成**空间电荷区**（space charge region），又称**耗尽层**（depletion layer）。空间电荷产生由 N 区指向 P 区的**内建电场**，其电势差称为**内建电势**（built-in potential）$V_{bi}$ 或**势垒**（barrier）。
    
    内建电场阻止多子继续扩散，同时把少子拉过结，当漂移与扩散达到动态平衡时，结宽与势垒不再变化。外加电压改变结宽：正偏使耗尽层变窄、势垒降低，反偏使耗尽层变宽、势垒升高。

!!! abstract "定理 3.1（内建电势）"
    设 P 区受主浓度 $N_A$、N 区施主浓度 $N_D$，二者形成突变 PN 结并处于热平衡，则其内建电势为
    
    $$V_{bi}=V_T\ln\frac{N_A N_D}{n_i^2},$$
    
    其中 $V_T=kT/q$（命题 2.2），$n_i$ 为本征载流子浓度（定义 1.1）。

    硅在 $N_AN_D=10^{32}\ \text{cm}^{-6}$ 时 $V_{bi}\approx0.7\ \text{V}$，锗约 $0.3\ \text{V}$。势垒高度只由两侧掺杂浓度决定，与结面积无关。

??? note "推导"
    **目标**：由热平衡时电子净电流为零，导出 $V_{bi}=V_T\ln\dfrac{N_A N_D}{n_i^2}$。
    
    **已知**：突变结、远离结的两侧仍是中性区，故 N 区电子浓度 $n_n\approx N_D$、P 区空穴浓度 $p_p\approx N_A$（定义 1.2）；质量作用定律 $np=n_i^2$（命题 1.3），故 P 区电子浓度 $n_p=n_i^2/N_A$；$D_n/\mu_n=V_T$（命题 2.2）；$\mathcal{E}=-\dfrac{\mathrm{d}V}{\mathrm{d}x}$；内建电场由 N 区指向 P 区，故 N 区电势高于 P 区（定义 3.1）。
    
    **第一步：先把电势的高低与坐标方向定下来。** 令 $x$ 由 P 指向 N，取 P 侧耗尽层边缘 $V=0$。内建电场沿 $-x$ 方向，即 $\mathcal{E}<0$，而 $\dfrac{\mathrm{d}V}{\mathrm{d}x}=-\mathcal{E}>0$，故 N 侧边缘处 $V=V_{bi}>0$。这一步必须先做：若反过来把 P 侧取作 $V=V_{bi}$，则 $\mathrm{d}V$ 与 $\mathrm{d}n$ 反号，积分会给出负的势垒。
    
    **第二步：电子电流为零给出 $\mathrm{d}n$ 与 $\mathrm{d}V$ 的关系。** 令 $J_n=qn\mu_n\mathcal{E}+qD_n\dfrac{\mathrm{d}n}{\mathrm{d}x}=0$，把 $\mathcal{E}=-\dfrac{\mathrm{d}V}{\mathrm{d}x}$ 与 $D_n=\mu_nV_T$ 代入：
    
    $$-qn\mu_n\frac{\mathrm{d}V}{\mathrm{d}x}+q\mu_nV_T\frac{\mathrm{d}n}{\mathrm{d}x}=0\quad\Longrightarrow\quad\frac{\mathrm{d}n}{n}=\frac{\mathrm{d}V}{V_T}.$$
    
    右端是 $+\mathrm{d}V/V_T$，与“电势高处电子多”（$n\propto e^{qV/(kT)}$）一致，可以拿它当符号的自检。
    
    **第三步：沿结从 P 侧积到 N 侧。** 左端 $\displaystyle\int_{n_p}^{n_n}\frac{\mathrm{d}n}{n}=\ln\frac{n_n}{n_p}$，右端 $\displaystyle\int_{0}^{V_{bi}}\frac{\mathrm{d}V}{V_T}=\frac{V_{bi}}{V_T}$。代入两端浓度：
    
    $$\ln\frac{N_D}{n_i^2/N_A}=\ln\frac{N_A N_D}{n_i^2}=\frac{V_{bi}}{V_T}.$$
    
    **第四步：解出 $V_{bi}$，并说明它为什么与结面积无关。** 两边乘 $V_T$ 得
    
    $$V_{bi}=V_T\ln\frac{N_A N_D}{n_i^2}.$$
    
    式中只出现两侧掺杂浓度与 $n_i$，不出现结面积、耗尽层宽度或坐标原点，故势垒高度只由掺杂决定。
    
    **结论**：$V_{bi}=V_T\ln\dfrac{N_A N_D}{n_i^2}$；硅在 $N_AN_D=10^{32}\ \text{cm}^{-6}$ 时约 $0.7\ \text{V}$。$\square$

!!! example "例 3.1（内建电势的估算）"
    P 区 $N_A=10^{17}\ \text{cm}^{-3}$，N 区 $N_D=10^{15}\ \text{cm}^{-3}$，$n_i=1.5\times10^{10}\ \text{cm}^{-3}$，$V_T=26\ \text{mV}$。求室温下的 $V_{bi}$。

??? note "解答"
    先算对数里的量：$N_AN_D/n_i^2=10^{32}/(2.25\times10^{20})\approx4.4\times10^{11}$。于是

    $$V_{bi}=0.026\ln(4.4\times10^{11})\approx0.026\times26.8\approx0.70\ \text{V}.$$

    这正是硅管正向导通压降取 $0.7\ \text{V}$ 的物理来源，也说明恒压降模型并不是人为约定。

耗尽层并非两侧对称：掺杂轻的一侧电荷密度小，必须展得更宽才能平衡对面的电荷，故

$$x_nN_D=x_pN_A,\qquad W=x_n+x_p.$$

这一关系是分析势垒电容（$W$ 随反偏增宽，故 $C_T$ 随反偏减小）与击穿电压的依据：轻掺杂、厚漂移区的结更耐压。

## 4. PN 结的伏安特性

!!! abstract "定理 4.1（Shockley 方程）"
    理想 PN 结的伏安特性为

    $$I=I_S\left(e^{U/V_T}-1\right),$$

    其中 $I_S$ 为**反向饱和电流**（reverse saturation current），$V_T=kT/q$ 为热电压（命题 2.2）。$U>0$ 表示正向偏置，$U<0$ 表示反向偏置。

??? note "推导"
    **目标**：由结两侧边界少子浓度的变化，导出 $I=I_S\left(e^{U/V_T}-1\right)$，并说清 $I_S$ 由什么决定。
    
    **已知**：扩散电流 $J_p=-qD_p\dfrac{\mathrm{d}p_n}{\mathrm{d}x}$（定义 2.1）；$L_p=\sqrt{D_p\tau_p}$ 为空穴扩散长度，$\tau_p$ 为少子寿命；热平衡时 N 区少子（空穴）浓度 $p_{n0}=n_i^2/N_D$（命题 1.3）；正偏 $U$ 使势垒由 $V_{bi}$ 降为 $V_{bi}-U$；平衡分布 $p\propto e^{-qV/(kT)}$（命题 2.2 推导的第四步）。
    
    **第一步：边界处的少子浓度被抬高多少。** 势垒降低 $U$，等价于结两侧的电势差少了 $U$；边界浓度与体内平衡浓度之比就是两个玻尔兹曼因子之比：
    
    $$\frac{p_n(0)}{p_{n0}}=\frac{e^{-q(V_{bi}-U)/(kT)}}{e^{-qV_{bi}/(kT)}}=e^{U/V_T},$$
    
    即 $p_n(0)=p_{n0}e^{U/V_T}$。被抬高的倍数只含 $U$、与 $V_{bi}$ 无关，所以最终表达式里也不该出现 $V_{bi}$。
    
    **第二步：写出稳态扩散方程，$-1$ 就是从这里来的。** 中性区里少子一边向体内扩散、一边复合，稳态方程为
    
    $$D_p\frac{\mathrm{d}^2p_n}{\mathrm{d}x^2}-\frac{p_n-p_{n0}}{\tau_p}=0,$$
    
    边界条件 $p_n(0)=p_{n0}e^{U/V_T}$、$p_n(\infty)=p_{n0}$，解为 $p_n(x)-p_{n0}=p_{n0}\left(e^{U/V_T}-1\right)e^{-x/L_p}$。于是
    
    $$\left.\frac{\mathrm{d}p_n}{\mathrm{d}x}\right|_{x=0}=-\frac{p_{n0}}{L_p}\left(e^{U/V_T}-1\right).$$
    
    关键是对 $p_n-p_{n0}$ 求导：平衡分布 $p_{n0}$ 是常数、梯度为零，只有“多出来的那部分”携带扩散电流，括号里的 $-1$ 正是减掉它得到的。平时所说的“少子在扩散长度内近似线性衰减”只是该指数解在 $x\ll L_p$ 处的粗略近似，代入边界梯度时必须用准确的 $p_{n0}/L_p$。
    
    **第三步：电子侧要把替换写出来。** P 区少子（电子）浓度 $n_{p0}=n_i^2/N_A$，扩散长度 $L_n=\sqrt{D_n\tau_n}$，稳态方程与边界条件同形、$U$ 的依赖也相同，故
    
    $$J_n=\frac{qD_nn_{p0}}{L_n}\left(e^{U/V_T}-1\right).$$
    
    两股的 $U$ 依赖完全一样，才能合并成一个 $I_S$：所谓“形式相同”，要检查的正是这个指数因子，而不只是两个式子长得像。
    
    **第四步：合并并读出 $I_S$。** 正偏时两股少子扩散流方向相同（都由 P 侧指向 N 侧，即正向），故总电流是两者之和乘结面积 $A$：
    
    $$I=A\left(\frac{qD_pp_{n0}}{L_p}+\frac{qD_nn_{p0}}{L_n}\right)\left(e^{U/V_T}-1\right)\equiv I_S\left(e^{U/V_T}-1\right).$$
    
    $I_S$ 与 $U$ 无关，只由掺杂、少子寿命、扩散系数与温度决定。
    
    **第五步：用两个极限核对。** $U=0$ 时 $I=0$，与“无外加电压时净电流为零”一致；反向且 $|U|\gg V_T$ 时 $e^{U/V_T}\to0$，$I\to-I_S$，即反向饱和电流。这两点既是 $I_S$ 这个名称的来历，也说明记号 $V_T$ 与命题 2.2 的 $V_T$ 是同一个量。
    
    **结论**：$I=I_S\left(e^{U/V_T}-1\right)$，其中 $I_S=\dfrac{AqD_pp_{n0}}{L_p}+\dfrac{AqD_nn_{p0}}{L_n}$ 与 $U$ 无关。$\square$

由定理 4.1 可以直接读出三条工程结论：

- 正偏且 $U\gg V_T$ 时 $I\approx I_Se^{U/V_T}$，电压每增加 $26\ \text{mV}$ 电流增大 $e$ 倍；反过来，电流每增大 10 倍电压只增加约 $60\ \text{mV}$。
- 反偏且 $|U|\gg V_T$ 时 $I\approx-I_S$，电流极小但随温度剧烈变化；工程经验是温度每升高 $10\ ^\circ\text{C}$，$I_S$ 约增大一倍。
- 正偏压降具有负温度系数，约 $-2\sim-2.5\ \text{mV}/^\circ\text{C}$，这是三极管温漂与二极管温度传感器的共同基础。

## 5. 结电容

!!! abstract "定义 5.1（势垒电容与扩散电容）"
    **势垒电容**（barrier capacitance）$C_T$ 来自空间电荷区宽度随反偏电压的变化，等效为对耗尽层电荷的充放电：

    $$C_T=\frac{C_{T0}}{\left(1-U/U_B\right)^{n}},$$

    其中 $U_B$ 为接触电势差，$n=1/2$（突变结）或 $1/3$（缓变结）。反偏越大 $C_T$ 越小，变容二极管即工作在这一区域。
    
    **扩散电容**（diffusion capacitance）$C_D$ 来自正偏时中性区存储的少子电荷随电压的变化，$C_D=\tau I/V_T$，$\tau$ 为少子寿命。正偏时 $C_D$ 远大于 $C_T$。两者并联构成**结电容** $C_j=C_T+C_D$。

结电容决定了器件的频率上限。反偏时 $C_T$ 只有几皮法，故二极管可作高频检波与变容调谐；正偏时 $C_D$ 可达数百皮法，且伴随少子存储，二极管由导通转为截止需要**反向恢复时间**，这是开关电源与高频整流必须考虑的量。

## 6. 击穿

!!! abstract "定义 6.1（电击穿与热击穿）"
    反向电压增大到 $U_{BR}$ 时反向电流急剧上升，称为**击穿**（breakdown）。**电击穿**是可逆的：**齐纳击穿**（Zener breakdown）发生在 $U_{BR}<5\ \text{V}$，强电场直接把共价键中的电子拉出来（隧穿效应）；**雪崩击穿**（avalanche breakdown）发生在 $U_{BR}>7\ \text{V}$，载流子在强场中获得足够动能，碰撞晶格产生新的电子-空穴对，形成倍增效应。
    
    齐纳击穿具有负温度系数、雪崩击穿具有正温度系数，二者在 $5\sim7\ \text{V}$ 附近并存并相互补偿，因此这一段的稳压管温度稳定性最好。若击穿后功耗超过允许值，器件因过热而**热击穿**，这是不可逆的损坏。

齐纳击穿与雪崩击穿都是可逆的，只要外部电路把电流限制在允许范围内，撤去电压后器件恢复原状。**稳压二极管正是利用这一性质，让管子长期工作在击穿区**，详见 [二极管及其应用电路](diode.md)。

由此得到三条选型常识：

- **稳压管**必须工作在击穿区，且把电流限制在 $I_{Z\min}\le I_Z\le I_{Z\max}$ 之内；
- **整流管**的额定反向电压 $U_{RM}$ 必须大于电路中可能出现的反向峰值，否则会被击穿；
- 击穿电压随掺杂浓度降低而升高，因此高压器件要用轻掺杂、厚漂移区的结构。

## 例题

!!! example "例 7.1（正向压降与动态电阻）"
    硅二极管 $I_S=10^{-14}\ \text{A}$，$T=300\ \text{K}$，$V_T=26\ \text{mV}$。求 $I=1\ \text{mA}$ 时的端电压 $U$ 与增量电阻 $r_d=\mathrm{d}U/\mathrm{d}I$。

??? note "解答"
    由 $I\approx I_Se^{U/V_T}$ 解出 $U=V_T\ln(I/I_S)=0.026\ln(10^{11})\approx0.026\times25.3\approx0.66\ \text{V}$。
    
    对 $I=I_Se^{U/V_T}$ 求导得 $\mathrm{d}I/\mathrm{d}U=I/V_T$，故

    $$r_d=\frac{V_T}{I}=\frac{26\ \text{mV}}{1\ \text{mA}}=26\ \Omega.$$
    
于是在该工作点附近，二极管可等效为 $0.66\ \text{V}$ 的恒压源串联 $26\ \Omega$ 电阻，这就是 [二极管及其应用电路](diode.md) 中要用的恒压降模型与小信号模型的物理来源。

!!! example "例 7.2（结电容与截止频率）"
    某变容二极管 $C_{T0}=10\ \text{pF}$，$U_B=0.7\ \text{V}$，突变结取 $n=1/2$。求反偏 $U=-5\ \text{V}$ 时的 $C_T$，并估算它在 $R=1\ \text{k}\Omega$ 回路中的截止频率。

??? note "解答"
    代入定义 5.1 的公式：

    $$C_T=\frac{10}{\sqrt{1+5/0.7}}=\frac{10}{\sqrt{8.14}}\approx3.5\ \text{pF}.$$
    
    截止频率 $f=1/(2\pi RC_T)=1/(2\pi\times10^{3}\times3.5\times10^{-12})\approx4.5\times10^{7}\ \text{Hz}$，即约 $45\ \text{MHz}$。
    
    可见反偏越深、$C_T$ 越小、可用频率越高，这既是变容管调谐的原理，也是高频检波管要选小结电容的原因。

## 习题

1. P 型硅 $N_A=10^{16}\ \text{cm}^{-3}$，$n_i=1.5\times10^{10}\ \text{cm}^{-3}$。求 $p_0$ 与 $n_0$，并说明为什么少子浓度对温度远比对掺杂敏感。
2. 某硅二极管在 $25\ ^\circ\text{C}$ 时 $U_D=0.65\ \text{V}$。取温度系数 $-2.3\ \text{mV}/^\circ\text{C}$，求 $65\ ^\circ\text{C}$ 时的 $U_D$，并说明这一效应在放大电路中的后果。
3. 反偏二极管 $C_{T0}=20\ \text{pF}$，$U_B=0.6\ \text{V}$，缓变结取 $n=1/3$。求 $U=-4\ \text{V}$ 时的 $C_T$。
4. 解释为什么稳压二极管把稳压值选在 $5\sim7\ \text{V}$ 附近时温度稳定性最好。

??? note "习题答案"
    **1.** 多子 $p_0\approx N_A=10^{16}\ \text{cm}^{-3}$；由质量作用定律，少子 $n_0=n_i^2/N_A=2.25\times10^{4}\ \text{cm}^{-3}$。多子浓度几乎由掺杂决定，温度变化时只有 $n_i$ 在变，而 $n_0$ 正比于 $n_i^2$，故相对变化率是多子的两倍，少子对温度远比掺杂敏感。
    
    **2.** $U_D(65\ ^\circ\text{C})=0.65-2.3\times10^{-3}\times40\approx0.558\ \text{V}$。在固定偏置电路中，$U_{BE}$ 每升高 $1\ ^\circ\text{C}$ 下降约 $2.3\ \text{mV}$，相当于基极驱动电压被抬高，集电极电流随之上升，这就是放大电路必须做温度补偿的原因。
    
    **3.** $C_T=20/(1+4/0.6)^{1/3}=20/(7.67)^{1/3}\approx20/1.97\approx10.1\ \text{pF}$。
    
    **4.** $5\ \text{V}$ 以下以齐纳击穿为主，温度系数为负；$7\ \text{V}$ 以上以雪崩击穿为主，温度系数为正；两者在 $5\sim7\ \text{V}$ 并存并相互抵消，故该段稳压管的电压温度系数接近零。

## 相关页面

- 先修：[模拟电路总览](../index.md)、[符号表](../../appendix/notation.md)
- 后续：[二极管及其应用电路](diode.md)、[双极型晶体管](bjt.md)、[场效应管](mosfet.md)
- 应用：[基本放大电路](amplifier-basics.md)、[直流稳压电源与功率放大](power-supply.md)

## 教材出处

教材：*电子技术基础·模拟部分*（康华光、张林主编，高等教育出版社，第 7 版），第 1 章“半导体基础与 PN 结”。

原书为扫描版、无文本层，页码无法核对，故只标章号；载流子统计与 PN 结物理的补充推导另见 *模拟电子技术基础*（童诗白、华成英）第 1 章；书目与章号对照见 [教材索引与页码对照](../../appendix/sources.md)。

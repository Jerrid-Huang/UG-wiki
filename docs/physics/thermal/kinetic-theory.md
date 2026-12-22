# 气体动理论与统计分布

在 $300\ \mathrm{K}$、$1\ \mathrm{atm}$ 下，$1\ \mathrm{L}$ 空气约有 $2.5\times10^{22}$ 个分子，每个分子每秒碰撞约 $10^{10}$ 次。压强是壁面收回动量的平均速率，温度是平均平动动能的量度；本页把二者还原为统计平均，并用同一套分布解释热容、外场分布、平均自由程与真实气体的偏离。

!!! tip "前置与后续"
    前置：[热力学定律与循环](thermodynamics-laws.md) 中的状态方程 $pV=\nu RT$、内能与焓，以及 [概率与随机过程](../../math/probability/index.md) 中的分布函数与平均值。
    后续：[输运过程与相变](transport-phase.md) 用本页的平均自由程估计扩散、热导与黏性；量子统计见[交换对称性与多电子原子](../quantum/many-electron.md)。

## 1. 压强的微观解释

压强不是静力，而是持续的动量输运：器壁上一小片面积在单位时间内被大量分子撞击、反弹，平均受力等于它收回动量的速率。只需三条假设：分子线度远小于间距、碰撞完全弹性、平衡态速度分布各向同性。

!!! abstract "定义 1.1（理想气体的微观模型）"
    把 $N$ 个质量为 $m$ 的分子看作体积可忽略的刚性小球，除弹性碰撞外无相互作用；体积为 $V$ 时数密度 $n=N/V$，物质的量 $\nu$ 与分子总数满足 $N=N_A\nu$（$N_A$ 为阿伏伽德罗常量）。平衡态下速度分布各向同性，三个分量彼此独立且 $\overline{v_x^2}=\overline{v_y^2}=\overline{v_z^2}$；$x$ 分量分布密度 $f(v_x)$ 满足 $\int_{-\infty}^{\infty}f(v_x)\,\mathrm{d}v_x=1$ 且为偶函数。

!!! abstract "定理 1.1（压强公式）"
    对处于平衡态、数密度为 $n$、分子质量为 $m$ 的理想气体，有

    $$p=\frac13nm\overline{v^{2}}=\frac23n\bar\varepsilon_k,\qquad \bar\varepsilon_k=\frac12m\overline{v^{2}}. \tag{1.1}$$

??? note "推导"
    **要证**：壁面所受平均压强等于单位面积上收回动量的速率，即 $\frac13nm\overline{v^2}$。

    **已知**：定义 1.1 的理想气体微观模型。

    **第一步（柱体计数）**：取 $x$ 轴垂直壁面。$\Delta t$ 内打到面积 $A$ 上、$v_x>0$ 的分子数为 $nf(v_x)v_xA\Delta t\,\mathrm{d}v_x$，每个交付动量 $2mv_x$。

    **第二步（积分成压强）**：对 $v_x>0$ 求和再除以 $A\Delta t$，

    $$p=2mn\int_0^\infty v_x^2f(v_x)\,\mathrm{d}v_x=mn\int_{-\infty}^{\infty}v_x^2f(v_x)\,\mathrm{d}v_x=mn\overline{v_x^2},$$

    最后一步用了 $f(v_x)$ 的偶性。

    **第三步（各向同性）**：由 $\overline{v_x^2}=\frac13\overline{v^2}$ 与 $\bar\varepsilon_k=\frac12m\overline{v^2}$ 得 (1.1)。

    **结论**：压强只由数密度与平均平动动能决定。 $\square$

式 (1.1) 表明等温压缩只改变 $n$，故 $p\propto1/V$。

!!! abstract "定理 1.2（温度的微观解释）"
    对处于平衡态的理想气体，分子的平均平动动能只由温度决定：

    $$\bar\varepsilon_k=\frac32kT,\qquad k=\frac{R}{N_A}=1.381\times10^{-23}\ \mathrm{J/K}. \tag{1.2}$$

    其中 $R=8.31\ \mathrm{J/(mol\cdot K)}$ 为摩尔气体常量；与式 (1.1) 联立即得 $p=nkT$。

??? note "证明"
    **要证**：$\bar\varepsilon_k=\frac32kT$，并由此得到 $p=nkT$。

    **已知**：式 (1.1)；状态方程 $pV=\nu RT$；$k=R/N_A$，$n=N/V$。

    **第一步（改写状态方程）**：$p=\frac{\nu RT}{V}=\frac{N}{V}\frac{R}{N_A}T=nkT$。

    **第二步（联立消去 $n$）**：代入 $p=\frac23n\bar\varepsilon_k$，约去 $n$ 即得 (1.2)。

    **结论**：$T$ 是平均平动动能的量度，与分子种类无关；同温同数密度下一切理想气体压强相同。 $\square$

在 $300\ \mathrm{K}$ 时 $\bar\varepsilon_k\approx6.2\times10^{-21}\ \mathrm{J}\approx0.039\ \mathrm{eV}$，比化学键能小两个数量级；含能垒的微观过程因此随温度指数变化。

## 2. 麦克斯韦速率分布

蒸发、逃逸与反应速率都取决于「有多少分子跑得足够快」，而定理 1.1 与 1.2 只用到 $\overline{v^2}$，因此必须知道完整的分布。

!!! abstract "定义 2.1（速率分布函数）"
    设 $\mathrm{d}N$ 为速率在 $[v,v+\mathrm{d}v]$ 内的分子数，则 $\mathrm{d}N/N=f(v)\,\mathrm{d}v$；速率分布函数 $f(v)$ 满足 $\int_0^\infty f(v)\,\mathrm{d}v=1$，对任意 $g(v)$ 有 $\overline{g}=\int_0^\infty g(v)f(v)\,\mathrm{d}v$。$f(v_x)$ 则是速度分量分布，积分区间为 $(-\infty,\infty)$，两者不能混用。

!!! abstract "定理 2.1（麦克斯韦速度与速率分布）"
    对处于温度为 $T$ 的平衡态的理想气体，速度分量服从高斯分布且彼此独立，换成速率后还要乘上球壳的几何权重 $4\pi v^2$：

    $$f(v_x)=\sqrt{\frac{m}{2\pi kT}}\exp\left(-\frac{mv_x^2}{2kT}\right),\qquad f(\boldsymbol v)=\left(\frac{m}{2\pi kT}\right)^{3/2}\exp\left(-\frac{mv^{2}}{2kT}\right),$$

    $$f(v)\,\mathrm{d}v=4\pi v^2f(\boldsymbol v)\,\mathrm{d}v=4\pi\left(\frac{m}{2\pi kT}\right)^{3/2}v^{2}\exp\left(-\frac{mv^{2}}{2kT}\right)\mathrm{d}v. \tag{2.1}$$

??? note "推导"
    **要证**：速度分布为 $\left(\frac{m}{2\pi kT}\right)^{3/2}e^{-mv^2/2kT}$，乘球壳体积得速率分布。

    **已知**：（i）$f(\boldsymbol v)=f(v_x)f(v_y)f(v_z)=\Phi(v^2)$；（ii）$\overline{v_x^2}=kT/m$（定理 1.2 与定义 1.1）；（iii）$\int_{-\infty}^{\infty}e^{-\alpha x^2}\mathrm{d}x=\sqrt{\pi/\alpha}$。

    **第一步（分离变量）**：取对数后对 $v_x$ 求偏导得 $\frac{f'(v_x)}{f(v_x)}=2v_x\frac{\mathrm{d}\ln\Phi}{\mathrm{d}(v^2)}$；再对 $v_y$ 求偏导得 $\frac{\mathrm{d}^2\ln\Phi}{\mathrm{d}(v^2)^2}=0$，故 $\frac{\mathrm{d}\ln\Phi}{\mathrm{d}(v^2)}=c$、$f(v_x)=Ae^{c v_x^2}$。收敛要求 $c<0$，记 $c=-\alpha$。

    **第二步（归一化与 $\overline{v_x^2}$ 定常数）**：$A\sqrt{\pi/\alpha}=1$ 给出 $A=\sqrt{\alpha/\pi}$；又 $\overline{v_x^2}=1/(2\alpha)=kT/m$，得 $\alpha=m/(2kT)$ 与 $A=\sqrt{m/(2\pi kT)}$。

    **第三步（换成速率）**：$f(\boldsymbol v)=A^3e^{-\alpha v^2}$；球坐标下乘以 $4\pi v^2$，得 (2.1)。

    **结论**：分布由 $m$ 与 $T$ 决定，速率分布先升后降。 $\square$

!!! abstract "定理 2.2（三种特征速率）"
    对 (2.1) 描述的平衡态气体，同一个分布在三个物理意义不同的尺度上取到特征值——峰位、平均与方均根：

    $$v_p=\sqrt{\frac{2kT}{m}}=\sqrt{\frac{2RT}{M}},\qquad \bar v=\sqrt{\frac{8kT}{\pi m}}=\sqrt{\frac{8RT}{\pi M}},\qquad v_{\mathrm{rms}}=\sqrt{\frac{3kT}{m}}=\sqrt{\frac{3RT}{M}}, \tag{2.2}$$

    其中 $M$ 为摩尔质量。三者之比恒为 $v_p:\bar v:v_{\mathrm{rms}}=\sqrt2:\sqrt{8/\pi}:\sqrt3=1:1.128:1.225$，与气体种类和温度都无关。

??? note "推导"
    **要证**：(2.2) 与三个特征速率的固定比值。

    **已知**：(2.1)；$\int_0^\infty v^3e^{-\alpha v^2}\,\mathrm{d}v=1/(2\alpha^2)$；$\overline{v^2}=3kT/m$（定理 1.2），$\alpha=m/(2kT)$。

    **第一步（最概然速率）**：令 $\mathrm{d}f/\mathrm{d}v=0$，去掉非零因子 $v^2e^{-\alpha v^2}$ 后得 $2/v-2\alpha v=0$，故 $v_p=1/\sqrt{\alpha}=\sqrt{2kT/m}$。

    **第二步（平均速率）**：$\bar v=\int_0^\infty vf(v)\,\mathrm{d}v=4\pi\left(\frac{\alpha}{\pi}\right)^{3/2}\frac{1}{2\alpha^2}=\frac{2}{\sqrt{\pi\alpha}}=\sqrt{\frac{8kT}{\pi m}}$。

    **第三步（方均根）**：由 $\overline{v^2}=3kT/m$ 得 $v_{\mathrm{rms}}=\sqrt{3kT/m}$；用 $kT/m=RT/M$ 换成 $M$ 的表述，并取比值得 $1:1.128:1.225$。

    **结论**：三种速率只差常数因子，均 $\propto\sqrt{T/M}$。 $\square$

在 $0.5v_p<v<1.5v_p$ 内的分子约占 $71\%$；高能尾部的权重含 $e^{-E_a/kT}$ 因子（$E_a$ 为能量阈值），这是反应速率对温度敏感的原因。

## 3. 能量均分与热容

分子还能转动、振动，这些运动同样通过碰撞交换能量，因此也参与热容的分配；定理 2.1 只处理了平动三个自由度。温度为 $T$ 的经典平衡态中，单个自由度的能量按权重 $e^{-E/kT}$ 分布，下面用它求二次型自由度的平均能量。

!!! abstract "定理 3.1（能量均分定理）"
    在温度 $T$ 的经典平衡态下，能量表达式中每一个**二次型**自由度——形如 $\frac12\kappa u^2$ 的动能项或势能项（$u$ 为速度分量或广义坐标，$\kappa>0$）——平均都分到 $\frac12kT$。含 $i$ 个二次型自由度的分子，平均能量为 $\frac i2kT$。

??? note "推导"
    **要证**：每个二次型自由度平均贡献 $\frac12kT$。

    **已知**：平衡态权重 $\propto e^{-E/kT}$（本节假设），$E=\frac12\kappa q^2$。

    **第一步（归一化）**：$\int e^{-\kappa q^2/(2kT)}\,\mathrm{d}q=\sqrt{2\pi kT/\kappa}$。

    **第二步（平均值）**：$\overline E=\frac12\kappa\cdot\frac{\int q^2e^{-\kappa q^2/(2kT)}\,\mathrm{d}q}{\int e^{-\kappa q^2/(2kT)}\,\mathrm{d}q}=\frac12\kappa\cdot\frac{kT}{\kappa}=\frac12kT$，与 $\kappa$ 无关。

    **第三步（求和）**：各二次型独立，$i$ 个相加得 $\frac i2kT$。

    **结论**：每个二次型自由度平均贡献 $\frac12kT$；能级间距远大于 $kT$ 时冻结。 $\square$

自由度能否激发取决于能级间距与 $kT$：多数双原子分子的转动特征温度只有几 $\mathrm{K}$，常温下 $i=5$（$3$ 平动加 $2$ 转动），氢的转动特征温度约 $85\ \mathrm{K}$，低温氢 $i=3$；振动特征温度在 $10^3\ \mathrm{K}$ 量级，高温才解冻成 $i=7$（一个振动模式贡献动能与势能两个二次型）。

!!! abstract "定理 3.2（理想气体的内能与摩尔热容）"
    由定理 3.1，对物质的量为 $\nu$ 的理想气体，内能 $U=\frac i2\nu RT$，且定容、定压摩尔热容与绝热指数分别为

    $$C_{V,m}=\frac i2R,\qquad C_{p,m}=\frac{i+2}{2}R,\qquad \gamma=\frac{C_{p,m}}{C_{V,m}}=1+\frac2i. \tag{3.1}$$

    定压时每摩尔多做 $R\Delta T$ 的体积功，故 $C_{p,m}-C_{V,m}=R$；后一关系只对理想气体成立。

??? note "证明"
    **要证**：$U=\frac i2\nu RT$，以及 (3.1) 与 $C_{p,m}-C_{V,m}=R$。

    **已知**：定理 3.1；理想气体状态方程 $pV=\nu RT$；$N=N_A\nu$、$k=R/N_A$；$H=U+pV$。

    **第一步（内能）**：分子平均能量为 $\frac i2kT$，取 $N=N_A\nu$ 得 $U=N\frac i2kT=\frac i2\nu RT$。

    **第二步（热容）**：$C_{V,m}=\frac1\nu(\partial U/\partial T)_V=\frac i2R$；$H=U+pV=\frac{i+2}{2}\nu RT$，故 $C_{p,m}=\frac1\nu(\partial H/\partial T)_p=\frac{i+2}{2}R$。

    **第三步（差与比）**：对理想气体 $C_{p,m}-C_{V,m}=R$，$\gamma=C_{p,m}/C_{V,m}=1+2/i$。

    **结论**：$U$ 只依赖 $T$；上述关系对经典理想气体成立，转动、振动按温度冻结。 $\square$

单原子气体 $C_{V,m}=\frac32R\approx12.5\ \mathrm{J/(mol\cdot K)}$、$\gamma\approx1.67$；双原子 $C_{V,m}\approx20.8\ \mathrm{J/(mol\cdot K)}$、$\gamma\approx1.40$；$i=6$ 的非线性多原子 $C_{V,m}\approx24.9\ \mathrm{J/(mol\cdot K)}$、$\gamma\approx1.33$。氮与氧的实测 $\gamma$ 接近 $1.40$。固体中每个原子三个方向各有动能与势能项，$i=6$，故每摩尔原子的 $C_{V,m}=3R$（杜隆–珀蒂定律）；低温下按 $T^3$ 跌落，是自由度冻结的证据。

## 4. 玻尔兹曼分布

加上重力、电场或离心力后，密度就不再均匀，而麦克斯韦分布与位置无关；把「按动能分配」改成「按总能量分配」，就得到有外场时的分布。

!!! abstract "定理 4.1（玻尔兹曼分布）"
    对处于温度 $T$ 的平衡态、保守外场势能 $\varepsilon_p(\boldsymbol r)$ 中的理想气体，数密度按势能指数衰减：

    $$n(\boldsymbol r)=n_0\exp\left[-\frac{\varepsilon_p(\boldsymbol r)}{kT}\right],\qquad \mathrm{d}N\propto\exp\left[-\frac{\varepsilon_k+\varepsilon_p}{kT}\right]\mathrm{d}^3r\,\mathrm{d}^3v, \tag{4.1}$$

    其中 $\varepsilon_k$ 为动能，$n_0$ 为 $\varepsilon_p=0$ 处的数密度；速度分布仍是麦克斯韦分布，与位置无关。

??? note "推导"
    **要证**：等温大气中 $n(h)=n_0e^{-mgh/kT}$，并推广成按总能量加权的 (4.1)。

    **已知**：等温大气中 $\mathrm{d}p=-nmg\,\mathrm{d}h$，$p=nkT$，$\varepsilon_p=mgh$（$g$ 为常数）。

    **第一步（合成微分方程）**：代入 $p=nkT$，$kT\,\mathrm{d}n=-nmg\,\mathrm{d}h$，即 $\frac{\mathrm{d}n}{n}=-\frac{mg}{kT}\mathrm{d}h$。

    **第二步（积分）**：$n=n_0e^{-mgh/kT}$；等温下 $p\propto n$，故 $p=p_0e^{-mgh/kT}=p_0e^{-Mgh/RT}$。

    **第三步（认出普遍形式）**：把 $mgh$ 换成任意保守势能 $\varepsilon_p(\boldsymbol r)$；速度部分仍由定理 2.1 给出且与位置无关，相乘即 (4.1)。

    **结论**：标高 $h_0=RT/(Mg)=kT/(mg)$，分布只由势能与 $kT$ 的比值决定。 $\square$

对空气（$M=29\ \mathrm{g/mol}$、$300\ \mathrm{K}$，取 $g=9.8\ \mathrm{m/s^2}$），$h_0\approx8.8\ \mathrm{km}$，即每升高 $8.8\ \mathrm{km}$ 气压降到 $1/e$。

## 5. 平均自由程与碰撞频率

黏性、热导与扩散的量级都由分子一次自由飞行能走多远决定；真空技术则要比较这个长度与容器尺度，才能判断气体是否还表现为连续介质。

!!! abstract "定义 5.1（平均自由程与碰撞频率）"
    平均自由程（mean free path）$\lambda$ 是分子在连续两次碰撞之间走过的平均路程；碰撞频率 $\bar Z$ 是单位时间内分子的平均碰撞次数，两者满足 $\lambda=\bar v/\bar Z$。

!!! abstract "定理 5.1（刚性球气体的平均自由程）"
    设稀薄气体（$\lambda$ 远小于容器尺度）中分子直径为 $d$、数密度为 $n$，则

    $$\bar Z=\sqrt2\,\pi d^2n\,\bar v,\qquad \lambda=\frac{\bar v}{\bar Z}=\frac{1}{\sqrt2\,\pi d^2n}=\frac{kT}{\sqrt2\,\pi d^2p}. \tag{5.1}$$

??? note "推导"
    **要证**：$\bar Z=\sqrt2\sigma n\bar v$、$\lambda=1/(\sqrt2\pi d^2n)$，以及 $\lambda\propto T/p$。

    **已知**：（i）刚性球直径 $d$，$\sigma=\pi d^2$；（ii）$\bar v=\sqrt{8kT/\pi m}$（定理 2.2）；（iii）$p=nkT$。

    **第一步（先让其余分子静止）**：一个分子以 $\bar v$ 飞行，$\Delta t$ 内扫过体积 $\sigma\bar v\Delta t$，其中分子数为 $\sigma\bar v\Delta t\,n$，故 $\lambda_0=1/(\sigma n)$。

    **第二步（相对速率修正）**：两独立麦克斯韦分布之差的相对速度仍是麦克斯韦型，质量换成约化质量 $m/2$，平均速率为 $\sqrt2\,\bar v$，故 $\bar Z=\sqrt2\sigma n\bar v$。

    **第三步（取倒数）**：$\lambda=1/(\sqrt2\pi d^2n)$；由 $n=p/(kT)$ 得 $\lambda=kT/(\sqrt2\pi d^2p)$。

    **结论**：$\lambda\propto T/p$，与分子质量无关。 $\square$

在 $300\ \mathrm{K}$ 下等温地从 $1\ \mathrm{atm}$ 抽到 $10^{-3}\ \mathrm{Pa}$，$\lambda$ 增大约 $10^8$ 倍，达到约 $6.8\ \mathrm{m}$，进入分子流区。黏度 $\eta\approx\frac13\rho\bar v\lambda$（$\rho$ 为质量密度）中 $\rho\propto p$ 与 $\lambda\propto1/p$ 相消，因而在 $\lambda$ 远小于容器尺度时，黏度近似与压强无关，见[输运过程与相变](transport-phase.md)。

## 6. 真实气体与 van der Waals 方程

理想模型忽略分子体积与吸引，这两条在高压低温下都失效：压缩因子 $Z=pV_m/(RT)$ 不再等于 $1$（$V_m=V/\nu$）。范德瓦尔斯（van der Waals）把这两条假设各折算成一个参数。

!!! abstract "定义 6.1（范德瓦尔斯方程）"
    对物质的量为 $\nu$ 的气体，

    $$\left(p+\frac{\nu^2a}{V^2}\right)(V-\nu b)=\nu RT,\qquad \left(p+\frac{a}{V_m^2}\right)(V_m-b)=RT, \tag{6.1}$$

    其中 $a$ 度量分子间吸引导致的压强亏损，$b$ 是硬球排除体积；$a,b$ 近似与温度无关，只在偏离理想气体不大的范围内可靠。

$b$ 来自硬球不可重叠：一个分子给邻近分子让出的空间是自身体积的 $4$ 倍，故 $b=\frac23N_A\pi d^3$。$a$ 来自吸引的不对称：内部分子净受力为零，离壁面一个力程内的分子被内部往内拉；撞壁分子数与每个被拉回动量都 $\propto n$，故压强亏损 $\propto n^2\propto1/V^2$。

!!! abstract "命题 6.1（临界参数与对应态）"
    对范德瓦尔斯气体，压缩因子在低压下展开为

    $$Z=1+\frac{1}{V_m}\left(b-\frac{a}{RT}\right)+O\left(V_m^{-2}\right). \tag{6.2}$$

    等温线的极值条件 $(\partial p/\partial V_m)_T=(\partial^2 p/\partial V_m^2)_T=0$ 给出临界常数

    $$V_{m,c}=3b,\qquad p_c=\frac{a}{27b^2},\qquad T_c=\frac{8a}{27Rb},\qquad Z_c=\frac{p_cV_{m,c}}{RT_c}=\frac38. \tag{6.3}$$

    以 $p_c,V_{m,c},T_c$ 为单位重写 (6.1)，得到不含物质参数的约化方程

    $$\left(p_r+\frac{3}{v_r^2}\right)(3v_r-1)=8T_r,\qquad p_r=\frac{p}{p_c},\quad v_r=\frac{V_m}{V_{m,c}},\quad T_r=\frac{T}{T_c}. \tag{6.4}$$

    约化状态方程近似相同，这就是**对应态定律**（law of corresponding states）。

??? note "推导"
    **要证**：维里展开 (6.2)、临界常数 (6.3) 与约化方程 (6.4)。

    **已知**：(6.1)；临界条件 $(\partial p/\partial V_m)_T=(\partial^2 p/\partial V_m^2)_T=0$。

    **第一步（维里展开）**：由 $p=RT/(V_m-b)-a/V_m^2$ 展开 $1/(V_m-b)$，得 (6.2)。

    **第二步（临界条件）**：一阶、二阶偏导为零给出 $V_{m,c}=3b$；代回得 $T_c=8a/(27Rb)$、$p_c=a/(27b^2)$，故 $Z_c=3/8$。

    **第三步（约化）**：以 $p=p_cp_r$、$V_m=V_{m,c}v_r$、$T=T_cT_r$ 代入 (6.1)，得 (6.4)。

    **结论**：$Z_c=3/8$ 与 $a,b$ 无关；对应态定律是近似。 $\square$

式 (6.2) 中的第二维里系数 $b-a/(RT)$ 在 $T_B=a/(Rb)$（**玻意耳温度**）处变号：$T>T_B$ 时 $Z$ 随压强单调增大；$T<T_B$ 时 $Z$ 先降后升。$a,b$ 因此可从等温线的偏离中测出。

$T<T_c$ 时等温线有极大与极小，$\partial p/\partial V_m>0$ 的中间段力学不稳定，实际气体分裂为气液两相；$T=T_c$ 时极值合并。实测 $Z_c\approx0.23\text{–}0.31$，比 $3/8$ 小；把 $a$ 改成温度的函数可改进，临界现象见[输运过程与相变](transport-phase.md)。

## 例题

!!! example "例 2.1（氧分子的三种速率）"
    氧气（$M=32\ \mathrm{g/mol}$）处在 $300\ \mathrm{K}$。求 $v_p$、$\bar v$、$v_{\mathrm{rms}}$ 与平均平动动能，并判断转动是否已解冻。

??? note "解答"
    $v_p=\sqrt{2RT/M}\approx395\ \mathrm{m/s}$，$\bar v=\sqrt{8RT/(\pi M)}\approx446\ \mathrm{m/s}$，$v_{\mathrm{rms}}=\sqrt{3RT/M}\approx484\ \mathrm{m/s}$，比值与 (2.2) 一致。

    $\bar\varepsilon_k=\frac32kT\approx6.2\times10^{-21}\ \mathrm{J}\approx0.039\ \mathrm{eV}$。氧的转动特征温度约 $2\ \mathrm{K}$，故转动解冻、$i=5$；振动特征温度约 $2.3\times10^3\ \mathrm{K}$，常温下未激发。 $\square$

!!! example "例 5.1（空气的平均自由程与碰撞频率）"
    空气取 $d=3.7\times10^{-10}\ \mathrm{m}$、$M=29\ \mathrm{g/mol}$，在 $300\ \mathrm{K}$、$1.013\times10^5\ \mathrm{Pa}$ 下求数密度、平均自由程与碰撞频率，并比较 $\lambda$ 与分子间距；估算与实测的偏差来自何处？

??? note "解答"
    $n=p/(kT)=1.013\times10^5/(1.381\times10^{-23}\times300)\approx2.4\times10^{25}\ \mathrm{m^{-3}}$，分子间距 $n^{-1/3}\approx3.4\times10^{-9}\ \mathrm{m}$；$\bar v=\sqrt{8RT/(\pi M)}\approx468\ \mathrm{m/s}$。

    由 (5.1)：$\lambda=1/(\sqrt2\pi d^2n)\approx6.7\times10^{-8}\ \mathrm{m}$，$\bar Z=\bar v/\lambda\approx7.0\times10^{9}\ \mathrm{s^{-1}}$；$\lambda$ 约为间距的 $20$ 倍。结果与实测 $\lambda$ 约 $6.8\times10^{-8}\ \mathrm{m}$ 接近，偏差来自把空气当作单一刚性球气体及有效直径的取值。 $\square$

## 习题

1. 由 (6.3) 与二氧化碳的 $T_c=304\ \mathrm{K}$、$p_c=7.4\times10^6\ \mathrm{Pa}$ 求 $a$ 与 $b$，再由 $b$ 估计分子直径。
2. 取 $x=v/v_p$，用 $x\gg1$ 时的渐近式估计 $v>3v_p$ 的分子所占比例，并由此说明反应速率为什么对温度极其敏感。

??? note "习题答案"
    **1.** 由 (6.3)：$b=\frac{RT_c}{8p_c}\approx4.3\times10^{-5}\ \mathrm{m^3/mol}$，$a=\frac{27R^2T_c^2}{64p_c}\approx0.36\ \mathrm{Pa\cdot m^6/mol^2}$。由 $b=\frac23N_A\pi d^3$ 得 $d=\left(\frac{3b}{2\pi N_A}\right)^{1/3}\approx3.2\times10^{-10}\ \mathrm{m}$。

    **2.** 令 $x=v/v_p$，则 $f(x)=\frac{4}{\sqrt\pi}x^2e^{-x^2}$。$\int_a^\infty x^2e^{-x^2}\mathrm{d}x\approx\frac{a}{2}e^{-a^2}(1+\frac{1}{2a^2})$，取 $a=3$ 得 $v>3v_p$ 的分子比例 $\approx4.4\times10^{-4}$。设能量阈值 $E_a$ 满足 $E_a/kT=30$，温度升高 $10\%$ 使该比例增大约 $e^{30(1-1/1.1)}\approx15$ 倍，反应速率因此对温度极敏感。

## 相关页面

- [热力学定律与循环](thermodynamics-laws.md)：本页用到的状态方程、内能与焓。
- [输运过程与相变](transport-phase.md)：平均自由程与碰撞频率的后续应用。
- [热学](index.md)：课程知识地图与阅读顺序。

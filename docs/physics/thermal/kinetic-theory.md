# 气体动理论与统计分布

一升空气在常温常压下约有 $2.5\times10^{22}$ 个分子，它们每秒彼此碰撞几十亿次。宏观的压强与温度并不需要追踪其中任何一个分子：压强是壁面收回动量的平均速率，温度是平均平动动能的重新标度。本页把这两个宏观量还原为统计平均，由此得到麦克斯韦速率分布、能量均分定理与玻尔兹曼分布，再算出热容与平均自由程，最后说明真实气体为什么需要 van der Waals 修正。

!!! tip "前置与后续"
    前置：[分析力学](../mechanics/analytical-mechanics.md) 中的哈密顿量与相空间、[热力学定律与循环](thermodynamics-laws.md) 中的状态方程 $pV=\nu RT$ 与内能概念；本页用到的概率工具只有分布函数与平均值。
    后续：[输运过程与相变](transport-phase.md) 用本页的平均自由程估计扩散、热导与黏性；把经典粒子的统计换成量子统计，就得到 [交换对称性与多电子原子](../quantum/many-electron.md) 中的 Fermi–Dirac 与 Bose–Einstein 分布。

## 1. 压强的微观解释

压强不是静力，而是持续的动量输运：器壁的一小片在单位时间内被大量分子撞击、反弹，平均受力就等于它收回动量的速率。要把它算出来只需要三条假设——分子线度远小于间距因而除碰撞外自由飞行，碰撞完全弹性，平衡态下速度分布各向同性。

!!! abstract "定义 1.1（理想气体的微观模型）"
    把 $N$ 个质量为 $m$ 的分子看作体积可忽略的刚性小球，除弹性碰撞外无相互作用，数密度为 $n=N/V$；速度分布各向同性，三个分量彼此独立且 $\overline{v_x^2}=\overline{v_y^2}=\overline{v_z^2}$。

取 $x$ 轴垂直壁面。在 $\Delta t$ 内撞到面积 $A$ 上、$x$ 分量落在 $[v_x,v_x+\mathrm dv_x]$（$v_x>0$）的分子，恰好位于底面积 $A$、高 $v_x\Delta t$ 的柱体内，其数目为 $n f(v_x)\mathrm dv_x\cdot Av_x\Delta t$（$f(v_x)$ 是 $x$ 分量的分布密度，见定义 2.1）；每次碰撞把 $v_x$ 换成 $-v_x$，向壁面交付动量 $2mv_x$。

!!! abstract "定理 1.1（压强公式）"
    设分子数密度为 $n$、质量为 $m$，则

    $$p=\frac13nm\overline{v^{2}}=\frac23n\bar\varepsilon_k,\qquad \bar\varepsilon_k=\frac12m\overline{v^{2}}. \tag{1.1}$$

??? note "推导"
    **要证**：壁面所受平均压强等于单位时间、单位面积上收回的动量，且它等于 $\frac13nm\overline{v^2}$。

    **已知**：（i）定义 1.1 的各向同性；（ii）$x$ 分量的分布密度 $f(v_x)$ 满足 $\int_{-\infty}^{\infty}f\,\mathrm dv_x=1$；（iii）$f$ 是偶函数。

    **第一步（柱体计数）**：$\Delta t$ 内打到 $A$ 上、$x$ 分量为 $v_x>0$ 的分子数为 $nf(v_x)v_xA\Delta t\,\mathrm dv_x$，每个分子交付动量 $2mv_x$。

    **第二步（积分成压强）**：对 $v_x>0$ 求和再除以 $A\Delta t$，

    $$p=2mn\int_0^\infty v_x^2f(v_x)\,\mathrm dv_x=mn\int_{-\infty}^{\infty}v_x^2f(v_x)\,\mathrm dv_x=mn\overline{v_x^2},$$

    最后一步用了（iii）：偶函数在正半轴的积分是全域积分的一半。

    **第三步（各向同性）**：由（i）$\overline{v_x^2}=\frac13\overline{v^2}$，故 $p=\frac13nm\overline{v^2}$；再由 $\bar\varepsilon_k=\frac12m\overline{v^2}$ 得 $p=\frac23n\bar\varepsilon_k$。

    **结论**：压强只由数密度与平均平动动能决定，与分子质量无关。$\square$

式 (1.1) 把玻意耳定律变成了几何事实：等温压缩只改变 $n$ 而不改变 $\overline{v^2}$，故 $p\propto n\propto1/V$；它也解释了为什么同温、同数密度下氢气与氧气给出相同的压强——压强只认平均平动动能，不认分子质量。

!!! abstract "定理 1.2（温度的微观解释）"
    平衡态下分子的平均平动动能只由温度决定：

    $$\bar\varepsilon_k=\frac32kT,\qquad k=\frac{R}{N_A}=1.381\times10^{-23}\ \mathrm{J/K}. \tag{1.2}$$

    与式 (1.1) 联立即得状态方程的微观形式 $p=nkT$。

??? note "证明"
    **要证**：$\bar\varepsilon_k=\frac32kT$，并由此得到 $p=nkT$。

    **已知**：（i）式 (1.1) $p=\frac23n\bar\varepsilon_k$；（ii）状态方程 $pV=\nu RT$ 与 $k=R/N_A$；（iii）$\nu N_A=N$ 且 $n=N/V$。

    **第一步（改写状态方程）**：由（ii）（iii）$p=\frac{\nu RT}{V}=\frac{N}{V}\cdot\frac{R}{N_A}T=nkT$，记作 $p=nkT$。

    **第二步（联立消去 $n$）**：把第一步代入（i），$nkT=\frac23n\bar\varepsilon_k$，两边约去 $n$ 即得 (1.2)。

    **结论**：$T$ 是平均平动动能的量度，与分子种类无关；同温同数密度下一切理想气体的压强相同。$\square$

常温 $300\ \mathrm K$ 时 $\bar\varepsilon_k=6.2\times10^{-21}\ \mathrm J\approx0.039\ \mathrm{eV}$，比化学键能小两个数量级，所以室温碰撞一般不足以改变化学结构。也正因能量以 $kT$ 为单位分配，凡是有能量阈值的微观过程都随温度指数式地变化。

## 2. 麦克斯韦速率分布

定理 1.1 与 1.2 只用到 $\overline{v^2}$ 这一个矩，而蒸发、逃逸、反应速率都取决于「有多少分子跑得足够快」。要回答这类问题必须知道完整的分布，而不只是它的二阶矩。

!!! abstract "定义 2.1（速率分布函数）"
    设 $\mathrm dN$ 为速率落在 $[v,v+\mathrm dv]$ 内的分子数，则 $\mathrm dN/N=f(v)\mathrm dv$，$f$ 称速率分布函数，满足 $\int_0^\infty f(v)\mathrm dv=1$；任意函数 $g(v)$ 的平均值为 $\overline{g}=\int_0^\infty g(v)f(v)\mathrm dv$。

!!! abstract "定理 2.1（麦克斯韦速度与速率分布）"
    平衡态下速度分布是各向同性的高斯分布；换成速率后还要乘上球壳的几何权重 $4\pi v^2$：

    $$f(\boldsymbol v)\,\mathrm d^3v=\left(\frac{m}{2\pi kT}\right)^{3/2}\exp\left(-\frac{mv^{2}}{2kT}\right)\mathrm d^3v,$$

    $$f(v)\,\mathrm dv=4\pi\left(\frac{m}{2\pi kT}\right)^{3/2}v^{2}\exp\left(-\frac{mv^{2}}{2kT}\right)\mathrm dv. \tag{2.1}$$

??? note "推导"
    **要证**：速度分布只能是 $\left(\frac{m}{2\pi kT}\right)^{3/2}e^{-mv^2/2kT}$，速率分布由它乘球壳体积 $4\pi v^2\mathrm dv$ 得到。

    **已知**：（i）平衡态速度各向同性且三分量独立，$f(\boldsymbol v)=f_1(v_x)f_1(v_y)f_1(v_z)=\Phi(v_x^2+v_y^2+v_z^2)$；（ii）$\frac12m\overline{v_x^2}=\frac12kT$（定理 1.2 加定义 1.1 的各向同性）；（iii）$\int_{-\infty}^{\infty}e^{-\alpha x^2}\mathrm dx=\sqrt{\pi/\alpha}$。

    **第一步（分离变量）**：对（i）取对数后对 $v_x$ 求偏导，得 $\frac{f_1'(v_x)}{f_1(v_x)}=2v_x\Phi'$；两边再对 $v_y$ 求偏导，左端为零，故 $4v_xv_y\Phi''=0$，即 $\Phi'=c$ 为常数；记 $c=-\alpha$，则 $\frac{f_1'(v_x)}{f_1(v_x)}=-2\alpha v_x$，于是 $f_1(v_x)=Ae^{-\alpha v_x^2}$。

    **第二步（归一化与均分定常数）**：由（iii）与归一化 $\int f_1\mathrm dv_x=A\sqrt{\pi/\alpha}=1$ 得 $A=\sqrt{\alpha/\pi}$；又 $\overline{v_x^2}=\frac{1}{2\alpha}$，代入（ii）得 $\alpha=\frac{m}{2kT}$，故 $A=\sqrt{m/(2\pi kT)}$。

    **第三步（换成速率）**：三维分布是三者之积 $f(\boldsymbol v)=A^3e^{-\alpha v^2}$；球坐标下 $\mathrm d^3v=4\pi v^2\mathrm dv$，代入即得 (2.1)。

    **结论**：分布完全由 $m$ 与 $T$ 决定；$v_x$ 是高斯型，速率分布则先升后降——高斯权重随 $v$ 衰减而球壳体积随 $v$ 增长，两者竞争给出一个峰。$\square$

!!! abstract "定理 2.2（三种特征速率）"
    同一个分布在三个物理意义不同的尺度上取到特征值——峰位、平均与均方根：

    $$v_p=\sqrt{\frac{2kT}{m}}=\sqrt{\frac{2RT}{M}},\qquad \bar v=\sqrt{\frac{8kT}{\pi m}}=\sqrt{\frac{8RT}{\pi M}},\qquad v_{\mathrm{rms}}=\sqrt{\frac{3kT}{m}}=\sqrt{\frac{3RT}{M}}, \tag{2.2}$$

    其中 $M$ 为摩尔质量。三者之比恒为 $v_p:\bar v:v_{\mathrm{rms}}=\sqrt2:\sqrt{8/\pi}:\sqrt3=1:1.128:1.225$，与气体种类和温度都无关，绝对值则都按 $\sqrt{T/M}$ 标度。

$v_p$ 由 $f'(v_p)=0$ 得到。把 (2.1) 写成 $f(v)=\frac{4}{\sqrt\pi}\frac{v^2}{v_p^3}e^{-v^2/v_p^2}$ 便于比较：峰值 $f(v_p)=\frac{4}{e\sqrt\pi\,v_p}$，而分布并不窄，$v$ 落在 $0.5v_p$ 与 $1.5v_p$ 之间的分子约占 $71\%$。真正控制「快分子」的是尾巴：$f\propto e^{-mv^2/2kT}$ 使能量超过阈值 $E_a$ 的分子比例约为 $e^{-E_a/kT}$，这正是反应速率随温度指数增长的来源。

## 3. 能量均分定理与热容

定理 2.1 只处理了平动三个自由度。分子还能转动、振动，这些运动的能量同样通过碰撞交换，因此也参与热容的分配。

!!! abstract "定理 3.1（能量均分定理）"
    在温度 $T$ 的平衡态下，能量表达式中每一个**二次型**自由度——形如 $\frac12a\dot q^2$ 的动能项或 $\frac12bq^2$ 的势能项——平均都分到 $\frac12kT$。含 $i$ 个二次型自由度的分子，平均能量为 $\frac i2kT$。

这条结论对单个二次型可以当场验证：若 $H=\frac12aq^2$，平衡分布 $\propto e^{-H/kT}$ 给出 $\overline{H}=\frac12kT$，与 $a$ 的大小无关。一个自由度能否算作「已被激发」取决于能级间距与 $kT$ 的比较：双原子分子的转动特征温度只有几 K，常温下 $i=5$（3 平动加 2 转动）；振动特征温度在 $10^3\ \mathrm K$ 量级，只有高温才解冻成 $i=7$（一个振动模式同时贡献动能与势能两个二次型）。氢分子的转动特征温度约 $85\ \mathrm K$，故低温氢的 $i=3$。

!!! abstract "定理 3.2（内能与摩尔热容）"
    对 $\nu$ 摩尔理想气体 $U=\frac i2\nu RT$，且

    $$C_{V,m}=\frac i2R,\qquad C_{p,m}=\frac{i+2}{2}R,\qquad \gamma=\frac{C_{p,m}}{C_{V,m}}=1+\frac2i. \tag{3.1}$$

    定压时每摩尔还要额外提供 $R\Delta T$ 的体积功，故 $C_{p,m}-C_{V,m}=R$ 对一切理想气体成立。

代入自由度数目：单原子气体 $C_{V,m}=12.5\ \mathrm{J/(mol\cdot K)}$、$\gamma=1.67$；双原子气体 $20.8$、$1.40$；含 $i=6$ 的非线性多原子气体 $24.9$、$1.33$。氮与氧的实测 $\gamma$ 都接近 $1.40$，直接确认常温下只有平动与转动参与。固体可作同样处理：每个原子在晶格点上三个方向各有一个动能项与一个势能项，$i=6$，故 $C_{V,m}=3R=24.9\ \mathrm{J/(mol\cdot K)}$，这就是 Dulong–Petit 定律；低温下它按 $T^3$ 跌落，是自由度被量子化冻结的直接证据。

## 4. 玻尔兹曼分布

麦克斯韦分布与位置无关，所以一旦加上重力、电场或离心力，分子在空间中的密度就不再均匀。把「按动能分配」改成「按总能量分配」，就得到有外场时的分布。

!!! abstract "定理 4.1（玻尔兹曼分布）"
    在温度 $T$ 的平衡态、外场势能 $\varepsilon_p(\boldsymbol r)$ 中，数密度按势能指数衰减：

    $$n(\boldsymbol r)=n_0\exp\left[-\frac{\varepsilon_p(\boldsymbol r)}{kT}\right],\qquad \mathrm dN\propto\exp\left[-\frac{\varepsilon_k+\varepsilon_p}{kT}\right]\mathrm d^3r\,\mathrm d^3v, \tag{4.1}$$

    而速度分布仍是麦克斯韦分布，与位置无关。

??? note "推导"
    **要证**：等温大气中 $n(h)=n_0e^{-mgh/kT}$，并把它推广成按总能量加权的 (4.1)。

    **已知**：（i）流体静力学平衡 $\mathrm dp=-nmg\,\mathrm dh$；（ii）等温下 $p=nkT$；（iii）重力势能 $\varepsilon_p=mgh$，在所讨论的高度范围内 $g$ 为常数。

    **第一步（合成微分方程）**：把（ii）代入（i），$kT\,\mathrm dn=-nmg\,\mathrm dh$，即 $\frac{\mathrm dn}{n}=-\frac{mg}{kT}\mathrm dh$。

    **第二步（积分）**：积分得 $n=n_0e^{-mgh/kT}$；等温下 $p$ 与 $n$ 成正比，故 $p=p_0e^{-mgh/kT}=p_0e^{-Mgh/RT}$，即等温大气公式。

    **第三步（认出普遍形式）**：把 $mgh$ 换成任意保守势能 $\varepsilon_p(\boldsymbol r)$；又因碰撞只交换动能、不改变势能的空间分布，速度部分仍由定理 2.1 给出且与 $\boldsymbol r$ 无关，两部分相乘即 (4.1)。

    **结论**：空间分布只由势能与 $kT$ 的比值决定，标高 $H=RT/(Mg)=kT/(mg)$ 是密度衰减 $e$ 倍所需的高度。$\square$

对空气（$M=29\ \mathrm{g/mol}$、$288\ \mathrm K$），$H\approx8.4\ \mathrm{km}$：每升高 $8.4\ \mathrm{km}$ 气压降到 $1/e$，珠峰高度的气压约为地面的 $0.35$ 倍。同一公式对悬浮颗粒也成立，只是质量要换成计入浮力后的有效质量——在不同高度计数乳胶颗粒即可定出 $N_A$，这是布朗运动研究的直接产物。把势能取成离心势 $\varepsilon_p=-\frac12m\omega^2r^2$，则 $n\propto e^{m\omega^2r^2/2kT}$，重分子富集在外侧，这就是超速离心分离同位素的原理。

对离散能级还可写成布居比 $N_i/N_j=e^{-(E_i-E_j)/kT}$，配分函数 $Z_1=\sum_ie^{-E_i/kT}$ 只是它的归一化因子。把经典粒子换成遵守交换对称性的粒子，就得到 [交换对称性与多电子原子](../quantum/many-electron.md) 中的 Fermi–Dirac 与 Bose–Einstein 分布，而麦克斯韦分布是它们在高温、稀薄极限下的经典形式。

## 5. 平均自由程与碰撞频率

黏性、热导与扩散的量级都由「分子一次自由飞行能走多远」决定；真空技术则必须比较这个长度与容器尺寸，才能判断气体是否还表现为连续介质。

!!! abstract "定义 5.1（平均自由程与碰撞频率）"
    平均自由程 $\lambda$ 是分子在连续两次碰撞之间走过的平均路程；碰撞频率 $\bar Z$ 是单位时间内分子的平均碰撞次数，两者满足 $\lambda=\bar v/\bar Z$。

!!! abstract "定理 5.1（刚性球气体的自由程）"
    设分子直径为 $d$、数密度为 $n$，则

    $$\bar Z=\sqrt2\,\pi d^2n\,\bar v,\qquad \lambda=\frac{\bar v}{\bar Z}=\frac{1}{\sqrt2\,\pi d^2n}=\frac{kT}{\sqrt2\,\pi d^2p}. \tag{5.1}$$

??? note "推导"
    **要证**：$\bar Z=\sqrt2\sigma n\bar v$、$\lambda=1/(\sqrt2\pi d^2n)$，以及 $\lambda\propto T/p$。

    **已知**：（i）分子是直径 $d$ 的刚性球，碰撞截面 $\sigma=\pi d^2$；（ii）平均速率 $\bar v=\sqrt{8kT/\pi m}$（定理 2.2）；（iii）$p=nkT$。

    **第一步（先让其余分子静止）**：一个分子以 $\bar v$ 飞行，$\Delta t$ 内扫过截面 $\sigma$、长 $\bar v\Delta t$ 的柱体，其中分子数为 $\sigma\bar v\Delta t\,n$，故 $\lambda_0=1/(\sigma n)$。

    **第二步（相对速率修正）**：实际两组分子都在运动，相对速率平均值 $\overline{|\boldsymbol v_1-\boldsymbol v_2|}$ 比 $\bar v$ 大 $\sqrt2$ 倍（由两个独立麦克斯韦分布直接算出），于是 $\bar Z=\sqrt2\sigma n\bar v$。

    **第三步（取倒数并用状态方程）**：$\lambda=\bar v/\bar Z=1/(\sqrt2\pi d^2n)$；由（iii）$n=p/(kT)$，得 $\lambda=kT/(\sqrt2\pi d^2p)$。

    **结论**：$\lambda$ 正比于 $T$、反比于 $p$，且与分子质量无关——质量只通过 $\bar v$ 影响碰撞频率。$\square$

空气取 $d=3.7\times10^{-10}\ \mathrm m$、$273\ \mathrm K$、$1\ \mathrm{atm}$：$n=2.7\times10^{25}\ \mathrm{m^{-3}}$，$\bar v=447\ \mathrm{m/s}$，$\lambda=6.1\times10^{-8}\ \mathrm m$，$\bar Z=7.3\times10^{9}\ \mathrm{s^{-1}}$。分子间距只有 $n^{-1/3}=3.3\times10^{-9}\ \mathrm m$，即分子平均自由飞行约 $18$ 个间距才碰到一次——碰撞极频繁，气体在分子尺度上仍相当稀薄。

这个长度对压强的依赖十分陡：等温地把压强降到 $10^{-3}\ \mathrm{Pa}$，$\lambda$ 增到 $6\ \mathrm m$，已与实验室容器尺度可比，分子主要与器壁碰撞，进入分子流区。输运系数也因此有反直觉的行为：黏度 $\eta\approx\frac13\rho\bar v\lambda$ 中 $\rho\propto p$ 与 $\lambda\propto1/p$ 相消，稀薄气体的黏度与压强无关——这曾是动理论最有力的胜利之一，细节见 [输运过程与相变](transport-phase.md)。

## 6. 真实气体与 van der Waals 方程

理想模型假设分子没有体积、彼此没有吸引，这两条在高压低温下都失效：压缩因子 $Z=\frac{pV_m}{RT}$ 不再等于 $1$。修正的办法是把两条假设各折算成一个参数，其余骨架仍保留理想气体的形式。

!!! abstract "定理 6.1（van der Waals 方程）"
    对 $\nu$ 摩尔气体，

    $$\left(p+\frac{\nu^2a}{V^2}\right)(V-\nu b)=\nu RT,\qquad \left(p+\frac{a}{V_m^2}\right)(V_m-b)=RT, \tag{6.1}$$

    其中 $V_m=V/\nu$，$a$ 度量分子间吸引导致的压强亏损，$b$ 是硬球排除体积。

$b$ 来自硬球不可重叠：一个分子给邻近分子让出的空间是自身体积的 $4$ 倍，故 $b=\frac23N_A\pi d^3$。$a$ 来自吸引力的不对称：气体内部的分子被四周均匀拉扯，净力为零；但离壁面一个力程内的分子只被内部往内拉，撞壁时动量被削掉一部分。撞壁分子数 $\propto n$，每个分子被拉回的动量也 $\propto n$，所以压强亏损正比于 $n^2\propto1/V^2$。

两项修正的竞争可以先看低压极限。把 (6.1) 按 $b/V_m$ 展开，得到维里形式的压缩因子

$$Z=\frac{pV_m}{RT}=1+\frac{1}{V_m}\left(b-\frac{a}{RT}\right)+O\left(V_m^{-2}\right). \tag{6.2}$$

第二维里系数 $b-a/(RT)$ 在 $T_B=a/(Rb)$（**玻意耳温度**）处变号：$T>T_B$ 时 $Z$ 随压强单调增大，硬球排斥占上风；$T<T_B$ 时 $Z$ 先降后升，低压下吸引力占上风。$a$ 与 $b$ 因此不是凑出来的拟合参数，而是能从等温线偏离中测出的两个物理量。

$T>T_c$ 时等温线单调下降；$T<T_c$ 时出现一个极大与一个极小，中间段 $\partial p/\partial V_m>0$ 在力学上不稳定，实际气体在这一段分裂为气液两相。$T=T_c$ 时极值合并，条件 $(\partial p/\partial V_m)_T=0$ 与 $(\partial^2p/\partial V_m^2)_T=0$ 给出临界常数

$$V_{m,c}=3b,\qquad p_c=\frac{a}{27b^2},\qquad T_c=\frac{8a}{27Rb},\qquad Z_c=\frac{p_cV_{m,c}}{RT_c}=\frac38. \tag{6.3}$$

以 $p_c$、$V_{m,c}$、$T_c$ 为单位重写 (6.1)，就得到不含任何物质参数的方程

$$\left(p_r+\frac{3}{v_r^2}\right)(3v_r-1)=8T_r,\qquad p_r=\frac{p}{p_c},\quad v_r=\frac{V_m}{V_{m,c}},\quad T_r=\frac{T}{T_c}. \tag{6.4}$$

所有遵守 (6.1) 的气体都落在同一条曲线上，这就是**对应状态原理**：临界常数只是各自的标度单位，约化之后物质差别消失。实际气体的 $Z_c$ 落在 $0.23\sim0.31$，比 $3/8$ 小，说明「硬球加均匀吸引」只是定性模型；工程上把 $a$ 改成温度的函数（Redlich–Kwong、Peng–Robinson 等）即可大幅改进，临界点附近的行为则留到 [输运过程与相变](transport-phase.md) 讨论。

## 例题

!!! example "例 1.1（氧分子的三种速率）"
    氧气（$M=32\ \mathrm{g/mol}$）处在 $300\ \mathrm K$。求 $v_p$、$\bar v$、$v_{\mathrm{rms}}$ 与平均平动动能，并判断转动是否已解冻。

??? note "解答"
    三个速率都按 $\sqrt{T/M}$ 标度：$v_p=\sqrt{2RT/M}=395\ \mathrm{m/s}$，$\bar v=\sqrt{8RT/\pi M}=446\ \mathrm{m/s}$，$v_{\mathrm{rms}}=\sqrt{3RT/M}=484\ \mathrm{m/s}$，比值 $1:1.128:1.225$ 与 (2.2) 一致。

    平均平动动能只依赖温度：$\bar\varepsilon_k=\frac32kT=6.2\times10^{-21}\ \mathrm J\approx0.039\ \mathrm{eV}$。氧的转动特征温度约 $2\ \mathrm K$，远低于 $300\ \mathrm K$，故转动完全解冻、$i=5$；振动特征温度约 $2.3\times10^3\ \mathrm K$，常温下未激发。$\square$

!!! example "例 2.1（氮气的热容与绝热指数）"
    把氮气视为双原子理想气体，求 $300\ \mathrm K$ 时的 $C_{V,m}$、$C_{p,m}$ 与 $\gamma$；$1$ mol 氮气等容升温 $10\ \mathrm K$ 内能增加多少？误当作单原子气体会差多少？

??? note "解答"
    双原子分子 $i=5$：$C_{V,m}=\frac52R=20.8\ \mathrm{J/(mol\cdot K)}$，$C_{p,m}=\frac72R=29.1\ \mathrm{J/(mol\cdot K)}$，$\gamma=1.40$。等容升温 $\Delta U=C_{V,m}\Delta T=2.5\times8.31\times10\approx208\ \mathrm J$。

    若按单原子 $i=3$：$C_{V,m}=12.5\ \mathrm{J/(mol\cdot K)}$、$\gamma=1.67$、$\Delta U\approx125\ \mathrm J$，比真实值低约 $40\%$。氮气的实测 $\gamma\approx1.40$，正好支持 $i=5$。$\square$

!!! example "例 3.1（空气的平均自由程）"
    空气取 $d=3.7\times10^{-10}\ \mathrm m$、$M=29\ \mathrm{g/mol}$，在 $273\ \mathrm K$、$1.01\times10^5\ \mathrm{Pa}$ 下求数密度、平均自由程与碰撞频率，并把 $\lambda$ 与分子间距比较。

??? note "解答"
    $n=p/kT=1.01\times10^5/(1.38\times10^{-23}\times273)=2.7\times10^{25}\ \mathrm{m^{-3}}$，分子间距 $n^{-1/3}=3.3\times10^{-9}\ \mathrm m$；$\bar v=\sqrt{8RT/\pi M}=447\ \mathrm{m/s}$。

    由 (5.1)：$\lambda=1/(\sqrt2\pi d^2n)=6.1\times10^{-8}\ \mathrm m$，$\bar Z=\bar v/\lambda=7.3\times10^{9}\ \mathrm{s^{-1}}$。$\lambda$ 约为间距的 $18$ 倍：分子每飞 $61\ \mathrm{nm}$ 才碰撞一次，而每秒要碰 $7\times10^9$ 次。$\square$

## 习题

1. 用式 (1.1) 与 (1.2) 写出 $\overline{v^2}$ 的表达式，并求 $273\ \mathrm K$、$1.01\times10^5\ \mathrm{Pa}$ 下氦气（$M=4\ \mathrm{g/mol}$）的数密度与方均根速率，与同温下的氧气比较。
2. 用 $x=v/v_p\gg1$ 时的渐进式估计 $v>3v_p$ 的分子所占比例，并由此说明反应速率为什么对温度极其敏感。
3. 由 (6.3) 与二氧化碳的 $T_c=304\ \mathrm K$、$p_c=7.4\times10^6\ \mathrm{Pa}$ 求 $a$ 与 $b$，再由 $b$ 估计分子直径。

??? note "习题答案"
    **1.** 由 $\bar\varepsilon_k=\frac12m\overline{v^2}=\frac32kT$ 得 $\overline{v^2}=3kT/m=3RT/M$。氦的数密度 $n=p/kT=2.7\times10^{25}\ \mathrm{m^{-3}}$，与空气相同（只依赖 $p$ 与 $T$）；$v_{\mathrm{rms}}=\sqrt{3RT/M}=1.3\times10^3\ \mathrm{m/s}$，比同温氧气的 $462\ \mathrm{m/s}$ 快 $\sqrt8$ 倍，与 $\overline{v^2}\propto1/M$ 一致。

    **2.** 令 $x=v/v_p$，则 $f(x)=\frac{4}{\sqrt\pi}x^2e^{-x^2}$。对大 $x$ 有 $\int_a^\infty x^2e^{-x^2}\mathrm dx=\frac{a}{2}e^{-a^2}+\frac12\int_a^\infty e^{-x^2}\mathrm dx\approx\frac{a}{2}e^{-a^2}\left(1+\frac{1}{2a^2}\right)$，取 $a=3$ 得 $P(v>3v_p)\approx4.4\times10^{-4}$，只有万分之四。但这个比例按 $e^{-E_a/kT}$ 变化：当 $E_a/kT=30$ 时，温度升高 $10\%$ 会使它增大约 $e^{30(1-1/1.1)}\approx15$ 倍，这就是反应速率对温度极敏感的根源。

    **3.** 由 (6.3)：$b=\frac{RT_c}{8p_c}=4.3\times10^{-5}\ \mathrm{m^3/mol}$，$a=\frac{27R^2T_c^2}{64p_c}=0.37\ \mathrm{Pa\cdot m^6/mol^2}$。由 $b=\frac23N_A\pi d^3$ 得 $d=\left(\frac{3b}{2\pi N_A}\right)^{1/3}=3.2\times10^{-10}\ \mathrm m$，与分子直径的独立估计同量级（与临界参数一起提取 $a,b$ 是 van der Waals 方程最实用的用法）。$\square$

## 相关页面

- 先修：[分析力学](../mechanics/analytical-mechanics.md)、[热力学定律与循环](thermodynamics-laws.md)
- 后续：[输运过程与相变](transport-phase.md)：扩散、热导与黏性，相平衡与临界现象
- 延伸：[交换对称性与多电子原子](../quantum/many-electron.md)：Fermi–Dirac 与 Bose–Einstein 分布，麦克斯韦分布的量子推广
- 目录：[热学](index.md)：本模块的知识地图与阅读顺序

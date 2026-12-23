# 近似方法：变分法、WKB 与绝热近似

精确可解的势场只有少数几个，多数问题的能谱与波函数只能近似。本页把三条互不重叠的路线放在一起：标度变分不含小参数，用基态能量上界优化试探函数的尺度；WKB 以 $\hbar\to0$ 为展开参数，给出束缚态量子化条件与隧穿指数；绝热近似处理随外部参数缓慢变化的哈密顿量，并由此得到只依赖路径的 Berry 相位。

!!! tip "前置与后续"
    前置：[变分法](perturbation-scattering-variational.md) 的能量泛函、变分原理与标度变分；[薛定谔方程与一维定态问题](../quantum/schrodinger.md) 的转折点与方势垒；[形式体系与态矢量](formalism.md) 的期望值与时间演化。

    后续：[全同粒子与交换对称](identical-particles.md) 的多体近似；[含时微扰与量子跃迁](time-dependent-perturbation.md) 的缓慢外场与跃迁速率；[密度泛函理论](density-functional-theory.md) 的多电子基态。

## 1. 三种近似的出发点

近似方法的共同前提是把难解的方程换成有控制参数的展开或极值问题。WKB 要求势在德布罗意波长尺度上变化缓慢，展开参数是 $\hbar$；绝热近似要求驱动参数的变化远慢于能级间隙对应的频率；标度变分不含小参数，用试探族的极值给出上界，误差由试探函数与真实基态的距离控制。作为对照，定态微扰的展开参数是矩阵元与能级差之比，在近简并处失效；WKB 在转折点失效；绝热近似在能级接近简并时破坏。

变分法与它们不同：它不含小参数，也不给出逐阶修正，而是给出基态能量的严格上界，误差只能靠试探函数与真实基态的距离判断。以下各节先给结论与适用条件，再给出氦原子、一维势场与自旋进动的具体计算。

本页限于非相对论量子力学；WKB 部分取一维势场，标度变分部分以氦原子为两电子模型。连续谱的散射与含时跃迁分别交给[散射截面与分波分析](perturbation-scattering-cross-section.md) 与[含时微扰与量子跃迁](time-dependent-perturbation.md)。

## 2. 标度变分与氦原子

氦原子的两个电子间排斥 $1/r_{12}$ 无法解析处理，但把核电荷换成可调参数 $Z_e$，就能把“内层电子屏蔽核电荷”的物理装进试探函数。$Z_e$ 的优化只调尺度不调形状，这正是[变分法](perturbation-scattering-variational.md) 的定理 2.1（标度变分）在库仑体系中的应用。

!!! abstract "定理 2.1（氦原子的标度变分上界）"
    采用原子单位 $\hbar=m_e=e=4\pi\varepsilon_0=1$，长度以玻尔半径计，能量以 Hartree 计，$1\ \mathrm{Hartree}=27.21\ \mathrm{eV}$。氦原子（$Z=2$）的哈密顿量为

    $$H=-\frac{\nabla_1^2}{2}-\frac{\nabla_2^2}{2}-\frac{Z}{r_1}-\frac{Z}{r_2}+\frac{1}{r_{12}},\qquad r_{12}=|\boldsymbol r_1-\boldsymbol r_2|.$$

    取单参数试探族 $\psi_{Z_e}(\boldsymbol r_1,\boldsymbol r_2)=\dfrac{Z_e^3}{\pi}e^{-Z_e(r_1+r_2)}$，则

    $$E(Z_e)=Z_e^2-2ZZ_e+\frac{5}{8}Z_e,\qquad \min_{Z_e}E(Z_e)=-\Big(Z-\frac{5}{16}\Big)^2 .$$

    对 $Z=2$，极小点为 $Z_e=27/16=1.6875$，$E_{\min}\simeq-2.848$ Hartree $\simeq-77.5$ eV，比实验值 $-79.0$ eV 高；固定 $Z_e=Z$ 只有 $\simeq-2.75$ Hartree $\simeq-74.8$ eV。

??? note "推导"
    **要证**：$E(Z_e)=Z_e^2-2ZZ_e+\frac58Z_e$，极小点为 $Z_e=Z-\frac{5}{16}$，极小值为 $-(Z-\frac{5}{16})^2$。

    **已知**：定理 2.1 的原子单位与试探函数；电荷 $\zeta$ 的氢样 $1s$ 态满足 $\langle T\rangle=\zeta^2/2$、$\langle1/r\rangle=\zeta$；同电荷的两个氢样 $1s$ 电子间 $\langle1/r_{12}\rangle=\frac58\zeta$；$\psi_{Z_e}$ 是两个单电子函数的乘积。

    **第一步（单电子项）**：每个电子的动能与核吸引分别为 $Z_e^2/2$ 与 $-ZZ_e$，两电子相加得 $Z_e^2-2ZZ_e$。

    **第二步（电子排斥）**：两个 $1s$ 电子间的平均排斥是 $\langle1/r_{12}\rangle=\frac58Z_e$，只随试探电荷增长。

    **第三步（极小化）**：对 $Z_e$ 求导并令其为零，

    $$\frac{\mathrm{d}E}{\mathrm{d}Z_e}=2Z_e-2Z+\frac58=0\quad\Longrightarrow\quad Z_e=Z-\frac{5}{16}.$$

    代回并把含 $Z$ 的一次项与 $\frac58$ 项合并，得 $E_{\min}=-Z_e^2=-(Z-\frac{5}{16})^2$。

    **结论**：一个可调电荷把能量从固定 $Z_e=Z$ 的 $-74.8$ eV 降到 $-77.5$ eV，误差由 $4.2$ eV 缩小到 $1.5$ eV。$\square$

这个单参数上界与实验差约 $1.5$ eV（约 $2\%$），来源是两个电子间的关联：$Z_e$ 只能整体缩放尺度，不能让两个电子各自避开对方。改善的办法是让试探函数含 $r_{12}$ 或增加参数，但结果始终不低于真实基态能量。氢样 $1s$ 形式在原点有尖点、在远处指数衰减，符合[氢原子与角动量](../quantum/hydrogen.md) 中库仑势基态的特征，所以适合作为出发点。

## 3. WKB 近似与量子化条件

当势能在一个德布罗意波长内的变化远小于粒子动能时，波函数仍是“快速振荡的相位乘缓慢变化的包络”。WKB 近似把这一图像写成显式解，并把求解束缚态能谱的问题化为一次定积分。

!!! abstract "定义 3.1（WKB 波函数）"
    设 $p(x)=\sqrt{2m(E-V(x))}$ 为经典动量。在 $E>V$ 的允许区，

    $$\psi(x)\simeq\frac{C}{\sqrt{p(x)}}\exp\Big(\pm\frac{\mathrm{i}}{\hbar}\int^x p(x')\,\mathrm{d}x'\Big).$$

    在 $E<V$ 的禁戒区把 $p$ 换成 $\mathrm{i}|p|$，指数变为实的

    $$\psi(x)\simeq\frac{C}{\sqrt{|p(x)|}}\exp\Big(\pm\frac{1}{\hbar}\int^x |p(x')|\,\mathrm{d}x'\Big).$$

    展开参数是 $\hbar\to0$，适用条件为

    $$\Big|\frac{\mathrm{d}}{\mathrm{d}x}\frac{\hbar}{p(x)}\Big|=\frac{\hbar|p'(x)|}{p^2}\ll1.$$

    它在转折点 $p=0$ 处失效，那里必须改用 Airy 函数的连接公式。

!!! abstract "定理 3.1（WKB 量子化条件）"
    设 $x_1<x_2$ 为束缚运动的两端，$n=1,2,3,\dots$。在 $\hbar\to0$ 的首阶近似下：(1) 两端都是光滑转折点时，允许能量满足

    $$\int_{x_1}^{x_2}p(x)\,\mathrm{d}x\simeq\Big(n-\frac12\Big)\pi\hbar.$$

    (2) 一端是刚性壁时右端为 $(n-\frac14)\pi\hbar$；(3) 两端都是刚性壁时右端为 $n\pi\hbar$。三种情形只差 $\frac{\pi}{4}\hbar$ 的整数倍：两个软转折点的右端为 $(n-\frac12)\pi\hbar$，每把一侧软转折点换成硬壁，右端增加 $\frac{\pi}{4}\hbar$。

??? note "推导"
    **要证**：两端光滑时 $\int_{x_1}^{x_2}p\,\mathrm{d}x\simeq(n-\frac12)\pi\hbar$，并给出硬壁情形的偏移。

    **已知**：定义 3.1 的经典区解；右、左光滑转折点的连接公式分别给出 $\psi\propto p^{-1/2}\sin\theta_R$ 与 $\psi\propto p^{-1/2}\sin\theta_L$，其中

    $$\theta_R=\frac1\hbar\int_x^{x_2}p\,\mathrm{d}x'+\frac{\pi}{4},\qquad \theta_L=\frac1\hbar\int_{x_1}^{x}p\,\mathrm{d}x'+\frac{\pi}{4};$$

    允许区内的解可写成一个正弦，故两端表达式只能相差常数倍。

    **第一步（区分两种匹配）**：$\theta_R+\theta_L=\frac1\hbar\int_{x_1}^{x_2}p\,\mathrm{d}x'+\frac{\pi}{2}$ 与 $x$ 无关；$\theta_R-\theta_L$ 的导数为 $-2p/\hbar\ne0$，随 $x$ 单调变化，不可能是常数倍关系。

    **第二步（解出量子化）**：故只能 $\theta_R+\theta_L=n\pi$，整理得 $\frac1\hbar\int_{x_1}^{x_2}p\,\mathrm{d}x\simeq n\pi-\frac{\pi}{2}$。

    **第三步（硬壁）**：硬壁处 $\psi=0$，不需要连接公式的 $\frac{\pi}{4}$ 相位偏移；把光滑转折点换成硬壁，右端增加 $\frac{\pi}{4}\hbar$，故一端硬壁给 $(n-\frac14)\pi\hbar$，两端硬壁给 $n\pi\hbar$。

    **结论**：首阶近似下每个光滑转折点使量子化条件损失 $\frac{\pi}{4}$ 的相位，硬壁不损失。$\square$

半经典极限下这个条件可以直接核对：对谐振子 $V=\frac12m\omega^2x^2$，积分给出 $E_n\simeq(n-\frac12)\hbar\omega$，与精确谱一致；对宽度为 $a$ 的无限深势阱，两端硬壁给出 $pa=n\pi\hbar$，也回到精确的 $\pi^2n^2\hbar^2/(2ma^2)$。低 $n$ 时必须数对硬壁的数目，否则会丢失 $\frac{\pi}{4}$ 的偏移；$n\gg1$ 时该偏移相对 $n\pi$ 可以忽略。

## 4. 隧穿与透射系数

禁戒区的 WKB 解是实指数，透射概率由指数在垒上的衰减决定。透射系数对垒宽与 $\sqrt{V-E}$ 是指数敏感的，这是扫描隧道显微镜达到原子级分辨率的物理基础。

!!! abstract "定理 4.1（WKB 透射系数）"
    设能量为 $E$ 的粒子自左侧入射，经典禁戒区为 $a<x<b$，$|p(x)|=\sqrt{2m(V(x)-E)}$，并设垒“高而宽”，$e^{-2\gamma}\ll1$。则透射概率

    $$T\simeq e^{-2\gamma},\qquad \gamma=\frac1\hbar\int_a^b\sqrt{2m\big(V(x)-E\big)}\,\mathrm{d}x.$$

    对垒高 $V_0>E$、宽 $L$ 的方垒，精确解为 $T=\big[1+\frac{V_0^2\sinh^2\kappa L}{4E(V_0-E)}\big]^{-1}$，$\kappa=\sqrt{2m(V_0-E)}/\hbar$，其指数因子与 WKB 结果相同，前置因子不同。

??? note "推导"
    **要证**：$T\simeq e^{-2\gamma}$，其中 $\gamma$ 是垒上 $|p|$ 对长度的积分除以 $\hbar$。

    **已知**：垒外为自由区，左侧 $\psi=Ae^{\mathrm{i}kx}+Be^{-\mathrm{i}kx}$、右侧 $\psi=Fe^{\mathrm{i}kx}$；垒内 WKB 解为两项 $|p|^{-1/2}\exp(\pm\frac1\hbar\int_a^x|p|)$；垒高而宽时增长项系数可忽略；概率流给出 $T=|F|^2/|A|^2$。

    **第一步（垒内衰减）**：只保留衰减项，振幅从 $a$ 走到 $b$ 时乘以 $\exp(-\frac1\hbar\int_a^b|p|\,\mathrm{d}x)=e^{-\gamma}$。

    **第二步（边界匹配）**：在 $a$、$b$ 两侧要求波函数与导数连续，匹配只给出 $\sqrt{p}$ 的比值与 $O(1)$ 的因子，它们不含指数中的小量。

    **第三步（平方并核对）**：$T=|F/A|^2\simeq e^{-2\gamma}$。方垒精确式在 $\kappa L\gg1$ 时利用 $\sinh\kappa L\simeq\frac12e^{\kappa L}$，得 $T\simeq\frac{16E(V_0-E)}{V_0^2}e^{-2\kappa L}$，指数与 $\gamma=\kappa L$ 一致。

    **结论**：WKB 正确给出隧穿的指数律，前置因子需另行计算；比较不同垒的相对隧穿率可靠。$\square$

适用条件是 $e^{-2\gamma}\ll1$ 且势垒内部满足定义 3.1 的缓慢变化条件；若垒太窄或太低，指数前因子与连接区不可忽略，绝对透射率应改用精确解或数值积分。

## 5. 绝热近似与 Berry 相位

若哈密顿量随外部参数缓慢变化，系统会跟上瞬时本征态：从第 $n$ 个本征态出发，到 $O(T_i/T_e)$ 为止仍留在第 $n$ 个瞬时本征态上。相位分成随能量累积的动力学相位和只依赖参数空间路径的几何相位；后者在闭合回路上与相位约定无关。

!!! abstract "定理 5.1（绝热定理）"
    设 $H(t)=H(\boldsymbol R(t))$ 的瞬时谱全程离散且非简并，$H(t)|n(t)\rangle=E_n(t)|n(t)\rangle$。若参数变化的特征时间 $T_e$ 满足 $T_e\gg T_i=\hbar/\min_{m\ne n}|E_m-E_n|$，则从 $|n(0)\rangle$ 出发的系统到 $O(T_i/T_e)$ 为止为

    $$|\Psi(t)\rangle\simeq e^{\mathrm{i}\theta_n(t)}e^{\mathrm{i}\gamma_n(t)}|n(t)\rangle,\qquad \theta_n(t)=-\frac1\hbar\int_0^tE_n(t')\,\mathrm{d}t'.$$

    $\theta_n$ 是**动力学相位**，$\gamma_n$ 是**几何相位**。等价的判据是 $|\langle m|\partial_tH|n\rangle|\ll|E_m-E_n|^2/\hbar$（$m\ne n$）：能隙越大、哈密顿量变得越慢，绝热近似越好。

!!! abstract "定理 5.2（Berry 相位）"
    在定理 5.1 的设置下，归一化瞬时本征态的几何相位为

    $$\gamma_n(T)=\mathrm{i}\int_0^T\langle n(t)|\partial_t n(t)\rangle\,\mathrm{d}t=\mathrm{i}\oint_C\langle n(\boldsymbol R)|\nabla_{\boldsymbol R}n(\boldsymbol R)\rangle\cdot \mathrm{d}\boldsymbol R.$$

    沿闭合回路 $C$ 的 $\gamma_n$ 与 $|n\rangle$ 的相位约定无关，称为 **Berry 相位**。对自旋 $1/2$ 处于大小不变、方向绕 $z$ 轴扫出张角 $\alpha$ 的锥面的磁场中的情形（$H=\frac{e}{m}\boldsymbol B\cdot\boldsymbol S$，$e>0$ 为元电荷、$m$ 为电子质量），自旋沿 $\boldsymbol B$ 与逆 $\boldsymbol B$ 的态分别获得 $\gamma_\pm=\mp\frac12\Omega$，其中 $\Omega=2\pi(1-\cos\alpha)$ 是回路张成的立体角。

??? note "证明"
    **要证**：$\dot\gamma_n=\mathrm{i}\langle n|\partial_t n\rangle$；闭合回路上它与相位约定无关；自旋 $1/2$ 情形给出 $\gamma_\pm=\mp\Omega/2$。

    **已知**：定理 5.1 的绝热形式；$\mathrm{i}\hbar\partial_t|\Psi\rangle=H|\Psi\rangle$ 与 $H|n\rangle=E_n|n\rangle$；归一化使 $\langle n|\partial_t n\rangle$ 为纯虚数，且 $\dot\theta_n=-E_n/\hbar$。

    **第一步（代入方程）**：对 $|\Psi\rangle=e^{\mathrm{i}\theta}e^{\mathrm{i}\gamma}|n(t)\rangle$ 求导，代入薛定谔方程并用 $\dot\theta=-E_n/\hbar$ 消去能量项，得

    $$-\hbar\dot\gamma|n\rangle+\mathrm{i}\hbar|\partial_t n\rangle=0.$$

    **第二步（投影）**：左乘 $\langle n|$，得 $\dot\gamma=\mathrm{i}\langle n|\partial_t n\rangle$，积分即第一式；把时间导数换成 $\nabla_{\boldsymbol R}$ 与 $\dot{\boldsymbol R}$ 得闭合回路形式。

    **第三步（规范不变性与实例）**：作 $|n\rangle\to e^{\mathrm{i}\lambda(\boldsymbol R)}|n\rangle$ 时，$\mathrm{i}\langle n|\nabla_{\boldsymbol R}n\rangle\to\mathrm{i}\langle n|\nabla_{\boldsymbol R}n\rangle-\nabla_{\boldsymbol R}\lambda$，而单值 $\lambda$ 的闭合回路积分为零，故 $\gamma_n$ 不变。取自旋 $1/2$ 沿 $\boldsymbol B$ 的态 $\chi_+=\big(\cos\frac\alpha2,e^{\mathrm{i}\varphi}\sin\frac\alpha2\big)$，$\varphi$ 绕一周，则

    $$\mathrm{i}\langle\chi_+|\partial_\varphi\chi_+\rangle=-\sin^2\frac\alpha2=-\frac{1-\cos\alpha}{2},$$

    积出 $\gamma_+=-\pi(1-\cos\alpha)=-\Omega/2$，$\chi_-$ 取相反号。

    **结论**：几何相位是瞬时本征态沿参数空间路径累积的相位，闭合回路上可观测，且只依赖路径形状而不依赖走完路径所需的时间。$\square$

自旋 $1/2$ 的矩阵表示与 $S_z$ 本征态记号见[角动量与对称性](angular-momentum.md)。沿同一回路改变扫过速度时 $\gamma_n$ 不变、只改变 $\theta_n$，所以两者可由不同转速下的干涉实验分离。绝热条件要求能隙不闭合；若 $E_m(t)=E_n(t)$ 在某处相交，Berry 联络在该点奇异，必须改用简并子空间内的非阿贝尔规范场。自旋 $1/2$ 模型中能隙为 $\hbar eB/m$，故判据化为转动角频率 $\omega\ll eB/m$。参数变化与能隙可比时绝热定理失效，应改用[含时微扰与量子跃迁](time-dependent-perturbation.md) 的一阶跃迁振幅。

## 6. 近似层级与失效判据

三条路线的误差控制方式不同。标度变分给出严格上界，没有阶数可标，精度取决于试探函数是否含真实基态的尖点、节点与渐近尾；氦原子的误差约 $1.5$ eV 来自缺少 $r_{12}$ 关联。WKB 以 $\hbar\to0$ 为小参数，在转折点附近失效，量子化条件对低 $n$ 靠连接公式补正，隧穿的指数律还要求 $e^{-2\gamma}\ll1$。绝热近似以 $T_i/T_e\ll1$ 为小参数，能级简并或交叉处失效，此时几何相位升级为非阿贝尔形式。

同一页的三种近似可以互相校验：谐振子与无限深势阱中，WKB 量子化条件分别回到精确的 $(n-\frac12)\hbar\omega$ 与 $\pi^2n^2\hbar^2/(2ma^2)$；氢样 $1s$ 试探函数在标度变分中给出精确的基态能量；自旋进动的几何相位只依赖立体角，与转速无关。本页的近似等式一律用 $\simeq$ 标出，并注明其展开参数或适用极限。

## 例题

!!! example "例 1（无限深势阱的三角试探函数）"
    宽为 $a$ 的无限深势阱中取“三角形”试探函数

    $$\psi(x)=\begin{cases}Ax, & 0\le x\le a/2,\\ A(a-x), & a/2\le x\le a,\\ 0, & \text{其它},\end{cases}\qquad A=\frac2a\sqrt{\frac3a},$$

    估计基态能量，并与精确值 $\pi^2\hbar^2/(2ma^2)$ 比较。

??? note "解答"
    阱内 $V=0$，故 $\langle H\rangle=\langle T\rangle$。$\psi'$ 分段常数，$\psi''=A\delta(x)-2A\delta(x-a/2)+A\delta(x-a)$，结合 $\psi(0)=\psi(a)=0$ 得

    $$\langle H\rangle=-\frac{\hbar^2}{2m}\int\psi\psi''\,\mathrm{d}x=\frac{\hbar^2A^2a}{2m}=\frac{6\hbar^2}{ma^2}=\frac{12\hbar^2}{2ma^2}.$$

    与精确值之比为 $12/\pi^2\simeq1.216$，上界高出基态 $21.6\%$。真实基态光滑，三角形在 $x=a/2$ 处有尖点，$\psi'$ 的跳变把动能算大了。

!!! example "例 2（场致发射的隧穿指数）"
    金属电子在外电场下穿过三角形势垒，近似取 $V(x)=V_0-eFx$（$x>0$，$e>0$ 为元电荷），$V_0$ 为功函数。取 $V_0-E=4.5$ eV、$F=5.0\times10^9$ V/m，估算透射概率的指数因子。

??? note "解答"
    禁戒区从 $x=0$ 到 $x_0=(V_0-E)/(eF)$，$|p|=\sqrt{2m(V_0-E-eFx)}$。令 $u=V_0-E-eFx$，$\mathrm{d}x=-\mathrm{d}u/(eF)$，由定理 4.1

    $$\gamma=\frac1\hbar\int_0^{x_0}\sqrt{2m u}\,\frac{\mathrm{d}u}{eF}=\frac{2\sqrt{2m}\,(V_0-E)^{3/2}}{3\hbar eF}.$$

    取 $eF=1.60\times10^{-19}\times5.0\times10^9=8.0\times10^{-10}$ N、$V_0-E=7.2\times10^{-19}$ J，得 $\gamma\simeq6.5$，

    $$T\simeq e^{-13}\simeq2\times10^{-6}.$$

    电场加倍时 $\gamma$ 减半，$T$ 增至 $e^{-6.5}\simeq1.5\times10^{-3}$，约 $10^3$ 倍。指数敏感性来自 $\gamma\propto F^{-1}$，这是场致发射与扫描隧道显微镜的工作基础。

## 习题

1. 用硬壁加光滑转折点的量子化条件求线性势 $V(x)=kx$（$x>0$，$x<0$ 处 $V=\infty$）的能级，并与 Airy 函数零点给出的精确能级比较前三个。
2. 同一磁场回路下，比较自旋沿 $\boldsymbol B$ 与逆 $\boldsymbol B$ 两个态的动力学相位与几何相位，说明如何用相位之和与差分离这两部分。

??? note "习题答案"
    **1.** 硬壁在 $x=0$，转折点 $x_2=E/k$，$p=\sqrt{2m(E-kx)}$，故

    $$\int_0^{E/k}\sqrt{2m(E-kx)}\,\mathrm{d}x=\frac{2\sqrt{2m}}{3k}E^{3/2}\simeq\Big(n-\frac14\Big)\pi\hbar,$$

    即 $E_n\simeq\big[\frac{3\pi k\hbar}{2\sqrt{2m}}(n-\frac14)\big]^{2/3}$。记 $z_n$ 为 $\mathrm{Ai}(-z)$ 的第 $n$ 个零点，精确能级为 $E_n^{\mathrm{ex}}=(\hbar^2k^2/2m)^{1/3}z_n$；WKB 对应 $z_n^{\mathrm{WKB}}=[\frac{3\pi}{2}(n-\frac14)]^{2/3}$。$z_n=2.338,4.088,5.521$ 对应 WKB 值 $2.321,4.082,5.517$，相对偏差均小于 $1\%$。

    **2.** 动力学相位 $\theta_\pm=-\frac1\hbar\int E_\pm\,\mathrm{d}t$，且 $E_+=-E_-$，故绕一周后 $\theta_++\theta_-=0$、$\theta_+-\theta_-=-\frac2\hbar\int|E_+|\,\mathrm{d}t$，只依赖周期。几何相位 $\gamma_\pm=\mp\frac12\Omega$ 给出 $\gamma_++\gamma_-=0$、$\gamma_+-\gamma_-=-\Omega$，与转速无关。记总相位 $\Phi_\pm=\theta_\pm+\gamma_\pm$，则 $\Phi_++\Phi_-=0$；$\Phi_+-\Phi_-=(\theta_+-\theta_-)+(\gamma_+-\gamma_-)$ 同时含两部分，但前项随周期线性变化、后项与转速无关。改变转速重复测量，直线斜率给出动力学部分，截距给出 $-\Omega$。

## 相关页面

- 概览：[定态微扰与散射](perturbation-scattering.md)——本页所属三页的总览。
- 前置：[变分法](perturbation-scattering-variational.md)——能量泛函、变分原理与标度变分的完整推导。
- 数学工具：[特殊函数](../../math/math-physics/special-functions.md)——Airy 函数与 WKB 渐近展开。
- 平行主题：[对称性与守恒律](symmetry-conservation.md)——绝热过程中哪些量子数仍是好量子数。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。

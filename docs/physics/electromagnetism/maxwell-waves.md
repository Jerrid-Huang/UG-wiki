# 麦克斯韦方程组与电磁波：位移电流、平面波与能量输运

静电场与稳恒磁场各自满足高斯定理与环流定理，但只要电荷或电流随时间变化，安培环路定理就与电荷守恒冲突。本页说明麦克斯韦如何用位移电流修补这一冲突，得到统一的方程组，再由方程组导出电磁波，讨论平面波的性质、能量的输运，以及导体对电磁波的衰减与波谱划分。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)、[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)、[电磁感应与暂态过程](induction-transients.md)（涡旋电场）、[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)（$\varepsilon,\mu$ 与宏观方程组）
    - 后续：[电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md)、[波导与谐振腔](waveguides.md)、[光的特性](../quantum/light.md)（干涉、衍射与偏振）、[波粒二象性](../quantum/wave-particle.md)；波动方程的解法见[数学物理方程](../../math/math-physics/pde-modeling.md)

## 1. 位移电流与安培-麦克斯韦定律

!!! abstract "定义 1.1（位移电流）"
    把安培环路定理用于正在充电的电容器回路会出问题：以穿过导线的曲面计算时环流为 $\mu_0I$，以穿过极板间隙的曲面计算时面内无传导电流、环流为零——同一回路给出两个结果，说明定理在非稳恒情形不完整。麦克斯韦补入

    $$\boldsymbol j_d=\frac{\partial\boldsymbol D}{\partial t},\qquad I_d=\int_S\boldsymbol j_d\cdot d\boldsymbol S,$$

    称为**位移电流密度**与**位移电流**（displacement current）；真空中 $\boldsymbol j_d=\varepsilon_0\dfrac{\partial\boldsymbol E}{\partial t}$。位移电流不是电荷的移动，而是电位移（电场）的变化；它的引入使“变化的电场”也成为磁场的源。

!!! abstract "定理 1.1（安培-麦克斯韦定律）"
    磁场沿闭合路径的环流由传导电流与位移电流共同决定：

    $$\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0\Big(I_0+\varepsilon_0\frac{d\Phi_e}{dt}\Big),\qquad \nabla\times\boldsymbol B=\mu_0\boldsymbol j+\mu_0\varepsilon_0\frac{\partial\boldsymbol E}{\partial t},$$

    右端两项之和称为**全电流**。介质中应改用磁场强度与电位移表述：$\nabla\times\boldsymbol H=\boldsymbol j+\dfrac{\partial\boldsymbol D}{\partial t}$。

!!! abstract "定理 1.2（与电荷守恒的相容性）"
    安培-麦克斯韦定律与高斯定理联合起来自动给出电荷守恒；若缺少位移电流项，则只有当电流稳恒（$\nabla\cdot\boldsymbol j=0$）时两式才自洽。

??? note "证明"
    **要证**：由 $\nabla\times\boldsymbol B=\mu_0\boldsymbol j+\mu_0\varepsilon_0\partial\boldsymbol E/\partial t$ 与 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$ 可推出连续性方程；删去位移电流项后只在稳恒时自洽。

    **已知**：(1) 安培-麦克斯韦定律的微分形式（定理 1.1）；(2) 高斯定理的微分形式 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$；(3) 连续性方程 $\partial\rho/\partial t+\nabla\cdot\boldsymbol j=0$（见[稳恒电流与磁场](magnetostatics.md)定理 1.1）；(4) 任意矢量场旋度的散度为零：$\nabla\cdot(\nabla\times\boldsymbol B)=0$。

    **第一步**（取散度）：对 (1) 两端取散度，左端由 (4) 为零。

    **第二步**（代入高斯定理）：右端为 $\mu_0\nabla\cdot\boldsymbol j+\mu_0\varepsilon_0\dfrac{\partial}{\partial t}(\nabla\cdot\boldsymbol E)$，用 (2) 替换后等于 $\mu_0\Big(\nabla\cdot\boldsymbol j+\dfrac{\partial\rho}{\partial t}\Big)$，为零即 (3)。

    **第三步**（反例）：若删去位移电流项，(1) 变为 $\nabla\times\boldsymbol B=\mu_0\boldsymbol j$，取散度得 $\nabla\cdot\boldsymbol j=0$，与 (3) 联立要求 $\partial\rho/\partial t=0$；在充电电容器的极板间隙中 $\partial\rho/\partial t\ne0$，矛盾正好出现。

    **结论**：位移电流项是使安培环路定理在非稳恒情形自洽的唯一补充，所需的大小由电荷守恒唯一确定。$\square$

## 2. 麦克斯韦方程组

!!! abstract "定义 2.1（真空中的麦克斯韦方程组：积分形式）"
    设 $q$、$I_0$ 分别为闭合曲面（或回路所围曲面）内的自由电荷与传导电流，$\Phi_e$、$\Phi_B$ 为对应的电通量与磁通量，则

    $$\begin{aligned}\oint_S\boldsymbol E\cdot d\boldsymbol S&=\frac{q}{\varepsilon_0},&\oint_S\boldsymbol B\cdot d\boldsymbol S&=0,\\\oint_L\boldsymbol E\cdot d\boldsymbol l&=-\frac{d\Phi_B}{dt},&\oint_L\boldsymbol B\cdot d\boldsymbol l&=\mu_0I_0+\mu_0\varepsilon_0\frac{d\Phi_e}{dt}.\end{aligned}$$

    四式依次称为高斯定理、磁场高斯定理、法拉第电磁感应定律与安培-麦克斯韦定律；它们分别只含电场、只含磁场、两场耦合各一式，前两式描述场的有源性，后两式描述场的环流性。

!!! abstract "定义 2.2（微分形式与本构关系）"
    把积分形式用于无限小回路与曲面（散度定理与斯托克斯定理），得

    $$\nabla\cdot\boldsymbol E=\frac{\rho}{\varepsilon_0},\quad \nabla\cdot\boldsymbol B=0,\quad \nabla\times\boldsymbol E=-\frac{\partial\boldsymbol B}{\partial t},\quad \nabla\times\boldsymbol B=\mu_0\boldsymbol j+\mu_0\varepsilon_0\frac{\partial\boldsymbol E}{\partial t}.$$

    介质中把 $\varepsilon_0,\mu_0$ 换成 $\varepsilon,\mu$，并补充**本构关系** $\boldsymbol D=\varepsilon\boldsymbol E$、$\boldsymbol B=\mu\boldsymbol H$、$\boldsymbol j=\sigma\boldsymbol E$，方程组才封闭。

四个方程的分工可以这样记：

| 方程 | 名称 | 物理内容 |
| :--- | :--- | :--- |
| $\oint_S\boldsymbol E\cdot d\boldsymbol S=q/\varepsilon_0$ | 高斯定理 | 电荷是电场的源，电场线起于正电荷、终于负电荷 |
| $\oint_S\boldsymbol B\cdot d\boldsymbol S=0$ | 磁场高斯定理 | 没有磁单极子，磁感线闭合 |
| $\oint_L\boldsymbol E\cdot d\boldsymbol l=-d\Phi_B/dt$ | 法拉第定律 | 变化的磁场产生涡旋电场 |
| $\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0(I_0+\varepsilon_0d\Phi_e/dt)$ | 安培-麦克斯韦定律 | 电流与变化的电场产生磁场 |

在两种介质的分界面上，把积分形式用于扁盒面与矩形回路可得 $E_{1t}=E_{2t}$、$D_{1n}-D_{2n}=\sigma_0$、$B_{1n}=B_{2n}$、$H_{1t}-H_{2t}=K_0$（$\boldsymbol n$ 由介质 2 指向介质 1，$\sigma_0$ 为自由面电荷密度、$K_0$ 为自由面电流线密度）；这些条件与方程一起决定反射与折射。

## 3. 电磁波方程

!!! abstract "定理 3.1（真空中的电磁波方程）"
    在无电荷、无电流的自由空间中，电场与磁场各自满足齐次波动方程

    $$\nabla^2\boldsymbol E=\frac{1}{c^2}\frac{\partial^2\boldsymbol E}{\partial t^2},\qquad \nabla^2\boldsymbol B=\frac{1}{c^2}\frac{\partial^2\boldsymbol B}{\partial t^2},\qquad c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}\approx2.998\times10^8\ \mathrm{m/s}.$$

    这一波速与真空光速一致，正是“光是电磁波”的定量依据。

??? note "证明"
    **要证**：真空中 $\boldsymbol E$、$\boldsymbol B$ 各满足以 $c=1/\sqrt{\mu_0\varepsilon_0}$ 为波速的波动方程。

    **已知**：(1) 真空麦克斯韦方程组（定义 2.2），其中 $\rho=0$、$\boldsymbol j=0$；(2) 矢量恒等式 $\nabla\times(\nabla\times\boldsymbol A)=\nabla(\nabla\cdot\boldsymbol A)-\nabla^2\boldsymbol A$；(3) 二阶偏导数可交换次序。

    **第一步**（对法拉第定律取旋度）：由 $\nabla\times\boldsymbol E=-\partial\boldsymbol B/\partial t$ 得 $\nabla\times(\nabla\times\boldsymbol E)=-\dfrac{\partial}{\partial t}(\nabla\times\boldsymbol B)$。

    **第二步**（化简左端）：由 (2) 左端等于 $\nabla(\nabla\cdot\boldsymbol E)-\nabla^2\boldsymbol E$；真空中 $\nabla\cdot\boldsymbol E=0$，故为 $-\nabla^2\boldsymbol E$。

    **第三步**（化简右端）：由安培-麦克斯韦定律（$\boldsymbol j=0$）得 $\nabla\times\boldsymbol B=\mu_0\varepsilon_0\dfrac{\partial\boldsymbol E}{\partial t}$，故右端为 $-\mu_0\varepsilon_0\dfrac{\partial^2\boldsymbol E}{\partial t^2}$。

    **第四步**（比较两端）：$-\nabla^2\boldsymbol E=-\mu_0\varepsilon_0\dfrac{\partial^2\boldsymbol E}{\partial t^2}$，即 $\nabla^2\boldsymbol E=\dfrac{1}{c^2}\dfrac{\partial^2\boldsymbol E}{\partial t^2}$，其中 $c=1/\sqrt{\mu_0\varepsilon_0}$。

    **第五步**（磁场）：对安培-麦克斯韦定律取旋度，代入同一个矢量恒等式并用 $\nabla\cdot\boldsymbol B=0$ 消去散度项、用 $\nabla\times\boldsymbol E=-\partial\boldsymbol B/\partial t$ 消去旋度项，得 $\nabla^2\boldsymbol B=\dfrac{1}{c^2}\dfrac{\partial^2\boldsymbol B}{\partial t^2}$。

    **结论**：两场满足同一波速的波动方程，$c=1/\sqrt{\mu_0\varepsilon_0}=2.998\times10^8\ \mathrm{m/s}$。$\square$

!!! abstract "定理 3.2（介质中的波速与折射率）"
    线性均匀介质中电磁波的速度为

    $$v=\frac{1}{\sqrt{\mu\varepsilon}}=\frac{c}{n},\qquad n=\sqrt{\varepsilon_r\mu_r},$$

    对非磁性介质 $\mu_r\approx1$，故 $n\approx\sqrt{\varepsilon_r}$。介质的电容率随频率变化（色散），因此 $n$ 也是频率的函数，这解释了棱镜的分光。

## 4. 平面电磁波的性质

!!! abstract "定义 4.1（平面波与偏振）"
    若某时刻场量在垂直于传播方向的平面上处处相同，则称**平面波**（plane wave）。沿 $z$ 方向传播的单色平面波可写为

    $$\boldsymbol E=\boldsymbol E_0\cos(kz-\omega t+\varphi_0),\qquad k=\frac{2\pi}{\lambda},\ \omega=2\pi\nu,\ v=\frac{\omega}{k},$$

    并把 $\boldsymbol E_0$ 的方向称为**偏振方向**（$\boldsymbol E_0$ 固定不变时为线偏振）。把 $kz-\omega t$ 换成 $\boldsymbol k\cdot\boldsymbol r-\omega t$ 即得沿任意方向 $\boldsymbol k$ 传播的平面波。

!!! abstract "定理 4.1（横波性与场量关系）"
    自由空间中的平面电磁波满足：(1) $\boldsymbol E\perp\boldsymbol k$、$\boldsymbol B\perp\boldsymbol k$，即电磁波是横波；(2) $\boldsymbol E\perp\boldsymbol B$，且 $\boldsymbol E\times\boldsymbol B$ 指向传播方向；(3) $E=vB$（真空中 $E=cB$），两场同相位。

??? note "证明"
    **要证**：上述三条。

    **已知**：(1) $\nabla\cdot\boldsymbol E=0$、$\nabla\cdot\boldsymbol B=0$（定义 2.2）；(2) 平面波 $\boldsymbol E=\boldsymbol E_0\cos(\boldsymbol k\cdot\boldsymbol r-\omega t)$（定义 4.1）；(3) 法拉第定律 $\nabla\times\boldsymbol E=-\partial\boldsymbol B/\partial t$。

    **第一步**（横波性）：因 $\partial_x\cos(\boldsymbol k\cdot\boldsymbol r-\omega t)=-k_x\sin(\cdot)$，有 $\nabla\cdot\boldsymbol E=-(\boldsymbol k\cdot\boldsymbol E_0)\sin(\cdot)$；它对任意位置、时刻为零只可能因为 $\boldsymbol k\cdot\boldsymbol E_0=0$，即 $\boldsymbol E\perp\boldsymbol k$；把 $\boldsymbol E$ 换成 $\boldsymbol B$ 并对 $\nabla\cdot\boldsymbol B=0$ 重复这一步计算，得 $\boldsymbol k\cdot\boldsymbol B_0=0$，即 $\boldsymbol B\perp\boldsymbol k$。

    **第二步**（两场正交）：用同一个偏导数公式算出 $\nabla\times\boldsymbol E=-(\boldsymbol k\times\boldsymbol E_0)\sin(\cdot)$，而 $-\partial\boldsymbol B/\partial t=-\omega\boldsymbol B_0\sin(\cdot)$，两者相等即 $\boldsymbol k\times\boldsymbol E_0=\omega\boldsymbol B_0$。叉积垂直于两个因子，故 $\boldsymbol B\perp\boldsymbol k$ 且 $\boldsymbol B\perp\boldsymbol E$。

    **第三步**（大小与方向）：对第二步取模，$kE_0=\omega B_0$，即 $E_0=vB_0$；再把 $\boldsymbol B_0=\frac{1}{\omega}\boldsymbol k\times\boldsymbol E_0$ 代入 $\boldsymbol E_0\times\boldsymbol B_0$，用矢量公式 $\boldsymbol E\times(\boldsymbol k\times\boldsymbol E)=\boldsymbol kE^2-\boldsymbol E(\boldsymbol k\cdot\boldsymbol E)=\boldsymbol kE^2$（末步用了 $\boldsymbol E\perp\boldsymbol k$），知 $\boldsymbol E\times\boldsymbol B$ 沿 $\boldsymbol k$ 方向，三矢量构成右手系。

    **第四步**（相位）：两场由同一个 $\cos(\boldsymbol k\cdot\boldsymbol r-\omega t)$ 决定，故同时达到最大、同时为零，即同相。

    **结论**：平面电磁波是横波，$\boldsymbol E\perp\boldsymbol B\perp\boldsymbol k$ 成右手系，$E=vB$。$\square$

由于 $\boldsymbol E\perp\boldsymbol k$，横波只有两个独立的偏振方向；自然光是大量偏振方向随机叠加的结果，而线偏振、圆偏振与椭圆偏振都是这两个方向的固定相位组合。横波性还带来一个直接推论：纵波（如声波）能通过流体传播，电磁波却不能——等离子体的截止频率之上才能透射，正是横波性加上“场推动的电荷反过来屏蔽场”的结果。

## 5. 电磁能量与坡印廷矢量

!!! abstract "定义 5.1（能量密度与坡印廷矢量）"
    电磁场的能量密度是电场能与磁场能之和

    $$u=\frac12\Big(\varepsilon_0E^2+\frac{B^2}{\mu_0}\Big),$$

    单位时间通过单位垂直面积输运的能量，由**坡印廷矢量**（Poynting vector）描述

    $$\boldsymbol S=\frac{1}{\mu_0}\boldsymbol E\times\boldsymbol B,$$

    单位 $\mathrm{W/m^2}$，方向即能量流动的方向；介质中 $\boldsymbol S=\boldsymbol E\times\boldsymbol H$。$\boldsymbol S$ 与 $u$ 都不依赖“能量储存在哪里”的直观图像，只由场量决定。

!!! abstract "定理 5.1（电磁能量守恒）"
    对任意固定体积 $V$（边界为闭合面 $S$，外法向），场能的减少率等于流出边界的能流与场对电荷做功的功率之和：

    $$-\frac{d}{dt}\int_Vu\,dV=\oint_S\boldsymbol S\cdot d\boldsymbol S+\int_V\boldsymbol j\cdot\boldsymbol E\,dV .$$

    右端末项的负值 $-\boldsymbol j\cdot\boldsymbol E$ 是场对电荷做正功（如焦耳热）时能量的去向，故该式是电磁场的能量守恒定律。

??? note "证明"
    **要证**：上式成立。

    **已知**：(1) $u=\frac12\big(\varepsilon_0E^2+B^2/\mu_0\big)$、$\boldsymbol S=\boldsymbol E\times\boldsymbol B/\mu_0$（定义 5.1）；(2) 真空麦克斯韦方程组（定义 2.2）；(3) 恒等式 $\nabla\cdot(\boldsymbol E\times\boldsymbol B)=\boldsymbol B\cdot(\nabla\times\boldsymbol E)-\boldsymbol E\cdot(\nabla\times\boldsymbol B)$ 与散度定理。

    **第一步**（对 $u$ 求时间导数）：$-\dfrac{\partial u}{\partial t}=-\varepsilon_0\boldsymbol E\cdot\dfrac{\partial\boldsymbol E}{\partial t}-\dfrac{1}{\mu_0}\boldsymbol B\cdot\dfrac{\partial\boldsymbol B}{\partial t}$。

    **第二步**（代入两方程）：由 $\dfrac{\partial\boldsymbol B}{\partial t}=-\nabla\times\boldsymbol E$ 与 $\varepsilon_0\dfrac{\partial\boldsymbol E}{\partial t}=\dfrac{1}{\mu_0}\nabla\times\boldsymbol B-\boldsymbol j$ 代入，得 $-\dfrac{\partial u}{\partial t}=\dfrac{\boldsymbol B\cdot(\nabla\times\boldsymbol E)-\boldsymbol E\cdot(\nabla\times\boldsymbol B)}{\mu_0}+\boldsymbol j\cdot\boldsymbol E$。

    **第三步**（合并为散度）：由 (3)，前两项等于 $\nabla\cdot\dfrac{\boldsymbol E\times\boldsymbol B}{\mu_0}=\nabla\cdot\boldsymbol S$，故 $-\dfrac{\partial u}{\partial t}=\nabla\cdot\boldsymbol S+\boldsymbol j\cdot\boldsymbol E$。

    **第四步**（积分）：对 $V$ 积分左端得 $-\dfrac{d}{dt}\int_Vu\,dV$，右端第一项用散度定理化为 $\oint_S\boldsymbol S\cdot d\boldsymbol S$，即得要证式。

    **结论**：$\oint_S\boldsymbol S\cdot d\boldsymbol S$ 确实是流出 $V$ 的能流，$\boldsymbol S$ 就是能流密度。$\square$

!!! abstract "定理 5.2（平面波的能量输运）"
    平面电磁波中电场能与磁场能相等，能流密度等于能量密度乘波速：

    $$u=\frac{B^2}{\mu_0}=\varepsilon_0E^2,\qquad |\boldsymbol S|=cu=\varepsilon_0cE^2 .$$

    对简谐波取时间平均，$\langle S\rangle=\frac12\varepsilon_0cE_0^2$；辐射对全吸收表面的压强为 $p=\langle S\rangle/c$，对全反射表面为 $p=2\langle S\rangle/c$。

??? note "证明"
    **要证**：$u=\varepsilon_0E^2$、$|\boldsymbol S|=cu$。

    **已知**：(1) $\boldsymbol S=\boldsymbol E\times\boldsymbol B/\mu_0$、$u=\frac12\big(\varepsilon_0E^2+B^2/\mu_0\big)$（定义 5.1）；(2) $E=cB$（定理 4.1）；(3) $c^2=1/(\mu_0\varepsilon_0)$（定理 3.1）。

    **第一步**（能流）：由 $\boldsymbol E\perp\boldsymbol B$ 得 $|\boldsymbol S|=EB/\mu_0$；再用 (2) 把 $E$ 换成 $B$，得 $|\boldsymbol S|=cB^2/\mu_0$。

    **第二步**（能量密度）：$u=\frac12\varepsilon_0c^2B^2+\dfrac{B^2}{2\mu_0}$，由 $\varepsilon_0c^2=1/\mu_0$ 得 $u=\dfrac{B^2}{2\mu_0}+\dfrac{B^2}{2\mu_0}=\dfrac{B^2}{\mu_0}$，即电场能与磁场能各占一半。

    **第三步**（比较）：$|\boldsymbol S|=cB^2/\mu_0=cu$；以 $B=E/c$ 代入 $u$ 得 $u=\varepsilon_0E^2$。

    **结论**：$|\boldsymbol S|=cu$，平面波以波速搬运能量。$\square$

## 6. 导体中的电磁波与电磁波谱

导体内部自由电荷密度为零（净电荷只能停留在表面），电流服从 $\boldsymbol j=\sigma\boldsymbol E$。把这条本构关系代进麦克斯韦方程，散度方程仍给出 $\nabla\cdot\boldsymbol D=0$，而安培-麦克斯韦定律多出传导电流项，最终电场与磁场都满足有阻尼的波动方程。阻尼项描述焦耳热：电磁波进入导体后能量不断转化为热，振幅随传播深度指数衰减。

!!! abstract "定义 6.1（导体中的波动方程）"
    均匀各向同性导体（电导率 $\sigma$、电容率 $\varepsilon$、磁导率 $\mu$）中，$\boldsymbol E$、$\boldsymbol B$ 的每个直角分量 $u$ 满足

    $$\nabla^2 u-\mu\varepsilon\frac{\partial^2u}{\partial t^2}-\mu\sigma\frac{\partial u}{\partial t}=0 .$$

    当 $\sigma=0$ 时退化为无耗介质的波动方程；$\mu\sigma\,\partial_t u$ 为电阻阻尼项。

!!! abstract "定理 6.1（良导体中的穿透深度）"
    良导体满足 $\sigma/(\omega\varepsilon)\gg1$。频率为 $\omega$ 的平面波沿 $z$ 传播时振幅按 $e^{-z/\delta}$ 衰减，

    $$\delta=\frac1\beta=\sqrt{\frac{2}{\omega\mu\sigma}},$$

    称为**穿透深度**（penetration depth）。一般情形下令 $\Psi=\Psi_0e^{-\beta z}e^{i(\alpha z-\omega t)}$，衰减常数与相移常数为

    $$\alpha=\omega\sqrt{\frac{\mu\varepsilon}{2}}\sqrt{\sqrt{1+\left(\frac{\sigma}{\omega\varepsilon}\right)^2}+1},\qquad \beta=\omega\sqrt{\frac{\mu\varepsilon}{2}}\sqrt{\sqrt{1+\left(\frac{\sigma}{\omega\varepsilon}\right)^2}-1},$$

    良导体中 $\alpha\approx\beta\approx\sqrt{\omega\mu\sigma/2}$，相速度为 $v=\omega/\alpha$。

??? note "证明"
    **要证**：良导体中平面波振幅按 $e^{-z/\delta}$ 衰减，且 $\delta=\sqrt{2/(\omega\mu\sigma)}$。

    **已知**：(1) 导体中的波动方程（定义 6.1）；(2) 良导体条件 $\sigma/(\omega\varepsilon)\gg1$；(3) 单色平面波试探解 $\Psi=\Psi_0e^{-\beta z}e^{i(\alpha z-\omega t)}$，其中 $\alpha,\beta$ 为正实数。

    **第一步**（代入方程）：记 $q=\beta-i\alpha$，则 $\partial_z^2\Psi=q^2\Psi$、$\partial_t\Psi=-i\omega\Psi$、$\partial_t^2\Psi=-\omega^2\Psi$，代入 (1) 得 $q^2+\mu\varepsilon\omega^2+i\mu\sigma\omega=0$。

    **第二步**（分离实虚部）：展开 $q^2=\beta^2-\alpha^2-2i\alpha\beta$，分别令实部与虚部为零，得 $\alpha^2-\beta^2=\mu\varepsilon\omega^2$ 与 $2\alpha\beta=\mu\sigma\omega$。

    **第三步**（良导体近似）：由 (2)，$\mu\sigma\omega\gg\mu\varepsilon\omega^2$，于是 $\alpha^2-\beta^2$ 相比 $2\alpha\beta$ 可忽略，即 $\alpha\approx\beta$；代入 $2\alpha\beta=\mu\sigma\omega$ 得 $2\beta^2\approx\mu\sigma\omega$，故 $\beta\approx\sqrt{\mu\sigma\omega/2}$。

    **第四步**（读衰减长度）：振幅因子为 $e^{-\beta z}$，它降到 $1/e$ 的深度 $\delta=1/\beta=\sqrt{2/(\omega\mu\sigma)}$。

    **结论**：良导体中波幅按 $e^{-z/\delta}$ 指数衰减，$\delta=\sqrt{2/(\omega\mu\sigma)}$。$\square$

对铜（$\sigma\approx5.8\times10^7\ \mathrm{S/m}$，$\mu\approx\mu_0$），工频 $50\ \mathrm{Hz}$ 时 $\delta\approx9.3\ \mathrm{mm}$，故电力线路中的电磁场只分布在导线表面附近；这也是趋肤效应的场论来源（见[电磁感应与暂态过程](induction-transients.md)）。随着频率升高，$\delta\propto\omega^{-1/2}$ 越来越小，高频电流被挤到表面薄层内，微波加热、金属屏蔽与同轴线的衰减都在此基础上理解。注意良导体中电场与磁场不再同相，每一组正交分量之比也不等于实波阻抗——这与自由空间平面波有本质区别。

真空中的电磁波满足 $\lambda\nu=c$。按波长从长到短，已知电磁波覆盖：

| 波段 | 典型波长范围 | 主要产生机制与应用 |
| :--- | :--- | :--- |
| 无线电波 | $10^{-4}\sim10^{6}\ \mathrm{m}$ | 天线中振荡电流；通信、广播 |
| 微波 | $1\ \mathrm{mm}\sim1\ \mathrm{m}$ | 微波器件；雷达、卫星通信、微波加热 |
| 红外线 | $760\ \mathrm{nm}\sim0.7\ \mathrm{mm}$ | 分子振动转动、热辐射；热成像、遥感 |
| 可见光 | $400\sim760\ \mathrm{nm}$ | 原子外层电子跃迁；视觉、照明 |
| 紫外线 | $5\sim400\ \mathrm{nm}$ | 原子外层电子跃迁；杀菌、荧光 |
| X 射线 | $0.01\sim20\ \mathrm{nm}$ | 原子内层电子跃迁与韧致辐射；透视、衍射、能谱 |
| $\gamma$ 射线 | 短于 X 射线 | 原子核跃迁与核反应；核谱、放疗 |

可见光只占全部波谱的极窄一段。微波具有似光性、穿透性与大信息容量；红外线的热效应显著，一切物体都在辐射红外线；紫外线有明显的生物作用；X 射线穿透力强，可用于人体与金属部件检查及晶体结构分析。各波段的界限是人为约定的，物理机制在相邻波段之间连续过渡。

## 例题

!!! example "例 1.1（平面波的磁场与能流）"
    真空中沿 $x$ 轴传播的平面电磁波，电场为 $\boldsymbol E=E_0\cos(kx-\omega t)\,\hat{\boldsymbol z}$，$E_0=100\ \mathrm{V/m}$。求磁场、坡印廷矢量与平均能流密度。

??? note "解答"
    **第一步**（磁场的方向）：由定理 4.1，$\boldsymbol B=\dfrac{1}{\omega}\boldsymbol k\times\boldsymbol E$，且 $\hat{\boldsymbol x}\times\hat{\boldsymbol z}=-\hat{\boldsymbol y}$，故 $\boldsymbol B=-\dfrac{E_0}{c}\cos(kx-\omega t)\,\hat{\boldsymbol y}$。

    **第二步**（坡印廷矢量）：$\boldsymbol S=\dfrac1{\mu_0}\boldsymbol E\times\boldsymbol B=\dfrac{E_0^2}{\mu_0c}\cos^2(kx-\omega t)\,\hat{\boldsymbol x}=\varepsilon_0cE_0^2\cos^2(kx-\omega t)\,\hat{\boldsymbol x}$，指向 $+x$，与传播方向一致。

    **第三步**（平均值）：$\langle\cos^2\rangle=\frac12$，故 $\langle S\rangle=\frac12\varepsilon_0cE_0^2=\frac12\times8.85\times10^{-12}\times3.00\times10^8\times10^4\approx13\ \mathrm{W/m^2}$。

    **第四步**（校核）：$\langle u\rangle=\frac12\varepsilon_0E_0^2\approx4.4\times10^{-8}\ \mathrm{J/m^3}$，而 $\langle S\rangle=c\langle u\rangle$ 成立，与定理 5.2 一致。$\square$

!!! example "例 1.2（电容器中的位移电流）"
    圆形平行板电容器极板半径为 $R=5.0\ \mathrm{cm}$，板间电场均匀，且以 $\dfrac{dE}{dt}=1.0\times10^{12}\ \mathrm{V/(m\cdot s)}$ 的速率变化。求位移电流与距轴 $r=5.0\ \mathrm{cm}$ 处的磁感应强度。

??? note "解答"
    **第一步**（位移电流）：均匀场下 $I_d=\varepsilon_0\dfrac{dE}{dt}\pi R^2=8.85\times10^{-12}\times10^{12}\times\pi\times(0.05)^2\approx7.0\times10^{-2}\ \mathrm{A}$。

    **第二步**（取回路）：板间磁场由轴对称性沿圆周方向，取半径 $r$ 的同心圆周为回路，环流为 $2\pi rB$；该回路所围曲面内的全电流只有位移电流 $\varepsilon_0\dfrac{dE}{dt}\pi r^2$。

    **第三步**（用定理 1.1）：$2\pi rB=\mu_0\varepsilon_0\dfrac{dE}{dt}\pi r^2$，故 $B=\dfrac{\mu_0\varepsilon_0r}{2}\dfrac{dE}{dt}=\dfrac{4\pi\times10^{-7}\times8.85\times10^{-12}\times0.05\times10^{12}}{2}\approx2.8\times10^{-7}\ \mathrm{T}$。

    **第四步**（与传导电流比较）：若把 $I_d$ 看成沿轴流动的电流，由例 1.1 的载流圆柱公式 $B=\dfrac{\mu_0I_dr}{2\pi R^2}$ 在 $r=R$ 处给出同一数值，说明位移电流与传导电流在激发磁场方面完全等效。$\square$

## 习题

1. 一束激光的功率为 $1.0\ \mathrm{mW}$，光束截面积为 $1.0\ \mathrm{mm^2}$。求光束的平均能流密度与电场振幅。

2. 真空中波长 $600\ \mathrm{nm}$ 的光进入 $n=1.5$、$\mu_r=1$ 的介质。求介质中的波速、频率、波长与相对电容率。

3. 太阳常数为 $1.4\ \mathrm{kW/m^2}$。求全吸收表面与全反射表面所受的辐射压强。

??? note "习题答案"
    **1.** $\langle S\rangle=\dfrac{P}{A}=\dfrac{1.0\times10^{-3}}{1.0\times10^{-6}}=1.0\times10^{3}\ \mathrm{W/m^2}$。由 $\langle S\rangle=\frac12\varepsilon_0cE_0^2$ 得 $E_0=\sqrt{\dfrac{2\langle S\rangle}{\varepsilon_0c}}=\sqrt{\dfrac{2.0\times10^3}{8.85\times10^{-12}\times3.00\times10^8}}\approx8.7\times10^{2}\ \mathrm{V/m}$。

    **2.** $v=\dfrac{c}{n}=2.0\times10^{8}\ \mathrm{m/s}$；频率由光源决定、进入介质不变，$\nu=\dfrac{c}{\lambda_0}=5.0\times10^{14}\ \mathrm{Hz}$；介质中 $\lambda=\dfrac{\lambda_0}{n}=400\ \mathrm{nm}$。由 $n=\sqrt{\varepsilon_r\mu_r}$ 且 $\mu_r=1$ 得 $\varepsilon_r=n^2=2.25$。

    **3.** 全吸收时压强 $p=\dfrac{\langle S\rangle}{c}=\dfrac{1.4\times10^3}{3.0\times10^8}\approx4.7\times10^{-6}\ \mathrm{Pa}$；全反射时光子动量反向变化，压强加倍，$p\approx9.3\times10^{-6}\ \mathrm{Pa}$。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：高斯定理、电势与电容器储能。

- [电磁感应与暂态过程](induction-transients.md)：涡旋电场、趋肤效应与似稳电路。

- [电磁辐射](radiation.md)：推迟势、多极辐射与辐射反作用。

- [波导与谐振腔](waveguides.md)：导行电磁波、模式与截止频率。

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：毕奥-萨伐尔定律、安培环路定理与电磁感应。

- [光的特性](../quantum/light.md)：光作为电磁波的干涉、衍射与偏振。

- [波粒二象性与不确定关系](../quantum/wave-particle.md)：光电效应如何突破经典电磁理论。

- [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)：波动方程与平面波解。

# 麦克斯韦方程组与电磁波：位移电流、平面波与能量输运

静电场满足高斯定理，稳恒磁场满足安培环路定理；只要电荷或电流随时间变化，安培环路定理就与电荷守恒冲突。本页用位移电流（displacement current）修补这一矛盾，得到电场强度（electric field strength）$\boldsymbol E$ 与磁感应强度（magnetic induction）$\boldsymbol B$ 的统一麦克斯韦方程组（Maxwell equations），并导出电磁波（electromagnetic wave）的波动方程、传播性质与能量输运，最后说明导体中的衰减。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（高斯定理）、[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)（安培环路定理与电磁感应）
    - 后续：[电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md)（方程组的推迟解与辐射）、[波导与谐振腔](waveguides.md)（导行波与截止频率）

## 1. 位移电流与安培-麦克斯韦定律

稳恒情形下，磁场的环流只由传导电流决定。本节考察电荷或电流随时间变化时的矛盾，并给出位移电流与推广后的安培环路定理。

!!! abstract "定义 1.1（位移电流）"
    把安培环路定理用于正在充电的电容器：取穿过导线的曲面时环流为 $\mu_0I$（$I$ 为传导电流），取穿过极板间隙的曲面时面内没有传导电流、环流为零，而这对应同一回路。麦克斯韦补入

    $$\boldsymbol j_d=\frac{\partial\boldsymbol D}{\partial t},\qquad I_d=\int_S\boldsymbol j_d\cdot d\boldsymbol S,$$

    称为**位移电流密度**（displacement current density）与**位移电流**，单位分别为 $\mathrm{A/m^2}$ 与 $\mathrm{A}$；其中 $\boldsymbol D$ 为电位移（electric displacement），真空中 $\boldsymbol D=\varepsilon_0\boldsymbol E$，故 $\boldsymbol j_d=\varepsilon_0\partial\boldsymbol E/\partial t$，$\varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)}$。位移电流不是电荷的移动，而是电位移随时间的变化。

!!! abstract "定理 1.1（安培-麦克斯韦定律）"
    对任意闭合回路 $L$ 及以 $L$ 为边界的曲面 $S$（$L$ 的正方向与 $S$ 的法向成右手螺旋），磁场的环流由穿过 $S$ 的传导电流 $I_0$ 与位移电流共同决定：

    $$\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0\Big(I_0+\varepsilon_0\frac{d\Phi_e}{dt}\Big),\qquad \nabla\times\boldsymbol B=\mu_0\boldsymbol j+\mu_0\varepsilon_0\frac{\partial\boldsymbol E}{\partial t},$$

    其中 $\Phi_e=\int_S\boldsymbol E\cdot d\boldsymbol S$，$\boldsymbol j$ 为传导电流密度，右端两项之和称为**全电流**（total current）；$\mu_0=4\pi\times10^{-7}\ \mathrm{H/m}$。介质中改用磁场强度（magnetic field strength）$\boldsymbol H$ 与 $\boldsymbol D$：$\nabla\times\boldsymbol H=\boldsymbol j+\partial\boldsymbol D/\partial t$。该定律与高斯定理（$\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$，$\rho$ 为自由电荷体密度）联合自动给出电荷守恒。

??? note "推导"
    **要证**：安培环路定理补入位移电流后对任意曲面一致，并与电荷守恒相容。

    **已知**：稳恒安培环路定理 $\nabla\times\boldsymbol B=\mu_0\boldsymbol j$（[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)）；高斯定理 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$；连续性方程 $\partial\rho/\partial t+\nabla\cdot\boldsymbol j=0$（[稳恒电流与电路](steady-current-circuits.md)）。

    **第一步**（同一回路的两张曲面）：对同一回路 $L$，以 $L$ 为边界且穿过导线的曲面内 $I_0=I$，穿过极板间隙的曲面内 $I_0=0$，而 $\oint_L\boldsymbol B\cdot d\boldsymbol l$ 只由 $L$ 决定，故稳恒形式在非稳恒情形不成立。

    **第二步**（确定补入项）：设 $\nabla\times\boldsymbol B=\mu_0\boldsymbol j+\mu_0\boldsymbol X$，取散度并用高斯定理与连续性方程，得 $\nabla\cdot\boldsymbol X=\partial\rho/\partial t=\varepsilon_0\partial(\nabla\cdot\boldsymbol E)/\partial t$，故取 $\boldsymbol X=\varepsilon_0\partial\boldsymbol E/\partial t$ 即可；积分形式即给出位移电流项 $\varepsilon_0d\Phi_e/dt$，且取散度自动回到连续性方程。

    **结论**：位移电流项的散度由电荷守恒确定，补入后方程在非稳恒情形自洽。$\square$

充电时，极板间的位移电流接续了导线中中断的传导电流，全电流在任意以 $L$ 为边界的曲面上相同。

## 2. 麦克斯韦方程组

把四个定律并列，就得到真空中的麦克斯韦方程组；本节先写积分形式，再用散度定理与斯托克斯定理取无限小极限，给出微分形式，并在介质情形引入相应关系。

!!! abstract "定义 2.1（本构关系）"
    在线性、各向同性、静止的介质中，电位移 $\boldsymbol D$ 与磁场强度 $\boldsymbol H$ 由

    $$\boldsymbol D=\varepsilon\boldsymbol E,\qquad \boldsymbol B=\mu\boldsymbol H,\qquad \boldsymbol j=\sigma\boldsymbol E$$

    联系，称为**本构关系**（constitutive relation）；其中 $\varepsilon=\varepsilon_r\varepsilon_0$、$\mu=\mu_r\mu_0$，$\varepsilon_r$、$\mu_r$ 为相对电容率与相对磁导率，$\sigma$ 为电导率（conductivity）。

!!! abstract "定理 2.1（真空中的麦克斯韦方程组）"
    设 $q$ 为闭合曲面（取外法向）内的自由电荷，$I_0$ 为回路所围曲面内的传导电流，$\Phi_e$、$\Phi_B$ 为相应曲面的电通量与磁通量；各回路的正方向与其所围曲面的法向成右手螺旋。积分形式为

    $$\begin{aligned}\oint_S\boldsymbol E\cdot d\boldsymbol S&=\frac{q}{\varepsilon_0},&\oint_S\boldsymbol B\cdot d\boldsymbol S&=0,\\\oint_L\boldsymbol E\cdot d\boldsymbol l&=-\frac{d\Phi_B}{dt},&\oint_L\boldsymbol B\cdot d\boldsymbol l&=\mu_0I_0+\mu_0\varepsilon_0\frac{d\Phi_e}{dt},\end{aligned}$$

    相应的微分形式为

    $$\nabla\cdot\boldsymbol E=\frac{\rho}{\varepsilon_0},\quad \nabla\cdot\boldsymbol B=0,\quad \nabla\times\boldsymbol E=-\frac{\partial\boldsymbol B}{\partial t},\quad \nabla\times\boldsymbol B=\mu_0\boldsymbol j+\mu_0\varepsilon_0\frac{\partial\boldsymbol E}{\partial t},$$

    其中 $\rho$ 为自由电荷体密度、$\boldsymbol j$ 为传导电流密度。四式依次为高斯定理、磁场高斯定理、法拉第电磁感应定律与安培-麦克斯韦定律；介质中把 $\varepsilon_0,\mu_0$ 换成 $\varepsilon,\mu$，右端的 $q,\boldsymbol j$ 只计自由电荷与传导电流。

??? note "推导"
    **要证**：积分形式与微分形式等价。

    **已知**：定理 2.1 的积分形式；散度定理与斯托克斯定理。

    **第一步**（高斯定理）：把 $\oint_S\boldsymbol E\cdot d\boldsymbol S=q/\varepsilon_0$ 用于无限小闭合曲面，$q/\varepsilon_0\to(\rho/\varepsilon_0)dV$，得 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$；对磁场同样得 $\nabla\cdot\boldsymbol B=0$。

    **第二步**（法拉第电磁感应定律与安培-麦克斯韦定律）：把 $\oint_L\boldsymbol E\cdot d\boldsymbol l=-d\Phi_B/dt$ 用于无限小回路，左边化为 $(\nabla\times\boldsymbol E)\cdot d\boldsymbol S$，右边化为 $-(\partial\boldsymbol B/\partial t)\cdot d\boldsymbol S$，得 $\nabla\times\boldsymbol E=-\partial\boldsymbol B/\partial t$；对安培-麦克斯韦定律同理得第四式。

    **结论**：积分形式与微分形式等价。$\square$

四式并不独立：法拉第电磁感应定律与磁场高斯定理相容，安培-麦克斯韦定律与高斯定理一起给出电荷守恒；前两式说明电场有源、磁场无磁单极子，后两式说明变化的磁场产生涡旋电场，传导电流与变化的电场产生磁场。

## 3. 电磁波方程

无源真空中，麦克斯韦方程组允许电磁扰动以有限速度传播。对法拉第电磁感应定律取旋度并代入安培-麦克斯韦定律，即可得到 $\boldsymbol E$ 与 $\boldsymbol B$ 各自的波动方程。

!!! abstract "定理 3.1（电磁波方程）"
    在无自由电荷、无传导电流的真空（$\rho=0$，$\boldsymbol j=0$）中，$\boldsymbol E$ 与 $\boldsymbol B$ 各满足

    $$\nabla^2\boldsymbol E=\frac{1}{c^2}\frac{\partial^2\boldsymbol E}{\partial t^2},\qquad \nabla^2\boldsymbol B=\frac{1}{c^2}\frac{\partial^2\boldsymbol B}{\partial t^2},\qquad c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}\approx2.998\times10^8\ \mathrm{m/s}.$$

    在同样的无源条件下，在线性、均匀、各向同性介质中同法得波速

    $$v=\frac{1}{\sqrt{\mu\varepsilon}}=\frac{c}{n},\qquad n=\sqrt{\varepsilon_r\mu_r},$$

    其中 $n$ 为折射率（refractive index）。

??? note "证明"
    **要证**：无源真空中 $\boldsymbol E$、$\boldsymbol B$ 满足以 $c=1/\sqrt{\mu_0\varepsilon_0}$ 为波速的波动方程；线性均匀介质中波速为 $v=1/\sqrt{\mu\varepsilon}=c/n$。

    **已知**：真空麦克斯韦方程组（定理 2.1），其中 $\rho=0$、$\boldsymbol j=0$；对任意矢量 $\boldsymbol A$ 的恒等式 $\nabla\times(\nabla\times\boldsymbol A)=\nabla(\nabla\cdot\boldsymbol A)-\nabla^2\boldsymbol A$；二阶偏导数可交换次序。

    **第一步**（取旋度）：由 $\nabla\times\boldsymbol E=-\partial\boldsymbol B/\partial t$ 得 $\nabla\times(\nabla\times\boldsymbol E)=-\partial(\nabla\times\boldsymbol B)/\partial t$；用恒等式与 $\nabla\cdot\boldsymbol E=0$ 化左端为 $-\nabla^2\boldsymbol E$，用安培-麦克斯韦定律化右端为 $-\mu_0\varepsilon_0\partial^2\boldsymbol E/\partial t^2$，即 $\nabla^2\boldsymbol E=c^{-2}\partial^2\boldsymbol E/\partial t^2$；对 $\boldsymbol B$ 同理。

    **第二步**（介质）：把 $\varepsilon_0,\mu_0$ 换成 $\varepsilon,\mu$ 重复上述运算，得 $v=1/\sqrt{\mu\varepsilon}$；由 $\varepsilon=\varepsilon_r\varepsilon_0$、$\mu=\mu_r\mu_0$ 得 $v=c/\sqrt{\varepsilon_r\mu_r}=c/n$。

    **结论**：两场满足同一波速的波动方程，$c=1/\sqrt{\mu_0\varepsilon_0}$。$\square$

这一波速与真空光速一致，是把光视为电磁波的定量依据；介质的 $\varepsilon_r$ 随频率变化，即色散（dispersion），故 $n$ 也与频率有关。波动方程的定解问题见 [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)。

## 4. 平面电磁波的性质

最简单的传播解是平面波（plane wave）。本节把单色平面波代入无源方程组，得到横波性、两场正交、振幅比与同相关系。

!!! abstract "定义 4.1（平面波与偏振）"
    若某时刻场量在垂直于传播方向的平面上处处相同，则称**平面波**（plane wave）。沿 $\hat{\boldsymbol k}$ 方向传播、角频率为 $\omega$ 的单色平面波可写为

    $$\boldsymbol E=\boldsymbol E_0\cos(\boldsymbol k\cdot\boldsymbol r-\omega t+\varphi_0),\qquad \boldsymbol k=k\hat{\boldsymbol k},\quad k=\frac{2\pi}{\lambda},\quad\omega=2\pi\nu,\quad v=\frac{\omega}{k},$$

    其中 $\boldsymbol r$ 为场点位置矢量，$\lambda$ 为波长、$\nu$ 为频率、$\varphi_0$ 为初相位；记 $E_0=|\boldsymbol E_0|$、$E=|\boldsymbol E|$、$B=|\boldsymbol B|$。$\boldsymbol E_0$ 的方向称为**偏振方向**，$\boldsymbol E_0$ 固定时为线偏振（linear polarization）。

!!! abstract "定理 4.1（横波性与场量关系）"
    自由空间中的单色平面电磁波满足：(1) $\boldsymbol E\perp\boldsymbol k$、$\boldsymbol B\perp\boldsymbol k$，即电磁波是横波；(2) $\boldsymbol E\perp\boldsymbol B$，且 $\boldsymbol E\times\boldsymbol B$ 指向传播方向；(3) 真空中 $E=cB$，两场同相位。

??? note "证明"
    **要证**：自由空间中的单色平面电磁波满足 $\boldsymbol E\perp\boldsymbol k$、$\boldsymbol B\perp\boldsymbol k$、$\boldsymbol E\perp\boldsymbol B$，$\boldsymbol E\times\boldsymbol B$ 沿 $\boldsymbol k$，且 $E=cB$、两场同相。

    **已知**：$\nabla\cdot\boldsymbol E=0$、$\nabla\cdot\boldsymbol B=0$（定理 2.1，无源）；平面波电场表达式（定义 4.1，取 $\varphi_0=0$），设磁场取同频平面波形式 $\boldsymbol B=\boldsymbol B_0\cos(\boldsymbol k\cdot\boldsymbol r-\omega t+\varphi_B)$；法拉第电磁感应定律 $\nabla\times\boldsymbol E=-\partial\boldsymbol B/\partial t$。

    **第一步**（横波性）：$\nabla\cdot\boldsymbol E=-(\boldsymbol k\cdot\boldsymbol E_0)\sin(\boldsymbol k\cdot\boldsymbol r-\omega t)$ 对任意位置、时刻为零，故 $\boldsymbol k\cdot\boldsymbol E_0=0$；对 $\boldsymbol B$ 同理。

    **第二步**（两场正交）：$\nabla\times\boldsymbol E=-(\boldsymbol k\times\boldsymbol E_0)\sin(\boldsymbol k\cdot\boldsymbol r-\omega t)$，而 $-\partial\boldsymbol B/\partial t=-\omega\boldsymbol B_0\sin(\boldsymbol k\cdot\boldsymbol r-\omega t+\varphi_B)$，两式对所有时刻成立，故 $\varphi_B=0$ 且 $\boldsymbol k\times\boldsymbol E_0=\omega\boldsymbol B_0$；叉积垂直于两个因子，故 $\boldsymbol B\perp\boldsymbol E$ 且 $\boldsymbol B\perp\boldsymbol k$。

    **第三步**（大小与方向）：取模得 $kE_0=\omega B_0$，即 $E=vB$（真空中 $E=cB$）；由 $\boldsymbol B_0=(\boldsymbol k\times\boldsymbol E_0)/\omega$ 与 $\boldsymbol E\perp\boldsymbol k$ 得 $\boldsymbol E\times\boldsymbol B$ 沿 $\boldsymbol k$ 方向，三矢量构成右手系。

    **结论**：平面电磁波是横波，$\boldsymbol E\perp\boldsymbol B\perp\boldsymbol k$ 成右手系，$E=vB$，两场同相。$\square$

由于 $\boldsymbol E\perp\boldsymbol k$，平面波只有两个独立偏振方向；自然光是大量随机偏振方向的叠加，线偏振只是其中之一。

## 5. 电磁能量与坡印廷矢量

电磁波既传播相位也携带能量。本节讨论场能的分布与输运，并由麦克斯韦方程组得到局域能量守恒。

!!! abstract "定义 5.1（能量密度与坡印廷矢量）"
    真空中电磁场的能量密度（energy density）为电场能与磁场能之和

    $$u=\frac12\Big(\varepsilon_0E^2+\frac{B^2}{\mu_0}\Big),$$

    单位 $\mathrm{J/m^3}$；单位时间通过单位垂直面积输运的能量由**坡印廷矢量**（Poynting vector）描述

    $$\boldsymbol S=\frac{1}{\mu_0}\boldsymbol E\times\boldsymbol B,$$

    单位 $\mathrm{W/m^2}$，方向即能量流动方向。介质中 $u=\frac12(\boldsymbol E\cdot\boldsymbol D+\boldsymbol B\cdot\boldsymbol H)$，$\boldsymbol S=\boldsymbol E\times\boldsymbol H$。

!!! abstract "定理 5.1（电磁能量守恒）"
    对任意固定体积 $V$（边界为闭合面 $S$，外法向），真空中的场能减少率等于流出边界的能流与场对电荷做功的功率之和：

    $$-\frac{d}{dt}\int_Vu\,dV=\oint_S\boldsymbol S\cdot d\boldsymbol S+\int_V\boldsymbol j\cdot\boldsymbol E\,dV.$$

    右端末项为场对电荷做功的功率；当 $\boldsymbol j\cdot\boldsymbol E>0$（如焦耳热）时场能减少，故该式是电磁场的能量守恒定律。

??? note "证明"
    **要证**：对任意固定体积 $V$，上述能量守恒式成立。

    **已知**：$u$、$\boldsymbol S$ 的定义（定义 5.1）；真空麦克斯韦方程组（定理 2.1）；恒等式 $\nabla\cdot(\boldsymbol E\times\boldsymbol B)=\boldsymbol B\cdot(\nabla\times\boldsymbol E)-\boldsymbol E\cdot(\nabla\times\boldsymbol B)$ 与散度定理。

    **第一步**（求时间导数）：$-\partial u/\partial t=-\varepsilon_0\boldsymbol E\cdot\partial\boldsymbol E/\partial t-(\boldsymbol B/\mu_0)\cdot\partial\boldsymbol B/\partial t$。

    **第二步**（代入方程并合并）：代入 $\partial\boldsymbol B/\partial t=-\nabla\times\boldsymbol E$ 与 $\varepsilon_0\partial\boldsymbol E/\partial t=\nabla\times\boldsymbol B/\mu_0-\boldsymbol j$，得 $-\partial u/\partial t=\nabla\cdot(\boldsymbol E\times\boldsymbol B/\mu_0)+\boldsymbol j\cdot\boldsymbol E=\nabla\cdot\boldsymbol S+\boldsymbol j\cdot\boldsymbol E$。

    **第三步**（积分）：对 $V$ 积分，右端第一项用散度定理化为 $\oint_S\boldsymbol S\cdot d\boldsymbol S$，即得能量守恒式。

    **结论**：$\oint_S\boldsymbol S\cdot d\boldsymbol S$ 是流出 $V$ 的能流，$\boldsymbol S$ 就是能流密度。$\square$

!!! abstract "定理 5.2（平面波的能量输运）"
    真空中的平面电磁波中电场能与磁场能相等，能流密度等于能量密度乘波速：

    $$u=\frac{B^2}{\mu_0}=\varepsilon_0E^2,\qquad |\boldsymbol S|=cu=\varepsilon_0cE^2.$$

    对简谐波，记 $\langle\cdot\rangle$ 为时间平均，有 $\langle u\rangle=\frac12\varepsilon_0E_0^2$、$\langle S\rangle=\frac12\varepsilon_0cE_0^2$。

??? note "证明"
    **要证**：真空平面波中 $u=\varepsilon_0E^2$、$|\boldsymbol S|=cu$，简谐波的时间平均如上。

    **已知**：$\boldsymbol S$ 与 $u$ 的定义（定义 5.1）；$E=cB$（定理 4.1）；$c^2=1/(\mu_0\varepsilon_0)$（定理 3.1）；简谐波表达式（定义 4.1）。

    **第一步**（能流）：由 $\boldsymbol E\perp\boldsymbol B$ 得 $|\boldsymbol S|=EB/\mu_0$，再代入 $E=cB$ 得 $|\boldsymbol S|=cB^2/\mu_0$。

    **第二步**（能量密度）：$u=\frac12\varepsilon_0c^2B^2+B^2/(2\mu_0)=B^2/\mu_0$，即电场能与磁场能各占一半；以 $B=E/c$ 代入得 $u=\varepsilon_0E^2$。

    **第三步**（比较与平均）：$|\boldsymbol S|=cB^2/\mu_0=cu$；简谐波中 $\cos^2$ 的平均为 $\frac12$，故 $\langle u\rangle=\frac12\varepsilon_0E_0^2$、$\langle S\rangle=\frac12\varepsilon_0cE_0^2$。

    **结论**：$|\boldsymbol S|=cu$，平面波以波速搬运能量。$\square$

垂直入射到全吸收表面时辐射压强 $p=\langle S\rangle/c$，全反射时为 $2\langle S\rangle/c$，说明电磁波携带动量。

## 6. 导体中的电磁波与电磁波谱

良导体内部净自由电荷只分布在表面，体内可近似取 $\rho=0$；电场驱动的传导电流 $\boldsymbol j=\sigma\boldsymbol E$ 把场能持续转化为焦耳热，因此电磁波在导体中按有阻尼的波动过程传播。

!!! abstract "定理 6.1（导体中的波动方程与穿透深度）"
    在均匀、各向同性、线性导体（$\varepsilon,\mu,\sigma$ 为实常数）的体内（$\rho=0$），$\boldsymbol E$、$\boldsymbol B$ 的每个直角分量 $\psi$ 满足阻尼波动方程

    $$\nabla^2\psi-\mu\varepsilon\frac{\partial^2\psi}{\partial t^2}-\mu\sigma\frac{\partial\psi}{\partial t}=0.$$

    当 $\sigma/(\omega\varepsilon)\gg1$（良导体）时，角频率为 $\omega$、沿 $z$ 传播的平面波振幅按 $e^{-z/\delta}$ 衰减，

    $$\delta=\sqrt{\frac{2}{\omega\mu\sigma}},$$

    称为**穿透深度**（penetration depth）。

??? note "证明"
    **要证**：导体中每个直角分量 $\psi$ 满足上述阻尼波动方程；良导体中平面波振幅按 $e^{-z/\delta}$ 衰减，$\delta=\sqrt{2/(\omega\mu\sigma)}$。

    **已知**：介质中的麦克斯韦方程组（定理 2.1、定义 2.1）与欧姆定律 $\boldsymbol j=\sigma\boldsymbol E$；导体内 $\rho=0$，故 $\nabla\cdot\boldsymbol E=0$；对任意矢量 $\boldsymbol A$ 的恒等式 $\nabla\times(\nabla\times\boldsymbol A)=\nabla(\nabla\cdot\boldsymbol A)-\nabla^2\boldsymbol A$；单色平面波试探解 $\psi=\psi_0e^{-\beta z}e^{i(\alpha z-\omega t)}$，$\alpha,\beta$ 为正实数。

    **第一步**（阻尼波动方程）：对 $\nabla\times\boldsymbol E=-\mu\partial\boldsymbol H/\partial t$ 取旋度，代入 $\nabla\times\boldsymbol H=\sigma\boldsymbol E+\varepsilon\partial\boldsymbol E/\partial t$ 与 $\nabla\cdot\boldsymbol E=0$，得 $\nabla^2\boldsymbol E=\mu\varepsilon\partial^2\boldsymbol E/\partial t^2+\mu\sigma\partial\boldsymbol E/\partial t$；每个分量 $\psi$ 满足阻尼波动方程。

    **第二步**（分离实虚部）：记 $q=\beta-i\alpha$，代入试探解得 $q^2+\mu\varepsilon\omega^2+i\mu\sigma\omega=0$，故 $\alpha^2-\beta^2=\mu\varepsilon\omega^2$、$2\alpha\beta=\mu\sigma\omega$。

    **第三步**（良导体）：由 $\sigma/(\omega\varepsilon)\gg1$ 得 $\mu\sigma\omega\gg\mu\varepsilon\omega^2$，故 $\alpha\approx\beta$；代入 $2\alpha\beta=\mu\sigma\omega$ 得 $\beta\approx\sqrt{\mu\sigma\omega/2}$，即 $\delta=1/\beta=\sqrt{2/(\omega\mu\sigma)}$。

    **结论**：良导体中波幅按 $e^{-z/\delta}$ 指数衰减，$\delta=\sqrt{2/(\omega\mu\sigma)}$。$\square$

对铜（$\sigma\approx5.8\times10^7\ \mathrm{S/m}$，$\mu\approx\mu_0$），工频 $50\ \mathrm{Hz}$ 时 $\delta\approx9.3\ \mathrm{mm}$，故电磁场只分布在导线表面附近；频率升高时 $\delta\propto\omega^{-1/2}$，高频电流被挤到表面薄层内，即趋肤效应（skin effect），微波加热、金属屏蔽与同轴电缆衰减都由此理解，涡旋电场的电路层面见 [电磁感应与暂态过程](induction-transients.md)。

真空中电磁波满足 $\lambda\nu=c$；按波长从长到短，电磁波谱包括无线电波、微波、红外线、可见光（$400\sim760\ \mathrm{nm}$）、紫外线、X 射线与 $\gamma$ 射线。各波段界限是人为约定的，相邻波段的产生机制连续过渡。

## 例题

!!! example "例 1.1（平面波的磁场与能流）"
    真空中沿 $x$ 轴传播的平面电磁波，电场为 $\boldsymbol E=E_0\cos(kx-\omega t)\hat{\boldsymbol z}$，$E_0=100\ \mathrm{V/m}$。求磁场、坡印廷矢量与平均能流密度。

??? note "解答"
    **第一步**（磁场的方向）：由定理 4.1，$\boldsymbol B=\frac{1}{\omega}\boldsymbol k\times\boldsymbol E$，且 $\hat{\boldsymbol x}\times\hat{\boldsymbol z}=-\hat{\boldsymbol y}$，故 $\boldsymbol B=-\frac{E_0}{c}\cos(kx-\omega t)\,\hat{\boldsymbol y}$。

    **第二步**（坡印廷矢量）：$\boldsymbol S=\frac1{\mu_0}\boldsymbol E\times\boldsymbol B=\varepsilon_0cE_0^2\cos^2(kx-\omega t)\,\hat{\boldsymbol x}$，指向 $+x$，与传播方向一致。

    **第三步**（平均值与核对）：$\langle\cos^2\rangle=\frac12$，故 $\langle S\rangle=\frac12\varepsilon_0cE_0^2=\frac12\times8.85\times10^{-12}\times3.00\times10^8\times10^4\approx13.3\ \mathrm{W/m^2}$；$\langle u\rangle=\frac12\varepsilon_0E_0^2\approx4.43\times10^{-8}\ \mathrm{J/m^3}$，而 $\langle S\rangle=c\langle u\rangle$，与定理 5.2 一致。$\square$

!!! example "例 1.2（电容器中的位移电流）"
    圆形平行板电容器极板半径为 $R=5.0\ \mathrm{cm}$，忽略边缘效应，板间电场均匀，且以 $dE/dt=1.0\times10^{12}\ \mathrm{V/(m\cdot s)}$ 的速率变化。求位移电流与距轴 $r=5.0\ \mathrm{cm}$ 处的磁感应强度。

??? note "解答"
    **第一步**（位移电流）：均匀场下 $I_d=\varepsilon_0\frac{dE}{dt}\pi R^2=8.85\times10^{-12}\times10^{12}\times\pi\times(0.05)^2\approx6.95\times10^{-2}\ \mathrm{A}$。

    **第二步**（取回路）：板间磁场由轴对称性沿圆周方向，取半径 $r$ 的同心圆周为回路，环流为 $2\pi rB$；该回路所围曲面内的全电流只有位移电流 $\varepsilon_0\frac{dE}{dt}\pi r^2$。

    **第三步**（用定理 1.1）：$2\pi rB=\mu_0\varepsilon_0\frac{dE}{dt}\pi r^2$，故 $B=\frac{\mu_0\varepsilon_0r}{2}\frac{dE}{dt}=\frac{4\pi\times10^{-7}\times8.85\times10^{-12}\times0.05\times10^{12}}{2}\approx2.78\times10^{-7}\ \mathrm{T}$。

    **第四步**（核对）：由 $r=R$ 处的 $B$ 反推等效电流 $I=2\pi RB/\mu_0\approx6.95\times10^{-2}\ \mathrm{A}$，与第一步一致，说明位移电流与传导电流激发磁场等效。$\square$

## 习题

1. 一束激光的功率为 $1.0\ \mathrm{mW}$，光束截面积为 $1.0\ \mathrm{mm^2}$。求光束的平均能流密度与电场振幅。
2. 真空中波长 $\lambda_0=600\ \mathrm{nm}$ 的光进入 $n=1.5$、$\mu_r=1$ 的介质。求介质中的波速、频率、波长与相对电容率。

??? note "习题答案"
    **1.** 记 $P=1.0\ \mathrm{mW}$、$A=1.0\ \mathrm{mm^2}$，则 $\langle S\rangle=P/A=1.0\times10^3\ \mathrm{W/m^2}$。由 $\langle S\rangle=\frac12\varepsilon_0cE_0^2$ 得 $E_0=\sqrt{2\langle S\rangle/(\varepsilon_0c)}\approx8.7\times10^2\ \mathrm{V/m}$。

    **2.** $v=c/n=2.0\times10^8\ \mathrm{m/s}$；频率由光源决定、进入介质不变，$\nu=c/\lambda_0=5.0\times10^{14}\ \mathrm{Hz}$；介质中 $\lambda=\lambda_0/n=400\ \mathrm{nm}$。由 $n=\sqrt{\varepsilon_r\mu_r}$ 且 $\mu_r=1$ 得 $\varepsilon_r=n^2=2.25$。

## 相关页面

- [多极展开、电介质与宏观电磁场](multipoles-dielectrics.md)：介质中的宏观麦克斯韦方程组与界面条件。
- [光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)：光作为电磁波的干涉、衍射与偏振。
- [波粒二象性与不确定关系](../quantum/wave-particle.md)：经典电磁理论在光电效应处的失效。

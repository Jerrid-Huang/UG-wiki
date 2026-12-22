# 稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应

电流在周围空间激发怎样的磁场，磁场又如何作用于运动电荷与电流？本页用电流密度与稳恒条件描述源，用毕奥-萨伐尔定律与安培环路定理计算稳恒磁场，再由磁介质修正、电磁感应、自感与磁场能量把磁场和电路联系起来。电路细节见[稳恒电流与电路](steady-current-circuits.md)，磁介质专题见[磁介质、磁性材料与磁场能量](magnetic-media-energy.md)，感应与暂态见[电磁感应与暂态过程](induction-transients.md)。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（场强、通量与环流），[稳恒电流与电路](steady-current-circuits.md)（电流密度、稳恒条件与电阻），[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（矢量分析与场论）
    - 后续：[磁介质、磁性材料与磁场能量](magnetic-media-energy.md)（磁化与磁场能量）、[电磁感应与暂态过程](induction-transients.md)（感应与暂态）、[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)（时变场方程）、[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)（光是电磁波）

## 1. 电流与稳恒条件

电流是磁场的源。用电流密度描述空间中的电流分布，再要求稳恒时电流线闭合，才能写出后文的静磁场；连续性方程与欧姆定律的完整讨论见[稳恒电流与电路](steady-current-circuits.md)。

!!! abstract "定义 1.1（电流强度与电流密度）"
    单位时间内通过曲面的电荷量为**电流强度**（electric current）$I$，单位安培 $\mathrm{A}=\mathrm{C/s}$。更细致的描述是**电流密度**（current density）矢量 $\boldsymbol j$，方向为正电荷运动方向，大小为单位时间穿过垂直于 $\boldsymbol j$ 的单位面积的电荷量：

    $$I=\int_S\boldsymbol j\cdot d\boldsymbol S,\qquad \boldsymbol j=n_eq\boldsymbol v .$$

    其中 $n_e$ 为载流子数密度、$q$ 为单个载流子的电荷、$\boldsymbol v$ 为漂移速度。稳恒时电荷密度不随时间变化，$\nabla\cdot\boldsymbol j=0$，电流线闭合；所需电荷守恒论证见[稳恒电流与电路](steady-current-circuits.md)。

## 2. 毕奥-萨伐尔定律

电流元产生磁场，磁场反过来作用于运动电荷。先用受力定义场量，再给出由电流分布直接叠加求场的定律。

!!! abstract "定义 2.1（磁感应强度）"
    运动电荷所受的洛伦兹力（Lorentz force）的磁力部分为 $\boldsymbol F=q\boldsymbol v\times\boldsymbol B$，由此定义**磁感应强度**（magnetic induction）$\boldsymbol B$：大小为 $B=F_\perp/(|q|v)$（$F_\perp$ 为垂直于速度的力分量），方向由正电荷所受 $\boldsymbol v\times\boldsymbol B$ 确定；单位特斯拉 $\mathrm{T}=\mathrm{N/(A\cdot m)}$。对载流导线，电流元受力 $d\boldsymbol F=I\,d\boldsymbol l\times\boldsymbol B$，该磁力也称安培力（Ampère force）。

    磁力总垂直于速度，不做功，只改变运动方向。

!!! abstract "定义 2.2（毕奥-萨伐尔定律）"
    真空中电流元 $I\,d\boldsymbol l$ 在相对位置 $\boldsymbol r$ 处（$\boldsymbol r$ 由电流元指向场点，$r=|\boldsymbol r|$）产生的磁感应强度为

    $$d\boldsymbol B=\frac{\mu_0}{4\pi}\frac{I\,d\boldsymbol l\times\boldsymbol r}{r^3},\qquad \mu_0=4\pi\times10^{-7}\ \mathrm{H/m}.$$

    任意电流分布由叠加得到；体电流以 $\boldsymbol j\,dV$ 代换 $I\,d\boldsymbol l$。$\mu_0$ 为真空磁导率（permeability of vacuum）。由该定律还可得磁场无源：$\nabla\cdot\boldsymbol B=0$，磁感线闭合。

!!! abstract "定理 2.1（无限长直导线的磁场）"
    载电流 $I$ 的无限长直导线在距它 $a$ 处的磁感应强度大小为

    $$B=\frac{\mu_0I}{2\pi a},$$

    方向由右手螺旋定则确定，磁感线是以导线为轴的同心圆。

??? note "证明"
    **要证**：$B=\mu_0I/(2\pi a)$。

    **已知**：毕奥-萨伐尔定律与叠加原理（定义 2.2）。

    **第一步**（选坐标）：取导线为 $z$ 轴，场点 $(a,0,0)$，电流元位于 $z$ 处。$d\boldsymbol l=dz\,\hat{\boldsymbol z}$，$\boldsymbol r=a\hat{\boldsymbol x}-z\hat{\boldsymbol z}$，$r=(a^2+z^2)^{1/2}$，故 $d\boldsymbol l\times\boldsymbol r=a\,dz\,\hat{\boldsymbol y}$，各电流元贡献同向。

    **第二步**（积分）：$dB=\dfrac{\mu_0I}{4\pi}\dfrac{a\,dz}{(a^2+z^2)^{3/2}}$；用 $\int_{-\infty}^{\infty}dz/(a^2+z^2)^{3/2}=2/a^2$，得 $B=\dfrac{\mu_0Ia}{4\pi}\cdot\dfrac{2}{a^2}=\dfrac{\mu_0I}{2\pi a}$。

    **第三步**（核对）：$I\to0$ 或 $a\to\infty$ 时 $B\to0$，量纲 $\mu_0I/a$ 正确；磁感线为绕导线的同心圆。

    **结论**：$B=\mu_0I/(2\pi a)$。$\square$

!!! abstract "定理 2.2（圆电流轴线上的磁场）"
    半径为 $R$、载电流 $I$ 的圆线圈在其轴线上距圆心 $x$ 处的磁感应强度沿轴线方向，大小为

    $$B=\frac{\mu_0IR^2}{2(R^2+x^2)^{3/2}}.$$

    圆心处 $B_0=\mu_0I/(2R)$；$x\gg R$ 时 $B\approx\mu_0IR^2/(2x^3)$，远处按 $x^{-3}$ 衰减。

??? note "证明"
    **要证**：轴线上的 $B=\mu_0IR^2/[2(R^2+x^2)^{3/2}]$。

    **已知**：毕奥-萨伐尔定律与叠加原理（定义 2.2）。

    **第一步**（单个电流元）：每个电流元到轴线上场点的距离均为 $(R^2+x^2)^{1/2}$，且 $d\boldsymbol l\perp\boldsymbol r$，故 $dB=\dfrac{\mu_0I\,dl}{4\pi(R^2+x^2)}$；轴向分量 $dB_x=dB\cdot\dfrac{R}{(R^2+x^2)^{1/2}}$。

    **第二步**（对称性）：关于轴线对称的两个电流元，其垂直于轴线的分量抵消，轴向分量相加。

    **第三步**（积分）：$\int dl=2\pi R$，故 $B=\dfrac{\mu_0I}{4\pi(R^2+x^2)}\cdot\dfrac{R}{(R^2+x^2)^{1/2}}\cdot2\pi R=\dfrac{\mu_0IR^2}{2(R^2+x^2)^{3/2}}$。

    **结论**：$x=0$ 得 $B_0=\mu_0I/(2R)$，$x\gg R$ 得 $B\approx\mu_0IR^2/(2x^3)$。$\square$

## 3. 安培环路定理

安培环路定理把磁场沿闭合回路的环流与所围电流联系起来；在具有对称性的情形下，它比逐点积分更直接。

!!! abstract "定理 3.1（安培环路定理）"
    真空中的稳恒磁场沿任意闭合回路 $L$ 的环流，等于 $L$ 所围曲面内电流代数和的 $\mu_0$ 倍：

    $$\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0\sum I_{\text{内}},$$

    电流正负由右手螺旋定则确定：右手四指沿回路绕行方向，拇指指向的电流为正；回路方向与所围曲面的法向也按右手螺旋对应。

??? note "证明"
    **要证**：$\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0\sum I_{\text{内}}$。

    **已知**：无限长直导线的磁场 $B=\mu_0I/(2\pi a)$（定理 2.1）；叠加原理（定义 2.2）。

    **第一步**（单个直导线）：取以导线为轴的圆周，$\boldsymbol B$ 与 $d\boldsymbol l$ 同向且大小恒定，$\oint_L\boldsymbol B\cdot d\boldsymbol l=\dfrac{\mu_0I}{2\pi a}\cdot2\pi a=\mu_0I$。

    **第二步**（任意回路与环绕数）：把圆路径连续变形为任意闭合回路，回路上一点绕导线的方位角净变化在套住导线时为 $2\pi$、未套住时为 $0$，分别给出 $\mu_0I$ 与 $0$。

    **第三步**（叠加）：套住导线 $N$ 次得 $\mu_0NI$；多个电流按叠加原理相加，反向电流贡献负号。

    **结论**：$\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0\sum I_{\text{内}}$。$\square$

与静电场的高斯定理一样，安培环路定理要算出磁场，需要先由对称性判断 $\boldsymbol B$ 在所选回路上大小恒定、方向与回路相切，否则只能得到环流的整体信息。对密绕长直螺线管（单位长度 $n$ 匝，忽略端部效应），取一边在管内、一边在管外的矩形回路可得管内 $B=\mu_0nI$、管外 $B=0$。两条平行长直导线相距 $d$、电流分别为 $I_1,I_2$ 时，每单位长度受力为 $\mu_0I_1I_2/(2\pi d)$，同向相吸、反向相斥。

## 4. 磁介质

介质在外磁场中磁化，出现磁化电流；把磁化电流并入磁场定义，就得到只由传导电流决定的磁场强度。

!!! abstract "定义 4.1（磁化强度与磁化电流）"
    磁介质中分子磁矩的集体取向，用单位体积内分子磁矩的矢量和描述，称为**磁化强度**（magnetization）

    $$\boldsymbol M=\frac{1}{\Delta V}\sum_i\boldsymbol m_i,$$

    其中 $\boldsymbol m_i$ 为体积元 $\Delta V$ 内的单个分子磁矩。磁化在介质中产生**磁化电流**（magnetization current，又称束缚电流）：穿过任意回路所围曲面的磁化电流为 $I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l$，等价地，体密度与面密度为

    $$\boldsymbol j_M=\nabla\times\boldsymbol M,\qquad \boldsymbol K_M=\boldsymbol M\times\hat{\boldsymbol n},$$

    $\hat{\boldsymbol n}$ 为介质表面的外法向。

!!! abstract "定理 4.1（磁场强度与介质中的安培环路定理）"
    定义**磁场强度**（magnetic field strength）

    $$\boldsymbol H=\frac{\boldsymbol B}{\mu_0}-\boldsymbol M,$$

    则对任意闭合回路 $L$，

    $$\oint_L\boldsymbol H\cdot d\boldsymbol l=\sum I_{0,\text{内}},$$

    即 $\boldsymbol H$ 的环流只由传导电流 $I_{0,\text{内}}$ 决定。各向同性线性介质中 $\boldsymbol M=\chi_m\boldsymbol H$（$\chi_m$ 为磁化率，magnetic susceptibility），$\mu_r=1+\chi_m$ 为相对磁导率（relative permeability），故 $\boldsymbol B=\mu_0\mu_r\boldsymbol H$。

??? note "证明"
    **要证**：$\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,\text{内}}$。

    **已知**：真空中的安培环路定理（定理 3.1）；磁化电流 $I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l$（定义 4.1）；$\boldsymbol H=\boldsymbol B/\mu_0-\boldsymbol M$（定理 4.1）。

    **第一步**（总电流）：回路所围总电流为传导电流与磁化电流之和，$I_{\text{内}}=I_{0,\text{内}}+I_M$；由定理 3.1，$\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0I_{0,\text{内}}+\mu_0\oint_L\boldsymbol M\cdot d\boldsymbol l$。

    **第二步**（移项）：$\oint_L\left(\dfrac{\boldsymbol B}{\mu_0}-\boldsymbol M\right)\cdot d\boldsymbol l=I_{0,\text{内}}$，即 $\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,\text{内}}$。

    **结论**：磁场强度的环流只计传导电流，介质的磁化被吸收到 $\boldsymbol H$ 的定义中。$\square$

按磁化率，顺磁质有 $\chi_m>0$（约 $10^{-5}$）、抗磁质有 $\chi_m<0$（约 $-10^{-5}$）；铁磁质为非线性，$\mu_r$ 随 $\boldsymbol H$ 变化，可达 $10^3$。两种介质 1、2 的分界面上，由 $\nabla\cdot\boldsymbol B=0$ 与无传导面电流时的安培环路定理得 $B_{1n}=B_{2n}$（法向分量连续）与 $H_{1t}=H_{2t}$（切向分量连续）；高磁导率材料中的磁感线更倾向于平行于界面。

## 5. 电磁感应

变化的磁场在静止导体中也能产生电动势；导体运动时洛伦兹力同样充当非静电力。把两种机制统一为磁通量的变化率，就是法拉第电磁感应定律。

!!! abstract "定义 5.1（磁通量与电动势）"
    取回路 $L$ 的正方向，并按右手螺旋规定它所围曲面 $S$ 的法向。穿过 $S$ 的**磁通量**（magnetic flux）为

    $$\Phi=\int_S\boldsymbol B\cdot d\boldsymbol S,$$

    单位韦伯 $\mathrm{Wb}=\mathrm{T\cdot m^2}$。回路中的**电动势**（electromotive force）是单位正电荷沿回路一周所受非静电力做的功：

    $$\mathcal E=\oint_L\boldsymbol f\cdot d\boldsymbol l,$$

    其中 $\boldsymbol f$ 为单位电荷所受非静电力；电动势与电势差不同：电动势沿闭合路径的积分可以不为零。

!!! abstract "定理 5.1（法拉第电磁感应定律）"
    取回路 $L$ 的正方向与所围曲面 $S$ 的法向成右手螺旋关系。穿过回路的磁通量随时间变化时，回路中的感应电动势为

    $$\mathcal E=-\frac{d\Phi}{dt}.$$

    对 $N$ 匝串联线圈，磁链（magnetic flux linkage）$\Psi=N\Phi$，故 $\mathcal E=-d\Psi/dt=-N\,d\Phi/dt$。负号与**楞次定律**一致：感应电流产生的磁场总是阻碍原磁通的变化。

??? note "推导"
    **要证**：运动回路中由洛伦兹力求出的电动势满足 $\mathcal E=-d\Phi/dt$。

    **已知**：电动势与磁通量定义（定义 5.1）；运动电荷受磁力 $\boldsymbol F=q\boldsymbol v\times\boldsymbol B$（定义 2.1）。

    **第一步**（动生）：导体中的电荷随导体以 $\boldsymbol v$ 运动，单位电荷所受非静电力为 $\boldsymbol v\times\boldsymbol B$，故 $\mathcal E_{\text{动}}=\oint_L(\boldsymbol v\times\boldsymbol B)\cdot d\boldsymbol l$；回路运动扫过的面积给出磁通变化率，按右手螺旋定向即 $\mathcal E_{\text{动}}=-d\Phi/dt$。

    **第二步**（感生）：固定回路、磁场随时间变化时，实验上感应电动势同样只由磁通变化率决定；把它的非静电力记为**涡旋电场**（vortex electric field）$\boldsymbol E_{\text{ind}}$，则 $\oint_L\boldsymbol E_{\text{ind}}\cdot d\boldsymbol l=-d\Phi/dt$。涡旋电场的电力线闭合，它不是有势场。

    **结论**：动生情形得证；感生情形以涡旋电场为机制，两类磁通变化统一为 $\mathcal E=-d\Phi/dt$。$\square$

磁通变化的两条来源对应两种机制，低速下是同一规律在不同参考系中的分解；感生与动生的严格区分见[电磁感应与暂态过程](induction-transients.md)，完整的时变场理论见[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)。

## 6. 自感、互感与磁场能量

电流变化时穿过回路自身的磁通也变化，回路因此具有自感；两个回路通过共同的磁场耦合，产生互感。建立磁场所需的能量也可以按场量写成体积分。

!!! abstract "定义 6.1（自感与互感）"
    对 $N$ 匝线圈，磁链 $\Psi=N\Phi$；单匝时 $\Psi=\Phi$。定义**自感系数**（self-inductance）

    $$\Psi=LI,\qquad \mathcal E_L=-L\frac{dI}{dt},$$

    单位亨利 $\mathrm{H}=\mathrm{Wb/A}=\mathrm{V\cdot s/A}$。两个回路间的**互感系数**（mutual inductance）$M$ 满足 $\Psi_{21}=MI_1$、$\mathcal E_2=-M\,dI_1/dt$。$L$ 与 $M$ 只由线圈的几何形状、相对位置和介质决定，与电流无关。

细导线回路的互感是对称的，$M_{12}=M_{21}$，证明见[电磁感应与暂态过程](induction-transients.md)。

!!! abstract "定理 6.1（磁场能量密度）"
    建立稳恒磁场时电源克服自感电动势做的功以磁场能储存。对线性介质，$W=\frac12LI^2$ 可写成场能积分

    $$W=\int_V\frac12\boldsymbol B\cdot\boldsymbol H\,dV,$$

    能量密度为 $u=\frac12\boldsymbol B\cdot\boldsymbol H$；真空中 $\boldsymbol B=\mu_0\boldsymbol H$，$u=B^2/(2\mu_0)$。

??? note "推导"
    **要证**：$\frac12LI^2=\int_V\frac12\boldsymbol B\cdot\boldsymbol H\,dV$（以长直螺线管为例）。

    **已知**：自感定义（定义 6.1）；密绕长直螺线管 $B=\mu_0nI$（第 3 节）；真空中 $\boldsymbol H=\boldsymbol B/\mu_0$（定理 4.1）。

    **第一步**（电源做功）：电流由 $0$ 增至 $I$ 时，电源克服自感电动势的功率为 $LI\,dI/dt$，故 $W=\int_0^I LI'\,dI'=\frac12LI^2$。

    **第二步**（螺线管）：体积 $V=Sl$、总匝数 $N=nl$，磁链 $\Psi=NBS=nl\cdot\mu_0nI\cdot S=\mu_0n^2VI$，故 $L=\mu_0n^2V$，$W=\frac12\mu_0n^2I^2V=\frac12BHV$（$H=nI$）。

    **第三步**（场能密度）：把 $W=\frac12BHV$ 除以体积得 $u=\frac12BH$；对任意稳恒电流分布按此能量密度积分，即得 $W=\int_V\frac12\boldsymbol B\cdot\boldsymbol H\,dV$。

    **结论**：磁场能量以密度 $\frac12\boldsymbol B\cdot\boldsymbol H$ 分布于磁场中，真空中为 $B^2/(2\mu_0)$。$\square$

自感与互感是交流电路、变压器与电力输送中的基本参数，相关分析见[交流电路与电力输送](ac-circuits-power.md)；磁介质中的磁化与磁场能量见[磁介质、磁性材料与磁场能量](magnetic-media-energy.md)。

## 例题

!!! example "例 1.1（载流圆柱导体的磁场）"
    半径为 $R$ 的长直圆柱导体，电流 $I$ 沿轴向均匀分布在截面上。求导体内外的磁感应强度，并说明 $B$ 随 $r$ 的变化。

??? note "解答"
    **第一步**（选回路）：由轴对称性，$\boldsymbol B$ 沿以轴为心的圆周切向、大小只依赖半径 $r$；取该圆周为安培环路，$\oint_L\boldsymbol B\cdot d\boldsymbol l=2\pi rB$。

    **第二步**（导体外 $r>R$）：回路内包含全部电流 $I$，由定理 3.1 得 $B=\mu_0I/(2\pi r)$，与电流在截面上的分布无关。

    **第三步**（导体内 $r<R$）：电流均匀分布，回路内电流为 $I r^2/R^2$，由定理 3.1 得 $2\pi rB=\mu_0I r^2/R^2$，即 $B=\mu_0Ir/(2\pi R^2)$。

    **第四步**（核对）：内部 $B\propto r$、外部 $B\propto1/r$，$r=R$ 处连续并取最大值 $\mu_0I/(2\pi R)$；$I\to0$ 时 $B\to0$，量纲正确。$\square$

!!! example "例 1.2（长直导线与矩形线圈的互感）"
    无限长直导线与一个共面矩形线圈，线圈垂直于导线的边长为 $a$，平行于导线的边长为 $b$，近边到导线的距离为 $d$。求二者的互感系数；若导线中电流 $I=I_0\sin\omega t$（$I_0$ 为振幅，$\omega$ 为角频率），求线圈中的感应电动势。

??? note "解答"
    **第一步**（导线周围的场）：由定理 2.1，距导线 $r$ 处的磁场大小为 $B=\mu_0I/(2\pi r)$，方向垂直于线圈平面。

    **第二步**（求磁通）：把线圈沿垂直于导线的方向分成宽 $dr$、长 $b$ 的窄条，穿过窄条的磁通为 $B\,b\,dr$，故

    $$\Phi=\frac{\mu_0Ib}{2\pi}\int_d^{d+a}\frac{dr}{r}=\frac{\mu_0Ib}{2\pi}\ln\frac{d+a}{d}.$$

    **第三步**（互感）：单匝线圈满足 $\Phi=MI$，得 $M=\dfrac{\mu_0b}{2\pi}\ln\!\left(1+\dfrac ad\right)$；$a$ 增大或 $d$ 减小时 $M$ 增大，符合“越近耦合越强”。

    **第四步**（感应电动势）：$\mathcal E=-M\dfrac{dI}{dt}=-\dfrac{\mu_0bI_0\omega}{2\pi}\ln\!\left(1+\dfrac ad\right)\cos\omega t$，与电流相位差 $90^\circ$。$\square$

## 习题

1. 两条平行长直导线相距 $d$，通以同向电流 $I$。(1) 求两导线连线中点处的磁感应强度；(2) 求单位长度导线所受的安培力。

2. 长 $1\,\mathrm{m}$、截面积 $10\,\mathrm{cm^2}$ 的密绕长螺线管共绕 $2000$ 匝，忽略端部效应。求其自感；当通以 $2\,\mathrm{A}$ 电流时，求管内磁感应强度与储存的磁场能量。

??? note "习题答案"
    **1.** (1) 两导线在中点产生的磁场大小相等、方向相反，故 $B=0$。(2) 由定理 2.1 与 $d\boldsymbol F=I\,d\boldsymbol l\times\boldsymbol B$，单位长度受力为 $\mu_0I^2/(2\pi d)$，同向电流相互吸引。

    **2.** 单位长度匝数 $n=N/l=2000\,\mathrm{m^{-1}}$，体积 $V=Sl=1.0\times10^{-3}\,\mathrm{m^3}$，故 $L=\mu_0n^2V=4\pi\times10^{-7}\times4\times10^6\times10^{-3}\approx5.0\times10^{-3}\,\mathrm{H}$。管内 $B=\mu_0nI=4\pi\times10^{-7}\times2000\times2\approx5.0\times10^{-3}\,\mathrm{T}$，储能 $W=\frac12LI^2\approx1.0\times10^{-2}\,\mathrm{J}$。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：前置，本页用到它的场强、通量与环流。
- [磁介质、磁性材料与磁场能量](magnetic-media-energy.md)：后续专题，展开磁化规律、磁路与磁场能量。
- [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)：跨课程数学工具，矢量分析与场论。

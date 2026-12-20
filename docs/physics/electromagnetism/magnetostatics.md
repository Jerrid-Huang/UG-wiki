# 稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应

电荷运动形成电流，电流在周围激发磁场，磁场又对运动的电荷施力——电与磁由此连成一体。本页先刻画稳恒电流，再由毕奥-萨伐尔定律与安培环路定理计算磁场，随后处理磁介质，最后讨论变化磁场如何产生电动势，并把自感、互感与磁场能量联系起来。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（场强、通量、环流与电势）
    - 后续：[麦克斯韦方程组与电磁波](maxwell-waves.md)、[光的特性](../quantum/light.md)（光是电磁波）；波动方程的解法见[数学物理方程](../../math/math-physics/pde-modeling.md)

## 1. 电流与稳恒条件

!!! abstract "定义 1.1（电流强度与电流密度）"
    电荷的定向流动形成电流。单位时间内通过某曲面的电荷量称为**电流强度** $I=dq/dt$，单位安培 $\mathrm{A}=\mathrm{C/s}$；更细致的描述是**电流密度**矢量 $\boldsymbol j$，其方向为该点正电荷运动的方向，大小等于单位时间穿过垂直于 $\boldsymbol j$ 的单位面积的电荷量。二者由

    $$I=\int_S\boldsymbol j\cdot d\boldsymbol S$$

    相联系。若载流子的电荷为 $q$、数密度为 $n$、漂移速度为 $\boldsymbol v$，则 $\boldsymbol j=nq\boldsymbol v$；对 $I$ 的积分而言，只有垂直于 $S$ 的分量起作用。

!!! abstract "定理 1.1（电荷守恒与稳恒条件）"
    任意闭合曲面流出的净电流等于面内电荷的减少率，写成**连续性方程**

    $$\frac{\partial\rho}{\partial t}+\nabla\cdot\boldsymbol j=0 .$$

    稳恒电流时各处电荷密度不随时间变化，故 $\nabla\cdot\boldsymbol j=0$：电流线既无源头也无汇尾，只能闭合。

??? note "证明"
    **要证**：连续性方程成立；稳恒时 $\nabla\cdot\boldsymbol j=0$。

    **已知**：(1) 电流强度与电流密度的关系 $I=\oint_S\boldsymbol j\cdot d\boldsymbol S$（定义 1.1）；(2) 电荷守恒：电荷既不能创生也不能消灭。

    **第一步**：取固定体积 $V$（边界为闭合面 $S$，$\boldsymbol n$ 向外）。单位时间经 $S$ 流出的电荷量为 $\oint_S\boldsymbol j\cdot d\boldsymbol S$。

    **第二步**：流出使 $V$ 内电荷减少，减少率为 $-\dfrac{d}{dt}\int_V\rho\,dV=-\int_V\dfrac{\partial\rho}{\partial t}\,dV$。由电荷守恒两者相等：$\oint_S\boldsymbol j\cdot d\boldsymbol S=-\int_V\dfrac{\partial\rho}{\partial t}\,dV$。

    **第三步**：由散度定理，左端等于 $\int_V\nabla\cdot\boldsymbol j\,dV$；因 $V$ 任意，两边的被积函数逐点相等，得 $\dfrac{\partial\rho}{\partial t}+\nabla\cdot\boldsymbol j=0$。

    **第四步**：稳恒时 $\partial\rho/\partial t=0$，故 $\nabla\cdot\boldsymbol j=0$，电流线闭合。

    **结论**：连续性方程与稳恒条件成立。$\square$

!!! abstract "定义 1.2（欧姆定律的微分形式）"
    各向同性导体中，电流密度与该点场强成正比：

    $$\boldsymbol j=\sigma\boldsymbol E,\qquad \rho_e=\frac{1}{\sigma},$$

    $\sigma$ 为电导率、$\rho_e$ 为电阻率。对截面均匀、长为 $l$ 的导体沿电流方向积分，得 $I=U/R$，其中 $R=\rho_el/S$ 称为**电阻**。金属的电阻率随温度升高而增大，因为晶格振动加剧、电子的平均自由程变短。

## 2. 毕奥-萨伐尔定律

!!! abstract "定义 2.1（磁感应强度）"
    运动电荷在磁场中受到 $\boldsymbol F=q\boldsymbol v\times\boldsymbol B$（洛伦兹力的磁力部分）。由此定义**磁感应强度**（magnetic induction）$\boldsymbol B$：其大小为 $B=F_\perp/(|q|v)$（$F_\perp$ 为垂直于速度的力），方向由 $\boldsymbol v\times\boldsymbol B$ 确定。单位为特斯拉 $\mathrm{T}=\mathrm{N/(A\cdot m)}$，$1\,\mathrm{T}=10^4\,\mathrm{Gs}$。电荷受到的总力为 $\boldsymbol F=q(\boldsymbol E+\boldsymbol v\times\boldsymbol B)$。

    磁力总垂直于速度，故对电荷不做功，只改变运动方向；这一点与静电力本质不同，也使磁场无法像静电场那样用“势能”按标量处理。

!!! abstract "定义 2.2（毕奥-萨伐尔定律）"
    电流元 $I\,d\boldsymbol l$ 在相对位置 $\boldsymbol r$ 处（$\boldsymbol r$ 由电流元指向场点）产生的磁感应强度为

    $$d\boldsymbol B=\frac{\mu_0}{4\pi}\frac{I\,d\boldsymbol l\times\boldsymbol r}{r^3},\qquad \mu_0=4\pi\times10^{-7}\ \mathrm{N/A^2},$$

    $\mu_0$ 称为真空磁导率（permeability of vacuum）。任意电流分布的磁场由叠加得到，体电流以 $\boldsymbol j\,dV$ 代换 $I\,d\boldsymbol l$：

    $$\boldsymbol B=\frac{\mu_0}{4\pi}\int\frac{I\,d\boldsymbol l\times\boldsymbol r}{r^3}.$$

!!! abstract "定理 2.1（无限长直导线的磁场）"
    载电流 $I$ 的无限长直导线在距它 $a$ 处的磁感应强度为

    $$B=\frac{\mu_0 I}{2\pi a},$$

    方向由右手螺旋定则确定，磁感线是以导线为轴的同心圆。

??? note "证明"
    **要证**：$B=\mu_0I/(2\pi a)$。

    **已知**：(1) 毕奥-萨伐尔定律（定义 2.2）；(2) 磁场叠加原理（定义 2.2）。

    **第一步**（选坐标）：取导线为 $z$ 轴，场点为 $(a,0,0)$，电流元位于 $z$ 处。则 $d\boldsymbol l=dz\,\hat{\boldsymbol z}$，$\boldsymbol r=a\hat{\boldsymbol x}-z\hat{\boldsymbol z}$，$r=\sqrt{a^2+z^2}$。

    **第二步**（算叉积）：$d\boldsymbol l\times\boldsymbol r=dz\,\hat{\boldsymbol z}\times(a\hat{\boldsymbol x}-z\hat{\boldsymbol z})=a\,dz\,\hat{\boldsymbol y}$，故 $dB=\dfrac{\mu_0I}{4\pi}\dfrac{a\,dz}{(a^2+z^2)^{3/2}}$，方向沿 $\hat{\boldsymbol y}$，即绕导线的切向。

    **第三步**（积分）：$\int_{-\infty}^{\infty}\dfrac{dz}{(a^2+z^2)^{3/2}}=\dfrac{1}{a^2}\Big[\dfrac{z}{\sqrt{a^2+z^2}}\Big]_{-\infty}^{\infty}=\dfrac{2}{a^2}$，故 $B=\dfrac{\mu_0Ia}{4\pi}\cdot\dfrac{2}{a^2}=\dfrac{\mu_0I}{2\pi a}$。

    **结论**：$B=\mu_0I/(2\pi a)$，磁感线为同心圆。$\square$

!!! abstract "定理 2.2（圆电流轴线上的磁场）"
    半径为 $R$、载电流 $I$ 的圆线圈，在其轴线上距圆心 $x$ 处的磁感应强度沿轴线方向，大小为

    $$B=\frac{\mu_0IR^2}{2(R^2+x^2)^{3/2}};$$

    圆心处 $B_0=\dfrac{\mu_0I}{2R}$，远处 $x\gg R$ 时 $B\approx\dfrac{\mu_0IR^2}{2x^3}$，与 $x^3$ 成反比而与直导线的 $1/a$ 不同——这是“磁偶极子”场的特征。

??? note "证明"
    **要证**：轴线上的 $B$ 如上式。

    **已知**：(1) 毕奥-萨伐尔定律（定义 2.2）；(2) 叠加原理。

    **第一步**（每个电流元的贡献）：线圈上每个电流元到轴线上场点的距离都是 $\sqrt{R^2+x^2}$，且 $d\boldsymbol l$ 与 $\boldsymbol r$ 垂直，故 $dB=\dfrac{\mu_0I\,dl}{4\pi(R^2+x^2)}$。

    **第二步**（对称性消去垂直分量）：取关于轴线对称的两个电流元，其 $dB$ 的垂直分量大小相等、方向相反而抵消，只剩沿轴分量 $dB_x=dB\cdot\dfrac{R}{\sqrt{R^2+x^2}}$。

    **第三步**（积分）：$\int dl=2\pi R$，故 $B=\dfrac{\mu_0I}{4\pi(R^2+x^2)}\cdot\dfrac{R}{\sqrt{R^2+x^2}}\cdot2\pi R=\dfrac{\mu_0IR^2}{2(R^2+x^2)^{3/2}}$。

    **第四步**（特例）：$x=0$ 给出 $B_0=\mu_0I/(2R)$；$x\gg R$ 时 $(R^2+x^2)^{3/2}\approx x^3$。

    **结论**：轴线磁场沿轴，大小如上。$\square$

## 3. 安培环路定理

!!! abstract "定理 3.1（安培环路定理）"
    真空中磁感应强度沿任意闭合路径的环流，只由穿过该路径所围曲面的电流代数和决定：

    $$\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0\sum I_{\text{内}},$$

    电流的正负由右手螺旋定则确定：右手四指沿回路绕行方向，拇指指向者为正。

??? note "证明"
    **要证**：$\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0I_{\text{内}}$（单根长直导线，再推广）。

    **已知**：(1) 无限长直导线的磁场 $B=\mu_0I/(2\pi a)$（定理 2.1）；(2) 叠加原理（定义 2.2）；(3) 回路上一点绕导线的角坐标 $\varphi$ 满足 $d\boldsymbol l$ 的切向分量为 $a\,d\varphi$。

    **第一步**（绕导线一周的圆周）：$\boldsymbol B$ 沿圆周切向且与 $d\boldsymbol l$ 同向，$\boldsymbol B\cdot d\boldsymbol l=\dfrac{\mu_0I}{2\pi a}\cdot a\,d\varphi=\dfrac{\mu_0I}{2\pi}d\varphi$，积分得 $\dfrac{\mu_0I}{2\pi}\cdot2\pi=\mu_0I$。

    **第二步**（任意形状的回路）：把 $\oint_L d\varphi$ 看作回路的**环绕数**乘以 $2\pi$——套住导线时 $\varphi$ 净变化 $2\pi$，不套住时回到初值、净变化为零，故分别得 $\mu_0I$ 与 $0$。

    **第三步**（多次穿过与多个电流）：回路套住导线 $N$ 次时 $\varphi$ 净变化 $2\pi N$，得 $\mu_0NI$；对多个电流按叠加原理逐项相加，反向电流贡献负值。

    **结论**：$\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0\sum I_{\text{内}}$。$\square$

与高斯定理一样，安培环路定理要真正算出磁场，需要先由对称性判断 $\boldsymbol B$ 在所选回路上大小恒定且与路径相切；否则它只能给出环流的整体信息。长直导线、同轴电缆、螺线管与螺绕环都满足这种对称性。

!!! abstract "定理 3.2（长直螺线管的磁场）"
    密绕的无限长直螺线管（单位长度 $n$ 匝，通电流 $I$）内部磁场均匀、平行于轴，大小为 $B=\mu_0nI$；管外磁场为零。

??? note "证明"
    **要证**：管内 $B=\mu_0nI$，管外 $B=0$。

    **已知**：安培环路定理（定理 3.1）；无限长螺线管的平移对称性（沿轴移动场不变）与绕轴旋转对称性。

    **第一步**（管外为零）：若管外有沿轴的分量 $B_z$，由平移对称性它沿轴不变，但远处 $\boldsymbol B$ 必须趋于零，故 $B_z=0$；径向与环向分量由 $\nabla\cdot\boldsymbol B=0$ 与旋转对称性同样为零。

    **第二步**（取矩形回路）：一边在管内、平行于轴（长 $l$），一边在管外，两短边垂直于轴。管外三边与 $\boldsymbol B$ 垂直或其上 $\boldsymbol B=0$，环流只有 $Bl$。

    **第三步**（包围的电流）：回路每穿过一条导线一次，共穿过 $nl$ 条，故 $\sum I_{\text{内}}=nlI$。由安培环路定理 $Bl=\mu_0nlI$，得 $B=\mu_0nI$。

    **结论**：管内均匀磁场 $\mu_0nI$，管外为零；半无限长或有限长螺线管在端点处场强约为 $\mu_0nI/2$。$\square$

## 4. 磁介质

!!! abstract "定义 4.1（磁化强度与磁化电流）"
    磁介质中分子电流（以及电子的轨道磁矩与自旋磁矩）的集体取向，用单位体积内分子磁矩的矢量和描述，称为**磁化强度**（magnetization）

    $$\boldsymbol M=\frac{1}{\Delta V}\sum_i\boldsymbol m_i .$$

    磁化使介质中出现**磁化电流**（束缚电流）：穿过任意回路所围曲面的磁化电流为 $I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l$，等价地，体密度 $\boldsymbol j_M=\nabla\times\boldsymbol M$、面密度 $\boldsymbol K_M=\boldsymbol M\times\boldsymbol n$（$\boldsymbol n$ 为外法向）。

!!! abstract "定理 4.1（磁场强度与介质中的安培环路定理）"
    定义**磁场强度** $\boldsymbol H=\dfrac{\boldsymbol B}{\mu_0}-\boldsymbol M$，则

    $$\oint_L\boldsymbol H\cdot d\boldsymbol l=\sum I_{0,内},$$

    即 $\boldsymbol H$ 的环流只由传导电流决定。各向同性线性磁介质中 $\boldsymbol M=\chi_m\boldsymbol H$，于是 $\boldsymbol B=\mu_0(1+\chi_m)\boldsymbol H=\mu_0\mu_r\boldsymbol H$。

??? note "证明"
    **要证**：$\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,内}$。

    **已知**：(1) 真空中安培环路定理 $\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0I_{\text{内}}$（定理 3.1）；(2) $I_M=\oint_L\boldsymbol M\cdot d\boldsymbol l$（定义 4.1）；(3) $\boldsymbol H=\boldsymbol B/\mu_0-\boldsymbol M$（定理 4.1 中 $\boldsymbol H$ 的定义）。

    **第一步**：穿过回路的电流包括传导电流与磁化电流，$I_{\text{内}}=I_{0,内}+I_M$，由 (1) 得 $\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0I_{0,内}+\mu_0I_M$。

    **第二步**：把 (2) 代入，得 $\oint_L\boldsymbol B\cdot d\boldsymbol l=\mu_0I_{0,内}+\mu_0\oint_L\boldsymbol M\cdot d\boldsymbol l$。

    **第三步**：移项合并 $\oint_L\Big(\dfrac{\boldsymbol B}{\mu_0}-\boldsymbol M\Big)\cdot d\boldsymbol l=I_{0,内}$，即 $\oint_L\boldsymbol H\cdot d\boldsymbol l=I_{0,内}$。

    **结论**：磁场强度的环流只由传导电流决定，介质的磁化被并入 $\boldsymbol H$ 的定义之中。$\square$

按磁化率把介质分为三类：

| 类型 | 磁化率 $\chi_m$ | 特征 |
| :--- | :--- | :--- |
| 顺磁质 | $\chi_m>0$，约 $10^{-5}$ | 分子有固有磁矩，$\boldsymbol M$ 与 $\boldsymbol H$ 同向，略增强磁场 |
| 抗磁质 | $\chi_m<0$，约 $-10^{-5}$ | 无固有磁矩，感生磁矩与外场反向，略减弱磁场 |
| 铁磁质 | 非线性，可达 $10^{3}$ | 存在磁畴，$\mu_r$ 随 $\boldsymbol H$ 变化，有磁滞、饱和与居里温度 |

两种介质的分界面上，磁场满足 $B_{1n}=B_{2n}$（由 $\nabla\cdot\boldsymbol B=0$ 作扁盒面得到）与 $H_{1t}=H_{2t}$（界面上无传导电流时由安培环路定理得到）；前者说明磁感线法向连续，后者说明高磁导率材料中的场线倾向于平行于界面。

## 5. 电磁感应

!!! abstract "定义 5.1（磁通量与电动势）"
    穿过曲面 $S$ 的**磁通量**（magnetic flux）为

    $$\Phi=\int_S\boldsymbol B\cdot d\boldsymbol S,$$

    单位韦伯 $\mathrm{Wb}=\mathrm{T\cdot m^2}$。回路中的**电动势**（electromotive force）定义为单位正电荷沿回路一周所受非静电力做的功：

    $$\mathcal E=\oint_L\boldsymbol f\cdot d\boldsymbol l,$$

    $\boldsymbol f$ 是单位电荷所受的非静电力；若非静电力来自电场，则 $\mathcal E=\oint_L\boldsymbol E\cdot d\boldsymbol l$。电动势是电源把其他形式能量转化为电能的量度，与电势差不同：后者沿闭合路径积分为零。

!!! abstract "定理 5.1（法拉第电磁感应定律）"
    回路中的感应电动势等于穿过回路的磁通量变化率的负值：

    $$\mathcal E=-\frac{d\Phi}{dt}.$$

    对 $N$ 匝串联的线圈，磁链为 $\Psi=N\Phi$，故 $\mathcal E=-N\dfrac{d\Phi}{dt}$。负号体现**楞次定律**：感应电流产生的磁场总是阻碍原磁通量的变化。

磁通量的变化有两条来源，对应两种机制：导体运动引起的**动生电动势**，其非静电力是洛伦兹力 $\boldsymbol v\times\boldsymbol B$；磁场随时间变化引起的**感生电动势**，其非静电力来自麦克斯韦所假设的**涡旋电场**：它的电力线是闭合曲线，与静电场有本质差别，并满足 $\nabla\times\boldsymbol E_{\rm ind}=-\partial\boldsymbol B/\partial t$。这两条“耦合项”（变化的磁场产生电场、变化的电场产生磁场）合起来，使电磁场能够脱离电荷与电流独立传播——这正是下一节电磁波的由来。

!!! abstract "定理 5.2（动生电动势）"
    长为 $l$ 的直导线在均匀磁场 $\boldsymbol B$ 中以速度 $\boldsymbol v$ 平动，若 $\boldsymbol B$、$\boldsymbol v$ 与导线两两垂直，则导线中的动生电动势为

    $$\mathcal E=vBl .$$

??? note "证明"
    **要证**：$\mathcal E=vBl$。

    **已知**：(1) 磁力 $\boldsymbol F=q\boldsymbol v\times\boldsymbol B$（定义 2.1）；(2) 电动势的定义（定义 5.1）；(3) 法拉第定律（定理 5.1）。

    **第一步**（非静电力途径）：导线中的自由电子随导线以速度 $\boldsymbol v$ 运动，受磁力 $q\boldsymbol v\times\boldsymbol B$。因 $\boldsymbol v\perp\boldsymbol B$，该力大小为 $qvB$、方向沿导线，把电子推向一端，相当于单位正电荷受非静电力 $\boldsymbol v\times\boldsymbol B$。

    **第二步**（沿导线积分）：$\boldsymbol v\times\boldsymbol B$ 与导线平行、大小恒为 $vB$，故 $\mathcal E=\int_0^lvB\,dl=vBl$。

    **第三步**（磁通量途径）：导线在 $dt$ 内扫过面积 $lv\,dt$，磁通量改变 $d\Phi=Blv\,dt$，由法拉第定律 $|\mathcal E|=d\Phi/dt=vBl$，与第二步一致；正负号由楞次定律给出。

    **结论**：$\mathcal E=vBl$。$\square$

## 6. 自感、互感与磁场能量

!!! abstract "定义 6.1（自感与互感）"
    回路电流变化时穿过自身的磁通随之变化，定义**自感系数**（自感）

    $$\Psi=LI,\qquad \mathcal E_L=-L\frac{dI}{dt},$$

    $\Psi=N\Phi$ 为磁链（$N$ 匝线圈）。单位亨利 $\mathrm{H}=\mathrm{Wb/A}=\mathrm{V\cdot s/A}$。两个回路的**互感系数** $M$ 满足 $\Psi_{21}=MI_1$ 与 $\mathcal E_2=-M\,dI_1/dt$，且 $M_{12}=M_{21}$（由 $\frac12\int\boldsymbol j_1\cdot\boldsymbol A_2\,dV=\frac12\int\boldsymbol j_2\cdot\boldsymbol A_1\,dV$ 可得），故只有一个互感系数。$L$ 与 $M$ 只由线圈的几何形状、相对位置与介质决定，与电流无关。

!!! abstract "定理 6.1（磁场能量密度）"
    载流回路建立磁场时电源做的功以磁场能储存，$W=\frac12LI^2$；这部分能量可写成能量密度的体积分

    $$W=\int_V\frac12\boldsymbol B\cdot\boldsymbol H\,dV ,$$

    真空中 $\boldsymbol B=\mu_0\boldsymbol H$，上式退化为 $\int_V\frac{B^2}{2\mu_0}\,dV$。

??? note "证明"
    **要证**：$W=\frac12LI^2$ 等于 $\int_V\frac12\boldsymbol B\cdot\boldsymbol H\,dV$（以无限长直螺线管为例，再推广）。

    **已知**：(1) 自感电动势 $\mathcal E_L=-L\,dI/dt$（定义 6.1）；(2) 长直螺线管的磁场 $B=\mu_0nI$（定理 3.2）；(3) 磁链 $\Psi=N\Phi$（定义 6.1）。

    **第一步**（电源做功）：电流由 $0$ 增至 $I$ 的过程中，电源须克服自感电动势，功率为 $-\mathcal E_LI=LI\,dI/dt$，故 $W=\int_0^ILI'\,dI'=\frac12LI^2$。

    **第二步**（螺线管的自感）：设体积 $V=Sl$、总匝数 $N=nl$，磁链 $\Psi=NBS=nl\cdot\mu_0nI\cdot S=\mu_0n^2VI$，故 $L=\Psi/I=\mu_0n^2V$。

    **第三步**（换成场量）：$W=\frac12\mu_0n^2VI^2$，而 $H=nI$、$B=\mu_0H$，故 $\mu_0n^2I^2=BH$，代入得 $W=\dfrac12BHV$。

    **第四步**（一般情形）：把 $\boldsymbol B=\nabla\times\boldsymbol A$ 代入并用分部积分，可得 $\dfrac12\int\boldsymbol B\cdot\boldsymbol H\,dV=\dfrac12\int\boldsymbol j\cdot\boldsymbol A\,dV$（线性介质中），后者正是电源维持电流所做的功 $\frac12LI^2$，故上式对任意稳恒电流分布成立。

    **结论**：磁场能量以密度 $\frac12\boldsymbol B\cdot\boldsymbol H$ 分布于磁场中；真空中即 $\dfrac{B^2}{2\mu_0}$。$\square$

## 例题

!!! example "例 1.1（载流圆柱导体的磁场）"
    半径为 $R$ 的长直圆柱导体，电流 $I$ 沿轴向均匀分布在截面上。求导体内外的磁感应强度，并画出 $B$ 随半径的变化。

??? note "解答"
    **第一步**（选回路）：由轴对称性，$\boldsymbol B$ 沿以轴为心的圆周切向、大小只依赖半径 $r$，取该圆周为安培环路，则 $\oint_L\boldsymbol B\cdot d\boldsymbol l=2\pi rB$。

    **第二步**（导体外 $r>R$）：回路内包含全部电流 $I$，由安培环路定理 $2\pi rB=\mu_0I$，得 $B=\dfrac{\mu_0I}{2\pi r}$，与长直导线相同，即电流在截面上如何分布不影响外部磁场。

    **第三步**（导体内 $r<R$）：电流均匀分布，回路内包含的电流为 $I\cdot\dfrac{\pi r^2}{\pi R^2}=I\dfrac{r^2}{R^2}$，故 $2\pi rB=\mu_0I\dfrac{r^2}{R^2}$，得 $B=\dfrac{\mu_0Ir}{2\pi R^2}$。

    **第四步**（讨论）：$B$ 在内部与 $r$ 成正比、在外部与 $r$ 成反比，于 $r=R$ 处连续并取最大值 $\dfrac{\mu_0I}{2\pi R}$；这与均匀带电球体内外场强的“线性—反比”结构完全平行，只是场的类型不同。$\square$

!!! example "例 1.2（长直导线与矩形线圈的互感）"
    无限长直导线与一个共面矩形线圈，线圈的边长为 $a$（垂直于导线）与 $b$（平行于导线），近边到导线的距离为 $d$。求二者的互感系数；若导线中电流为 $I=I_0\sin\omega t$，求线圈中的感应电动势。

??? note "解答"
    **第一步**（导线周围的场）：由定理 2.1，导线在距离 $r$ 处的磁场为 $B=\dfrac{\mu_0I}{2\pi r}$，在线圈所在平面内垂直于平面。

    **第二步**（求磁通）：把线圈沿垂直导线方向分成宽 $dr$、长 $b$ 的窄条，穿过窄条的磁通为 $B\,b\,dr$，故 $\Phi=\dfrac{\mu_0Ib}{2\pi}\int_d^{d+a}\dfrac{dr}{r}=\dfrac{\mu_0Ib}{2\pi}\ln\dfrac{d+a}{d}$。

    **第三步**（互感）：由 $\Phi=MI$ 得 $M=\dfrac{\mu_0b}{2\pi}\ln\Big(1+\dfrac ad\Big)$。$M$ 随 $a$ 增大而增大、随 $d$ 增大而减小，符合“越近耦合越强”的直觉。

    **第四步**（感应电动势）：$\mathcal E=-M\dfrac{dI}{dt}=-\dfrac{\mu_0bI_0\omega}{2\pi}\ln\Big(1+\dfrac ad\Big)\cos\omega t$，即电动势与电流的相位差为 $90^\circ$。$\square$

## 习题

1. 两条平行长直导线相距 $d$，通以同向电流 $I$。(1) 求两导线连线中点处的磁感应强度；(2) 求单位长度导线所受的安培力。

2. 边长为 $a$ 的正方形线圈载有电流 $I$。求正方形中心处的磁感应强度。

3. 长 $1\,\mathrm{m}$、截面积 $10\,\mathrm{cm^2}$ 的螺线管共绕 $2000$ 匝。求自感；当通以 $2\,\mathrm{A}$ 电流时，求管内的磁感应强度与储存的磁场能量。

??? note "习题答案"
    **1.** (1) 两导线在中点产生的磁场大小相等（$B=\dfrac{\mu_0I}{2\pi(d/2)}$）、方向相反，故 $B=0$。(2) 每条导线处在另一条导线的场中，单位长度受力 $\dfrac{F}{l}=IB=\dfrac{\mu_0I^2}{2\pi d}$，同向电流相互吸引。

    **2.** 一条边在中心处产生的场：由有限长直导线的公式 $B=\dfrac{\mu_0I}{4\pi r}(\sin\alpha_1+\sin\alpha_2)$，此处 $r=\dfrac a2$、$\alpha_1=\alpha_2=45^\circ$，得 $B_1=\dfrac{\mu_0I}{2\pi a}\cdot\sqrt2$。四条边的贡献同向叠加，故 $B=4B_1=\dfrac{2\sqrt2\mu_0I}{\pi a}\approx\dfrac{0.90\mu_0I}{a}$。

    **3.** 单位长度匝数 $n=2000\,\mathrm{m^{-1}}$，体积 $V=Sl=1.0\times10^{-3}\,\mathrm{m^3}$，故 $L=\mu_0n^2V=4\pi\times10^{-7}\times4\times10^6\times10^{-3}\approx5.0\times10^{-3}\,\mathrm{H}$。管内 $B=\mu_0nI=4\pi\times10^{-7}\times2000\times2\approx5.0\times10^{-3}\,\mathrm{T}$，储能 $W=\frac12LI^2\approx1.0\times10^{-2}\,\mathrm{J}$。

## 相关页面

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：场的通量与环流、导体与介质、电容与静电能。

- [稳恒电流与电路](steady-current-circuits.md)：电流密度、欧姆定律、电源与电动势、基尔霍夫定律与 RC 暂态。

- [磁介质、磁性材料与磁场能量](magnetic-media-energy.md)：磁化规律、磁路与磁屏蔽、磁场能量密度。

- [电磁感应与暂态过程](induction-transients.md)：法拉第定律、动生与感生电动势、互感自感与 RLC 暂态。

- [交流电路与电力输送](ac-circuits-power.md)：相量法、复阻抗、功率因数、变压器与高压输电。

- [麦克斯韦方程组与电磁波](maxwell-waves.md)：位移电流、涡旋电场与电磁波方程。

- [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)：波动方程与定解问题的提法。

- [光的特性](../quantum/light.md)：光作为电磁波的干涉与衍射。

# 点的运动学与刚体运动学

运动的描述必须先选定参考系：矢量法把位置写成时间的矢量函数，坐标法把它展开成分量，自然坐标法则直接区分速率变化与方向变化。刚体运动可分解为随基点的平动与绕基点的转动，平面运动、定点运动与一般运动由此共用一套速度、加速度分布公式。本页建立这些公式并给出基点法、速度瞬心与科氏加速度；欧拉角与定点转动的完整动力学见[刚体运动学与定点转动](rigid-body.md)。

!!! tip "前置与后续"
    - 前置：[数学物理方法](../../math/math-physics/index.md) 中的矢量微分与空间曲线；[线性方程组](../../math/ode/ode-systems.md) 中的二阶常系数方程与相平面。
    - 后续：[刚体运动学与定点转动](rigid-body.md) 把第 6 节的定点运动展开为欧拉角与定点转动动力学；[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md) 把速度与加速度分布用于动量、动量矩和动能定理。

## 1. 点的运动描述

点是最简单的运动学对象。选定参考系与坐标系后，位矢随时间的变化给出轨迹，位矢的一阶、二阶时间导数给出速度与加速度；换用不同坐标只改变分量形式，不改变这两个矢量本身。

!!! abstract "定义 1.1（运动方程、速度与加速度）"
    取定参考系与坐标系 $Oxyz$。动点的位矢 $\boldsymbol r(t)$ 随时间的函数关系称**运动方程**，其矢端曲线称**轨迹**；一阶、二阶时间导数

    $$\boldsymbol v=\dot{\boldsymbol r},\qquad \boldsymbol a=\ddot{\boldsymbol r}$$

    分别称**速度**与**加速度**。在极坐标中取正交动标架 $\hat{\boldsymbol e}_r,\hat{\boldsymbol e}_\varphi$，速度与加速度为

    $$\boldsymbol v=\dot r\hat{\boldsymbol e}_r+r\dot\varphi\hat{\boldsymbol e}_\varphi,\qquad \boldsymbol a=(\ddot r-r\dot\varphi^2)\hat{\boldsymbol e}_r+(r\ddot\varphi+2\dot r\dot\varphi)\hat{\boldsymbol e}_\varphi.$$

!!! abstract "定理 1.1（自然坐标与切向、法向加速度）"
    沿轨迹取弧坐标 $s$，令 $\hat{\boldsymbol\tau}$ 为切线单位矢量、$\hat{\boldsymbol n}$ 为主法线单位矢量、$\rho$ 为曲率半径。则 $\boldsymbol v=v\hat{\boldsymbol\tau}$，且

    $$\boldsymbol a=\dot v\hat{\boldsymbol\tau}+\frac{v^2}{\rho}\hat{\boldsymbol n}=a_\tau\hat{\boldsymbol\tau}+a_n\hat{\boldsymbol n},$$

    其中 $a_\tau,a_n$ 分别称**切向加速度**与**法向加速度**。

??? note "证明"
    **要证**：$\boldsymbol a=\dot v\hat{\boldsymbol\tau}+\frac{v^2}{\rho}\hat{\boldsymbol n}$。

    **已知**：（i）$\boldsymbol v=v\hat{\boldsymbol\tau}$，$v=\dot s$；（ii）弧长参数化曲线的单位切矢量满足 $\mathrm d\hat{\boldsymbol\tau}/\mathrm ds=\hat{\boldsymbol n}/\rho$。

    **第一步（分解）**：对（i）求时间导数，得 $\boldsymbol a=\dot v\hat{\boldsymbol\tau}+v\dot{\hat{\boldsymbol\tau}}$。

    **第二步（链式法则）**：由（ii），$\dot{\hat{\boldsymbol\tau}}=\frac{\mathrm d\hat{\boldsymbol\tau}}{\mathrm ds}\dot s=\frac{v}{\rho}\hat{\boldsymbol n}$。

    **结论**：代入第一步即得分解式；第一项只改变速率，第二项只改变速度方向，$|\boldsymbol a|=\sqrt{a_\tau^2+a_n^2}$。$\square$

量纲核对：$[a_\tau]=[v^2/\rho]=\mathrm{m/s^2}$；直线运动 $\rho\to\infty$ 时 $a_n\to0$，匀速圆周运动 $a_\tau=0$、$a_n=v^2/\rho$。

## 2. 刚体平动与定轴转动

平动使刚体上各点的速度与加速度相同，定轴转动则使各点绕同一条轴作半径不同的圆周运动。二者既是独立的基本运动形式，也是分解平面运动与一般运动的两个基本成分。

!!! abstract "定义 2.1（平动）"
    在固定参考系中，刚体运动时若其上任意一条直线始终平行于初始位置，称**平动**。取刚体上任意两点 $A,B$，$\boldsymbol r_B=\boldsymbol r_A+\overrightarrow{AB}$，其中 $\overrightarrow{AB}$ 为刚体上固连的常矢量；求导得 $\boldsymbol v_B=\boldsymbol v_A$，$\boldsymbol a_B=\boldsymbol a_A$。

!!! abstract "定义 2.2（定轴转动）"
    在固定参考系中，刚体上有两点固定不动时称**定轴转动**，过两点的直线为转轴。定轴转动只有一个自由度，取转角 $\varphi(t)$ 为广义坐标，角速度与角加速度为

    $$\omega=\dot\varphi,\qquad \varepsilon=\ddot\varphi,$$

    方向沿转轴并由右手定则确定。

!!! abstract "定理 2.1（定轴转动的速度与加速度分布）"
    取转轴上一点 $O$ 为原点，刚体上点 $P$ 的位矢为 $\boldsymbol r$，其垂直于转轴的分量记为 $\boldsymbol r_\perp$，$r=|\boldsymbol r_\perp|$。则

    $$\boldsymbol v=\boldsymbol\omega\times\boldsymbol r,\qquad \boldsymbol a=\boldsymbol\varepsilon\times\boldsymbol r+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r),\qquad v=r\omega,\ a_\tau=r\varepsilon,\ a_n=r\omega^2.$$

??? note "证明"
    **要证**：上述速度、加速度公式及标量分量 $v=r\omega$、$a_\tau=r\varepsilon$、$a_n=r\omega^2$。

    **已知**：（i）定义 2.2 中定轴转动的 $\boldsymbol\omega=\omega\boldsymbol k$、$\boldsymbol\varepsilon=\varepsilon\boldsymbol k$ 沿转轴；（ii）$P$ 绕轴作半径为 $r$ 的圆周运动，其向径 $\boldsymbol r_\perp$ 以角速度 $\omega$ 绕轴转动。

    **第一步（速度）**：$P$ 的速度沿圆周切线，大小为 $v=\omega r$；用角速度矢量表示，$\boldsymbol v=\boldsymbol\omega\times\boldsymbol r=\boldsymbol\omega\times\boldsymbol r_\perp$。

    **第二步（加速度）**：对速度求导并用 $\dot{\boldsymbol\omega}=\boldsymbol\varepsilon$，得 $\boldsymbol a=\boldsymbol\varepsilon\times\boldsymbol r+\boldsymbol\omega\times\boldsymbol v=\boldsymbol\varepsilon\times\boldsymbol r+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r)$。第一项沿切线、为 $a_\tau=\varepsilon r$，第二项大小为 $\omega^2r$、沿 $-\boldsymbol r_\perp$ 指向轴。

    **结论**：即得标量式 $v=r\omega$、$a_\tau=r\varepsilon$、$a_n=r\omega^2$；$\omega=\varepsilon=0$ 时该瞬时各点速度、加速度为零。$\square$

量纲核对：$\omega$ 与 $\varepsilon$ 的单位分别为 $\mathrm{rad/s}$ 与 $\mathrm{rad/s^2}$；$r$ 是点到轴的垂直距离，不是位矢的模。

## 3. 平面运动基点法

平面运动中刚体上各点始终在平行于固定平面的平面内运动，垂直于该平面的直线作平动。取基点后，平面图形的运动分解为随基点的平动与绕基点的转动，速度分布由此完全确定。

!!! abstract "定义 3.1（平面运动与运动方程）"
    在固定参考系中，刚体运动时若其上每一点到某一固定平面的距离保持不变，称**平面运动**。取平面图形上的基点 $A$ 及图形内一条直线 $AB$ 相对固定轴 $Ox$ 的转角 $\varphi$，取 $\boldsymbol k$ 垂直运动平面并规定逆时针为正，则

    $$x_A=x_A(t),\quad y_A=y_A(t),\quad \varphi=\varphi(t)$$

    称**平面运动的运动方程**。平面运动有 $3$ 个自由度，可分解为随基点 $A$ 的平动与绕 $A$ 的转动。

!!! abstract "定理 3.1（基点法与速度投影定理）"
    设平面图形的角速度为 $\boldsymbol\omega=\omega\boldsymbol k$，$B$ 为图形上任一点，以 $A$ 为基点，则

    $$\boldsymbol v_B=\boldsymbol v_A+\boldsymbol\omega\times\overrightarrow{AB}.$$

    由此得到速度投影定理 $\boldsymbol v_A\cdot\overrightarrow{AB}=\boldsymbol v_B\cdot\overrightarrow{AB}$：任意两点的速度在两点连线上的投影相等。$\omega=0$ 时刚体作瞬时平动，各点速度相同。

??? note "证明"
    **要证**：$\boldsymbol v_B=\boldsymbol v_A+\boldsymbol\omega\times\overrightarrow{AB}$ 与 $\boldsymbol v_A\cdot\overrightarrow{AB}=\boldsymbol v_B\cdot\overrightarrow{AB}$。

    **已知**：定义 3.1 中随基点 $A$ 的平动与绕 $A$ 的转动；$\boldsymbol\omega=\omega\boldsymbol k$ 垂直于运动平面；$\overrightarrow{AB}$ 为刚体上的固连矢量。

    **第一步（相对速度）**：$B$ 绕 $A$ 以角速度 $\boldsymbol\omega$ 转动，相对速度为 $\boldsymbol\omega\times\overrightarrow{AB}$；加上 $A$ 的速度即得基点法公式。

    **第二步（投影）**：两边与 $\overrightarrow{AB}$ 点乘，利用 $(\boldsymbol\omega\times\overrightarrow{AB})\cdot\overrightarrow{AB}=0$，即得投影定理。

    **结论**：基点法公式与速度投影定理均成立。$\square$

量纲核对：$\boldsymbol\omega\times\overrightarrow{AB}$ 与 $\boldsymbol v$ 的单位均为 $\mathrm{m/s}$；速度投影定理只对速度成立，不能对加速度套用。

## 4. 速度瞬心与加速度分析

基点法表明速度场由基点速度与角速度决定。若平面内存在速度为零的点，速度场就简化为绕该点的转动；加速度也有类似的基点公式，但加速度为零的点与速度为零的点一般并不重合。

!!! abstract "定义 4.1（速度瞬心）"
    在平面运动中，若某瞬时图形上一点 $C$ 的速度为零，称 $C$ 为**速度瞬心**。

!!! abstract "定义 4.2（加速度瞬心）"
    若某瞬时图形上一点 $C^*$ 的加速度为零，称 $C^*$ 为**加速度瞬心**；它与速度瞬心一般不重合。

!!! abstract "定理 4.1（速度瞬心的存在与性质）"
    在平面运动中只要 $\omega\ne0$，图形上存在唯一的速度瞬心 $C$，且对图形上任一点 $M$ 有

    $$\boldsymbol v_M=\boldsymbol\omega\times\overrightarrow{CM}.$$

    若基点 $A$ 的速度为 $\boldsymbol v_A$，则 $\overrightarrow{AC}=\boldsymbol k\times\boldsymbol v_A/\omega$，其大小为 $AC=v_A/|\omega|$，方向由 $\boldsymbol v_A$ 顺着 $\boldsymbol\omega$ 转过 $90^\circ$；无滑动滚动时接触点即速度瞬心。

??? note "证明"
    **要证**：存在唯一 $C$ 使 $\boldsymbol v_C=0$，且 $\boldsymbol v_M=\boldsymbol\omega\times\overrightarrow{CM}$。

    **已知**：（i）定理 3.1 的基点法；（ii）$\boldsymbol\omega=\omega\boldsymbol k$，$\omega\ne0$，$\boldsymbol k$ 垂直于运动平面。

    **第一步（构造）**：取 $\overrightarrow{AC}=\boldsymbol k\times\boldsymbol v_A/\omega$，则 $\omega\boldsymbol k\times\overrightarrow{AC}=\boldsymbol k\times(\boldsymbol k\times\boldsymbol v_A)=-\boldsymbol v_A$，故 $\boldsymbol v_C=0$。

    **第二步（分布）**：对任意 $M$，$\boldsymbol v_M=\boldsymbol v_A+\omega\boldsymbol k\times\overrightarrow{AM}=\omega\boldsymbol k\times\overrightarrow{CM}$。

    **结论**：若另有 $C'$ 使 $\boldsymbol v_{C'}=0$，则 $\boldsymbol\omega\times\overrightarrow{CC'}=0$，由 $\omega\ne0$ 得 $C'=C$，故速度瞬心存在唯一。$\square$

!!! abstract "定理 4.2（加速度基点法）"
    以 $A$ 为基点，图形上任一点 $B$ 的加速度为

    $$\boldsymbol a_B=\boldsymbol a_A+\boldsymbol\varepsilon\times\overrightarrow{AB}+\boldsymbol\omega\times(\boldsymbol\omega\times\overrightarrow{AB}).$$

    在平面内记 $\boldsymbol\omega=\omega\boldsymbol k$、$\boldsymbol\varepsilon=\varepsilon\boldsymbol k$，则

    $$\boldsymbol a_B=\boldsymbol a_A+\varepsilon\boldsymbol k\times\overrightarrow{AB}-\omega^2\overrightarrow{AB},$$

    其中 $\varepsilon\boldsymbol k\times\overrightarrow{AB}$ 为相对切向加速度，$-\omega^2\overrightarrow{AB}$ 为相对法向加速度（由 $B$ 指向 $A$）。

??? note "证明"
    **要证**：上述加速度基点公式及其在平面内的分量形式。

    **已知**：（i）定理 3.1 的 $\boldsymbol v_B=\boldsymbol v_A+\boldsymbol\omega\times\overrightarrow{AB}$；（ii）$A,B$ 在刚体上固定，$\overrightarrow{AB}$ 固连于刚体，故 $\dot{\overrightarrow{AB}}=\boldsymbol\omega\times\overrightarrow{AB}$；（iii）$\boldsymbol\varepsilon=\dot{\boldsymbol\omega}$。

    **第一步（求导）**：对（i）求时间导数，得 $\boldsymbol a_B=\boldsymbol a_A+\boldsymbol\varepsilon\times\overrightarrow{AB}+\boldsymbol\omega\times\dot{\overrightarrow{AB}}$。

    **第二步（代入）**：由（ii），$\dot{\overrightarrow{AB}}=\boldsymbol\omega\times\overrightarrow{AB}$，代入即得上式；取 $\boldsymbol\omega=\omega\boldsymbol k$、$\boldsymbol\varepsilon=\varepsilon\boldsymbol k$，化为 $\boldsymbol a_B=\boldsymbol a_A+\varepsilon\boldsymbol k\times\overrightarrow{AB}-\omega^2\overrightarrow{AB}$。

    **结论**：相对切向项为 $\varepsilon\boldsymbol k\times\overrightarrow{AB}$、相对法向项为 $-\omega^2\overrightarrow{AB}$。$\square$

速度瞬心一般具有非零加速度（例 4.1 中为向心的 $v^2/R$），不能把“瞬时速度为零”当作“瞬时加速度为零”。量纲核对：$[\varepsilon AB]=[\omega^2 AB]=\mathrm{m/s^2}$。

## 5. 运动合成与科氏加速度

同一动点相对不同参考系有不同的运动。取定系与动系，可把动点的运动拆成随动系的牵连运动与相对动系的相对运动；速度可以直接相加，加速度则多出一项科氏加速度。

!!! abstract "定义 5.1（三种运动与三种速度、加速度）"
    取定参考系 $Oxyz$ 与动参考系 $O'x'y'z'$。动点相对定系的运动称**绝对运动**，相对动系的运动称**相对运动**；某瞬时动系上与动点重合的那一点相对定系的运动称**牵连运动**。相应的速度、加速度分别记为 $\boldsymbol v_a,\boldsymbol v_r,\boldsymbol v_e$ 与 $\boldsymbol a_a,\boldsymbol a_r,\boldsymbol a_e$。

!!! abstract "定理 5.1（速度合成定理与加速度合成定理）"
    在任意运动的动系中，

    $$\boldsymbol v_a=\boldsymbol v_e+\boldsymbol v_r,\qquad \boldsymbol a_a=\boldsymbol a_e+\boldsymbol a_r+\boldsymbol a_k,\qquad \boldsymbol a_k=2\boldsymbol\omega_e\times\boldsymbol v_r,$$

    其中 $\boldsymbol\omega_e$ 是动系的角速度，$\boldsymbol a_k$ 称**科氏加速度**，$\boldsymbol a_e$ 是瞬时重合点（不是动系上固定质点）的牵连加速度。动系作平动时 $\boldsymbol\omega_e=0$，故 $\boldsymbol a_k=0$、$\boldsymbol a_a=\boldsymbol a_e+\boldsymbol a_r$。

??? note "证明"
    **要证**：$\boldsymbol v_a=\boldsymbol v_e+\boldsymbol v_r$ 与 $\boldsymbol a_a=\boldsymbol a_e+\boldsymbol a_r+2\boldsymbol\omega_e\times\boldsymbol v_r$。

    **已知**：（i）定义 5.1 的绝对、相对与牵连运动；（ii）$\boldsymbol r_a=\boldsymbol r_{O'}+R\boldsymbol\rho$，其中 $O'$ 为动系原点、$R$ 为动系相对定系的正交矩阵、$\boldsymbol\rho$ 为动系内位矢，且 $R\dot{\boldsymbol\rho}=\boldsymbol v_r$、$R\ddot{\boldsymbol\rho}=\boldsymbol a_r$；（iii）固连矢量满足 $\dot R\boldsymbol\rho=\boldsymbol\omega_e\times(R\boldsymbol\rho)$，且 $\dot{\boldsymbol\omega}_e=\boldsymbol\varepsilon_e$。

    **第一步（速度）**：对（ii）求导，得 $\boldsymbol v_a=\boldsymbol v_{O'}+\dot R\boldsymbol\rho+R\dot{\boldsymbol\rho}=\boldsymbol v_{O'}+\boldsymbol\omega_e\times(R\boldsymbol\rho)+\boldsymbol v_r=\boldsymbol v_e+\boldsymbol v_r$。

    **第二步（加速度）**：再求导，由（iii）得 $\ddot R\boldsymbol\rho=\boldsymbol\varepsilon_e\times(R\boldsymbol\rho)+\boldsymbol\omega_e\times(\boldsymbol\omega_e\times(R\boldsymbol\rho))$、$\dot R\dot{\boldsymbol\rho}=\boldsymbol\omega_e\times\boldsymbol v_r$，故 $\boldsymbol a_a=\boldsymbol a_{O'}+\ddot R\boldsymbol\rho+2\dot R\dot{\boldsymbol\rho}+R\ddot{\boldsymbol\rho}=\boldsymbol a_e+\boldsymbol a_r+2\boldsymbol\omega_e\times\boldsymbol v_r$。

    **结论**：科氏项系数为 $2$：相对运动改变瞬时重合点的位置、动系转动改变相对速度的方向，各贡献一项 $\boldsymbol\omega_e\times\boldsymbol v_r$。$\square$

牵连点是瞬时重合点而非固定质点；科氏加速度仅当动系转动或作一般运动时才出现，动系平动时 $\boldsymbol a_k=0$ 是特例。量纲核对：$\omega_e v_r$ 与 $a$ 的单位均为 $\mathrm{m/s^2}$。

## 6. 刚体定点运动与一般运动

刚体只有一点固定时，其运动仍由三个参数描述，任一有限位移可看作绕过定点的某轴的一次转动。撤去定点约束后，一般运动分解为随基点的平动与绕基点的定点运动；速度场还可化成沿一条瞬时螺旋轴的平动与转动。

!!! abstract "定义 6.1（定点运动与一般运动）"
    在固定参考系中，刚体运动时若仅有一个点 $O$ 固定不动，称**定点运动**；若刚体上没有固定点、可在空间中任意运动，称**一般运动**。

!!! abstract "定理 6.1（欧拉位移定理与定点运动的速度、加速度）"
    定点运动中任一有限位移可看作绕过 $O$ 的某轴的一次转动（欧拉位移定理）；当位移趋于零时该轴的极限方向称**瞬时转动轴**。以 $\boldsymbol\omega$ 为角速度（沿瞬时转动轴），$\boldsymbol\varepsilon=\dot{\boldsymbol\omega}$，刚体上点 $P$ 的位矢为 $\boldsymbol r=\overrightarrow{OP}$，则

    $$\boldsymbol v=\boldsymbol\omega\times\boldsymbol r,\qquad \boldsymbol a=\boldsymbol\varepsilon\times\boldsymbol r+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r).$$

    第一项称**旋转加速度**，第二项称**向轴加速度**；$\boldsymbol\omega$ 与 $\boldsymbol\varepsilon$ 一般不共线。

??? note "证明"
    **要证**：任一有限位移有不动轴；定点运动的速度、加速度为上述两式。

    **已知**：（i）定点运动的取向由正交矩阵 $R$ 描述，$R^{\mathsf T}R=\mathbb 1$，$\det R=1$；（ii）位矢 $\boldsymbol r$ 固连于刚体；（iii）$R(t+\Delta t)R^{\mathsf T}(t)=\mathbb 1+[\boldsymbol\omega]_\times\Delta t+O(\Delta t^2)$，$[\boldsymbol\omega]_\times\boldsymbol r=\boldsymbol\omega\times\boldsymbol r$。

    **第一步（不动轴存在）**：由 $R^{\mathsf T}R=\mathbb 1$ 得 $R-\mathbb 1=-R(R-\mathbb 1)^{\mathsf T}$，取行列式得 $\det(R-\mathbb 1)=-\det(R-\mathbb 1)$，故 $\det(R-\mathbb 1)=0$；于是存在单位矢量 $\hat{\boldsymbol u}$ 使 $R\hat{\boldsymbol u}=\hat{\boldsymbol u}$，有限位移是绕过 $\hat{\boldsymbol u}$ 的一次转动。

    **第二步（瞬时转动轴与速度）**：对（iii），当 $\Delta t\to0$ 时转轴趋于 $\boldsymbol\omega$ 方向；点在 $\Delta t$ 内的位移为 $[\boldsymbol\omega]_\times\boldsymbol r\,\Delta t$，故 $\boldsymbol v=\boldsymbol\omega\times\boldsymbol r$。

    **第三步（加速度）**：对速度求导并用 $\dot{\boldsymbol\omega}=\boldsymbol\varepsilon$，得 $\boldsymbol a=\boldsymbol\varepsilon\times\boldsymbol r+\boldsymbol\omega\times\boldsymbol v=\boldsymbol\varepsilon\times\boldsymbol r+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r)$。

    **结论**：欧拉位移定理成立，瞬时转动轴上的点速度为零；$\boldsymbol\omega$ 与 $\boldsymbol\varepsilon$ 一般不共线，两项通常既不沿轨迹切线也不沿主法线。$\square$

!!! abstract "定理 6.2（一般运动的分解与瞬时螺旋轴）"
    自由刚体的一般运动可选基点 $A$ 分解为随 $A$ 的平动与绕 $A$ 的定点运动，速度与加速度分布为

    $$\boldsymbol v_M=\boldsymbol v_A+\boldsymbol\omega\times\overrightarrow{AM},\qquad \boldsymbol a_M=\boldsymbol a_A+\boldsymbol\varepsilon\times\overrightarrow{AM}+\boldsymbol\omega\times(\boldsymbol\omega\times\overrightarrow{AM}).$$

    若 $\boldsymbol\omega\ne0$，则存在一条平行于 $\boldsymbol\omega$ 的直线，其上各点速度相同且沿 $\boldsymbol\omega$ 方向，称**瞬时螺旋轴**。记

    $$h=\frac{\boldsymbol\omega\cdot\boldsymbol v_A}{\omega^2},\qquad \boldsymbol v_\parallel=h\boldsymbol\omega,$$

    $h$ 称**螺距**；瞬时螺旋轴到 $A$ 的距离为 $|\boldsymbol v_A-\boldsymbol v_\parallel|/\omega$。$h=0$ 时退化为瞬时转动轴；$\boldsymbol\omega=0$ 时刚体作瞬时平动。

??? note "证明"
    **要证**：存在与 $\boldsymbol\omega$ 平行的直线，其上各点速度均为 $\boldsymbol v_\parallel=(\boldsymbol\omega\cdot\boldsymbol v_A/\omega^2)\boldsymbol\omega$。

    **已知**：（i）由定理 6.1 的定点运动速度场与随 $A$ 的平动合成，$\boldsymbol v_M=\boldsymbol v_A+\boldsymbol\omega\times\overrightarrow{AM}$；（ii）$\boldsymbol\omega\ne0$，$\boldsymbol\omega\cdot(\boldsymbol\omega\times\overrightarrow{AM})=0$。

    **第一步（沿轴分量）**：由（i）（ii），$\boldsymbol\omega\cdot\boldsymbol v_M=\boldsymbol\omega\cdot\boldsymbol v_A$；记 $\boldsymbol v_\parallel=(\boldsymbol\omega\cdot\boldsymbol v_A/\omega^2)\boldsymbol\omega$，$\boldsymbol v_\perp=\boldsymbol v_A-\boldsymbol v_\parallel$。

    **第二步（求轴上一点）**：取 $\overrightarrow{AC}=\boldsymbol\omega\times\boldsymbol v_\perp/\omega^2$，则 $\boldsymbol\omega\times\overrightarrow{AC}=-\boldsymbol v_\perp$，故 $\boldsymbol v_C=\boldsymbol v_\parallel$，且 $AC=|\boldsymbol v_\perp|/\omega$。

    **第三步（沿直线移动）**：对直线 $C+t\boldsymbol\omega$（$t\in\mathbb R$）上任一点 $M$，$\boldsymbol v_M=\boldsymbol v_C+\boldsymbol\omega\times(t\boldsymbol\omega)=\boldsymbol v_\parallel$。

    **结论**：这条直线即瞬时螺旋轴；$h=(\boldsymbol\omega\cdot\boldsymbol v_A)/\omega^2$，$h=0$ 时轴上速度为零，退化为瞬时转动轴。$\square$

瞬时螺旋轴上的点速度沿轴方向，$h\ne0$ 时不为零，因此不能与速度瞬心混同。量纲核对：$[h]=\mathrm m$。

## 例题

!!! example "例 4.1（纯滚动车轮上点的加速度）"
    半径 $R$ 的轮子沿水平直线无滑动滚动，某瞬时轮心 $O$ 的速度为 $v$、加速度为 $a$，均向右。求接地点 $G$ 和最高点 $T$ 的加速度，并解释为什么 $G$ 点的加速度不为零。

??? note "解答"
    取地面为定系，$x$ 轴向右、$y$ 轴向上，$\boldsymbol k$ 垂直纸面向外（逆时针为正）。无滑动给出 $\omega=v/R$、$\varepsilon=a/R$，均为顺时针，即 $\boldsymbol\omega=-(v/R)\boldsymbol k$、$\boldsymbol\varepsilon=-(a/R)\boldsymbol k$；以 $O$ 为基点，$\boldsymbol a_O=a\boldsymbol i$。

    对 $G$：$\overrightarrow{OG}=-R\boldsymbol j$，相对切向加速度大小为 $\varepsilon R=a$、方向向左，相对法向加速度大小为 $\omega^2R=v^2/R$、方向向上。与 $\boldsymbol a_O$ 相加得

    $$\boldsymbol a_G=\frac{v^2}{R}\boldsymbol j.$$

    对 $T$：$\overrightarrow{OT}=R\boldsymbol j$，相对切向加速度大小为 $\varepsilon R=a$、方向向右，相对法向加速度大小为 $\omega^2R=v^2/R$、方向向下。故

    $$\boldsymbol a_T=2a\boldsymbol i-\frac{v^2}{R}\boldsymbol j,\qquad |\boldsymbol a_T|=\sqrt{4a^2+\frac{v^4}{R^2}}.$$

    核对：$G$ 虽是速度瞬心，其加速度仍为向心的 $v^2/R$ 而非零；量纲 $[v^2/R]=\mathrm{m/s^2}$。

!!! example "例 5.1（旋转圆盘上径向运动质点的科氏加速度）"
    圆盘绕通过盘心 $O$ 的竖直轴以恒定角速度 $\omega_0$ 逆时针转动。盘上沿径向的光滑直槽内有一质点 $P$，相对圆盘以恒定速度 $u$ 由中心向外运动。当 $P$ 距 $O$ 为 $r$ 时，求其绝对速度、绝对加速度与科氏加速度。

??? note "解答"
    取盘面为 $xy$ 平面、转轴为 $z$ 轴，$\boldsymbol k$ 沿转轴向上（从上方看逆时针为正），动系固结在圆盘上，$\boldsymbol\omega_e=\omega_0\boldsymbol k$。在 $P$ 处取径向单位矢量 $\hat{\boldsymbol e}_r$ 与横向单位矢量 $\hat{\boldsymbol e}_\varphi$，使 $\hat{\boldsymbol e}_r\times\hat{\boldsymbol e}_\varphi=\boldsymbol k$。相对运动沿直槽，$\boldsymbol v_r=u\hat{\boldsymbol e}_r$，$\boldsymbol a_r=0$。

    该瞬时与 $P$ 重合的牵连点作半径 $r$ 的圆周运动，故

    $$\boldsymbol v_e=\omega_0 r\hat{\boldsymbol e}_\varphi,\qquad \boldsymbol a_e=-\omega_0^2 r\hat{\boldsymbol e}_r$$

    （角速度恒定，牵连切向加速度为零）。科氏加速度为

    $$\boldsymbol a_k=2\boldsymbol\omega_e\times\boldsymbol v_r=2\omega_0u\hat{\boldsymbol e}_\varphi.$$

    由速度合成与加速度合成定理，

    $$\boldsymbol v_a=u\hat{\boldsymbol e}_r+\omega_0 r\hat{\boldsymbol e}_\varphi,\qquad \boldsymbol a_a=-\omega_0^2r\hat{\boldsymbol e}_r+2\omega_0u\hat{\boldsymbol e}_\varphi.$$

    核对：极坐标中 $r$ 为极径、$\varphi=\omega_0t$，则 $a_r=\ddot r-r\dot\varphi^2=-\omega_0^2r$，$a_\varphi=r\ddot\varphi+2\dot r\dot\varphi=2\omega_0u$，与上式一致；$\omega_0u$ 与 $r\omega_0^2$ 的量纲均为 $\mathrm{m/s^2}$。

## 习题

1. 质点沿半径 $R$ 的圆周运动，弧坐标 $s=v_0t-\frac12bt^2$（$v_0,b>0$）。求停止前任意时刻的切向、法向与总加速度，以及停止时刻。
2. 长 $l$ 的杆 $AB$ 的 $A$ 端沿水平面滑动、$B$ 端沿铅垂面滑动。当杆与水平面成 $30^\circ$ 且 $A$ 端速度为 $v_A$ 时，求 $B$ 端速度、杆的角速度与速度瞬心位置。
3. 刚体作一般运动，某瞬时基点 $A$ 的速度 $\boldsymbol v_A=2\boldsymbol i+4\boldsymbol k\,\mathrm{m/s}$，角速度 $\boldsymbol\omega=3\boldsymbol k\,\mathrm{rad/s}$。求螺距、瞬时螺旋轴上点的速度，以及 $A$ 到瞬时螺旋轴的距离。

??? note "习题答案"
    **1.** 由 $v=\dot s=v_0-bt$，$a_\tau=\dot v=-b$；$a_n=v^2/R=(v_0-bt)^2/R$。总加速度

    $$a=\sqrt{b^2+\frac{(v_0-bt)^4}{R^2}}.$$

    停止时 $v=0$，即 $t=v_0/b$；此时 $a_\tau=-b$、$a_n=0$，总加速度大小为 $b$。

    **2.** 设墙角为原点，$A=(l\cos\theta,0)$、$B=(0,l\sin\theta)$，$\theta=30^\circ$。由 $l^2=x_A^2+y_B^2$ 求导得 $x_A\dot x_A+y_B\dot y_B=0$；令 $A$ 端向右的速率 $v_A=\dot x_A$，得 $v_B=\dot y_B=-\cot\theta\,v_A=-\sqrt3\,v_A$，方向向下，大小为 $\sqrt3v_A$。速度瞬心是过 $A$ 的竖直线与过 $B$ 的水平线交点 $C=(l\cos\theta,l\sin\theta)$；$AC=l/2$、$BC=\sqrt3l/2$，故 $\omega=v_A/AC=2v_A/l$（逆时针），$v_B=\omega BC=\sqrt3v_A$。

    **3.** 由 $h=(\boldsymbol\omega\cdot\boldsymbol v_A)/\omega^2$，$\boldsymbol\omega\cdot\boldsymbol v_A=(3\boldsymbol k)\cdot(2\boldsymbol i+4\boldsymbol k)=12$，$\omega^2=9$，故 $h=4/3\,\mathrm m$。瞬时螺旋轴上点速度为

    $$\boldsymbol v_\parallel=h\boldsymbol\omega=4\boldsymbol k\,\mathrm{m/s}.$$

    $\boldsymbol v_A$ 的垂直分量为 $2\boldsymbol i$，故 $A$ 到瞬时螺旋轴的距离为 $|\boldsymbol v_A-\boldsymbol v_\parallel|/\omega=2/3\,\mathrm m$。

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：欧拉角、转动惯量张量、欧拉方程与陀螺，是第 6 节定点运动的动力学延伸。
- [动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)：把速度与加速度分布用于动量、动量矩和动能定理。
- [非惯性系动力学](non-inertial.md)：科氏加速度与惯性力，讨论旋转参考系中的动力学后果。
- [数学物理方法](../../math/math-physics/index.md)：本页用到的矢量微分、空间曲线与正交矩阵工具。
- [物理](../index.md)：模块总入口与阅读顺序。

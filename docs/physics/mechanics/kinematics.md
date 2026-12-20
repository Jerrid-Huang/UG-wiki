# 点的运动学与刚体运动学

运动的描述必须先选定参考系：矢量法把位置写成时间的矢量函数，坐标法把它展开成分量，自然坐标法则直接区分速率变化与方向变化。刚体的运动可分解为随基点的平动与绕基点的转动，于是平面运动、定点运动和一般运动有统一的描述框架。本页给出点的运动学、刚体平面运动、运动的合成以及定点与一般运动的基本结论；欧拉角、转动惯量与欧拉方程的细节见[刚体运动学与定点转动](rigid-body.md)。

!!! tip "前置与后续"
    - 前置：[数学物理方法](../../math/math-physics/index.md) 中的矢量微分与空间曲线，[常微分方程](../../math/ode/ode-systems.md) 中的一阶、二阶方程；后续：[动力学基本定理](dynamics-theorems.md) 把速度与加速度分布用于动量、动量矩和动能定理，[非惯性系与惯性力](non-inertial.md) 讨论科氏加速度的动力学后果，[刚体运动学与定点转动](rigid-body.md) 给出欧拉角与定点转动的完整动力学。

## 1. 点的运动描述

点是最简单的运动学对象。选定参考系与坐标系后，位矢随时间的变化给出轨迹，位矢的一阶、二阶时间导数给出速度与加速度；换用不同坐标只改变分量形式，不改变这两个矢量本身。

!!! abstract "定义 1.1（运动方程、速度与加速度）"
    在坐标系 $Oxyz$ 中，动点的位矢 $\boldsymbol r(t)$ 随时间的函数关系称**运动方程**，矢端画出的曲线称**轨迹**。定义

    $$\boldsymbol v=\frac{\mathrm d\boldsymbol r}{\mathrm dt}=\dot{\boldsymbol r},\qquad \boldsymbol a=\frac{\mathrm d\boldsymbol v}{\mathrm dt}=\ddot{\boldsymbol r},$$

    分别称**速度**与**加速度**。

在直角坐标中 $\boldsymbol v=\dot x\boldsymbol i+\dot y\boldsymbol j+\dot z\boldsymbol k$，$\boldsymbol a=\ddot x\boldsymbol i+\ddot y\boldsymbol j+\ddot z\boldsymbol k$。在极坐标中取正交动标架 $\hat{\boldsymbol e}_\rho,\hat{\boldsymbol e}_\varphi$，由 $\mathrm d\hat{\boldsymbol e}_\rho/\mathrm dt=\dot\varphi\hat{\boldsymbol e}_\varphi$、$\mathrm d\hat{\boldsymbol e}_\varphi/\mathrm dt=-\dot\varphi\hat{\boldsymbol e}_\rho$ 得

$$\boldsymbol v=\dot\rho\hat{\boldsymbol e}_\rho+\rho\dot\varphi\hat{\boldsymbol e}_\varphi,\qquad \boldsymbol a=(\ddot\rho-\rho\dot\varphi^2)\hat{\boldsymbol e}_\rho+(\rho\ddot\varphi+2\dot\rho\dot\varphi)\hat{\boldsymbol e}_\varphi.$$

!!! abstract "定理 1.1（自然坐标与切向、法向加速度）"
    沿轨迹取弧坐标 $s$，令 $\boldsymbol\tau$ 为切线单位矢量、$\boldsymbol n$ 为主法线单位矢量、$\rho$ 为曲率半径。则 $\boldsymbol v=v\boldsymbol\tau$，且

    $$\boldsymbol a=\frac{\mathrm dv}{\mathrm dt}\boldsymbol\tau+\frac{v^2}{\rho}\boldsymbol n=a_\tau\boldsymbol\tau+a_n\boldsymbol n.$$

    $a_\tau$ 称**切向加速度**，$a_n$ 称**法向加速度**。

??? note "证明"
    **要证**：$\boldsymbol a=\frac{\mathrm dv}{\mathrm dt}\boldsymbol\tau+\frac{v^2}{\rho}\boldsymbol n$。

    **已知**：（i）$\boldsymbol v=v\boldsymbol\tau$，$v=\mathrm ds/\mathrm dt$；（ii）弧长参数化曲线的单位切矢量满足 $\mathrm d\boldsymbol\tau/\mathrm ds=\boldsymbol n/\rho$。

    **第一步**：对（i）求时间导数，得 $\boldsymbol a=\frac{\mathrm dv}{\mathrm dt}\boldsymbol\tau+v\frac{\mathrm d\boldsymbol\tau}{\mathrm dt}$。

    **第二步**：由链式法则与（ii），$\frac{\mathrm d\boldsymbol\tau}{\mathrm dt}=\frac{\mathrm d\boldsymbol\tau}{\mathrm ds}\frac{\mathrm ds}{\mathrm dt}=\frac{v}{\rho}\boldsymbol n$。

    **结论**：代入第一步即得分解式；第一项只改变速率，第二项只改变速度方向，$|\boldsymbol a|=\sqrt{a_\tau^2+a_n^2}$。$\square$

## 2. 刚体的平动与定轴转动

平动把刚体的运动学化归为一个点；定轴转动则是最简单的转动。二者既是独立的基本运动形式，也是分解平面运动与一般运动的两个基本成分。

!!! abstract "定义 2.1（平动）"
    刚体运动时若其上任意一条直线始终平行于初始位置，称**平动**。取刚体上任意两点 $A,B$，有 $\boldsymbol r_B=\boldsymbol r_A+\overrightarrow{AB}$，其中 $\overrightarrow{AB}$ 为常矢量，求导得

    $$\boldsymbol v_B=\boldsymbol v_A,\qquad \boldsymbol a_B=\boldsymbol a_A.$$

!!! abstract "定理 2.1（定轴转动的速度与加速度）"
    刚体上有两点固定不动时称**定轴转动**，过两点的直线为转轴。定轴转动只有一个自由度，取转角 $\varphi(t)$ 为广义坐标，角速度与角加速度为

    $$\omega=\dot\varphi,\qquad \varepsilon=\ddot\varphi,$$

    方向沿转轴并由右手定则确定。距轴 $r$ 的点作半径 $r$ 的圆周运动：

    $$v=r\omega,\qquad a_\tau=r\varepsilon,\qquad a_n=r\omega^2,$$

    用矢量写为

    $$\boldsymbol v=\boldsymbol\omega\times\boldsymbol r,\qquad \boldsymbol a=\boldsymbol\varepsilon\times\boldsymbol r+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r).$$

## 3. 刚体平面运动：运动方程与基点法

平面运动是刚体最常用的一种运动形式。平面上任一点的垂直于平面的垂线都作平动，因此刚体的平面运动可用一个平面图形的运动代表。平面图形有三个自由度，其运动可分解为跟随基点的平动与绕基点的转动。

!!! abstract "定义 3.1（平面运动与运动方程）"
    刚体运动时若其上每一点到某一固定平面的距离保持不变，称**平面运动**。取平面图形上的基点 $A$ 及图形内一条直线 $AB$ 相对固定轴 $Ox$ 的转角 $\varphi$，则

    $$x_A=x_A(t),\quad y_A=y_A(t),\quad \varphi=\varphi(t)$$

    称**平面运动的运动方程**。平面运动有 $3$ 个自由度，可分解为随基点 $A$ 的平动与绕 $A$ 的转动。

!!! abstract "定理 3.1（基点法与速度投影定理）"
    设平面图形的角速度为 $\boldsymbol\omega$（垂直于平面），$B$ 为图形上任一点，以 $A$ 为基点，则

    $$\boldsymbol v_B=\boldsymbol v_A+\boldsymbol\omega\times\overrightarrow{AB}.$$

    两边点乘 $\overrightarrow{AB}$，并用 $(\boldsymbol\omega\times\overrightarrow{AB})\cdot\overrightarrow{AB}=0$，得速度投影定理

    $$\boldsymbol v_A\cdot\overrightarrow{AB}=\boldsymbol v_B\cdot\overrightarrow{AB}.$$

    即任意两点的速度在两点连线上的投影相等。若 $\boldsymbol\omega=0$，刚体作瞬时平动，各点速度相同。

## 4. 速度瞬心与加速度分析

基点法表明速度场由基点速度与角速度决定。若能在平面内找到速度为零的点，速度场就简化为绕该点的转动，这个点就是速度瞬心。加速度场有类似的结构，但加速度瞬心与速度瞬心一般并不重合。

!!! abstract "定理 4.1（速度瞬心的存在与性质）"
    在平面运动中，只要 $\boldsymbol\omega\ne0$，图形上存在唯一的点 $C$ 使 $\boldsymbol v_C=0$，称**速度瞬心**。对图形上任一点 $M$，

    $$\boldsymbol v_M=\boldsymbol\omega\times\overrightarrow{CM}.$$

    若基点 $A$ 的速度为 $\boldsymbol v_A$，则 $\overrightarrow{AC}=\boldsymbol k\times\boldsymbol v_A/\omega$（$\boldsymbol k$ 为平面法向），即从 $A$ 沿垂直于 $\boldsymbol v_A$ 并顺着 $\boldsymbol\omega$ 方向转过 $90^\circ$ 的方向取距离 $AC=v_A/\omega$。无滑滚动时接触点即速度瞬心。

??? note "证明"
    **要证**：存在唯一 $C$ 使 $\boldsymbol v_C=0$，且 $\boldsymbol v_M=\boldsymbol\omega\times\overrightarrow{CM}$。

    **已知**：（i）基点法速度公式（定理 3.1）；（ii）$\boldsymbol\omega=\omega\boldsymbol k$，$\omega\ne0$，$\boldsymbol k$ 垂直于运动平面。

    **第一步**：令 $\boldsymbol v_C=\boldsymbol v_A+\omega\boldsymbol k\times\overrightarrow{AC}=0$。取 $\overrightarrow{AC}=\boldsymbol k\times\boldsymbol v_A/\omega$，则 $\omega\boldsymbol k\times\overrightarrow{AC}=\boldsymbol k\times(\boldsymbol k\times\boldsymbol v_A)=-\boldsymbol v_A$，故 $\boldsymbol v_C=0$。

    **第二步**：对任意 $M$，$\boldsymbol v_M=\boldsymbol v_A+\omega\boldsymbol k\times\overrightarrow{AM}=-\omega\boldsymbol k\times\overrightarrow{AC}+\omega\boldsymbol k\times\overrightarrow{AM}=\omega\boldsymbol k\times\overrightarrow{CM}$。

    **结论**：$C$ 存在；若另有 $C'$ 使 $\boldsymbol v_{C'}=0$，则 $\boldsymbol\omega\times\overrightarrow{CC'}=0$，由 $\omega\ne0$ 得 $\overrightarrow{CC'}=0$，故 $C$ 唯一。$\square$

!!! abstract "定理 4.2（加速度基点法）"
    平面图形上任一点 $B$ 的加速度可用基点 $A$ 表示为

    $$\boldsymbol a_B=\boldsymbol a_A+\boldsymbol\varepsilon\times\overrightarrow{AB}+\boldsymbol\omega\times(\boldsymbol\omega\times\overrightarrow{AB}).$$

    在平面内记 $\boldsymbol\omega=\omega\boldsymbol k$、$\boldsymbol\varepsilon=\varepsilon\boldsymbol k$，则

    $$\boldsymbol a_B=\boldsymbol a_A+\varepsilon\boldsymbol k\times\overrightarrow{AB}-\omega^2\overrightarrow{AB}.$$

    其中 $\varepsilon\boldsymbol k\times\overrightarrow{AB}$ 为相对切向加速度，大小为 $\varepsilon\cdot AB$；$-\omega^2\overrightarrow{AB}$ 为相对法向加速度，大小为 $\omega^2\cdot AB$，方向由 $B$ 指向 $A$。

!!! abstract "定理 4.3（加速度瞬心）"
    若某瞬时 $\omega$ 与 $\varepsilon$ 不全为零，平面图形上存在唯一的点 $C^*$ 使 $\boldsymbol a_{C^*}=0$，称**加速度瞬心**。对任一点 $M$，

    $$\boldsymbol a_M=\boldsymbol\varepsilon\times\overrightarrow{C^*M}+\boldsymbol\omega\times(\boldsymbol\omega\times\overrightarrow{C^*M}).$$

    若基点 $A$ 的加速度为 $\boldsymbol a_A$，则

    $$\overrightarrow{AC^*}=\frac{\omega^2\boldsymbol a_A+\varepsilon\boldsymbol k\times\boldsymbol a_A}{\omega^4+\varepsilon^2},$$

    其大小为 $a_A/\sqrt{\omega^4+\varepsilon^2}$，方向由 $\boldsymbol a_A$ 向 $\boldsymbol k\times\boldsymbol a_A$ 转过角 $\alpha$，$\tan\alpha=\varepsilon/\omega^2$。

??? note "证明"
    **要证**：$\overrightarrow{AC^*}$ 的表达式及 $C^*$ 的存在唯一性。

    **已知**：（i）加速度基点法（定理 4.2）；（ii）$\boldsymbol\varepsilon=\varepsilon\boldsymbol k$、$\boldsymbol\omega=\omega\boldsymbol k$，把 $\boldsymbol k\times$ 看作平面上的算子，$(\boldsymbol k\times)^2=-1$。

    **第一步**：把 $\boldsymbol a_M=\boldsymbol a_A+\varepsilon\boldsymbol k\times\overrightarrow{AM}-\omega^2\overrightarrow{AM}$ 改写为 $\boldsymbol a_M=\boldsymbol a_A-(\omega^2-\varepsilon\boldsymbol k\times)\overrightarrow{AM}$。令 $\boldsymbol a_{C^*}=0$，得

    $$(\omega^2-\varepsilon\boldsymbol k\times)\overrightarrow{AC^*}=\boldsymbol a_A.$$

    **第二步**：由（ii），$(\omega^2-\varepsilon\boldsymbol k\times)(\omega^2+\varepsilon\boldsymbol k\times)=\omega^4+\varepsilon^2$，故

    $$\overrightarrow{AC^*}=\frac{\omega^2+\varepsilon\boldsymbol k\times}{\omega^4+\varepsilon^2}\boldsymbol a_A.$$

    当 $(\omega,\varepsilon)\ne(0,0)$ 时分母非零，解唯一。

    **结论**：把 $\overrightarrow{AC^*}$ 代回加速度基点法即得绕 $C^*$ 的表达式；$C^*$ 与速度瞬心一般不重合，速度瞬心具有加速度，加速度瞬心具有速度。$\square$

## 5. 运动的合成与科氏加速度

同一动点相对不同参考系有不同的运动。取定系与动系，把动点的运动拆成随动系的牵连运动与相对动系的相对运动，速度可以直接相加；加速度则多出一项科氏加速度。这一拆分是分析机构、旋转机械与大气运动的基本工具。

!!! abstract "定义 5.1（三种运动与三种速度、加速度）"
    取定参考系 $S$ 与动参考系 $S'$。动点相对 $S$ 的运动称**绝对运动**，相对 $S'$ 的运动称**相对运动**；某瞬时动系上与动点重合的那一点相对 $S$ 的运动称**牵连运动**。相应的轨迹、速度、加速度分别称绝对、相对、牵连轨迹、速度、加速度，记为 $\boldsymbol v_a,\boldsymbol v_r,\boldsymbol v_e$ 与 $\boldsymbol a_a,\boldsymbol a_r,\boldsymbol a_e$。注意牵连点随瞬时改变，一般不是动系上的同一个点。

!!! abstract "定理 5.1（速度合成定理）"
    动点的绝对速度等于牵连速度与相对速度的矢量和（对动系作任何运动都成立）：

    $$\boldsymbol v_a=\boldsymbol v_e+\boldsymbol v_r.$$

!!! abstract "定理 5.2（加速度合成定理与科氏加速度）"
    动点的绝对加速度为

    $$\boldsymbol a_a=\boldsymbol a_e+\boldsymbol a_r+\boldsymbol a_k,\qquad \boldsymbol a_k=2\boldsymbol\omega_e\times\boldsymbol v_r,$$

    其中 $\boldsymbol\omega_e$ 是动系的角速度，$\boldsymbol\varepsilon_e=\mathrm d\boldsymbol\omega_e/\mathrm dt$，$\boldsymbol a_k$ 称**科氏加速度**。当动系作平动时 $\boldsymbol\omega_e=0$，于是 $\boldsymbol a_k=0$、$\boldsymbol a_a=\boldsymbol a_e+\boldsymbol a_r$。

??? note "证明"
    **要证**：上述加速度合成公式。

    **已知**：（i）绝对位矢 $\boldsymbol r_a=\boldsymbol r_{O'}+R\boldsymbol\rho$，其中 $O'$ 是动系原点，$R(t)$ 是动系相对定系的正交矩阵，$\boldsymbol\rho$ 是动点相对动系的位矢；（ii）$R\dot{\boldsymbol\rho}=\boldsymbol v_r$，$R\ddot{\boldsymbol\rho}=\boldsymbol a_r$；（iii）动系中固连矢量的导数满足 $\dot R\boldsymbol\rho=\boldsymbol\omega_e\times(R\boldsymbol\rho)$，$\ddot R\boldsymbol\rho=\boldsymbol\varepsilon_e\times(R\boldsymbol\rho)+\boldsymbol\omega_e\times(\boldsymbol\omega_e\times(R\boldsymbol\rho))$。

    **第一步**：对（i）求导得

    $$\boldsymbol v_a=\boldsymbol v_{O'}+\boldsymbol\omega_e\times(R\boldsymbol\rho)+\boldsymbol v_r=\boldsymbol v_e+\boldsymbol v_r,$$

    其中 $\boldsymbol v_e=\boldsymbol v_{O'}+\boldsymbol\omega_e\times(R\boldsymbol\rho)$ 是瞬时重合点的速度。

    **第二步**：再求导，利用（ii）（iii）与 $(R\dot{\boldsymbol\rho})^{\cdot}=\boldsymbol\omega_e\times\boldsymbol v_r+\boldsymbol a_r$，合并得

    $$\boldsymbol a_a=\boldsymbol a_e+\boldsymbol a_r+2\boldsymbol\omega_e\times\boldsymbol v_r,$$

    其中 $\boldsymbol a_e=\boldsymbol a_{O'}+\boldsymbol\varepsilon_e\times(R\boldsymbol\rho)+\boldsymbol\omega_e\times(\boldsymbol\omega_e\times(R\boldsymbol\rho))$。

    **结论**：科氏加速度的两半分别来自相对运动改变牵连速度和动系转动改变相对速度方向。$\square$

## 6. 刚体定点运动与一般运动

当刚体只有一点固定时，运动仍由三个参数描述；任一有限位移可看作绕过定点的某轴的一次转动，因而每一瞬时存在一条转动瞬轴。撤去定点约束后，一般运动可分解为随基点的平动与绕基点的定点运动，速度场还可化成沿一条螺旋轴的平动与绕该轴的转动。

!!! abstract "定理 6.1（欧拉位移定理与转动瞬轴）"
    刚体运动时若仅有一个点 $O$ 固定不动，称**定点运动**。定点运动中任一有限位移都可看作绕过 $O$ 的某轴的一次转动；当位移趋于零时该轴趋于瞬时转动瞬轴，刚体在该瞬时的速度场为

    $$\boldsymbol v=\boldsymbol\omega\times\boldsymbol r,$$

    其中 $\boldsymbol r$ 是相对定点 $O$ 的位矢，$\boldsymbol\omega$ 沿转动瞬轴。转动瞬轴与球面的交点对应平面运动的速度瞬心。

!!! abstract "定理 6.2（定点运动的加速度分布）"
    定点运动刚体的角加速度为 $\boldsymbol\varepsilon=\mathrm d\boldsymbol\omega/\mathrm dt$，任一点的加速度为

    $$\boldsymbol a=\boldsymbol\varepsilon\times\boldsymbol r+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r).$$

    一般 $\boldsymbol\omega$ 与 $\boldsymbol\varepsilon$ 不共线，因而 $\boldsymbol\varepsilon\times\boldsymbol r$ 不沿轨迹切线，称**旋转加速度**；$\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r)$ 不沿轨迹法线，而是指向转动瞬轴，称**向轴加速度**。

!!! abstract "定理 6.3（角速度合成与规则进动）"
    刚体同时绕若干相交轴转动时，其瞬时角速度等于各分角速度的矢量和：

    $$\boldsymbol\omega=\sum_i\boldsymbol\omega_i.$$

    特别地，刚体以恒定角速度 $\boldsymbol\omega_r$ 绕自转轴转动、该轴又以恒定角速度 $\boldsymbol\omega_e$ 绕相交的固定轴公转，且两轴夹角保持不变时，称**规则进动**；此时 $|\boldsymbol\omega|$ 不变，角加速度为

    $$\boldsymbol\varepsilon=\boldsymbol\omega_e\times\boldsymbol\omega_r.$$

!!! abstract "定理 6.4（一般运动的分解与瞬时螺旋轴）"
    自由刚体的一般运动可选基点 $A$ 分解为随 $A$ 的平动与绕 $A$ 的定点运动，速度与加速度分布为

    $$\boldsymbol v_M=\boldsymbol v_A+\boldsymbol\omega\times\overrightarrow{AM},\qquad \boldsymbol a_M=\boldsymbol a_A+\boldsymbol\varepsilon\times\overrightarrow{AM}+\boldsymbol\omega\times(\boldsymbol\omega\times\overrightarrow{AM}).$$

    若 $\boldsymbol\omega\ne0$，则存在一条平行于 $\boldsymbol\omega$ 的直线，其上各点速度相同且沿 $\boldsymbol\omega$ 方向；该直线称**瞬时螺旋轴**。记

    $$h=\frac{\boldsymbol\omega\cdot\boldsymbol v_A}{\omega^2},\qquad \boldsymbol v_\parallel=h\boldsymbol\omega,$$

    $h$ 称**螺距**；瞬时螺旋轴到 $A$ 的距离为 $|\boldsymbol v_A-\boldsymbol v_\parallel|/\omega$。若 $h=0$ 则退化为瞬时转动轴；若 $\boldsymbol\omega=0$ 则刚体作瞬时平动。

??? note "证明"
    **要证**：存在一条与 $\boldsymbol\omega$ 平行的直线，其上各点速度均为 $\boldsymbol v_\parallel=(\boldsymbol\omega\cdot\boldsymbol v_A/\omega^2)\boldsymbol\omega$。

    **已知**：（i）一般运动速度分布 $\boldsymbol v_M=\boldsymbol v_A+\boldsymbol\omega\times\overrightarrow{AM}$（由随基点平动与绕基点定点运动合成得到）；（ii）$\boldsymbol\omega\cdot(\boldsymbol\omega\times\overrightarrow{AM})=0$；（iii）$\boldsymbol\omega\ne0$。

    **第一步**：由（i）（ii），$\boldsymbol\omega\cdot\boldsymbol v_M=\boldsymbol\omega\cdot\boldsymbol v_A$，即速度沿 $\boldsymbol\omega$ 的分量与点的位置无关；记 $\boldsymbol v_\parallel=(\boldsymbol\omega\cdot\boldsymbol v_A/\omega^2)\boldsymbol\omega$，$\boldsymbol v_\perp=\boldsymbol v_A-\boldsymbol v_\parallel$。

    **第二步**：取 $\overrightarrow{AC}=\boldsymbol\omega\times\boldsymbol v_\perp/\omega^2$，则 $\boldsymbol\omega\times\overrightarrow{AC}=-\boldsymbol v_\perp$，故 $\boldsymbol v_C=\boldsymbol v_\parallel$，且 $AC=|\boldsymbol v_\perp|/\omega$。

    **第三步**：对直线 $C+t\boldsymbol\omega$（$t\in\mathbb R$）上任一点 $M$，$\boldsymbol v_M=\boldsymbol v_C+\boldsymbol\omega\times(t\boldsymbol\omega)=\boldsymbol v_\parallel$。

    **结论**：这条直线即瞬时螺旋轴；$h=(\boldsymbol\omega\cdot\boldsymbol v_A)/\omega^2$，$h=0$ 时轴上速度为零，退化为转动轴。$\square$

## 例题

!!! example "例 1.1（纯滚动车轮上点的加速度）"
    半径 $R$ 的轮子沿水平直线无滑动滚动，某瞬时轮心 $O$ 的速度为 $v$、加速度为 $a$，均向右。求接地点 $G$ 和最高点 $T$ 的加速度，并解释为什么 $G$ 点的加速度不为零。

??? note "解答"
    无滑动给出角速度 $\omega=v/R$、角加速度 $\varepsilon=a/R$，均为顺时针（取 $\boldsymbol k$ 垂直纸面向外，则 $\boldsymbol\omega=-\omega\boldsymbol k$、$\boldsymbol\varepsilon=-\varepsilon\boldsymbol k$）。以 $O$ 为基点，$\boldsymbol a_O=a\boldsymbol i$。

    对 $G$：$\overrightarrow{OG}=-R\boldsymbol j$，相对切向加速度大小为 $\varepsilon R=a$、方向向左，相对法向加速度大小为 $\omega^2R=v^2/R$、方向向上。切向项与 $\boldsymbol a_O$ 抵消，故

    $$\boldsymbol a_G=\frac{v^2}{R}\boldsymbol j.$$

    对 $T$：$\overrightarrow{OT}=R\boldsymbol j$，相对切向加速度向右、大小为 $a$，相对法向加速度向下、大小为 $v^2/R$，故

    $$\boldsymbol a_T=2a\boldsymbol i-\frac{v^2}{R}\boldsymbol j,\qquad |\boldsymbol a_T|=\sqrt{4a^2+\frac{v^4}{R^2}}.$$

    $G$ 虽是速度瞬心，但其加速度为向心的 $v^2/R$，并不为零；速度瞬心只保证瞬时速度为零，不保证加速度为零。

!!! example "例 2.1（曲柄滑块的瞬心与速度）"
    曲柄 $OA$ 长 $3\,\mathrm{cm}$，绕 $O$ 以匀角速度 $\omega_0$ 逆时针转动；连杆 $AB$ 长 $4\,\mathrm{cm}$，滑块 $B$ 在过 $O$ 的水平直槽内滑动。当 $OA\perp AB$ 且 $OB=5\,\mathrm{cm}$ 时，求连杆 $AB$ 的角速度、滑块 $B$ 的速度及连杆的速度瞬心。

??? note "解答"
    由 $OA\perp AB$ 及 $OA=3$、$AB=4$、$OB=5$，三角形 $OAB$ 在 $A$ 为直角，$\cos\angle AOB=3/5$、$\sin\angle AOB=4/5$。取 $O=(0,0)$、$B=(5,0)$，则 $A=(9/5,12/5)$。$\boldsymbol v_A$ 大小为 $3\omega_0$，方向垂直于 $OA$，即

    $$\boldsymbol v_A=\frac{3\omega_0}{5}(-4\boldsymbol i+3\boldsymbol j).$$

    过 $A$ 作 $\boldsymbol v_A$ 的垂线（即直线 $OA$），过 $B$ 作 $\boldsymbol v_B$ 的垂线（竖直直线 $x=5$），交点

    $$C=\left(5,\frac{20}{3}\right)$$

    即连杆 $AB$ 的速度瞬心。于是 $AC=16/3$、$BC=20/3$，$\omega_{AB}=v_A/AC=9\omega_0/16$（顺时针），$v_B=\omega_{AB}\cdot BC=15\omega_0/4$（向左）。速度投影定理可作核对：$AB$ 方向单位矢量为 $(4/5,-3/5)$，$\boldsymbol v_A\cdot\boldsymbol u_{AB}=-3\omega_0$，故 $v_B(4/5)=-3\omega_0$，即 $v_B=-15\omega_0/4$。

!!! example "例 3.1（旋转圆盘上径向运动质点的科氏加速度）"
    圆盘绕通过盘心 $O$ 的竖直轴以恒定角速度 $\Omega$ 逆时针转动。盘上沿径向的光滑直槽内有一质点 $P$，相对圆盘以恒定速度 $u$ 由中心向外运动。当 $P$ 距 $O$ 为 $r$ 时，求其绝对速度、绝对加速度与科氏加速度。

??? note "解答"
    取固结在圆盘上的转动系，$\boldsymbol\omega_e=\Omega\boldsymbol k$。在 $P$ 处取径向单位矢量 $\hat{\boldsymbol e}_r$ 与横向单位矢量 $\hat{\boldsymbol e}_\theta$。相对运动沿直槽，$\boldsymbol v_r=u\hat{\boldsymbol e}_r$，$\boldsymbol a_r=0$。

    该瞬时与 $P$ 重合的牵连点作半径 $r$ 的圆周运动，故

    $$\boldsymbol v_e=\Omega r\hat{\boldsymbol e}_\theta,\qquad \boldsymbol a_e=-\Omega^2r\hat{\boldsymbol e}_r$$

    （角速度恒定，牵连切向加速度为零）。科氏加速度为

    $$\boldsymbol a_k=2\boldsymbol\omega_e\times\boldsymbol v_r=2\Omega u\hat{\boldsymbol e}_\theta.$$

    由速度合成与加速度合成定理，

    $$\boldsymbol v_a=u\hat{\boldsymbol e}_r+\Omega r\hat{\boldsymbol e}_\theta,\qquad \boldsymbol a_a=-\Omega^2r\hat{\boldsymbol e}_r+2\Omega u\hat{\boldsymbol e}_\theta.$$

    与极坐标公式核对：$r$ 为极径、$\varphi=\Omega t$，则 $a_\rho=\ddot r-r\dot\varphi^2=-\Omega^2r$，$a_\varphi=r\ddot\varphi+2\dot r\dot\varphi=2\Omega u$，完全一致。如取 $r=0.5\,\mathrm m$、$\Omega=2\,\mathrm{s^{-1}}$、$u=1\,\mathrm{m/s}$，则 $|\boldsymbol v_a|=\sqrt2\,\mathrm{m/s}$、$|\boldsymbol a_a|=\sqrt{20}\approx4.47\,\mathrm{m/s^2}$。

## 习题

1. 质点沿半径 $R$ 的圆周运动，弧坐标 $s=v_0t-\frac12bt^2$（$v_0,b>0$）。求停止前任意时刻的切向、法向与总加速度，以及停止时刻。
2. 长 $l$ 的杆 $AB$ 的 $A$ 端沿水平面滑动、$B$ 端沿铅垂面滑动。当杆与水平面成 $30^\circ$ 且 $A$ 端速度为 $v_A$ 时，求 $B$ 端速度、杆的角速度与速度瞬心位置。
3. 刚体作一般运动，某瞬时基点 $A$ 的速度 $\boldsymbol v_A=2\boldsymbol i+4\boldsymbol k\,\mathrm{m/s}$，角速度 $\boldsymbol\omega=3\boldsymbol k\,\mathrm{rad/s}$。求螺距、瞬时螺旋轴上点的速度，以及 $A$ 到瞬时螺旋轴的距离。

??? note "习题答案"
    **1.** 由 $v=\mathrm ds/\mathrm dt=v_0-bt$，$a_\tau=\mathrm dv/\mathrm dt=-b$；$a_n=v^2/R=(v_0-bt)^2/R$。总加速度

    $$a=\sqrt{b^2+\frac{(v_0-bt)^4}{R^2}}.$$

    停止时 $v=0$，即 $t=v_0/b$；此时 $a_\tau=-b$、$a_n=0$，总加速度大小为 $b$。

    **2.** 设墙角为原点，$A=(l\cos\theta,0)$、$B=(0,l\sin\theta)$，$\theta=30^\circ$。由 $l^2=x_A^2+y_B^2$ 求导得 $x_Av_A+y_Bv_B=0$，故 $v_B=-\cot\theta\,v_A=-\sqrt3\,v_A$，大小为 $\sqrt3v_A$、方向向下。速度瞬心是过 $A$ 的竖直线与过 $B$ 的水平线交点 $C=(l\cos\theta,l\sin\theta)$；$AC=l/2$，$BC=\sqrt3l/2$，故 $\omega=v_A/AC=2v_A/l$（逆时针），$v_B=\omega\cdot BC=\sqrt3v_A$。

    **3.** 由 $h=(\boldsymbol\omega\cdot\boldsymbol v_A)/\omega^2$，$\boldsymbol\omega\cdot\boldsymbol v_A=(3\boldsymbol k)\cdot(2\boldsymbol i+4\boldsymbol k)=12$，$\omega^2=9$，故 $h=4/3\,\mathrm m$。瞬时螺旋轴上点速度为

    $$\boldsymbol v_\parallel=h\boldsymbol\omega=4\boldsymbol k\,\mathrm{m/s}.$$

    $\boldsymbol v_A$ 的垂直分量为 $2\boldsymbol i$，故 $A$ 到螺旋轴的距离为 $|\boldsymbol v_A-\boldsymbol v_\parallel|/\omega=2/3\,\mathrm m$。

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：欧拉角、转动惯量、欧拉方程与陀螺，是第 6 节定点运动的动力学延伸。
- [动力学基本定理](dynamics-theorems.md)：动量、动量矩与动能定理，把速度与加速度分布用于求解运动方程。
- [非惯性系与惯性力](non-inertial.md)：科氏加速度与惯性力，讨论旋转参考系中的动力学。
- [刚体静力学](statics.md)：力系简化与平衡条件，平面运动的速度瞬心与静力学的力系简化互为镜像。
- [常微分方程](../../math/ode/ode-systems.md)：平面运动方程与轨迹方程的求解工具。
- [物理](../index.md)：模块总入口与阅读顺序。

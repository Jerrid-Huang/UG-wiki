# 刚体静力学：力系简化与平衡

力系作用下刚体能否静止、支座反力多大，是静力学的两个基本问题。先把力系等价成简单的形式（一个力、一个力偶或一个力螺旋），再用主矢与主矩同时为零判定平衡。本页建立力系简化、平衡方程、桁架与摩擦自锁，相邻的运动学与动力学内容见[点的运动学与刚体运动学](kinematics.md)与[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)。

!!! tip "前置与后续"
    - 前置：[点的运动学与刚体运动学](kinematics.md) 的刚体与定轴转动；[线性代数](../../math/linear-algebra/index.md) 的叉积与线性方程组。
    - 后续：[虚位移原理与分析静力学](virtual-work.md) 用虚功重写平衡；[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md) 把平衡方程换成运动方程。

## 1. 力对点的矩、主矢与主矩

力对刚体的作用取决于大小、方向与作用线；对一点取矩把作用线位置压成矢量，各力矩之和表征转动效果，主矢则给出平动效果。以下先建立力对点的矩与力系的两个特征量，并给出换取矩点时主矩的变化规律。

!!! abstract "定义 1.1（力对点的矩、主矢与主矩）"
    取定参考系 $Oxyz$；力 $\boldsymbol F$ 作用于点 $P$，$\boldsymbol r_{AP}=\overrightarrow{AP}$。定义**力对点 $A$ 的矩**

    $$\boldsymbol m_A(\boldsymbol F)=\boldsymbol r_{AP}\times\boldsymbol F,\qquad |\boldsymbol m_A|=Fd,$$

    其中 $F=|\boldsymbol F|$，$d$ 为 $A$ 到作用线的距离，单位 $\mathrm{N\cdot m}$。对作用点为 $P_i$ 的力系 $\{\boldsymbol F_i\}$，定义**主矢**与对点 $A$ 的**主矩**

    $$\boldsymbol R=\sum_i\boldsymbol F_i,\qquad \boldsymbol L_A=\sum_i\boldsymbol m_A(\boldsymbol F_i).$$

    平面问题中取 $z$ 轴垂直运动平面、逆时针为正，记该力对过 $A$ 的 $z$ 轴之矩的代数值 $m_A(\boldsymbol F)=\boldsymbol k\cdot\boldsymbol m_A(\boldsymbol F)$；以下不加粗的 $m_A$ 均指这一代数量。

!!! abstract "定义 1.2（等效力系）"
    对同一刚体作用效果相同的两力系称**等效力系**。本页约定：主矢相同且对同一点的主矩相同的两力系等效；第 3 节的简化定理说明这一代数判据与前述作用效果一致。

!!! abstract "定理 1.1（力系主矩定理）"
    同一力系对任意两点 $A,B$ 的主矩满足

    $$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R.$$

??? note "证明"
    **要证**：$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R$。

    **已知**：（i）定义 1.1；（ii）$\overrightarrow{AP_i}=\overrightarrow{AB}+\overrightarrow{BP_i}$。

    **第一步（拆矢径）**：由定义 1.1 及（ii）得

    $$\boldsymbol L_A=\sum_i\big[\overrightarrow{AB}\times\boldsymbol F_i+\overrightarrow{BP_i}\times\boldsymbol F_i\big].$$

    **第二步（提出常矢量）**：$\overrightarrow{AB}$ 与求和指标无关，第一项为 $\overrightarrow{AB}\times\boldsymbol R$，第二项由定义 1.1 为 $\boldsymbol L_B$。

    **结论**：$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R$。$\square$

沿作用线滑动不改变效果（滑动矢量），故力矩可任选作用线上的点；加减平衡力系也不改变主矢与主矩。平面问题中力矩的正负由 $z$ 轴正向与逆时针约定判定，力矩方程中的 $m_A$ 是代数量。

## 2. 力偶与力偶系

大小相等、方向相反但不共线的两力主矢为零，却仍能使刚体转动；其全部信息是一个矢量——力偶矩。

!!! abstract "定义 2.1（力偶与力偶矩）"
    大小相等、方向相反且不共线的两力称**力偶**；作用线决定作用平面，间距 $d$ 称**力偶臂**。$\boldsymbol P$ 作用于 $A_1$、$-\boldsymbol P$ 作用于 $A_2$ 时，定义

    $$\boldsymbol M=\overrightarrow{A_2A_1}\times\boldsymbol P,\qquad |\boldsymbol M|=Pd,$$

    称**力偶矩**，方向垂直于作用平面并由右手定则确定。

!!! abstract "定理 2.1（力偶的性质与合成）"
    （1）力偶的主矢恒为零；（2）力偶对任意取矩点的主矩恒等于 $\boldsymbol M$；（3）两力偶等效当且仅当 $\boldsymbol M$ 相等，故力偶矩是自由矢量；（4）力偶系可合成为一个力偶，其矩为各力偶矩的矢量和 $\sum_i\boldsymbol M_i$。

??? note "证明"
    **要证**：（1）（2）及（3）（4）中的等效与合成结论。

    **已知**：（i）定义 2.1；（ii）定义 1.2；（iii）任一矢量都可由力偶实现：在垂直于该矢量的平面内取 $Pd$ 等于其模。

    **第一步（主矢）**：$\boldsymbol R=\boldsymbol P+(-\boldsymbol P)=\boldsymbol 0$。

    **第二步（主矩与取矩点无关）**：对任意点 $A$，

    $$\boldsymbol L_A=\overrightarrow{AA_1}\times\boldsymbol P+\overrightarrow{AA_2}\times(-\boldsymbol P)=(\overrightarrow{AA_1}-\overrightarrow{AA_2})\times\boldsymbol P=\overrightarrow{A_2A_1}\times\boldsymbol P=\boldsymbol M.$$

    **第三步（等效与合成）**：两力偶的主矢同为 0、对任一点的主矩分别为 $\boldsymbol M_1,\boldsymbol M_2$，由（ii）等效当且仅当 $\boldsymbol M_1=\boldsymbol M_2$，故力偶矩是自由矢量。力偶系的主矢为 0、对任一点主矩为 $\sum_i\boldsymbol M_i$，取（iii）中矩为 $\sum_i\boldsymbol M_i$ 的力偶，由（ii）它与力偶系等效。

    **结论**：力偶的全部作用由 $\boldsymbol M$ 唯一确定，力偶系合成为一个合力偶。$\square$

力偶不能与单个力平衡（主矢不为零）；力偶系合成按矢量相加，与各力偶所在平面无关，这是力偶矩为自由矢量的直接结果。

## 3. 力系向一点的简化

主矩定理使任意力系能在一点「合并」：各力平移到简化中心时补上力偶，力偶再合成，最终只剩一点的一个力与一个力偶。

!!! abstract "定义 3.1（简化中心与两个不变量）"
    把力系向点 $A$ 合并，$A$ 称**简化中心**。主矢 $\boldsymbol R$ 与 $A$ 无关，称**第一不变量**；由定理 1.1，$\boldsymbol L_A\cdot\boldsymbol R$ 也与 $A$ 无关，称**第二不变量**。

!!! abstract "定义 3.2（平行力系中心与重心）"
    对沿 $z$ 轴方向的平行力系 $\boldsymbol F_i=F_i\hat{\boldsymbol e}_z$，若 $\sum_iF_i\ne0$，合力作用线与 $Oxy$ 平面的交点满足 $x_B=\frac{\sum_i x_iF_i}{\sum_i F_i}$、$y_B=\frac{\sum_i y_iF_i}{\sum_i F_i}$，称**平行力系中心**。各力同向且大小与质量成正比时即**重心**；均匀场中与质心重合。

!!! abstract "定理 3.1（向一点简化的等效力系）"
    力系 $\{\boldsymbol F_i\}$ 等效于「作用于 $A$ 的力 $\boldsymbol F_A=\boldsymbol R$ 加力偶矩 $\boldsymbol M=\boldsymbol L_A$」。

??? note "证明"
    **要证**：原力系与「$A$ 处力 $\boldsymbol R$ 加力偶 $\boldsymbol L_A$」等效。

    **已知**：（i）定义 1.1；（ii）在 $A$ 处加一对等值反向共线的力不改变主矢与主矩，由定义 1.2 是等效操作；（iii）定理 2.1（力偶合成）。

    **第一步（逐力平移）**：对每个 $\boldsymbol F_i$，在 $A$ 处加一对 $\pm\boldsymbol F_i$。原来作用于 $P_i$ 的 $\boldsymbol F_i$ 与 $A$ 处的 $-\boldsymbol F_i$ 组成力偶，矩为 $\boldsymbol m_A(\boldsymbol F_i)$；$A$ 处留下 $\boldsymbol F_i$。

    **第二步（合成）**：$A$ 处的共点力合成为 $\boldsymbol R$；各力偶由（iii）合成为矩 $\boldsymbol L_A$ 的单个力偶。

    **第三步（比较特征量）**：新力系对 $A$ 的主矩为 $\boldsymbol L_A$（$A$ 处力无矩），主矢为 $\boldsymbol R$，与原力系相同，故由定义 1.2 等效。

    **结论**：力系等效于 $A$ 处的力 $\boldsymbol R$ 与力偶 $\boldsymbol L_A$；换简化中心时 $\boldsymbol R$ 不变而 $\boldsymbol L_A$ 改变。$\square$

!!! abstract "定理 3.2（简化结果与力螺旋）"
    记 $R=|\boldsymbol R|$，设 $\boldsymbol R\ne0$。若 $\boldsymbol L_A\cdot\boldsymbol R=0$，力系化为过点 $B$ 的合力 $\boldsymbol R$，$\overrightarrow{AB}=\boldsymbol R\times\boldsymbol L_A/R^2$；若 $\boldsymbol L_A\cdot\boldsymbol R\ne0$，力系化为**力螺旋**：过 $B$ 的力 $\boldsymbol R$ 加力偶矩

    $$\boldsymbol M_B=\frac{\boldsymbol L_A\cdot\boldsymbol R}{R^2}\boldsymbol R,$$

    方向沿 $\boldsymbol R$。若 $\boldsymbol R=0$，只剩合力偶（$\boldsymbol L_A\ne0$）或平衡。

??? note "证明"
    **要证**：按 $B$ 取矩后，力系只剩力、力螺旋或合力偶/平衡四类。

    **已知**：（i）定理 1.1：$\boldsymbol L_B=\boldsymbol L_A+\overrightarrow{BA}\times\boldsymbol R$；（ii）三重矢积公式；（iii）$\overrightarrow{AB}=\boldsymbol R\times\boldsymbol L_A/R^2$。

    **第一步（把主矩搬到 $B$）**：由（i）（ii）（iii）得

    $$\boldsymbol L_B=\boldsymbol L_A-\frac{(\boldsymbol R\times\boldsymbol L_A)\times\boldsymbol R}{R^2}=\frac{\boldsymbol L_A\cdot\boldsymbol R}{R^2}\boldsymbol R.$$

    **第二步（分类）**：$\boldsymbol L_A\cdot\boldsymbol R=0$ 时 $\boldsymbol L_B=0$，只剩过 $B$ 的合力；否则 $\boldsymbol L_B\parallel\boldsymbol R$，为力螺旋。$\boldsymbol R=0$ 时力偶矩与点无关，只剩合力偶或平衡。

    **结论**：力系最终只有平衡、合力偶、合力、力螺旋四种简化结果。$\square$

汇交力系以交点为简化中心时 $\boldsymbol L_A=0$；平面与平行力系都有 $\boldsymbol L_A\cdot\boldsymbol R=0$，除平衡或合力偶外可合成合力。

## 4. 平衡条件与平衡方程

核心判据是主矢与对一点的主矩都为零，但力系平衡不等于刚体静止：若初始已有速度或角速度，力系平衡只让它保持匀速平动与匀角速转动。本节先给矢量形式的力条件，再投影成平面上的标量平衡方程。

!!! abstract "定义 4.1（平衡力系与静平衡）"
    主矢与对任一点主矩同时为零的力系称**平衡力系**：

    $$\boldsymbol R=\sum_i\boldsymbol F_i=\boldsymbol 0,\qquad \boldsymbol L_A=\sum_i\boldsymbol m_A(\boldsymbol F_i)=\boldsymbol 0.$$

    若刚体初始静止（质心速度与角速度均为零）且受平衡力系作用，称它处于**静平衡**。

!!! abstract "定理 4.1（平面刚体静平衡的充要条件）"
    初始静止的刚体在平面力系作用下保持静止，当且仅当 $\boldsymbol R=\boldsymbol 0$、$\boldsymbol L_A=\boldsymbol 0$；取 $z$ 轴垂直平面、逆时针为正，这等价于

    $$\sum_iX_i=0,\qquad \sum_iY_i=0,\qquad \sum_i m_A(\boldsymbol F_i)=0,$$

    其中 $X_i,Y_i$ 为 $\boldsymbol F_i$ 沿 $x,y$ 轴的分量，$m_A$ 为对 $A$ 的矩的代数值。

??? note "证明"
    **要证**：上述充要条件。

    **已知**：（i）平面刚体运动方程 $m\boldsymbol a_C=\boldsymbol R$、$I_C\dot\omega=\boldsymbol k\cdot\boldsymbol L_C$（$m$ 为质量，$C$ 为质心，$I_C$ 为对质心的转动惯量）；（ii）初始 $\boldsymbol v_C=0$、$\omega=0$；（iii）定理 1.1。

    **第一步（必要性）**：保持静止则 $\boldsymbol a_C=0$、$\dot\omega=0$，由（i）得 $\boldsymbol R=0$、$\boldsymbol k\cdot\boldsymbol L_C=0$，再由（iii）得任意点 $\boldsymbol L_A=0$。

    **第二步（充分性）**：若 $\boldsymbol R=0$、$\boldsymbol L_A=0$，由（iii）$\boldsymbol k\cdot\boldsymbol L_C=0$；代入（i）得 $\boldsymbol a_C=0$、$\dot\omega=0$。结合（ii），质心速度与角速度保持为零，故静止。

    **结论**：力系平衡是力条件，初始静止是运动学条件，缺一不可。$\square$

!!! abstract "定理 4.2（平面平衡方程的两矩式与三矩式）"
    记 $\sum m_A=\sum_i m_A(\boldsymbol F_i)$。对平面力系：（1）若 $y$ 轴不垂直于 $AB$，则 $\sum m_A=0$、$\sum m_B=0$、$\sum Y_i=0$ 与基本方程等价；（2）若 $A,B,C$ 不共线，则 $\sum m_A=0$、$\sum m_B=0$、$\sum m_C=0$ 也与基本方程等价。

??? note "证明"
    **要证**：两组方程在各自几何条件下都等价于 $\boldsymbol R=0$、$\boldsymbol L_A=0$。

    **已知**：（i）若 $\sum m_A=0$ 且 $\boldsymbol R\ne0$，平面力系化为过 $A$ 的合力；（ii）合力矩定理：$\sum_i\boldsymbol m_B(\boldsymbol F_i)=\overrightarrow{BA}\times\boldsymbol R$。

    **第一步（两矩式）**：由（i）（ii），$\sum m_A=\sum m_B=0$ 使合力作用线同时过 $A,B$，故 $\boldsymbol R\parallel\overrightarrow{BA}$；再由 $\sum Y_i=0$ 和 $y$ 轴不垂直于 $\overrightarrow{BA}$，得 $\boldsymbol R=0$。

    **第二步（三矩式）**：同理 $\sum m_A=\sum m_B=0$ 给出 $\boldsymbol R\parallel\overrightarrow{BA}$ 且过 $A,B$；若 $\boldsymbol R\ne0$，对不共线的 $C$ 取矩不可能为零，故 $\boldsymbol R=0$。

    **结论**：两种形式在几何条件下都给三个独立方程；条件不满足时方程线性相关。$\square$

!!! abstract "定理 4.3（二力构件与三力构件）"
    （1）只在两力作用下平衡的刚体，两力大小相等、方向相反，作用线沿两力作用点连线，称**二力构件**（二力杆）；（2）同一平面内三个力使刚体平衡时，三力作用线必汇交于一点（平行时交于无穷远），称**三力构件**。

??? note "证明"
    **要证**：二力构件的两力等值、反向且共线；三力平衡时三力作用线共点。

    **已知**：（i）定理 4.1 的平衡条件；（ii）力的合成与定义 1.1 的力矩。

    **第一步（二力）**：由 $\boldsymbol R=\boldsymbol F_1+\boldsymbol F_2=0$ 得 $\boldsymbol F_2=-\boldsymbol F_1$；对 $\boldsymbol F_1$ 的作用点取矩，$\boldsymbol F_1$ 的矩为零，故 $\boldsymbol F_2$ 的矩也为零，其作用线过该点，两力共线。

    **第二步（三力）**：若有两力平行，由总主矢为零，第三力也只能与它们平行（全平行情形）；否则任取两力的交点 $O$，其合力过 $O$，总主矩对 $O$ 为零要求第三力也过 $O$。全平行时视为交于无穷远。

    **结论**：二力构件与三力构件满足上述几何条件。$\square$

空间问题的平衡条件仍是 $\boldsymbol R=\boldsymbol 0$、$\boldsymbol L_A=\boldsymbol 0$，在直角坐标中分解为 $6$ 个独立的标量方程（三个力的投影方程与三个力矩的投影方程）；平面力系退化为 $3$ 个。

## 5. 静定结构与桁架

工程桁架由直杆在端点铰接而成；把节点视为质点、载荷只加在节点上，每根杆只受两端沿杆轴的力——二力构件。

!!! abstract "定义 5.1（理想桁架）"
    忽略杆重、把连接抽象为光滑铰链、把所有载荷移到连接点，得到的模型称**理想桁架**，连接点称**节点**。各杆只受两端沿杆轴的力，是二力构件；轴力以拉力为正。

!!! abstract "定义 5.2（静定与静不定）"
    设支座反力与杆件内力等未知量数为 $u$、独立平衡方程数为 $n$。$u=n$ 时称**静定**，$u>n$ 时称**静不定**；单个平面刚体 $n=3$，空间刚体 $n=6$。

!!! abstract "定理 5.1（零力杆的判别）"
    在节点无外力的前提下：（1）节点只连接两根不共线杆时，两杆轴力均为零；（2）节点连接三根杆、其中两根共线、第三根与它们不共线时，第三根杆的轴力为零。

??? note "证明"
    **要证**：上述两种情形中相应杆的轴力为零。

    **已知**：（i）二力杆的轴力沿杆轴（定义 5.1、定理 4.3）；（ii）节点上汇交力系平衡：各轴力的矢量和为零（定理 4.1 的力条件）。

    **第一步（两杆节点）**：设两杆轴力为 $\boldsymbol N_1,\boldsymbol N_2$。由（ii）$\boldsymbol N_1+\boldsymbol N_2=0$，但两力作用线不共线；由（i）它们分别沿各自杆轴，故 $\boldsymbol N_1=\boldsymbol N_2=0$。

    **第二步（三杆节点）**：设共线两杆轴力为 $\boldsymbol N_1,\boldsymbol N_2$，第三杆为 $\boldsymbol N_3$。由（ii）$\boldsymbol N_1+\boldsymbol N_2+\boldsymbol N_3=0$；前两项沿同一直线，若 $\boldsymbol N_3\ne0$，则第三杆也须沿该直线，与三杆不共线矛盾，故 $\boldsymbol N_3=0$。

    **结论**：满足前提时零力杆可在列方程前删去。$\square$

平面桁架 $j$ 个节点、$b$ 根杆。节点法每节点两个方程，先求支座反力，再从至多两个未知轴力的节点开始；截面法一个平面隔离体三个方程，通常截开三根未知杆。简单桁架 $b=2j-3$，加 $3$ 个支座反力后未知量 $2j$ 与节点方程数相等，故由定义 5.2 知其为静定。

## 6. 摩擦平衡与自锁

真实接触处还有静摩擦力与滚阻力偶，大小可在区间内调整但不超过极限；本节给出摩擦区间、摩擦角与自锁判据。

!!! abstract "定义 6.1（静摩擦极限、摩擦角与摩擦锥）"
    接触面有相对滑动趋势时，法向力 $N=|\boldsymbol N|$ 与切向静摩擦力 $F=|\boldsymbol F|$ 满足

    $$0\le F\le F_{\max}=fN,\qquad 0\le M\le M_{\max}=\delta N,$$

    其中 $f$ 为静摩擦系数，$\delta$ 为滚动摩阻系数（长度量纲）；第二式对应滚动趋势。$F=fN$ 时称**临界状态**；**摩擦角** $\varphi=\arctan f$。全反力 $\boldsymbol S=\boldsymbol N+\boldsymbol F$ 与法线夹角 $\theta$ 满足 $0\le\theta\le\varphi$，绕法线扫出的锥面称**摩擦锥**。

!!! abstract "定理 6.1（滑动自锁条件）"
    设刚体仅靠一个粗糙接触点支承，除接触点全反力外其余力对该点的主矩为零、主矢为 $\boldsymbol R_A\ne0$，它与法线的夹角为 $\alpha$。则无论 $|\boldsymbol R_A|$ 多大都能静止（**自锁**）当且仅当 $\alpha\le\varphi$；若 $\alpha>\varphi$，则无论 $|\boldsymbol R_A|$ 多小都会滑动。

??? note "证明"
    **要证**：存在满足库仑条件的全反力与 $\boldsymbol R_A$ 平衡，当且仅当 $\alpha\le\varphi$。

    **已知**：（i）库仑条件 $F/N\le f=\tan\varphi$；（ii）平衡要求 $\boldsymbol S=-\boldsymbol R_A$，故 $\theta=\alpha$。

    **第一步（$\alpha\le\varphi$ 时）**：取 $N=|\boldsymbol R_A|\cos\alpha$、$F=|\boldsymbol R_A|\sin\alpha$，则 $F/N=\tan\alpha\le\tan\varphi=f$，符合（i）。

    **第二步（$\alpha>\varphi$ 时）**：由（ii）所需 $F/N=\tan\alpha>f$，超出静摩擦极限，库仑条件不满足。

    **结论**：自锁条件为 $0\le\alpha\le\varphi$，只与几何角度有关、与力的大小无关。$\square$

滑动后摩擦系数改称动摩擦系数 $f'$，其值通常小于 $f$ 并与相对速度有关；库仑定律只给区间不等式，具体 $F$ 由平衡方程确定。滚阻力偶矩 $M=\delta N$ 与滚动趋势反向，滚动过程中始终做负功，能量问题中不能忽略。

## 例题

!!! example "例 3.1（力系向一点简化并判断力螺旋）"
    取 $Oxyz$ 为定系，矢量按分量书写，力以 $\mathrm N$ 计、坐标以 $\mathrm m$ 计。刚体上作用 $\boldsymbol F_1=(2,0,0)$ 于原点 $O$，$\boldsymbol F_2=(0,0,2)$ 于 $P(0,1,0)$。把力系向 $O$ 简化并判断最终结果；若为力螺旋，求其中心线。

??? note "解答"
    取 $Oxyz$ 为定系，各轴按右手系规定正向；力和力矩都以矢量计算，力以 $\mathrm N$、长度以 $\mathrm m$ 计。由定义 1.1，$\boldsymbol R=\boldsymbol F_1+\boldsymbol F_2=(2,0,2)\,\mathrm N$，对 $O$ 的主矩

    $$\boldsymbol L_O=\boldsymbol r_P\times\boldsymbol F_2=(0,1,0)\times(0,0,2)=(2,0,0)\,\mathrm{N\cdot m},$$

    其中 $\boldsymbol r_P=\overrightarrow{OP}=(0,1,0)\,\mathrm m$。第二不变量 $\boldsymbol L_O\cdot\boldsymbol R=4\ne0$，故不能合成一个力，最终为力螺旋。由定理 3.2，$R^2=8$，中心线上一点 $B$ 满足

    $$\overrightarrow{OB}=\frac{\boldsymbol R\times\boldsymbol L_O}{R^2}=(0,\tfrac12,0)\,\mathrm m,$$

    在 $B$ 处

    $$\boldsymbol M_B=\frac{\boldsymbol L_O\cdot\boldsymbol R}{R^2}\boldsymbol R=(1,0,1)\,\mathrm{N\cdot m},$$

    沿 $\boldsymbol R$。故力螺旋轴过 $B(0,\tfrac12,0)$ 且平行于 $\boldsymbol R$。核对：$|\boldsymbol M_B|=|\boldsymbol L_O\cdot\boldsymbol R|/R=4/\sqrt8=\sqrt2\,\mathrm{N\cdot m}$，与 $(1,0,1)$ 的模一致；$\boldsymbol L_O\cdot\boldsymbol R/R^2$ 的量纲为长度。

!!! example "例 4.1（平面梁的支座反力）"
    水平梁 $AB$ 长 $4\,\mathrm m$，$A$ 端为固定铰链，$B$ 端为滚动支座。梁上作用逆时针力偶 $M=4\,\mathrm{kN\cdot m}$，距 $A$ 端 $1\,\mathrm m$ 处有向下集中力 $F=12\,\mathrm{kN}$，全梁受向下均布载荷 $q=2\,\mathrm{kN/m}$，$A$ 端另受向右水平力 $H=6\,\mathrm{kN}$。梁重不计，求 $A,B$ 处约束反力。

??? note "解答"
    取梁为分离体，以地面为参考系，取向右、向上为正，力矩以逆时针为正；以下长度以 $\mathrm m$、力以 $\mathrm{kN}$ 计。设 $A$ 处反力为 $(N_{Ax},N_{Ay})$，$B$ 处竖直反力为 $N_B$。均布载荷合力 $q\cdot4=8\,\mathrm{kN}$，作用于梁中点。对 $A$ 取矩：

    $$\sum m_A=0:\quad N_B\cdot4-12\cdot1-8\cdot2+4=0,$$

    得 $N_B=6\,\mathrm{kN}$。铅垂、水平方向分别给出

    $$\sum Y=0:\quad N_{Ay}+6-12-8=0,\qquad \sum X=0:\quad N_{Ax}+6=0,$$

    故 $N_{Ay}=14\,\mathrm{kN}$（向上），$N_{Ax}=-6\,\mathrm{kN}$（向左）。核对：对 $B$ 取矩得 $-14\cdot4+12\cdot3+8\cdot2+4=0$，且各反力均以 $\mathrm{kN}$ 计，量纲一致。

!!! example "例 6.1（梯子的摩擦自锁）"
    梯子 $AB$ 长 $l$，靠在光滑竖直墙上，与墙夹角为 $\alpha$；底端 $A$ 在粗糙水平地面上，静摩擦系数为 $f$，梯重不计。工人重 $P$，可沿梯上到任意位置。证明：工人到达顶端 $B$ 时，梯子不滑的安全条件为 $\alpha\le\arctan f$。

??? note "解答"
    取梯子与工人为分离体，以地面为参考系，取向右、向上为正，力矩以逆时针为正。设工人在距 $A$ 端 $AC$ 处。墙对梯子的法向反力大小为 $N_B$、方向水平向左；地面全反力含法向 $N_A$ 与静摩擦 $F$。平衡方程为

    $$\sum Y=0:\quad N_A=P,\qquad \sum X=0:\quad F=N_B,$$

    对 $A$ 取矩：

    $$\sum m_A=0:\quad N_B\cdot l\cos\alpha-P\cdot AC\sin\alpha=0,$$

    得 $N_B=P\frac{AC}{l}\tan\alpha$，从而 $F=P\frac{AC}{l}\tan\alpha$。不滑要求 $F\le fN_A=fP$，即

    $$\tan\alpha\le\frac{l}{AC}f.$$

    条件随 $AC$ 增大而变严；$AC=l$（到达顶端）时得 $\tan\alpha\le f$，即 $\alpha\le\varphi=\arctan f$。若 $\alpha$ 再大，任何重量的工人都会滑倒；这正是定理 6.1 的几何自锁条件。检验：$f\to0$ 时对 $\alpha>0$ 无法静止，$f\to\infty$ 时任意 $\alpha<90^\circ$ 都安全，与摩擦角判据一致。

## 习题

1. 在 $x=0$、$2$、$4\,\mathrm m$ 处分别有竖直向下的力 $3$、$2$、$5\,\mathrm N$。求该平行力系的合力与作用点；若把中间的 $2\,\mathrm N$ 改为向上，合力作用点移到何处？
2. 证明力系对任意两点 $A,B$ 的主矩在主矢方向上的投影相等，并说明为什么 $\boldsymbol R\ne0$ 时「力系可化为一个合力」的充要条件是 $\boldsymbol L_A\cdot\boldsymbol R=0$。
3. 物块放在倾角为 $\theta$ 的粗糙斜面上，静摩擦系数为 $f$。求物块不下滑的条件，并说明它为什么与物块质量无关。

??? note "习题答案"
    **1.** 取向下为正。由定义 3.2 的平行力系中心公式（或对原点取矩的合力矩定理），原力系合力 $R=3+2+5=10\,\mathrm N$，作用点

    $$x_B=\frac{0\cdot3+2\cdot2+4\cdot5}{10}=2.4\,\mathrm m.$$

    若中间的力改为向上，则 $R=3-2+5=6\,\mathrm N$（向下），

    $$x_B=\frac{0\cdot3+2\cdot(-2)+4\cdot5}{6}=\frac83\,\mathrm m\approx2.67\,\mathrm m.$$

    **2.** 由定理 1.1，$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R$，两边点乘 $\boldsymbol R$ 得 $\boldsymbol L_A\cdot\boldsymbol R=\boldsymbol L_B\cdot\boldsymbol R$，因为 $(\overrightarrow{AB}\times\boldsymbol R)\cdot\boldsymbol R=0$，这正是第二不变量。若 $\boldsymbol R\ne0$：$\boldsymbol L_A\cdot\boldsymbol R=0$ 时按定理 3.2 可取 $B$ 使 $\boldsymbol L_B=0$，力系化为一力；反之若能化为过某点的合力，对该点取矩为零，移回 $A$ 得 $\boldsymbol L_A\cdot\boldsymbol R=0$。

    **3.** 沿斜面方向，重力分力为 $mg\sin\theta$，最大静摩擦为 $fN=fmg\cos\theta$。不下滑要求 $mg\sin\theta\le fmg\cos\theta$，即 $\tan\theta\le f$，或 $\theta\le\varphi=\arctan f$。质量 $m$ 相消，故条件与质量无关；超过 $\theta=\varphi$ 时无论质量多大都下滑，这是定理 6.1 的摩擦角判据。

## 相关页面

- [虚位移原理与分析静力学](virtual-work.md)：用虚位移重写平衡条件，与本页平衡方程等价。
- [刚体运动学与定点转动](rigid-body.md)：刚体运动与转动惯量，是平衡条件与动力学的基础。
- [动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)：把主矢、主矩换成动量与动量矩的变化率。
- [线性代数](../../math/linear-algebra/index.md)：叉积与线性方程组，用于力矩与平衡方程求解。
- [物理](../index.md)：模块总入口与阅读顺序。

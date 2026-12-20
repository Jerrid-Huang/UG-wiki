# 刚体静力学：力系简化与平衡

静力学要回答的是：给定一组力，物体能否保持静止，约束会给出多大的反力。回答分两步：先把刚体上的力系等价成尽可能简单的形式——一个力、一个力偶或力螺旋，再用「主矢与主矩同时为零」判断平衡并列出平衡方程。本页从力矩与主矩出发，讲清力系简化的不变量、平衡方程、静定结构与摩擦自锁。

!!! tip "前置与后续"
    - 前置：[刚体运动学与定点转动](rigid-body.md) 给出刚体的自由度与角速度；[物理](../index.md) 提供矢量叉积与牛顿定律；[线性代数](../../math/linear-algebra/index.md) 提供叉积与线性方程组。
    - 后续：[虚功原理与虚位移](virtual-work.md) 从功的角度重写平衡；[动力学基本定理](dynamics-theorems.md) 把平衡方程换成加速度方程；[分析力学](analytical-mechanics.md) 在广义坐标下处理约束。

## 1. 力对点的矩、主矢与主矩

研究刚体平衡时，力的大小、方向和作用线三者都会起作用。对一点取矩把「作用线离点多远」这个信息压成一个矢量；把所有力对同一点的矩加起来，就得到表征力系对外作用的主矩。

!!! abstract "定义 1.1（力对点的矩与力系的主矩）"
    设力 $\boldsymbol F$ 作用于点 $P$，从取矩点 $A$ 到 $P$ 的矢径为 $\boldsymbol r_{AP}$，定义力对点 $A$ 的矩

    $$\boldsymbol m_A(\boldsymbol F)=\boldsymbol r_{AP}\times\boldsymbol F,\qquad |\boldsymbol m_A|=Fd,$$

    其中 $d$ 为 $A$ 到力作用线的距离。对力系 $\{\boldsymbol F_i\}$ 定义**主矢**与对点 $A$ 的**主矩**

    $$\boldsymbol R=\sum_i\boldsymbol F_i,\qquad \boldsymbol L_A=\sum_i\boldsymbol m_A(\boldsymbol F_i).$$

!!! abstract "定理 1.1（力系主矩定理）"
    对任意两点 $A,B$，同一力系的主矩满足

    $$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R.$$

??? note "证明"
    **要证**：$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R$。

    **已知**：（i）力 $\boldsymbol F_i$ 的作用点为 $P_i$；（ii）$\boldsymbol L_A=\sum_i(\boldsymbol r_{P_i}-\boldsymbol r_A)\times\boldsymbol F_i$；（iii）对每个 $P_i$ 有 $\boldsymbol r_{P_i}-\boldsymbol r_A=\overrightarrow{AB}+(\boldsymbol r_{P_i}-\boldsymbol r_B)$。

    **第一步（拆矢径并展开）**：由（iii）

    $$\boldsymbol L_A=\sum_i\big[\overrightarrow{AB}\times\boldsymbol F_i+(\boldsymbol r_{P_i}-\boldsymbol r_B)\times\boldsymbol F_i\big].$$

    **第二步（提出常矢量）**：$\overrightarrow{AB}$ 与求和指标无关，第一项化为 $\overrightarrow{AB}\times\sum_i\boldsymbol F_i=\overrightarrow{AB}\times\boldsymbol R$；由（ii）第二项正是 $\boldsymbol L_B$。

    **结论**：$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R$。$\square$

!!! abstract "定理 1.2（力系等效判据）"
    对同一刚体产生相同作用效果的两个力系称为**等效力系**。两力系等效的充要条件是主矢相同，且对同一点 $A$ 的主矩相同；在力系中加减一个平衡力系不改变等效性。

对刚体来说，力沿其作用线滑动不改变作用效果（力是滑动矢量）：平移后附加力偶的矩 $\boldsymbol r\times\boldsymbol F$ 因位移与力共线而为零。这一事实使力矩计算可以自由选取作用线上的点。

## 2. 力偶与力偶系

一对大小相等、方向相反但不共线的力具有零主矢，却仍能使刚体转动。把这对象单独抽出来，可看到它携带的全部信息就是一个矢量——力偶矩。

!!! abstract "定义 2.1（力偶与力偶矩）"
    大小相等、方向相反且不共线的两个力组成的力系称**力偶**；两作用线决定的平面称为作用平面，两线间距 $d$ 称**力偶臂**。设 $\boldsymbol P$ 作用于 $A_1$、$-\boldsymbol P$ 作用于 $A_2$，定义

    $$\boldsymbol M=\overrightarrow{A_2A_1}\times\boldsymbol P,\qquad |\boldsymbol M|=Pd.$$

    $\boldsymbol M$ 垂直于作用平面，称**力偶矩**。

!!! abstract "定理 2.1（力偶的性质）"
    （1）力偶的主矢恒为零；（2）力偶对任意取矩点的主矩恒等于 $\boldsymbol M$；（3）两力偶等效当且仅当 $\boldsymbol M$ 相等，故力偶矩是自由矢量。

??? note "证明"
    **要证**：（1）（2），以及（3）中「等效则力偶矩相等」。

    **已知**：（i）力偶的定义 2.1；（ii）$\boldsymbol M=\overrightarrow{A_2A_1}\times\boldsymbol P$；（iii）力系等效判据（定理 1.2）。

    **第一步（主矢）**：$\boldsymbol R=\boldsymbol P+(-\boldsymbol P)=0$。

    **第二步（主矩与取矩点无关）**：对任意点 $A$，

    $$\boldsymbol L_A=\overrightarrow{AA_1}\times\boldsymbol P+\overrightarrow{AA_2}\times(-\boldsymbol P)=(\overrightarrow{AA_1}-\overrightarrow{AA_2})\times\boldsymbol P=\overrightarrow{A_2A_1}\times\boldsymbol P=\boldsymbol M.$$

    **第三步（自由矢量）**：主矢都为零，由（2）和（iii），两力偶等效要求它们的 $\boldsymbol M$ 相同；保持 $Pd$ 不变改变力与力偶臂，或平移力偶，都不改变 $\boldsymbol M$。

    **结论**：力偶的全部作用由一个力偶矩矢量决定。$\square$

力偶系的主矢恒为零，其主矩是各力偶矩的矢量和 $\sum_i\boldsymbol M_i$，故可合成一个合力偶。力偶不能与单个力平衡：力偶的主矢为零，而单个力的主矢非零。

## 3. 力系向一点的简化

有了主矩定理，就可以把任意力系在一点「合并」：每个力平移到简化中心时补上一个力偶；把这些力偶再合成，就剩下一个力与一个力偶。这种把一个力系化为一点的一个力与一个力偶的做法也称 Poinsot 简化；最终形态只有四种。

!!! abstract "定义 3.1（简化中心、第一与第二不变量）"
    任取一点 $A$ 作为把力系向它合并的**简化中心**。主矢 $\boldsymbol R$ 与 $A$ 无关，称**第一不变量**；由定理 1.1，$\boldsymbol L_A\cdot\boldsymbol R$ 也与 $A$ 无关，称**第二不变量**。

!!! abstract "定理 3.1（向一点简化的等效力系）"
    力系 $\{\boldsymbol F_i\}$ 与「作用于 $A$ 的力 $\boldsymbol F_A=\boldsymbol R$ 加上力偶矩 $\boldsymbol M=\boldsymbol L_A$」等效。

??? note "证明"
    **要证**：两力系的主矢与对 $A$ 的主矩相同。

    **已知**：（i）把作用于 $P_i$ 的 $\boldsymbol F_i$ 移到 $A$ 时，需附加力偶 $\boldsymbol m_A(\boldsymbol F_i)$；（ii）力偶系可合成为矩 $\sum_i\boldsymbol m_A(\boldsymbol F_i)$ 的合力偶；（iii）定理 1.2。

    **第一步（逐个平移）**：由（i），平移后得到作用于 $A$ 的共点力系与力偶系；共点力系的主矢为 $\sum_i\boldsymbol F_i=\boldsymbol R$，力偶系由（ii）合成矩为 $\boldsymbol L_A$ 的力偶。

    **第二步（比较特征量）**：作用于 $A$ 的力对 $A$ 的矩为零，故新力系对 $A$ 的主矩就是 $\boldsymbol L_A$，主矢就是 $\boldsymbol R$，与原力系相同。

    **结论**：由（iii），新力系与原力系等效；换简化中心时 $\boldsymbol R$ 不变而 $\boldsymbol L_A$ 改变。$\square$

!!! abstract "定理 3.2（简化结果的四类情形与力螺旋）"
    设 $\boldsymbol R\ne0$。若 $\boldsymbol L_A\cdot\boldsymbol R=0$，力系可化为一个合力 $\boldsymbol R$，其作用线过点 $B$，$\overrightarrow{AB}=\boldsymbol R\times\boldsymbol L_A/R^2$；若 $\boldsymbol L_A\cdot\boldsymbol R\ne0$，力系可化为一个**力螺旋**：过 $B$ 的力 $\boldsymbol R$ 加力偶矩

    $$\boldsymbol M_B=\frac{\boldsymbol L_A\cdot\boldsymbol R}{R^2}\boldsymbol R,$$

    方向沿 $\boldsymbol R$。若 $\boldsymbol R=0$，则只剩一个合力偶（$\boldsymbol L_A\ne0$）或平衡（$\boldsymbol L_A=0$）。

??? note "证明"
    **要证**：按（iii）取 $B$，对第二不变量分类后即得四类结果。

    **已知**：（i）主矩定理 $\boldsymbol L_B=\boldsymbol L_A+\overrightarrow{BA}\times\boldsymbol R$；（ii）三重矢积 $(\boldsymbol R\times\boldsymbol L_A)\times\boldsymbol R=R^2\boldsymbol L_A-(\boldsymbol L_A\cdot\boldsymbol R)\boldsymbol R$；（iii）$\overrightarrow{AB}=\boldsymbol R\times\boldsymbol L_A/R^2$。

    **第一步（把主矩搬到 $B$）**：由（i）（iii）

    $$\boldsymbol L_B=\boldsymbol L_A-\frac{(\boldsymbol R\times\boldsymbol L_A)\times\boldsymbol R}{R^2}=\frac{\boldsymbol L_A\cdot\boldsymbol R}{R^2}\boldsymbol R,$$

    其中用了（ii）。

    **第二步（分类）**：若 $\boldsymbol L_A\cdot\boldsymbol R=0$，则 $\boldsymbol L_B=0$，只剩过 $B$ 的力 $\boldsymbol R$，为合力；若 $\boldsymbol L_A\cdot\boldsymbol R\ne0$，则 $\boldsymbol L_B\parallel\boldsymbol R$，得到力螺旋。$\boldsymbol R=0$ 时力偶矩与点无关，只剩合力偶或平衡。

    **结论**：力系的最终简化只有平衡、合力偶、合力、力螺旋四种情形；第二不变量决定是否有合力。$\square$

!!! abstract "定义 3.2（平行力系中心与重心）"
    对沿 $z$ 轴的平行力系 $\boldsymbol F_i=F_i\boldsymbol e_z$，若 $\sum_iF_i\ne0$，其合力作用线与 $Oxy$ 平面的交点满足

    $$x_B=\frac{\sum_i x_iF_i}{\sum_i F_i},\qquad y_B=\frac{\sum_i y_iF_i}{\sum_i F_i},$$

    称**平行力系中心**。当各力同向且大小与质量成正比时，该点即**重心**；均匀重力下它与质心重合。

汇交力系以公共交点为简化中心时 $\boldsymbol L_A=0$，直接合成一个合力；平面力系中每个 $\boldsymbol m_A(\boldsymbol F_i)$ 都垂直于作用平面，故 $\boldsymbol L_A\cdot\boldsymbol R=0$，于是除平衡或合力偶外总可合成合力；平行力系同理也总有 $\boldsymbol L_A\cdot\boldsymbol R=0$。

## 4. 平衡条件与平衡方程

静力学的核心判据只有两个矢量等式：主矢为零、主矩为零。但「力系平衡」与「刚体静止」并不完全等同：若刚体初始有角速度，零主矩只会让它匀角速转动。

!!! abstract "定义 4.1（平衡力系与静平衡）"
    主矢与对任一点的主矩同时为零的力系称**平衡力系**：

    $$\boldsymbol R=\sum_i\boldsymbol F_i=0,\qquad \boldsymbol L_A=\sum_i\boldsymbol m_A(\boldsymbol F_i)=0.$$

    若刚体初始静止（质心速度与角速度均为零）且所受外力系为平衡力系，称它处于**静平衡**。

!!! abstract "定理 4.1（平面刚体静平衡的充要条件）"
    初始静止的刚体在平面力系作用下保持静止，当且仅当 $\boldsymbol R=0$ 且 $\boldsymbol L_A=0$；等价地

    $$\sum_iX_i=0,\qquad \sum_iY_i=0,\qquad \sum_i m_A(\boldsymbol F_i)=0,$$

    其中力矩按逆时针为正取代数量。

??? note "证明"
    **要证**：上述充要条件。

    **已知**：（i）平面刚体的运动方程为 $M\boldsymbol a_C=\boldsymbol R$、$I_C\dot\omega=L_C$；（ii）初始时 $\boldsymbol v_C=0$、$\omega=0$；（iii）定理 1.1：$\boldsymbol R=0$ 时各点主矩相等。

    **第一步（必要性）**：保持静止则 $\boldsymbol a_C=0$、$\dot\omega=0$，由（i）得 $\boldsymbol R=0$、$L_C=0$；由（iii）得任意点 $\boldsymbol L_A=0$。

    **第二步（充分性）**：若 $\boldsymbol R=0$、$\boldsymbol L_A=0$，由（iii）$L_C=0$；代入（i）得 $\boldsymbol a_C=0$、$\dot\omega=0$。结合（ii），速度和角速度保持为零，故静止。

    **结论**：力系平衡是静平衡的力条件，初角速度为零是运动学条件，两者缺一不可。$\square$

!!! abstract "定理 4.2（平面平衡方程的两矩式与三矩式）"
    对平面力系：（1）若 $y$ 轴不垂直于 $A,B$ 的连线，则 $\sum m_A=0$、$\sum m_B=0$、$\sum Y=0$ 与三个基本方程等价；（2）若 $A,B,C$ 不共线，则 $\sum m_A=0$、$\sum m_B=0$、$\sum m_C=0$ 也与三个基本方程等价。

??? note "证明"
    **要证**：两组方程在各自几何条件下都等价于 $\boldsymbol R=0$、$L_A=0$。

    **已知**：（i）平面力系的力矩是代数量，$\boldsymbol m_A$ 垂直平面；（ii）$\sum m_A=0$ 且 $\boldsymbol R\ne0$ 时，力系化为过 $A$ 的合力 $\boldsymbol R$；（iii）合力矩定理：$\sum_i\boldsymbol m_B(\boldsymbol F_i)=\overrightarrow{BA}\times\boldsymbol R$。

    **第一步（两矩式）**：由（ii）（iii），$\sum m_A=\sum m_B=0$ 使合力作用线同时过 $A,B$，故 $\boldsymbol R\parallel\overrightarrow{BA}$；再由 $\sum Y=0$（即 $R_y=0$）和 $y$ 轴不垂直于 $\overrightarrow{BA}$，得 $\boldsymbol R=0$。

    **第二步（三矩式）**：同理由 $\sum m_A=\sum m_B=0$ 得 $\boldsymbol R\parallel\overrightarrow{BA}$ 且作用线过 $A,B$；若 $\boldsymbol R\ne0$，对不共线的 $C$ 取矩不可能为零，故必有 $\boldsymbol R=0$。

    **结论**：两种形式在相应几何条件下都给出三个独立方程；条件不满足时方程之间线性相关，不能用来解三个未知量。$\square$

!!! abstract "定理 4.3（二力构件与三力构件）"
    （1）只在两个力作用下平衡的刚体，两力大小相等、方向相反，作用线沿两力作用点的连线，称**二力构件**（二力杆）；（2）在同一平面内的三个力作用下平衡的刚体，三力作用线必汇交于一点（平行时交于无穷远），称**三力构件**。

空间问题取 $Oxyz$ 后多出 $z$ 方向与两个取矩分量，共六个独立方程

$$\sum_iX_i=\sum_iY_i=\sum_iZ_i=0,\qquad \sum_im_{Ax}=\sum_im_{Ay}=\sum_im_{Az}=0.$$

力矩可对过 $A$ 的平行轴取；未知力通过取矩点或与取矩轴共面时其矩为零，因此选取矩点或取矩轴可预先消去未知量。未知量个数等于独立方程数的问题称**静定**，多于方程数的称**静不定**；单个平面刚体一般有 $3$ 个独立方程，空间有 $6$ 个，平面汇交或平行力系只有 $2$ 个。

## 5. 静定结构与桁架

工程中的桁架由一批直杆在端点铰接而成。把每个节点看成质点、载荷只加在节点上，每根杆就只受两端拉力或压力——这正是二力构件。

!!! abstract "定义 5.1（理想桁架）"
    忽略杆重、把各杆连接抽象为光滑铰链、把所有载荷移到连接点，得到的模型称**理想桁架**，连接点称**节点**。各杆只受两端沿杆轴的力，是二力构件，轴力以拉力为正。

!!! abstract "定理 5.1（零力杆的判别）"
    （1）节点只连接两根不共线杆且无外力时，两杆轴力均为零；（2）节点连接三根杆、其中两根共线、第三根与它们不共线且无外力时，第三根杆的轴力为零。

??? note "证明"
    **要证**：上述两种情形中相应杆的轴力为零。

    **已知**：（i）二力杆的轴力沿杆轴（定理 4.3）；（ii）节点上汇交力系的平衡条件。

    **第一步（两杆节点）**：设两杆轴力为 $\boldsymbol N_1,\boldsymbol N_2$。由（ii）$\boldsymbol N_1+\boldsymbol N_2=0$，但两力作用线不共线；由（i）它们只能分别沿各自杆轴，于是 $\boldsymbol N_1=\boldsymbol N_2=0$。

    **第二步（三杆节点）**：设共线两杆的轴力为 $\boldsymbol N_1,\boldsymbol N_2$，第三杆轴力为 $\boldsymbol N_3$。由（ii）$\boldsymbol N_1+\boldsymbol N_2+\boldsymbol N_3=0$；前两项沿同一直线，若 $\boldsymbol N_3\ne0$ 则第三杆也须沿该直线，与三杆不共线矛盾，故 $\boldsymbol N_3=0$。

    **结论**：零力杆可在列方程前删去，从而减少未知量。$\square$

平面桁架有 $j$ 个节点、$m$ 根杆。节点法逐个取节点为分离体，每个节点给两个方程，须从至多两个未知轴力的节点开始。截面法假想截开若干杆、取一部分为分离体，一个平面隔离体给三个方程，故通常截开三根未知杆。简单桁架从铰接三角形出发，每添一个节点添两根杆，故 $m=2j-3$，加上 $3$ 个支座反力，未知量恰为 $2j$ 个，与 $2j$ 个节点方程相等，是静定的。

## 6. 摩擦平衡与自锁

前面把接触面都视为光滑的。真实接触处除法向反力外，还有阻碍相对滑动或滚动的被动力：静摩擦力与滚阻力偶。它们的大小可在某个区间内自动调整，但不能超过极限。

!!! abstract "定义 6.1（静摩擦极限、摩擦角与摩擦锥）"
    接触面有相对滑动趋势时，切向静摩擦力 $F$ 与法向力 $N$ 满足

    $$0\le F\le F_{\max}=fN,\qquad 0\le M\le M_{\max}=\delta N,$$

    其中 $f$ 是静滑动摩擦系数（无量纲），$\delta$ 是滚阻系数（长度量纲），第二式对应滚动趋势。$F=F_{\max}$ 时称**临界状态**；定义**摩擦角** $\varphi=\arctan f$。接触处全反力 $\boldsymbol S=\boldsymbol N+\boldsymbol F$ 与法线的夹角 $\theta$ 满足 $0\le\theta\le\varphi$，绕法线转一周扫出的锥面称**摩擦锥**。

!!! abstract "定理 6.1（滑动自锁条件）"
    设除全反力外，其他力向接触点简化的主矢为 $\boldsymbol R_A$，它与法线的夹角为 $\alpha$。则无论 $|\boldsymbol R_A|$ 多大都能静止，当且仅当 $\alpha\le\varphi$；此时称**自锁**。若 $\alpha>\varphi$，则无论 $|\boldsymbol R_A|$ 多小都会滑动。

??? note "证明"
    **要证**：存在满足库伦条件的全反力与 $\boldsymbol R_A$ 平衡，当且仅当 $\alpha\le\varphi$。

    **已知**：（i）库伦条件 $\tan\theta=F/N\le f=\tan\varphi$；（ii）平衡要求 $\boldsymbol S=-\boldsymbol R_A$，故 $\theta=\alpha$。

    **第一步（$\alpha\le\varphi$ 时）**：取 $N=|\boldsymbol R_A|\cos\alpha$、$F=|\boldsymbol R_A|\sin\alpha$，则 $F/N=\tan\alpha\le\tan\varphi=f$，符合（i），全反力可与 $\boldsymbol R_A$ 平衡。

    **第二步（$\alpha>\varphi$ 时）**：由（ii）所需比值 $F/N=\tan\alpha>\tan\varphi=f$，超出静摩擦极限，库伦条件不满足，不存在这样的全反力。

    **结论**：自锁条件为 $0\le\alpha\le\varphi$，它是只与几何角度有关的条件，与力的大小无关。$\square$

出现相对滑动后摩擦系数改称动摩擦系数 $f^{\prime}$，它还与相对速度有关。库仑定律只给出极限不等式，不能预先确定 $F$ 的大小。滚阻力偶矩 $M=\delta N$ 与滚动趋势反向；滚阻远小于滑动摩擦，所以车辆使用轮子，但它在滚动中始终做功，处理能量问题时不能忽略。

## 例题

!!! example "例 3.1（力系向一点简化并判断力螺旋）"
    力以 N 计、坐标以 m 计。刚体上作用 $\boldsymbol F_1=(2,0,0)$ 于原点 $O$，$\boldsymbol F_2=(0,0,2)$ 于 $P(0,1,0)$。把力系向 $O$ 简化并判断最终结果；若为力螺旋，求其中心线。

??? note "解答"
    由定义 1.1，$\boldsymbol R=\boldsymbol F_1+\boldsymbol F_2=(2,0,2)$，对 $O$ 的主矩

    $$\boldsymbol L_O=\boldsymbol r_P\times\boldsymbol F_2=(0,1,0)\times(0,0,2)=(2,0,0).$$

    向 $O$ 简化的等效力系为 $\boldsymbol F_O=(2,0,2)$ 与力偶 $\boldsymbol M_O=(2,0,0)$。第二不变量

    $$\boldsymbol L_O\cdot\boldsymbol R=(2,0,0)\cdot(2,0,2)=4\ne0,$$

    故不能合成一个力，最终结果是力螺旋。取 $\boldsymbol R^2=8$，中心线上一点 $B$ 满足

    $$\overrightarrow{OB}=\frac{\boldsymbol R\times\boldsymbol L_O}{R^2}=\frac{(2,0,2)\times(2,0,0)}{8}=(0,\tfrac12,0).$$

    在 $B$ 处力偶矩为

    $$\boldsymbol M_B=\frac{\boldsymbol L_O\cdot\boldsymbol R}{R^2}\boldsymbol R=(1,0,1),$$

    它沿 $\boldsymbol R$ 的方向。因此力系等价于过 $B(0,\tfrac12,0)$ 的力 $\boldsymbol R=(2,0,2)$ 与力偶 $\boldsymbol M_B=(1,0,1)$；力螺旋的轴为过 $B$ 且平行于 $(1,0,1)$ 的直线。

!!! example "例 4.1（平面梁的支座反力）"
    水平梁 $AB$ 长 $4\,\mathrm m$，$A$ 端为固定铰链，$B$ 端为滚动支座。梁上作用逆时针力偶 $M=4\,\mathrm{kN\cdot m}$，距 $A$ 端 $1\,\mathrm m$ 处有向下集中力 $F=12\,\mathrm{kN}$，全梁受向下均布载荷 $q=2\,\mathrm{kN/m}$，$A$ 端另受向右水平力 $H=6\,\mathrm{kN}$。梁重不计，求 $A,B$ 处约束反力。

??? note "解答"
    取梁为分离体。设 $A$ 处反力为 $(N_{Ax},N_{Ay})$，$B$ 处竖直反力为 $N_B$（向上为正），力矩取逆时针为正。均布载荷的合力为 $qL=2\times4=8\,\mathrm{kN}$，作用于梁中点（距 $A$ 端 $2\,\mathrm m$）。对 $A$ 取矩：

    $$\sum m_A=0:\quad N_B\cdot4-12\cdot1-8\cdot2+4=0,$$

    得 $N_B=6\,\mathrm{kN}$。铅垂与水平方向分别给出

    $$\sum Y=0:\quad N_{Ay}+6-12-8=0,\qquad \sum X=0:\quad N_{Ax}+6=0,$$

    故 $N_{Ay}=14\,\mathrm{kN}$，$N_{Ax}=-6\,\mathrm{kN}$（向左）。

!!! example "例 6.1（梯子的摩擦自锁）"
    梯子 $AB$ 长 $l$，靠在光滑竖直墙上，与墙夹角为 $\alpha$；底端 $A$ 在粗糙水平地面上，静摩擦系数为 $f$，梯重不计。工人重 $P$，可沿梯上升到任意位置。证明工人到达顶端 $B$ 时，梯子不滑的安全条件为 $\alpha\le\arctan f$。

??? note "解答"
    设工人在距 $A$ 端 $AC$ 处。梯子受墙在 $B$ 端的水平法向反力 $N_B$、工人的重力 $P$、地面在 $A$ 端的全反力（法向 $N_A$ 与静摩擦 $F$）。平衡方程为

    $$\sum Y=0:\quad N_A=P,\qquad \sum X=0:\quad F=N_B,$$

    对 $A$ 取矩：

    $$\sum m_A=0:\quad P\cdot(AC\sin\alpha)-N_B\cdot l\cos\alpha=0,$$

    得 $N_B=P\frac{AC}{l}\tan\alpha$，从而 $F=P\frac{AC}{l}\tan\alpha$。不滑要求 $F\le fN_A=fP$，即

    $$\tan\alpha\le\frac{l}{AC}f.$$

    工人越往上 $AC$ 越大，条件越严；$AC=l$（到达顶端）时得 $\tan\alpha\le f$，即 $\alpha\le\varphi=\arctan f$。墙光滑只提供水平力，地面摩擦是唯一的阻碍；把地面全反力与法线的夹角与摩擦角比较，正是定理 6.1 的自锁条件。若 $\alpha$ 再大，任何重量的工人都会使梯子滑倒，说明这是几何自锁条件。

## 习题

1. 证明力系对任意两点 $A,B$ 的主矩在主矢方向上的投影相等，并说明为什么 $\boldsymbol R\ne0$ 时「力系可化为一个合力」的充要条件是 $\boldsymbol L_A\cdot\boldsymbol R=0$。
2. 在 $x=0$、$2$、$4\,\mathrm m$ 处分别有竖直向下的力 $3$、$2$、$5\,\mathrm N$。求该平行力系的合力与作用点。若把中间的 $2\,\mathrm N$ 改为向上，合力作用点移到何处？
3. 物块放在倾角为 $\theta$ 的粗糙斜面上，静摩擦系数为 $f$。求物块不下滑的条件，并说明它为什么与物块质量无关。

??? note "习题答案"
    **1.** 由定理 1.1，$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R$，两边点乘 $\boldsymbol R$ 得 $\boldsymbol L_A\cdot\boldsymbol R=\boldsymbol L_B\cdot\boldsymbol R$，因为 $(\overrightarrow{AB}\times\boldsymbol R)\cdot\boldsymbol R=0$。这正是第二不变量。若 $\boldsymbol R\ne0$：$\boldsymbol L_A\cdot\boldsymbol R=0$ 时按定理 3.2 可取 $B$ 使 $\boldsymbol L_B=0$，力系化为一力；反之若能化为一个过某点的合力，对该点取矩为零，再移回 $A$ 得 $\boldsymbol L_A\cdot\boldsymbol R=0$。

    **2.** 取向下为正。原力系合力 $F_B=3+2+5=10\,\mathrm N$，由定义 3.2，

    $$x_B=\frac{0\cdot3+2\cdot2+4\cdot5}{10}=2.4\,\mathrm m.$$

    若中间的力改为向上，则 $F_B=3-2+5=6\,\mathrm N$（向下），

    $$x_B=\frac{0\cdot3+2\cdot(-2)+4\cdot5}{6}=\frac83\,\mathrm m\approx2.67\,\mathrm m.$$

    **3.** 沿斜面方向，重力分力为 $P\sin\theta$，最大静摩擦为 $fN=fP\cos\theta$。不下滑要求 $P\sin\theta\le fP\cos\theta$，即 $\tan\theta\le f$，或 $\theta\le\varphi=\arctan f$。质量 $P$ 在不等式两边相消，故条件只由 $\theta$ 与 $f$ 决定；达到 $\theta=\varphi$ 时是临界，超过则无论质量多大都下滑，这是定理 6.1 的摩擦角判据。

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：刚体的运动描述、角速度与转动惯量，是本页平衡条件在动力学中的前提。
- [虚功原理与虚位移](virtual-work.md)：用虚位移不解除约束地重写平衡条件，与本页的力系平衡方程等价。
- [动力学基本定理](dynamics-theorems.md)：把本页的主矢、主矩换成动量与角动量的变化率。
- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：在广义坐标下处理受约束系统，本页静力学可视为速度为零的特例。
- [线性代数](../../math/linear-algebra/index.md)：叉积、行列式与线性方程组，是力矩计算和平衡方程消元的工具。
- [物理](../index.md)：本模块的总入口与阅读顺序。

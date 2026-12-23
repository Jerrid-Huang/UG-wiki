# 动力学基本定理：动量、动量矩与动能

质点系往往包含大量质点，逐点列牛顿方程既繁琐，又会被未知约束力淹没。把系统作为整体，用动量、对某点的动量矩与动能记录外力系的主矢、主矩与功，就能用少数几条定理把握质心平动、绕质心转动与机械能转换。本页依次建立动量定理、动量矩定理与动能定理，并用柯尼希定理分解动能；刚体的惯量张量与定点转动见[刚体运动学与定点转动](rigid-body.md)，碰撞的冲量形式见[碰撞理论](collision.md)。

!!! tip "前置与后续"
    - 前置：[点的运动学与刚体运动学](kinematics.md) 中的速度合成与基点法；[刚体运动学与定点转动](rigid-body.md) 中的转动惯量与平面运动。
    - 后续：[碰撞理论](collision.md) 把本页的积分形式用于极短过程；[达朗贝尔原理与动静法](d-alembert.md) 用惯性力把动力学方程改写为平衡方程。

## 1. 动量定理与质心运动

无论系统内部如何碰撞、爆炸或变形，外部作用的总效果只通过外力系的主矢与主矩进入整体方程。首先问：质点系的整体平动由什么决定，质心为何能代表系统的平动？

!!! abstract "定义 1.1（质点系、动量与质心）"
    取惯性系 $Oxyz$。设质点系含 $n$ 个质点，第 $i$ 个质点质量为 $m_i$、位矢为 $\boldsymbol r_i$、绝对速度为 $\boldsymbol v_i$，所受外力为 $\boldsymbol F_i^{(e)}$；质点 $j$ 对 $i$ 的内力记为 $\boldsymbol F_{ij}$，满足 $\boldsymbol F_{ij}=-\boldsymbol F_{ji}$ 且沿两点连线。定义**总质量** $M=\sum_i m_i$、**动量** $\boldsymbol p=\sum_i m_i\boldsymbol v_i$（单位 $\mathrm{kg\cdot m/s}$）与**质心** $\boldsymbol r_C=\sum_i m_i\boldsymbol r_i/M$（质心速度 $\boldsymbol v_C=\mathrm d\boldsymbol r_C/\mathrm dt$）；外力系的主矢记为 $\boldsymbol R^{(e)}=\sum_i\boldsymbol F_i^{(e)}$。

!!! abstract "定理 1.1（质点系动量定理与质心运动定理）"
    在惯性系中，质点系动量对时间的变化率等于外力系主矢，且动量等于总质量乘质心速度（$\boldsymbol a_C=\mathrm d\boldsymbol v_C/\mathrm dt$）：

    $$\frac{\mathrm d\boldsymbol p}{\mathrm dt}=\boldsymbol R^{(e)},\qquad \boldsymbol p=M\boldsymbol v_C,\qquad M\boldsymbol a_C=\boldsymbol R^{(e)}.$$

    积分形式为 $\boldsymbol p_2-\boldsymbol p_1=\int_{t_1}^{t_2}\boldsymbol R^{(e)}\,\mathrm dt$。若 $\boldsymbol R^{(e)}=\boldsymbol 0$，总动量守恒；若它在某方向的投影为零，则该方向动量分量守恒。

??? note "证明"
    **要证**：在惯性系中 $\mathrm d\boldsymbol p/\mathrm dt=\boldsymbol R^{(e)}$，且 $\boldsymbol p=M\boldsymbol v_C$、$M\boldsymbol a_C=\boldsymbol R^{(e)}$。

    **已知**：（i）第 $i$ 个质点的牛顿方程 $m_i\mathrm d\boldsymbol v_i/\mathrm dt=\boldsymbol F_i^{(e)}+\sum_{j\ne i}\boldsymbol F_{ij}$；（ii）内力成对且沿连线（定义 1.1）；（iii）求导与有限求和可交换。

    **第一步（求和）**：由（iii），$\mathrm d\boldsymbol p/\mathrm dt=\sum_i m_i\mathrm d\boldsymbol v_i/\mathrm dt=\sum_i\boldsymbol F_i^{(e)}+\sum_i\sum_{j\ne i}\boldsymbol F_{ij}=\boldsymbol R^{(e)}$；内力项由（ii）成对抵消为零。

    **第二步（质心速度）**：由定义 1.1，

    $$\boldsymbol p=\sum_i m_i\boldsymbol v_i=M\frac{\mathrm d}{\mathrm dt}\left(\frac{\sum_i m_i\boldsymbol r_i}{M}\right)=M\boldsymbol v_C,$$

    再对时间求导得 $M\boldsymbol a_C=\boldsymbol R^{(e)}$。

    **结论**：上述两式成立，对时间积分即得积分形式；当 $\boldsymbol R^{(e)}=\boldsymbol 0$ 时 $\boldsymbol p$ 不变。$\square$

动量定理在惯性系中成立；在非惯性系中须把惯性力并入外力系。量纲核对：$[\boldsymbol R^{(e)}]=\mathrm N=\mathrm{kg\cdot m/s^2}=[\mathrm d\boldsymbol p/\mathrm dt]$。该定理只给出质心平动，不含绕质心的转动。

## 2. 动量矩定理

动量只记录平动：一个绕质心匀速转动的圆盘总动量为零，动量定理看不到它的转动。要描述转动，需把各质点的动量对某点取矩，并用外力系对该点的主矩驱动这一动量矩；取矩点能否随意选，是本节的关键。

!!! abstract "定义 2.1（动量矩、力对点之矩与对点主矩）"
    取惯性系 $Oxyz$。对任意点 $A$（位矢 $\boldsymbol r_A$），质点系的**动量矩**为

    $$\boldsymbol H_A=\sum_i(\boldsymbol r_i-\boldsymbol r_A)\times m_i\boldsymbol v_i.$$

    当 $A$ 为固定点 $O$（通常取坐标原点，此时 $\boldsymbol r_O=\boldsymbol 0$）时，对过 $O$ 的固定轴 $z$ 的投影记为 $H_z$（单位 $\mathrm{kg\cdot m^2/s}$）。力 $\boldsymbol F$ 作用点的位矢为 $\boldsymbol r$，它关于点 $A$ 的**矩**与外力系关于 $A$ 的**主矩**分别为

    $$\boldsymbol m_A(\boldsymbol F)=(\boldsymbol r-\boldsymbol r_A)\times\boldsymbol F,\qquad \boldsymbol L_A=\sum_i(\boldsymbol r_i-\boldsymbol r_A)\times\boldsymbol F_i^{(e)},$$

    对固定轴 $z$ 的外力矩记为 $M_z$。动量矩与力矩都依赖取矩点，使用时必须指明。

!!! abstract "定理 2.1（质点系动量矩定理）"
    在惯性系中，对固定点 $O$ 有 $\mathrm d\boldsymbol H_O/\mathrm dt=\boldsymbol L_O$。令相对质心的位矢与速度 $\boldsymbol r'_i=\boldsymbol r_i-\boldsymbol r_C$、$\boldsymbol v'_i=\boldsymbol v_i-\boldsymbol v_C$，并定义 $\boldsymbol H'_C=\sum_i\boldsymbol r'_i\times m_i\boldsymbol v'_i$、$\boldsymbol L_C=\sum_i\boldsymbol r'_i\times\boldsymbol F_i^{(e)}$，则

    $$\boldsymbol H_O=\boldsymbol r_C\times M\boldsymbol v_C+\boldsymbol H'_C,\qquad \frac{\mathrm d\boldsymbol H'_C}{\mathrm dt}=\boldsymbol L_C.$$

    内力对任一点的矩之和为零；若 $\boldsymbol L_O=\boldsymbol 0$（或对某固定轴 $M_z=0$），则相应动量矩守恒。

??? note "证明"
    **要证**：对固定点 $O$ 有 $\mathrm d\boldsymbol H_O/\mathrm dt=\boldsymbol L_O$，对质心 $C$ 有 $\mathrm d\boldsymbol H'_C/\mathrm dt=\boldsymbol L_C$，且 $\boldsymbol H_O=\boldsymbol r_C\times M\boldsymbol v_C+\boldsymbol H'_C$。

    **已知**：（i）定义 2.1 的动量矩，以及取 $O$ 为原点时质点对固定点的动量矩定理 $\mathrm d(\boldsymbol r_i\times m_i\boldsymbol v_i)/\mathrm dt=\boldsymbol r_i\times\left(\boldsymbol F_i^{(e)}+\sum_{j\ne i}\boldsymbol F_{ij}\right)$；（ii）内力成对且沿连线（定义 1.1），故 $\sum_{i}\sum_{j\ne i}\boldsymbol r_i\times\boldsymbol F_{ij}=\boldsymbol 0$；（iii）质心定义给出 $\sum_i m_i\boldsymbol r'_i=\boldsymbol 0$、$\sum_i m_i\boldsymbol v'_i=\boldsymbol 0$；（iv）定理 1.1 的 $\mathrm d(M\boldsymbol v_C)/\mathrm dt=\boldsymbol R^{(e)}$ 与 $\sum_i m_i\boldsymbol v_i=M\boldsymbol v_C$；（v）$\boldsymbol L_O=\boldsymbol r_C\times\boldsymbol R^{(e)}+\boldsymbol L_C$。

    **第一步（固定点形式）**：把（i）对 $i$ 求和，左边为 $\mathrm d\boldsymbol H_O/\mathrm dt$，右边外力项为 $\boldsymbol L_O$，内力项由（ii）为零。

    **第二步（动量矩分解）**：将 $\boldsymbol r_i=\boldsymbol r_C+\boldsymbol r'_i$、$\boldsymbol v_i=\boldsymbol v_C+\boldsymbol v'_i$ 代入定义 2.1，利用（iii）与（iv），交叉项为零，得 $\boldsymbol H_O=\boldsymbol r_C\times M\boldsymbol v_C+\boldsymbol H'_C$。

    **第三步（质心形式）**：对分解式求时间导数，利用（iv）与（v），消去 $\boldsymbol r_C\times\boldsymbol R^{(e)}$，得 $\mathrm d\boldsymbol H'_C/\mathrm dt=\boldsymbol L_C$。

    **结论**：对定点与对质心的动量矩定理都成立；$\boldsymbol L_O=\boldsymbol 0$ 时 $\boldsymbol H_O$ 守恒。$\square$

!!! abstract "定义 2.2（定轴转动惯量）"
    刚体绕固定轴 $z$ 转动，质点到轴的垂直距离为 $\rho_i$。称

    $$I_z=\sum_i m_i\rho_i^2$$

    为刚体对 $z$ 轴的**转动惯量**，单位为 $\mathrm{kg\cdot m^2}$。

!!! abstract "定理 2.2（刚体定轴转动方程）"
    刚体绕固定轴 $z$ 转动，角速度为 $\omega$、角加速度为 $\varepsilon=\dot\omega$，取 $z$ 轴正向与 $\boldsymbol\omega$ 同向（右手定则）。则对 $z$ 轴的动量矩 $H_z=I_z\omega$，且

    $$I_z\varepsilon=M_z,$$

    其中 $M_z$ 为外力对 $z$ 轴的矩；理想轴承的约束力矩为零。

??? note "证明"
    **要证**：$H_z=I_z\omega$ 且 $I_z\varepsilon=M_z$。

    **已知**：（i）定义 2.1 的 $H_z$ 与定义 2.2 的 $I_z$；（ii）刚体定轴转动时各质点作圆周运动，$v_i=\omega\rho_i$，速度垂直于半径；（iii）定理 2.1 对固定轴 $z$ 的投影 $\mathrm dH_z/\mathrm dt=M_z$。

    **第一步（$H_z$）**：质点 $i$ 的动量对 $z$ 轴的矩为 $m_i\rho_i v_i=m_i\rho_i^2\omega$，求和得 $H_z=\sum_i m_i\rho_i^2\omega=I_z\omega$。

    **第二步（转动方程）**：由（iii），且刚体的 $I_z$ 与时间无关，$M_z=\mathrm dH_z/\mathrm dt=I_z\dot\omega=I_z\varepsilon$。

    **结论**：$H_z=I_z\omega$、$I_z\varepsilon=M_z$；$M_z$ 是外力对轴之矩。$\square$

动量矩依赖取矩点：对一般动点 $A$（速度 $\boldsymbol v_A$）有 $\mathrm d\boldsymbol H_A/\mathrm dt=\boldsymbol L_A-\boldsymbol v_A\times\boldsymbol p$，只有 $A$ 为定点或质心时附加项消失。量纲核对：$[\boldsymbol H_O]=\mathrm{kg\cdot m^2/s}$，$[\mathrm d\boldsymbol H_O/\mathrm dt]=\mathrm{kg\cdot m^2/s^2}=\mathrm{N\cdot m}$。对固定轴投影时 $M_z$ 只计入对轴有矩的外力。

## 3. 功与势能

动量与动量矩中内力成对抵消，动能定理却不然：弹簧伸长时一对内力总功一般不为零。因此需要单独计算力系的功，并把功只依赖端点的力归为保守力，用势能记录它的全部功。

!!! abstract "定义 3.1（力系的元功与功率）"
    取惯性系 $Oxyz$。对作用在质点系上的力系，第 $i$ 个力 $\boldsymbol F_i$ 作用点的位矢为 $\boldsymbol r_i$，其元功与总元功为

    $$\delta W_i=\boldsymbol F_i\cdot\mathrm d\boldsymbol r_i,\qquad \delta W=\sum_i\delta W_i,$$

    功率为 $P=\sum_i\boldsymbol F_i\cdot\boldsymbol v_i$。元功与功率的单位分别为 $\mathrm J$ 与 $\mathrm W$；$\delta$ 表示微小过程量，不是某个状态函数的微分。

!!! abstract "定义 3.2（保守力与势能）"
    若某力的元功在任意路径上都能写成 $\delta W=-\mathrm dV$，其中 $V$ 是只依赖位形的单值连续函数，则称该力为**保守力**，$V$ 为**势能**，可差一个任意常数。地面附近重力 $V=mgz$（$z$ 向上为正），弹簧 $V=\frac12kx^2$（$x$ 为形变量，$k$ 为劲度系数）。

!!! abstract "定理 3.1（内力对质点系的功）"
    设质点 $i,j$ 间的一对内力满足 $\boldsymbol F_{ij}=-\boldsymbol F_{ji}$ 且沿两点连线，则它们的元功之和为 $\delta W_{ij}=\boldsymbol F_{ij}\cdot(\mathrm d\boldsymbol r_i-\mathrm d\boldsymbol r_j)$，只由两质点间距离的变化决定。因此刚体内任意两点距离不变，刚体所有内力总元功为零；弹簧等可变形的连接，内力总功一般不为零。

??? note "推导"
    **要证**：一对内力的元功之和只由相对距离变化决定，刚体内力总功为零。

    **已知**：（i）$\boldsymbol F_{ji}=-\boldsymbol F_{ij}$；（ii）内力沿两点连线，记 $\boldsymbol e_{ij}=(\boldsymbol r_i-\boldsymbol r_j)/r_{ij}$、$r_{ij}=|\boldsymbol r_i-\boldsymbol r_j|$，则 $\boldsymbol F_{ij}=F\boldsymbol e_{ij}$；（iii）刚体任意两点距离 $r_{ij}$ 不变。

    **第一步（合并）**：$\delta W_{ij}=\boldsymbol F_{ij}\cdot\mathrm d\boldsymbol r_i+\boldsymbol F_{ji}\cdot\mathrm d\boldsymbol r_j=\boldsymbol F_{ij}\cdot\mathrm d(\boldsymbol r_i-\boldsymbol r_j)$。

    **第二步（只留距离）**：由（ii），$\mathrm d(\boldsymbol r_i-\boldsymbol r_j)=\boldsymbol e_{ij}\,\mathrm d r_{ij}+r_{ij}\,\mathrm d\boldsymbol e_{ij}$，而 $\boldsymbol e_{ij}\cdot\mathrm d\boldsymbol e_{ij}=0$，故

    $$\delta W_{ij}=F\,\mathrm d r_{ij}.$$

    **结论**：内力功只源于 $r_{ij}$ 的变化；由（iii），刚体内力总功为零，而弹簧等变形连接的内力总功一般不为零。$\square$

量纲核对：$[\delta W]=\mathrm N\cdot\mathrm m=\mathrm J$，$[P]=\mathrm J/\mathrm s=\mathrm W$。势能的零点可任意选取，只有势能差进入方程；同一问题中所有势能必须取同一零点。常见错误是把理想约束或刚体内力不做功的结论无条件用于变形体。

## 4. 动能定理

动能定理把力的功直接换成速率的平方变化，是一条标量方程；在理想约束下约束力不做功，因此它能在不知道约束反力时求速率或位移。代价是丢失方向信息，也不能直接给出约束反力。

!!! abstract "定义 4.1（动能）"
    取惯性系 $Oxyz$。质点系的**动能**为

    $$T=\sum_i\frac12m_i v_i^2,$$

    单位 $\mathrm J$。

!!! abstract "定义 4.2（理想约束）"
    若所有约束力在任意允许位移上的元功之和为零，则称该约束为**理想约束**，此时约束力的总功为零。光滑接触面、光滑铰链与纯滚动时的静摩擦，其约束力在允许位移上不做功。

!!! abstract "定理 4.1（质点系动能定理）"
    在惯性系中，质点系动能的微分等于所有力的总元功：

    $$\mathrm dT=\sum_i\boldsymbol F_i\cdot\mathrm d\boldsymbol r_i=\delta W^{(e)}+\delta W^{(i)},$$

    积分形式为 $T_2-T_1=W_{12}$，$W_{12}$ 为 $t_1$ 到 $t_2$ 之间所有力的总功。若约束为理想约束，则 $\mathrm dT=\delta W^{(A)}$，只需计入主动力（除约束力外的力）的功。功包含内力功：刚体内力总功为零，但变形系统的内力功一般不为零。

??? note "推导"
    **要证**：$\mathrm dT=\sum_i\boldsymbol F_i\cdot\mathrm d\boldsymbol r_i$，积分形式 $T_2-T_1=W_{12}$；理想约束下只需计主动力功。

    **已知**：（i）对每个质点，$\boldsymbol F_i=\boldsymbol F_i^{(e)}+\sum_{j\ne i}\boldsymbol F_{ij}$ 为所受合力，由牛顿第二定律 $m_i\mathrm d\boldsymbol v_i/\mathrm dt=\boldsymbol F_i$ 与 $\boldsymbol v_i\,\mathrm dt=\mathrm d\boldsymbol r_i$ 得 $\mathrm d(\frac12 m_i v_i^2)=\boldsymbol F_i\cdot\mathrm d\boldsymbol r_i$；（ii）微分与求和可交换。

    **第一步（逐点写）**：由（i），$\mathrm dT_i=\boldsymbol F_i\cdot\mathrm d\boldsymbol r_i$。

    **第二步（求和）**：由（ii），$\mathrm dT=\sum_i\mathrm dT_i=\sum_i\left(\boldsymbol F_i^{(e)}+\sum_{j\ne i}\boldsymbol F_{ij}\right)\cdot\mathrm d\boldsymbol r_i=\delta W^{(e)}+\delta W^{(i)}$。

    **结论**：积分即得 $T_2-T_1=W_{12}$；由定义 4.2，理想约束的约束力总功为零，故只留主动力功。$\square$

动能定理是牛顿方程沿位移的累积，不给出新的方向信息；在理想约束下它能消去未知约束力，求约束反力仍需动量或动量矩方程。纯滚动时接触点瞬时静止，静摩擦力不做功；滑动摩擦中接触点有相对滑动，摩擦做负功，两者不能混同。量纲核对：$[T]=\mathrm{kg\cdot(m/s)^2}=\mathrm J$，与功同量纲。

## 5. 柯尼希定理

刚体的动能既含整体平动也含绕质心的转动；对任意质点系，取质心平动系后交叉项消失，总动能分成质心平动与相对质心两部分。由此刚体动能计算统一为平动项与转动项。

!!! abstract "定义 5.1（质心平动系与相对质心动能）"
    取惯性系 $Oxyz$ 与质心 $C$。**质心平动系** $Cx'y'z'$ 的原点在 $C$、坐标轴相对惯性系无转动，随质心平动；当 $\boldsymbol a_C\ne\boldsymbol 0$ 时它是非惯性系。质点相对质心的位矢与速度记为 $\boldsymbol r'_i=\boldsymbol r_i-\boldsymbol r_C$、$\boldsymbol v'_i=\boldsymbol v_i-\boldsymbol v_C$，相对质心动能 $T'_C=\sum_i\frac12m_i |\boldsymbol v'_i|^2$。

!!! abstract "定理 5.1（柯尼希定理）"
    在惯性系中，质点系的总动能等于质心平动动能与相对质心动能之和：

    $$T=\frac12Mv_C^2+T'_C.$$

    特别地，若系统是平面运动的刚体，$T'_C=\frac12I_C\omega^2$，故 $T=\frac12Mv_C^2+\frac12I_C\omega^2$，其中 $I_C$ 为刚体对过质心且垂直于运动平面的轴的转动惯量。

??? note "推导"
    **要证**：$T=\frac12Mv_C^2+T'_C$，且平面运动刚体的相对质心动能为 $\frac12I_C\omega^2$。

    **已知**：（i）$\boldsymbol v_i=\boldsymbol v_C+\boldsymbol v'_i$；（ii）由质心定义，$\sum_i m_i\boldsymbol r'_i=\boldsymbol 0$，且 $\sum_i m_i\boldsymbol v'_i=\mathrm d(\sum_i m_i\boldsymbol r'_i)/\mathrm dt=\boldsymbol 0$；（iii）$M=\sum_i m_i$；（iv）平面运动刚体可分解为随质心的平动与绕质心的转动，刚体上点到质心的距离为 $\rho_i$ 时 $v'_i=\omega\rho_i$。

    **第一步（展开平方）**：由（i），

    $$T=\sum_i\frac12m_i(v_C^2+(v'_i)^2+2\boldsymbol v_C\cdot\boldsymbol v'_i)=\frac12Mv_C^2+\frac12\sum_i m_i(v'_i)^2+\boldsymbol v_C\cdot\sum_i m_i\boldsymbol v'_i.$$

    **第二步（交叉项为零）**：由（ii），最后一项为零，得柯尼希分解。对平面运动刚体，由（iv），$T'_C=\frac12\sum_i m_i\rho_i^2\omega^2=\frac12I_C\omega^2$。

    **结论**：$T=\frac12Mv_C^2+T'_C$；平面运动刚体的相对质心动能为 $\frac12I_C\omega^2$。$\square$

取质心平动系时交叉项为零；取一般参考点时交叉项一般不为零。刚体定轴转动与定点转动的动能公式见[刚体运动学与定点转动](rigid-body.md)。量纲核对：$[T]=\mathrm{kg\cdot m^2/s^2}=\mathrm J$。

## 6. 三条定理的分工与机械能守恒

三条基本定理的右边分别是外力主矢、外力主矩与力的功，描述同一牛顿系统的不同侧面；解题前先判断待求量是速率、约束反力还是角速度、角加速度，再选最省未知量的定理。对只有保守力的理想系统，动能定理进一步积分为机械能守恒。

!!! abstract "定义 6.1（机械能）"
    取惯性系 $Oxyz$。质点系的**机械能**为

    $$E=T+V,$$

    其中 $V$ 为所有保守力的势能之和（同一问题取同一零点）。

!!! abstract "定义 6.2（保守系统）"
    若所有主动力都是保守力、所有约束都是理想约束，则称该系统为**保守系统**。

!!! abstract "定理 6.1（机械能守恒定律）"
    在惯性系中，若系统为保守系统，则机械能在运动过程中保持不变：

    $$E_2=T_2+V_2=T_1+V_1=E_1.$$

    更一般地，若存在非保守主动力，其总功为 $W_{\mathrm{nc}}$，则 $T_2+V_2=T_1+V_1+W_{\mathrm{nc}}$。机械能守恒要求所有非保守力不做功；纯滚动时静摩擦不做功，滑动摩擦做负功，二者不能混同。

??? note "推导"
    **要证**：$T_2+V_2=T_1+V_1+W_{\mathrm{nc}}$；当 $W_{\mathrm{nc}}=0$ 时 $T+V$ 守恒。

    **已知**：（i）定理 4.1 的积分形式 $T_2-T_1=W_{12}$；（ii）保守力的元功 $\delta W=-\mathrm dV$（定义 3.2）；（iii）理想约束力总功为零（定义 4.2 与定理 4.1）。

    **第一步（分类总功）**：$W_{12}=W_{\mathrm c}+W_{\mathrm{nc}}=-\int_{t_1}^{t_2}\mathrm dV+W_{\mathrm{nc}}=V_1-V_2+W_{\mathrm{nc}}$。

    **第二步（代入动能定理）**：$T_2-T_1=V_1-V_2+W_{\mathrm{nc}}$，移项得 $T_2+V_2=T_1+V_1+W_{\mathrm{nc}}$；取 $W_{\mathrm{nc}}=0$ 即得 $E_2=E_1$。

    **结论**：保守系统的机械能守恒；有非保守力时机械能的变化由 $W_{\mathrm{nc}}$ 决定。$\square$

| 定理 | 方程类型与数目 | 内力是否影响 | 典型用途 |
| :--- | :--- | :--- | :--- |
| 动量定理 | 矢量，至多 $3$ 个标量方程 | 主矢为零，不影响 | 质心运动、爆炸、碰撞前后 |
| 动量矩定理 | 矢量，至多 $3$ 个标量方程 | 主矩为零，不影响 | 刚体转动、动量矩守恒 |
| 动能定理 | 标量，$1$ 个方程 | 可做功，通常影响 | 速率与位移、纯滚动、保守系统 |

动量与动量矩的矢量式合计最多给出 $6$ 个独立标量方程；动能定理的微分形式是牛顿方程沿速度点乘求和的结果，不额外增加独立方程，但可在理想约束下消去约束力。求解时优先判断守恒条件：某方向外力主矢为零则动量分量守恒，某固定轴外力矩为零则对该轴动量矩守恒，非保守力不做功则机械能守恒；求速率或位移优先用动能定理，求约束反力或角速度、角加速度则需动量矩定理与运动学补充关系。常见错误有：把相对速度当绝对速度；以为内力一定不做功；把 $\boldsymbol H_O$ 只写成 $\boldsymbol r_C\times\boldsymbol p$ 而漏掉 $\boldsymbol H'_C$；纯滚动漏写 $v_C=R\omega$；对一般动点直接用对定点的动量矩定理。

## 例题

!!! example "例 1.1（光滑楔块上的物块下滑）"
    质量为 $M$ 的光滑楔块置于光滑水平面上，斜面与水平面夹角为 $\alpha$，斜面朝右下方。质量为 $m$ 的物块从斜面上由静止下滑，物块高度下降 $h$ 时，求楔块速度大小 $V$ 与物块相对楔块的速度大小 $u$。

??? note "解答"
    取地面为惯性系，规定水平向右为正。设楔块速度大小为 $V$、方向向左；物块相对楔块沿斜面向下的速度大小为 $u$，故物块绝对速度的水平分量为 $u\cos\alpha-V$、竖直分量大小为 $u\sin\alpha$（向下）。

    系统水平方向不受外力，且初始静止，所以水平总动量为零：

    $$M(-V)+m(u\cos\alpha-V)=0\quad\Longrightarrow\quad V=\frac{m\cos\alpha}{M+m}u.$$

    地面对楔块的支持力竖直而楔块只水平移动，不做功；物块与楔块间的法向力是一对内力，相对位移沿斜面而力沿法向，其总功为零。由动能定理（定理 4.1），只有重力做功 $mgh$：

    $$mgh=\frac12MV^2+\frac12m\left[(u\cos\alpha-V)^2+(u\sin\alpha)^2\right].$$

    代入 $V$ 并整理：

    $$mgh=\frac12mu^2\frac{M+m\sin^2\alpha}{M+m},\qquad u=\sqrt{\frac{2gh(M+m)}{M+m\sin^2\alpha}},\qquad V=\frac{m\cos\alpha}{M+m}u.$$

    检验：$M\to\infty$ 时 $u\to\sqrt{2gh}$、$V\to0$，与固定斜面上下滑的机械能守恒一致；$m\gg M$ 时 $u\to\sqrt{2gh}/\sin\alpha$，物块绝对速度的水平分量 $u\cos\alpha-V\to0$，楔块被挤向左侧。量纲上 $[gh]=\mathrm{m^2/s^2}=[u^2]$，$M,m$ 消于比值。

!!! example "例 4.1（均质圆柱沿斜面纯滚动）"
    质量为 $m$、半径为 $R$ 的均质实心圆柱，在倾角为 $\alpha$、斜面朝右下方的粗糙斜面上由静止向下纯滚动。求质心加速度 $a$ 与斜面对圆柱的静摩擦力 $F$。

??? note "解答"
    取地面为惯性系，规定沿斜面向下及绕质心顺时针为正，则纯滚动给出 $v=R\omega$、$a=R\varepsilon$。圆柱对过质心且垂直于运动平面的轴的转动惯量为 $I_C=\frac12mR^2$；接触点瞬时静止，静摩擦力不做功，故只有重力做功。

    由动能定理（定理 4.1），下滑距离 $s$ 时

    $$mgs\sin\alpha=\frac12mv^2+\frac12I_C\omega^2=\frac34mv^2.$$

    对时间求导并利用 $v=\dot s$、$a=\dot v$，得 $a=\frac23g\sin\alpha$。

    再对质心应用相对质心的动量矩定理（定理 2.1）：静摩擦力对质心的矩为 $FR$，于是

    $$FR=I_C\varepsilon=\frac12mR^2\cdot\frac aR\quad\Longrightarrow\quad F=\frac12ma=\frac13mg\sin\alpha,$$

    方向沿斜面向上。

    检验：量纲 $[F]=\mathrm{kg\cdot m/s^2}=\mathrm N$；$\alpha\to0$ 时 $a,F\to0$；用沿斜面方向的质心方程 $mg\sin\alpha-F=ma$ 可复核同一结果，且滑动无摩擦时 $a=g\sin\alpha$，大于纯滚动的 $\frac23g\sin\alpha$。

## 习题

1. 质量分别为 $m_1,m_2$ 的两小球置于光滑水平面上，中间连有劲度系数为 $k$ 的轻弹簧，弹簧压缩 $x_0$ 后由静止释放。求弹簧恢复原长时两球的速度大小。
2. 长度 $l$、质量 $m$ 的均质细杆一端用光滑铰链悬挂，从水平位置由静止释放。求杆转到竖直位置时铰链的约束反力。

??? note "习题答案"
    **1.** 水平方向动量守恒且初动量为零：$m_1v_1=m_2v_2$（$v_1,v_2$ 为速度大小，方向相反）。机械能守恒：$\frac12kx_0^2=\frac12m_1v_1^2+\frac12m_2v_2^2$。消去 $v_2$ 得

    $$v_1=x_0\sqrt{\frac{km_2}{m_1(m_1+m_2)}},\qquad v_2=x_0\sqrt{\frac{km_1}{m_2(m_1+m_2)}}.$$

    **2.** 绕悬挂点的转动惯量 $I_O=\frac13ml^2$。从水平到竖直质心下降 $l/2$，机械能守恒给出 $mg\frac l2=\frac12I_O\omega^2$，故 $\omega=\sqrt{3g/l}$。此时重力对铰链的矩为零，角加速度为零，质心只有向心加速度 $a_C=\omega^2l/2=3g/2$，方向向上；设铰链对杆的约束反力竖直向上、大小为 $N$，由质心运动定理 $N-mg=ma_C$，得 $N=\frac52mg$。

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：转动惯量张量、平行轴定理与刚体定点转动，本页的定轴与平面运动公式在那里展开。
- [空间解析几何与向量代数](../../math/calculus/space-analytic-geometry.md)：叉积、力矩与空间坐标系，本页矢量运算的工具页。
- [物理](../index.md)：模块总入口与阅读顺序。

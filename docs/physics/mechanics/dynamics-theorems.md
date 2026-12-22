# 动力学基本定理：动量、动量矩与动能

质点系往往包含大量质点，逐点列牛顿方程既繁琐，又会被未知约束力淹没。把系统作为一个整体，用动量、对某点的动量矩和动能记录外力系的主矢、主矩与功，就能用少数几条定理把握质心平动、绕质心转动以及机械能的转换。本页依次建立这三类定理，并说明它们各自能看见什么、看不见什么。

!!! tip "前置与后续"
    - 前置：[物理](../index.md) 中力的冲量与功、[刚体运动学与定点转动](rigid-body.md) 中的转动惯量和平面运动、[点的运动学与刚体运动学](kinematics.md) 中的速度合成与基点法。
    - 后续：[达朗贝尔原理与动静法](d-alembert.md) 把运动方程改写为平衡方程；[碰撞理论](collision.md) 把本页的积分定理用于极短过程的冲量；[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 从广义坐标重写能量与守恒量。

## 1. 动量定理与质心运动

给质点系编号后，任意两个质点之间的作用力互为反作用并沿两点连线，这一性质使内力在整体方程中成对消去。外力则通过主矢与主矩这两个总体特征量起作用；本节先看主矢如何驱动质心平动。

!!! abstract "定义 1.1（内力和外力）"
    取 $n$ 个质点组成的系统，第 $i$ 个质点质量 $m_i$、位矢 $\boldsymbol{r}_i$。系内质点 $j$ 对 $i$ 的作用力记为 $\boldsymbol{F}_{ij}^{(i)}$（$j=i$ 时为零），系外物体对 $i$ 的作用力记为 $\boldsymbol{F}_i^{(e)}$；前者称**内力**，后者称**外力**。由作用反作用定律 $\boldsymbol{F}_{ij}^{(i)}=-\boldsymbol{F}_{ji}^{(j)}$，且两力沿 $\boldsymbol{r}_i-\boldsymbol{r}_j$ 的连线。于是内力的主矢与对任一点 $P$ 的主矩都为零：

    $$\sum_{i=1}^n\sum_{j=1}^n\boldsymbol{F}_{ij}^{(i)}=0,\qquad \sum_{i=1}^n\sum_{j=1}^n(\boldsymbol{r}_i-\boldsymbol{r}_P)\times\boldsymbol{F}_{ij}^{(i)}=0.$$

    成对求和时，两力的贡献为 $(\boldsymbol{r}_i-\boldsymbol{r}_j)\times\boldsymbol{F}_{ij}^{(i)}=0$，关键只在于作用力沿两质点的连线。

!!! abstract "定理 1.1（质点系动量定理）"
    定义质点系的动量 $\boldsymbol{p}=\sum_i m_i\boldsymbol{v}_i$，其中 $\boldsymbol{v}_i$ 为相对惯性系的绝对速度；记外力系主矢 $\boldsymbol{R}^{(e)}=\sum_i\boldsymbol{F}_i^{(e)}$。则 $\mathrm{d}\boldsymbol{p}/\mathrm{d}t=\boldsymbol{R}^{(e)}$，积分形式为 $\boldsymbol{p}_2-\boldsymbol{p}_1=\int_{t_1}^{t_2}\boldsymbol{R}^{(e)}\,\mathrm{d}t$。若 $\boldsymbol{R}^{(e)}$ 在某方向的投影为零，则动量在该方向的分量守恒；动量守恒只约束整体，不要求每个质点的动量不变。

??? note "证明"
    **要证**：$\mathrm{d}\boldsymbol{p}/\mathrm{d}t=\boldsymbol{R}^{(e)}$。

    **已知**：（i）每个质点的动量定理 $\mathrm{d}(m_i\boldsymbol{v}_i)/\mathrm{d}t=\boldsymbol{F}_i^{(e)}+\sum_j\boldsymbol{F}_{ij}^{(i)}$；（ii）内力主矢为零（定义 1.1）；（iii）求导与有限求和可交换。

    **第一步（求和）**：把各质点的方程相加，由（iii）左边为 $\sum_i\mathrm{d}(m_i\boldsymbol{v}_i)/\mathrm{d}t=\mathrm{d}\boldsymbol{p}/\mathrm{d}t$。

    **第二步（消去内力）**：右边内力部分为 $\sum_i\sum_j\boldsymbol{F}_{ij}^{(i)}=0$，由（ii）；于是右边只剩 $\sum_i\boldsymbol{F}_i^{(e)}=\boldsymbol{R}^{(e)}$。

    **结论**：$\mathrm{d}\boldsymbol{p}/\mathrm{d}t=\boldsymbol{R}^{(e)}$；对时间积分即得积分形式。$\square$

!!! abstract "定理 1.2（质心运动定理与动量守恒）"
    质心位矢 $\boldsymbol{r}_C=\sum_i m_i\boldsymbol{r}_i/M$，总质量 $M=\sum_i m_i$。由定义求导得 $\boldsymbol{p}=M\boldsymbol{v}_C$，故 $M\boldsymbol{a}_C=\boldsymbol{R}^{(e)}$，即质心运动定理：质心如同一个质量为 $M$ 的质点，受外力系主矢作用。若 $\boldsymbol{R}^{(e)}=\boldsymbol{0}$，则质心速度不变；若仅某方向投影为零，则该方向质心速度分量不变。

## 2. 动量矩定理与定轴转动

动量只记录平动：一个绕质心匀速转动的圆盘，总动量为零，动量定理看不到它的转动。要描述转动，需要把各质点的动量对某点取矩，并用外力系对该点的主矩来驱动这个矩。

!!! abstract "定义 2.1（质点系的动量矩）"
    质点系对固定点 $O$ 的动量矩 $\boldsymbol{H}_O=\sum_i\boldsymbol{r}_i\times m_i\boldsymbol{v}_i$。在过 $O$ 的固定轴 $z$ 上的投影 $H_z$ 称对 $z$ 轴的动量矩；在直角坐标中 $H_z=\sum_i m_i(x_i\dot{y}_i-y_i\dot{x}_i)$。动量矩依赖取矩点或转轴，使用时必须指明。

!!! abstract "定理 2.1（质点系动量矩定理）"
    对固定点 $O$，$\mathrm{d}\boldsymbol{H}_O/\mathrm{d}t=\boldsymbol{L}_O^{(e)}$，其中 $\boldsymbol{L}_O^{(e)}=\sum_i\boldsymbol{r}_i\times\boldsymbol{F}_i^{(e)}$ 为外力系对 $O$ 的主矩；对固定轴取投影得到轴上的标量方程。若 $\boldsymbol{L}_O^{(e)}=\boldsymbol{0}$ 或外力系对某固定轴的矩为零，则相应的动量矩守恒。内力不能改变系统的总动量矩。

??? note "证明"
    **要证**：$\mathrm{d}\boldsymbol{H}_O/\mathrm{d}t=\boldsymbol{L}_O^{(e)}$。

    **已知**：（i）质点对固定点的动量矩定理 $\mathrm{d}(\boldsymbol{r}_i\times m_i\boldsymbol{v}_i)/\mathrm{d}t=\boldsymbol{r}_i\times\boldsymbol{F}_i$；（ii）$\boldsymbol{F}_i=\boldsymbol{F}_i^{(e)}+\sum_j\boldsymbol{F}_{ij}^{(i)}$；（iii）内力对任一点的主矩为零（定义 1.1）；（iv）求导与有限求和可交换。

    **第一步（求和）**：由（iv），左边 $\sum_i\mathrm{d}(\boldsymbol{r}_i\times m_i\boldsymbol{v}_i)/\mathrm{d}t=\mathrm{d}\boldsymbol{H}_O/\mathrm{d}t$。

    **第二步（分出外力矩与内力矩）**：由（ii）右边分为 $\sum_i\boldsymbol{r}_i\times\boldsymbol{F}_i^{(e)}+\sum_i\sum_j\boldsymbol{r}_i\times\boldsymbol{F}_{ij}^{(i)}$；第二项由（iii）为零。

    **结论**：$\mathrm{d}\boldsymbol{H}_O/\mathrm{d}t=\boldsymbol{L}_O^{(e)}$。$\square$

!!! abstract "定理 2.2（刚体定轴转动方程）"
    刚体绕固定轴 $z$ 转动，角速度 $\omega$、角加速度 $\varepsilon=\dot\omega$，质点到转轴的垂直距离为 $\rho_i$。定义对 $z$ 轴的转动惯量 $I_z=\sum_i m_i\rho_i^2$，则对 $z$ 轴的动量矩 $H_z=I_z\omega$，动力学方程为 $I_z\varepsilon=L_z$。理想轴承的约束力对转轴之矩为零，$L_z$ 通常只计主动力之矩；$I_z$ 只由几何与质量分布决定，平行轴关系见[刚体运动学与定点转动](rigid-body.md)。

## 3. 相对质心的动量矩与平面运动

对固定点 $O$ 的动量矩定理不能随便搬到动点：对一般动点取矩会出现含惯性力的附加项。质心平动系虽非惯性系，但惯性力合力通过质心，对质心的矩为零，因而相对质心的动量矩仍满足与固定点同形式的定理。

!!! abstract "定理 3.1（对固定点与对质心的动量矩分解）"
    设质心平动系中质点相对质心的位矢与速度分别为 $\boldsymbol{r}'_i=\boldsymbol{r}_i-\boldsymbol{r}_C$、$\boldsymbol{v}'_i=\boldsymbol{v}_i-\boldsymbol{v}_C$，相对质心的动量矩 $\boldsymbol{H}'_C=\sum_i\boldsymbol{r}'_i\times m_i\boldsymbol{v}'_i$。则对任一点 $O$

    $$\boldsymbol{H}_O=\boldsymbol{r}_C\times M\boldsymbol{v}_C+\boldsymbol{H}'_C.$$

    即总动量矩由质心运动的动量矩与相对质心的动量矩两部分组成，一般不能简化为 $\boldsymbol{r}_C\times\boldsymbol{p}$。

??? note "证明"
    **要证**：上述分解式。

    **已知**：（i）$\boldsymbol{r}_i=\boldsymbol{r}_C+\boldsymbol{r}'_i$，$\boldsymbol{v}_i=\boldsymbol{v}_C+\boldsymbol{v}'_i$；（ii）$\sum_i m_i\boldsymbol{r}'_i=\boldsymbol{0}$（质心定义）；（iii）$\sum_i m_i\boldsymbol{v}_i=M\boldsymbol{v}_C$（定理 1.2）。

    **第一步（展开）**：$\boldsymbol{H}_O=\sum_i(\boldsymbol{r}_C+\boldsymbol{r}'_i)\times m_i\boldsymbol{v}_i=\boldsymbol{r}_C\times\sum_i m_i\boldsymbol{v}_i+\sum_i\boldsymbol{r}'_i\times m_i(\boldsymbol{v}_C+\boldsymbol{v}'_i)$。

    **第二步（交叉项为零）**：$\sum_i\boldsymbol{r}'_i\times m_i\boldsymbol{v}_C=(\sum_i m_i\boldsymbol{r}'_i)\times\boldsymbol{v}_C=\boldsymbol{0}$，由（ii）；再由（iii）第一项为 $\boldsymbol{r}_C\times M\boldsymbol{v}_C$，余项为 $\boldsymbol{H}'_C$。

    **结论**：得分解式；质心平动的动量矩与相对质心的动量矩各自独立。$\square$

!!! abstract "定理 3.2（相对质心的动量矩定理）"
    在质心平动系中，$\mathrm{d}\boldsymbol{H}'_C/\mathrm{d}t=\boldsymbol{L}_C^{(e)}$，其中 $\boldsymbol{L}_C^{(e)}=\sum_i\boldsymbol{r}'_i\times\boldsymbol{F}_i^{(e)}$ 为外力系对质心的主矩。与定理 2.1 形式相同，但取矩点由固定点换成了质心；对一般动点不成立。

??? note "证明"
    **要证**：$\mathrm{d}\boldsymbol{H}'_C/\mathrm{d}t=\boldsymbol{L}_C^{(e)}$。

    **已知**：（i）定理 2.1 与定理 3.1；（ii）质心运动定理 $\mathrm{d}(M\boldsymbol{v}_C)/\mathrm{d}t=\boldsymbol{R}^{(e)}$（定理 1.2）；（iii）由 $\boldsymbol{r}_i=\boldsymbol{r}_C+\boldsymbol{r}'_i$，外力主矩分解为 $\boldsymbol{L}_O^{(e)}=\boldsymbol{r}_C\times\boldsymbol{R}^{(e)}+\boldsymbol{L}_C^{(e)}$。

    **第一步（对分解式求导）**：$\mathrm{d}\boldsymbol{H}_O/\mathrm{d}t=\boldsymbol{v}_C\times M\boldsymbol{v}_C+\boldsymbol{r}_C\times\mathrm{d}(M\boldsymbol{v}_C)/\mathrm{d}t+\mathrm{d}\boldsymbol{H}'_C/\mathrm{d}t$，首项为零。

    **第二步（比较两个表达式）**：由（i）（ii）左边等于 $\boldsymbol{r}_C\times\boldsymbol{R}^{(e)}+\mathrm{d}\boldsymbol{H}'_C/\mathrm{d}t$，右边由（iii）为 $\boldsymbol{r}_C\times\boldsymbol{R}^{(e)}+\boldsymbol{L}_C^{(e)}$；消去相同项即得。

    **结论**：$\mathrm{d}\boldsymbol{H}'_C/\mathrm{d}t=\boldsymbol{L}_C^{(e)}$；惯性力的等效力通过质心，其矩为零，故形式不受质心加速影响。$\square$

!!! abstract "定理 3.3（刚体平面运动方程）"
    平面运动刚体有 $M\ddot{x}_C=\sum_iF_{ix}^{(e)}$、$M\ddot{y}_C=\sum_iF_{iy}^{(e)}$、$I_C\dot\omega=\sum_iL_{Cz,i}^{(e)}$，其中 $x_C,y_C$ 为质心坐标，$\omega=\dot\varphi$ 为角速度，$I_C$ 为对过质心并垂直于运动平面的轴的转动惯量。若做纯滚动，接触点速度为零，通常补充 $v_C=R\omega$、$a_C=R\varepsilon$（按选定的正方向取符号）。三个方程可解 $x_C,y_C,\varphi$，但含未知静摩擦力等还需运动学补充条件。

## 4. 力系的功与保守力

动量、动量矩定理中内力成对相消，动能定理中却不然：弹簧伸长时一对内力总功一般不为零。因此需要单独计算力系的功，并把功只依赖端点的力归为保守力。

!!! abstract "定义 4.1（力系的元功与功率）"
    对作用在质点系上的力系 $\boldsymbol{F}_i$（受力点 $\boldsymbol{r}_i$），总元功 $\delta W=\sum_i\boldsymbol{F}_i\cdot\mathrm{d}\boldsymbol{r}_i$，总功率 $P=\sum_i\boldsymbol{F}_i\cdot\boldsymbol{v}_i$。对刚体，利用各点速度由基点速度与角速度决定，可化为：

    - 平动：$\delta W=\boldsymbol{R}\cdot\mathrm{d}\boldsymbol{r}_C$；
    - 定轴转动：$\delta W=L_z\,\mathrm{d}\varphi$；
    - 平面运动：$\delta W=\boldsymbol{R}\cdot\mathrm{d}\boldsymbol{r}_C+L_{Cz}\,\mathrm{d}\varphi$，功率为 $\boldsymbol{R}\cdot\boldsymbol{v}_C+L_{Cz}\omega$。

!!! abstract "定理 4.1（内力对质点系的功）"
    任取质点 $i,j$ 间的一对内力 $\boldsymbol{F}_{ij}^{(i)}=-\boldsymbol{F}_{ji}^{(j)}$，它们对系统元功之和为 $\delta W_{ij}=\boldsymbol{F}_{ij}^{(i)}\cdot(\mathrm{d}\boldsymbol{r}_i-\mathrm{d}\boldsymbol{r}_j)$。由于内力沿两质点连线，只有两点距离的变化贡献功。因此刚体内任意两点距离不变，内力总元功为零；弹簧等可变形连接的内力总功一般不为零。

??? note "推导"
    **要证**：$\delta W_{ij}=\boldsymbol{F}_{ij}^{(i)}\cdot(\mathrm{d}\boldsymbol{r}_i-\mathrm{d}\boldsymbol{r}_j)$，距离不变时为零。

    **已知**：（i）$\boldsymbol{F}_{ji}^{(j)}=-\boldsymbol{F}_{ij}^{(i)}$；（ii）内力沿两点连线，即 $\boldsymbol{F}_{ij}^{(i)}\parallel\boldsymbol{r}_i-\boldsymbol{r}_j$。

    **第一步（合并两力的功）**：$\delta W_{ij}=\boldsymbol{F}_{ij}^{(i)}\cdot\mathrm{d}\boldsymbol{r}_i+\boldsymbol{F}_{ji}^{(j)}\cdot\mathrm{d}\boldsymbol{r}_j=\boldsymbol{F}_{ij}^{(i)}\cdot(\mathrm{d}\boldsymbol{r}_i-\mathrm{d}\boldsymbol{r}_j)$，由（i）。

    **第二步（只保留距离变化）**：把 $\mathrm{d}(\boldsymbol{r}_i-\boldsymbol{r}_j)$ 分解为沿连线与垂直于连线两部分；由（ii）垂直部分与力点乘为零，故只剩距离变化部分；距离不变时该部分为零。

    **结论**：刚体内力总功为零，可变形系统内力总功一般不为零。$\square$

!!! abstract "定义 4.2（保守力、势能与保守系统）"
    若力在任意路径上的元功可写成 $\delta W=-\mathrm{d}V$，其中 $V$ 为位形的单值连续函数，则称该力为**保守力**，$V$ 为**势能**（可取差一个常数）。地面附近重力 $V=mgz$（$z$ 向上为正），弹簧 $V=\frac12kx^2$（$x$ 为形变量，$k$ 为劲度系数）；一对内力常写成只依赖相对距离的势能。若系统的所有主动力都保守、所有约束都是理想约束（定义见定理 5.1），则称**保守系统**。

## 5. 动能定理与机械能守恒

动能定理是标量方程；在理想约束下约束力不做功，所以它能消去未知约束力。代价是丢失方向信息，并且不能直接求约束力。把系统动能拆成质心平动与相对质心转动两部分，是计算刚体动能的常用方法。

!!! abstract "定理 5.1（质点系动能定理）"
    动能 $T=\sum_i\frac12m_i v_i^2$。微分形式 $\mathrm{d}T=\sum_i\delta W_i^{(e)}+\sum_i\delta W_i^{(i)}=\delta W$；积分形式 $T_2-T_1=W_{12}$，$W_{12}$ 为 $t_1$ 到 $t_2$ 间所有力的总功。若所有约束力在任意允许位移上的元功之和为零，称该约束为**理想约束**；此时 $\mathrm{d}T=\delta W^{(A)}$，只需计主动力的功。

??? note "推导"
    **要证**：$\mathrm{d}T=\sum_i\delta W_i$。

    **已知**：（i）每个质点的动能定理 $\mathrm{d}(\frac12m_i v_i^2)=\boldsymbol{F}_i\cdot\mathrm{d}\boldsymbol{r}_i$；（ii）$\boldsymbol{F}_i=\boldsymbol{F}_i^{(e)}+\sum_j\boldsymbol{F}_{ij}^{(i)}$；（iii）求和与微分可交换。

    **第一步（逐点写）**：令 $T_i=\frac12m_i v_i^2$，由（i）$\mathrm{d}T_i=\boldsymbol{F}_i\cdot\mathrm{d}\boldsymbol{r}_i$。

    **第二步（求和）**：由（iii）$\mathrm{d}T=\sum_i\mathrm{d}T_i=\sum_i(\boldsymbol{F}_i^{(e)}+\sum_j\boldsymbol{F}_{ij}^{(i)})\cdot\mathrm{d}\boldsymbol{r}_i=\delta W$。

    **结论**：$\mathrm{d}T=\delta W$；若约束理想，$\delta W=\delta W^{(A)}$。$\square$

!!! abstract "定理 5.2（柯尼希定理与刚体动能）"
    在质心平动系中，$T=\frac12M\boldsymbol{v}_C^2+T'_C$，$T'_C=\frac12\sum_i m_i v_i'^2$，即总动能等于质心平动动能加相对质心动能。对刚体：平动 $T=\frac12Mv_C^2$；定轴转动 $T=\frac12I_z\omega^2$；平面运动 $T=\frac12Mv_C^2+\frac12I_C\omega^2$；定点转动 $T=\frac12\boldsymbol{\omega}\cdot\boldsymbol{I}\boldsymbol{\omega}$（惯量张量见[刚体运动学与定点转动](rigid-body.md)）。

??? note "推导"
    **要证**：$T=\frac12Mv_C^2+\frac12\sum_i m_i v_i'^2$。

    **已知**：（i）$\boldsymbol{v}_i=\boldsymbol{v}_C+\boldsymbol{v}'_i$；（ii）$\sum_i m_i\boldsymbol{v}'_i=\frac{\mathrm{d}}{\mathrm{d}t}\sum_i m_i\boldsymbol{r}'_i=\boldsymbol{0}$（质心定义）；（iii）$M=\sum_i m_i$。

    **第一步（展开平方）**：$T=\sum_i\frac12m_i(v_C^2+v_i'^2+2\boldsymbol{v}_C\cdot\boldsymbol{v}'_i)=\frac12Mv_C^2+\frac12\sum_i m_i v_i'^2+\boldsymbol{v}_C\cdot\sum_i m_i\boldsymbol{v}'_i$。

    **第二步（交叉项为零）**：由（ii）第三项为零；对平面运动刚体，$v_i'=\omega\rho_i$（$\rho_i$ 为到质心的距离），故 $\frac12\sum_i m_i v_i'^2=\frac12I_C\omega^2$。

    **结论**：得柯尼希定理；分解只在质心平动系中使交叉项为零。$\square$

!!! abstract "定理 5.3（机械能守恒定律）"
    对保守系统（主动力全保守、约束理想），$T+V=C$，其中 $V$ 为各势能之和，常数由初始条件确定。若存在非保守主动力且其总功为 $W_{\mathrm{nc}}$，则 $T_2+V_2=T_1+V_1+W_{\mathrm{nc}}$；机械能的减少量等于非保守力做负功的绝对值，摩擦时转化为内能。

??? note "推导"
    **要证**：$T_2+V_2=T_1+V_1+W_{\mathrm{nc}}$，且 $W_{\mathrm{nc}}=0$ 时 $T+V=C$。

    **已知**：（i）定理 5.1 的积分形式；（ii）保守力的元功 $\delta W=-\mathrm{d}V$（定义 4.2）；（iii）理想约束力不做功。

    **第一步（写出总功）**：$W_{12}=\int\sum\delta W=\int(-\mathrm{d}V)+W_{\mathrm{nc}}=V_1-V_2+W_{\mathrm{nc}}$。

    **第二步（代入动能定理）**：$T_2-T_1=V_1-V_2+W_{\mathrm{nc}}$，移项即得。

    **结论**：保守系统中动能与势能相互转换、总和不变；有非保守力时用含 $W_{\mathrm{nc}}$ 的等式。$\square$

## 6. 基本定理的综合运用

三条定理各管一摊：动量定理约束质心平动，动量矩定理约束绕固定点或质心的转动，动能定理约束速率与能量。解题时先判自由度、未知量和守恒方向，再选方程，不必一开始就展开大量未知约束力。

| 定理 | 方程类型与数目 | 内力是否影响 | 典型用途 |
| :--- | :--- | :--- | :--- |
| 动量定理 | 矢量，至多 $3$ 个标量方程 | 主矢为零，不影响 | 质心运动、爆炸、碰撞前后 |
| 动量矩定理 | 矢量，至多 $3$ 个标量方程 | 主矩为零，不影响 | 刚体转动、角动量守恒 |
| 动能定理 | 标量，$1$ 个方程 | 可做功，通常影响 | 速率与位移、纯滚动、保守系统 |

- 动量与动量矩的矢量式合计最多给出 $6$ 个独立标量方程；动能定理的微分形式是各质点动量方程沿速度点乘求和的结果，不能额外增加独立方程，但能在理想约束下消去约束力。
- 优先尝试动能定理：只需计算主动力的功，避免求加速度和未知约束力；若要求约束反力、或系统自由度较多，则需要拆分系统并补充动量、动量矩方程与运动学关系。
- 先找守恒条件：某方向外力主矢投影为零则动量分量守恒；某固定轴外力矩为零则对该轴动量矩守恒；主动力全保守且约束理想则机械能守恒。
- 常犯的错误：把相对速度当作绝对速度；以为内力一定不做功；把总动量矩写成 $\boldsymbol{r}_C\times\boldsymbol{p}$；忘记纯滚动的运动学补充条件。

## 例题

!!! example "例 1.1（楔块上的物块）"
    质量为 $M$ 的光滑楔块置于光滑水平面上，斜面与水平面夹角为 $\alpha$；质量为 $m$ 的物块从楔面顶端由静止下滑。释放后物块相对楔块沿斜面下滑，其高度下降 $h$，求此时楔块速度 $V$ 与物块相对楔块的速度 $u$。

??? note "解答"
    系统水平方向无外力，初始静止，所以水平总动量恒为零。设楔块向左速度为 $V$，物块相对楔块沿斜面向下的速度为 $u$，则物块绝对速度的水平分量为 $u\cos\alpha-V$、竖直分量为 $u\sin\alpha$（向下）。

    $$MV=m(u\cos\alpha-V)\quad\Longrightarrow\quad V=\frac{m}{M+m}u\cos\alpha.$$

    楔块与物块间的法向力是一对内力，相对位移沿斜面而力沿法向，故其功之和为零；地面对楔块的支持力竖直而楔块只水平移动，也不做功。总功只有物块重力做的 $mgh$，由动能定理

    $$mgh=\frac12MV^2+\frac12m\big[(u\cos\alpha-V)^2+(u\sin\alpha)^2\big].$$

    代入 $V$ 化简：

    $$T=\frac12mu^2\frac{M+m\sin^2\alpha}{M+m},\qquad u=\sqrt{\frac{2gh(M+m)}{M+m\sin^2\alpha}}.$$

    故 $V=\dfrac{m\cos\alpha}{M+m}\sqrt{\dfrac{2gh(M+m)}{M+m\sin^2\alpha}}$。取 $M\to\infty$ 得 $u=\sqrt{2gh}$，与固定斜面上下滑的机械能守恒一致；取 $m\gg M$ 得 $u\to\sqrt{2gh}/\sin\alpha$，物块几乎竖直下落而楔块被挤向左侧。

!!! example "例 1.2（人船模型）"
    长度为 $L$、质量为 $M$ 的船静止在平静水面上，质量为 $m$ 的人从船头走到船尾。不计水的阻力，求船相对岸的位移。

??? note "解答"
    人与船组成系统，水平方向不受外力且初始静止，所以水平总动量为零，质心水平坐标保持不变。设船向人走动反方向移动 $s$，并取人的走动方向为正；人相对船的位移大小为 $L$，则人的绝对位移为 $L-s$。

    $$m(L-s)=Ms\quad\Longrightarrow\quad s=\frac{mL}{M+m}.$$

    船的位移大小为 $mL/(M+m)$，方向与人相反；人的绝对位移为 $ML/(M+m)$。结果与行走方式无关，因为脚对船的作用力是内力，不能改变系统质心的水平位置。

!!! example "例 5.1（纯滚动圆柱沿斜面）"
    质量为 $m$、半径为 $R$ 的均质实心圆柱在倾角为 $\alpha$ 的粗糙斜面上由静止向下纯滚动。求质心加速度 $a$ 和斜面作用于圆柱的静摩擦力 $F$。

??? note "解答"
    纯滚动时接触点速度为零，静摩擦力对圆柱不做功；支持力不做功，故只有重力做功。圆柱动能分平动与绕质心转动两项：$T=\frac12mv^2+\frac12I_C\omega^2$，其中 $I_C=\frac12mR^2$、$v=R\omega$，所以

    $$T=\frac34mv^2.$$

    沿斜面下滑距离 $s$ 时重力做功 $mgs\sin\alpha$，由动能定理 $\tfrac34mv^2=mgs\sin\alpha$。对时间求导，利用 $v=\dot s$、$a=\dot v$，得

    $$\frac32mva=mgv\sin\alpha\quad\Longrightarrow\quad a=\frac23g\sin\alpha.$$

    再对质心用相对质心动量矩定理：$FR=I_C\varepsilon=\frac12mR^2\cdot\frac aR$，得 $F=\frac12ma=\frac13mg\sin\alpha$，方向沿斜面向上。用沿斜面方向的质心方程 $mg\sin\alpha-F=ma$ 可复核。

## 习题

1. 质量分别为 $m_1$、$m_2$ 的两个小球放在光滑水平面上，中间连有劲度系数为 $k$ 的轻弹簧，弹簧被压缩 $x_0$ 后由静止释放。求弹簧恢复原长时两球的速度大小。
2. 长度 $l$、质量 $m$ 的均质细杆一端用光滑铰链悬挂，从水平位置由静止释放。求杆转到竖直位置时铰链的约束反力。
3. 两个相同的均质圆盘同轴放置，一个以角速度 $\omega_0$ 绕轴转动，另一个静止。使它们接触并最终以同一角速度转动；每个圆盘质量 $m$、半径 $R$。求最终角速度及系统损失的动能。

??? note "习题答案"
    **1.** 水平方向动量守恒且初动量为零：$m_1v_1=m_2v_2$。机械能守恒：$\frac12kx_0^2=\frac12m_1v_1^2+\frac12m_2v_2^2$。消去 $v_2$ 得

    $$v_1=x_0\sqrt{\frac{km_2}{m_1(m_1+m_2)}},\qquad v_2=x_0\sqrt{\frac{km_1}{m_2(m_1+m_2)}},$$

    方向相反。

    **2.** 绕端点转动惯量 $I_O=\frac13ml^2$。从水平到竖直质心下降 $l/2$，机械能守恒给出 $mg\frac l2=\frac12I_O\omega^2$，故 $\omega=\sqrt{3g/l}$。此时质心速度 $v_C=\omega l/2$，向心加速度 $a_C=\omega^2l/2=3g/2$，方向向上；由质心运动定理 $N-mg=ma_C$，得 $N=\frac52mg$。

    **3.** 接触过程中的摩擦为内力，对轴的合外力矩为零，故角动量守恒。每个圆盘 $I=\frac12mR^2$，由 $I\omega_0=(2I)\omega$ 得 $\omega=\omega_0/2$。初动能 $E_1=\frac14mR^2\omega_0^2$，末动能 $E_2=\frac18mR^2\omega_0^2$，损失 $\Delta E=\frac18mR^2\omega_0^2$，转化为接触面的内能。

## 相关页面

- [碰撞理论](collision.md)：动量定理与动量矩定理在极短过程中的积分形式，本页的冲量关系在那里用于碰撞与冲击。
- [达朗贝尔原理与动静法](d-alembert.md)：用惯性力把动力学方程改写为平衡方程，求瞬时约束反力时与本页的动量矩定理互补。
- [非惯性系动力学](non-inertial.md)：质心平动系是非惯性系，但惯性力合力通过质心，这正是相对质心动量矩定理成立的原因。
- [刚体运动学与定点转动](rigid-body.md)：转动惯量张量、平行轴定理与欧拉方程；本页只展开定轴转动和平面运动两类。
- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：用广义坐标重写本页的能量与动量守恒；能量积分和循环积分是这里的两个特例。
- [小振动与简正模](oscillations.md)：机械能守恒在微小振动中的二次型形式与简正模分解。
- [物理](../index.md)：本模块的阅读顺序与全部页面。

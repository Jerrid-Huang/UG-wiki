# 虚位移原理与分析静力学

矢量静力学先解除约束、代之以约束反力，再列平衡方程；约束越多，未知量越多。分析静力学反过来利用理想约束反力在任意虚位移上不做功这一事实，只保留主动力：一个标量方程可以在每个自由度上代替一组矢量方程。本页从虚位移、广义力与理想约束出发，证明虚位移原理，导出势能驻值与稳定性判据，再由它推出刚体平衡方程，最后讨论约束整体等速平动时原理的一般形式。

!!! tip "前置与后续"
    - 前置：[刚体静力学：力系简化与平衡](statics.md) 中的力系简化与刚体平衡方程；[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md) 中的动能定理、势力场与势能。
    - 后续：[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 把虚位移原理推广为拉格朗日方程；[小振动与简正模](oscillations.md) 用势能二阶导数讨论小振动与稳定性。

## 1. 虚位移、自由度与广义力

分析静力学的出发点是约束允许的位移方向，而不是力的分解。把约束在某一瞬时冻结后，约束曲面在该点的切空间给出全部虚位移；它只取决于当前位置与约束，与系统是否真的运动无关。

!!! abstract "定义 1.1（虚位移与等时变分）"
    设 $n$ 个质点受 $k$ 个完整、双面约束 $f_j(\boldsymbol r_1,\dots,\boldsymbol r_n,t)=0$（$j=1,\dots,k$）。在给定瞬时 $t$ 把约束冻结，与该瞬时约束相容的无穷小位移 $\delta\boldsymbol r_i=(\delta x_i,\delta y_i,\delta z_i)$ 称**虚位移**，它在数学上是矢径的**等时变分**（$\delta t=0$）。其充要条件为

    $$\sum_{i=1}^{n}\frac{\partial f_j}{\partial\boldsymbol r_i}\cdot\delta\boldsymbol r_i=0,\qquad j=1,\dots,k.$$

    虚位移比较的是同一瞬时、两组相邻位形，而不是真实运动在 $\mathrm dt$ 内的位移。

实位移沿真实轨道，记 $\mathrm d\boldsymbol r_i$。定常约束下它也满足同一组等时变分条件，因而也是虚位移集合中的元素，但虚位移集合还包含沿相反方向的切向位移，并不必是实际发生的位移。约束含时（非定常）时，对 $f_j(\cdots;t)=0$ 求全微分多出 $\frac{\partial f_j}{\partial t}\mathrm dt$ 项，实位移便不再满足虚位移条件；这一差别在推广到非定常约束时会再次出现。

!!! abstract "定义 1.2（虚功、自由度与广义力）"
    把约束反力以外的力统称**主动力**。主动力系 $\{\boldsymbol F_i\}$ 在虚位移上的总虚功为

    $$\delta W=\sum_{i=1}^{n}\boldsymbol F_i\cdot\delta\boldsymbol r_i.$$

    受完整约束时，独立广义坐标数 $s=3n-k$ 称**自由度数**；取 $s$ 个独立广义坐标 $q_1,\dots,q_s$，虚位移可按链式法则写成

    $$\delta\boldsymbol r_i=\sum_{\alpha=1}^{s}\frac{\partial\boldsymbol r_i}{\partial q_\alpha}\delta q_\alpha,\qquad \delta W=\sum_{\alpha=1}^{s}Q_\alpha\delta q_\alpha,$$

    其中 $Q_\alpha=\sum_i\boldsymbol F_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}$ 称与 $q_\alpha$ 对应的**广义力**。广义力的量纲由广义坐标决定：$q_\alpha$ 是长度时为力，是角度时为力矩。

把 $\delta\boldsymbol r_i$ 的链式法则代入虚功即得 $\delta W=\sum_\alpha Q_\alpha\delta q_\alpha$；这一步只是换坐标，真正的压缩发生在下一步利用约束。完整约束下 $\delta q_1,\dots,\delta q_s$ 可相互独立取值，这使平衡条件从 $3n$ 个分量方程缩减为 $s$ 个标量方程。

## 2. 理想约束与虚位移原理

约束反力通常未知，但如果它们在任意虚位移上的总虚功为零，未知反力就不会进入平衡方程。光滑面、不可伸长的绳、无摩擦铰链、刚体内部的刚性连接都具有这一性质。

!!! abstract "定义 2.1（理想约束）"
    设约束作用在第 $i$ 个质点上的反力为 $\boldsymbol N_i$。若对质点系的任何虚位移都有

    $$\sum_{i=1}^{n}\boldsymbol N_i\cdot\delta\boldsymbol r_i=0,$$

    则称该约束为**理想约束**，对应的约束反力称**理想约束反力**。

光滑面上的反力沿法向，而虚位移沿切面，故点积为零；不可伸长绳中张力在两端虚位移沿绳方向的分量相同，成对做功相消；无摩擦铰链的反力成对作用在虚位移相同的点上，同样相消。若滑动摩擦在虚位移中做功，就把它从约束反力划出、并入主动力，剩余约束仍是理想的；滚动而不滑的接触点虚位移为零，静摩擦力也不做功。单面约束（绳可松弛、支承面可脱离）只有在受力分析确认接触不被解除时，才可按双面约束处理。

!!! abstract "定理 2.1（虚位移原理，静止形式）"
    受定常、完整、理想约束的质点系原来处于静止，则其继续保持静止的充要条件是：所有主动力在任何虚位移上的总虚功为零，即

    $$\sum_{i=1}^{n}\boldsymbol F_i\cdot\delta\boldsymbol r_i=0.$$

    取独立广义坐标，这等价于 $\sum_\alpha Q_\alpha\delta q_\alpha=0$ 对一切独立的 $\delta q_\alpha$ 成立，因而等价于 $Q_1=\dots=Q_s=0$。

??? note "证明"
    **要证**：条件 $\sum_i\boldsymbol F_i\cdot\delta\boldsymbol r_i=0$ 对一切虚位移成立，当且仅当质点系保持静止。

    **已知**：（i）质点系原来静止；若继续保持静止，则每个质点所受主动力与约束反力满足 $\boldsymbol F_i+\boldsymbol N_i=0$。（ii）约束定常、双面，初始静止后若进入运动，其无穷小实位移也满足虚位移的等时变分条件。（iii）约束理想，$\sum_i\boldsymbol N_i\cdot\delta\boldsymbol r_i=0$ 对任意虚位移成立。（iv）质点系动能定理 $\mathrm dT=\sum_i(\boldsymbol F_i+\boldsymbol N_i)\cdot\mathrm d\boldsymbol r_i$。

    **第一步（必要性）**：若原来静止的质点系继续保持静止，由（i）对每个质点有 $\boldsymbol F_i+\boldsymbol N_i=0$。与任意虚位移点乘并对 $i$ 求和，得 $\sum_i\boldsymbol F_i\cdot\delta\boldsymbol r_i+\sum_i\boldsymbol N_i\cdot\delta\boldsymbol r_i=0$；再由（iii）得 $\sum_i\boldsymbol F_i\cdot\delta\boldsymbol r_i=0$。

    **第二步（充分性）**：设该条件对一切虚位移成立而质点系进入运动。由（i）初动能为零，进入运动后 $\mathrm dT>0$；由（ii）可把这一无穷小实位移当作允许的虚位移 $\delta\boldsymbol r_i=\mathrm d\boldsymbol r_i$，由（iii）约束反力虚功为零，于是（iv）给出 $\mathrm dT=\sum_i\boldsymbol F_i\cdot\delta\boldsymbol r_i>0$，与假设该和为零矛盾。

    **结论**：主动力虚功在所有允许虚位移上为零，既是保持静止的必要条件也是充分条件。$\square$

由此，受理想约束的系统可以不解除约束直接列虚功方程；若待求的是某个约束反力，就解除与该反力对应的约束、把它并入主动力。这样做能显著减少方程数，也使每个自由度只对应一个待定条件。

## 3. 势能原理与平衡稳定性

若主动力有势，所有广义力都由一个标量函数 $V$ 的偏导给出，虚功条件退化为 $V$ 的驻值条件；而驻值附近势能的升降决定平衡的稳定性，这比逐个投影力更方便。

!!! abstract "定义 3.1（势能函数）"
    若存在标量函数 $V(\boldsymbol r_1,\dots,\boldsymbol r_n)$ 使每个主动力满足 $\boldsymbol F_i=-\nabla_i V$，则称主动力**有势**，$V$ 称**势能**；取广义坐标后 $V=V(q_1,\dots,q_s)$。相应广义力为

    $$Q_\alpha=-\frac{\partial V}{\partial q_\alpha}.$$

    势能只确定到可加常数，平衡与稳定判据不受这一常数影响。

!!! abstract "定理 3.1（势能原理）"
    受定常、完整、理想约束的质点系原来处于静止，若主动力有势，则其继续保持静止的充要条件是势能取驻值：$\delta V=0$，即

    $$\frac{\partial V}{\partial q_\alpha}=0,\qquad \alpha=1,\dots,s.$$

??? note "证明"
    **要证**：静止平衡等价于 $\delta V=0$，即所有 $\partial V/\partial q_\alpha=0$。

    **已知**：（i）主动力虚功 $\delta W=\sum_i\boldsymbol F_i\cdot\delta\boldsymbol r_i=\sum_\alpha Q_\alpha\delta q_\alpha$；（ii）$Q_\alpha=-\partial V/\partial q_\alpha$；（iii）定常完整约束下 $\delta q_1,\dots,\delta q_s$ 相互独立，可分别任取；（iv）虚位移原理（定理 2.1）：平衡当且仅当 $\delta W=0$ 对一切虚位移成立。

    **第一步（把虚功化为势能变分）**：由（i）（ii），$\delta W=\sum_\alpha\big(-\frac{\partial V}{\partial q_\alpha}\big)\delta q_\alpha=-\delta V$。

    **第二步（用独立性取驻值）**：由（iv），平衡等价于 $\delta W=0$ 对一切虚位移成立，也就等价于 $\delta V=0$ 对一切独立虚位移成立。由（iii）取 $\delta q_\alpha\ne0$、其余为零，得 $\partial V/\partial q_\alpha=0$ 对每个 $\alpha$ 成立；这正是 $V$ 的驻值条件。

    **结论**：在势力场中，只需一个标量势能的 $s$ 个偏导方程就代替 $s$ 个广义力方程。$\square$

驻值只给出平衡，不给稳定性。若受到微小扰动后质点系能回到原位置，平衡称**稳定**的；偏离继续增大则称**不稳定**的；偏离后能在新位置静止则称**随遇**的。对一维势能，$q_0$ 为平衡位置时 $V'(q_0)=0$。

!!! abstract "定理 3.2（势能极值与平衡稳定性）"
    在势力场中，受定常、完整、理想约束的质点系原来处于静止。若平衡位置的势能取严格局部极小，则平衡稳定；若势能取局部极大，则平衡不稳定；若势能在某个独立广义坐标方向上为常数，则沿该方向随遇。对单自由度系统，在 $V'(q_0)=0$ 处：$V''(q_0)>0$ 为稳定，$V''(q_0)<0$ 为不稳定；$V''(q_0)=0$ 时考察最低阶非零导数，偶数阶为正则稳定、为负则不稳定，奇数阶对应拐点，不稳定。

??? note "推导"
    **要证**：单自由度势能 $V(q)$ 在 $V'(q_0)=0$ 处，$V''(q_0)>0$ 为稳定平衡，$V''(q_0)<0$ 为不稳定平衡；退化时由第一个非零高阶导数的阶数与符号判断。

    **已知**：（i）广义力 $Q(q)=-V'(q)$，惯性系数为正，故小偏离上广义加速度与 $Q$ 同号；（ii）$V'(q_0)=0$；（iii）$V$ 在 $q_0$ 邻域有足够高阶连续导数。

    **第一步（二阶项）**：令 $q=q_0+\xi$，展开 $V'(q_0+\xi)=V''(q_0)\xi+O(\xi^2)$，故 $Q=-V''(q_0)\xi+O(\xi^2)$。若 $V''(q_0)>0$，则 $\xi>0$ 时 $Q<0$、$\xi<0$ 时 $Q>0$，广义力指回 $q_0$，平衡稳定；若 $V''(q_0)<0$，广义力指向离开 $q_0$ 的一侧，平衡不稳定。

    **第二步（退化情形）**：若 $V''(q_0)=0$，设 $m\ge3$ 是首个使 $V^{(m)}(q_0)\ne0$ 的阶数，则 $V'(q_0+\xi)\approx\frac{V^{(m)}(q_0)}{(m-1)!}\xi^{m-1}$。$m$ 为奇数时 $m-1$ 为偶数，$Q$ 在 $q_0$ 两侧同号，推向一侧，不稳定；$m$ 为偶数时 $m-1$ 为奇数，$Q$ 在两侧变号，若 $V^{(m)}(q_0)>0$ 则指回 $q_0$（稳定），若 $V^{(m)}(q_0)<0$ 则指向离开的一侧（不稳定）。

    **结论**：一维平衡的稳定性由势能驻值处第一个非零导数的阶数与符号决定，与定理 3.2 的判据一致。$\square$

直观上，势能极小处的广义力指向平衡位置（恢复力），极大处指向离开平衡位置的方向；随遇情形广义力在该方向恒为零，既无恢复力也无驱离力。多自由度时，二阶变分正定对应对称矩阵 $\partial^2V/\partial q_\alpha\partial q_\beta$ 正定，这是[小振动与简正模](oscillations.md)中小振动频率平方为正的条件。

## 4. 由虚位移原理导出刚体平衡方程

把刚体看成质点系，虚位移原理可直接使用；如果把外部约束全部解除，刚体的虚位移由随基点平移与绕基点无穷小转动组成。代入虚功为零，主矢与主矩为零的平衡方程就会自动出现。这与[刚体静力学：力系简化与平衡](statics.md) 第 4 节的矢量平衡方程是同一组条件的两种推导，可互为校验。

取基点 $A$，刚体上任一点 $M$ 相对基点的位矢为 $\boldsymbol r'_M=\boldsymbol r_M-\boldsymbol r_A$。刚体的无穷小虚位移可分解为随基点平移与绕基点无穷小转动两部分，故任一点的虚位移为

$$\delta\boldsymbol r_M=\delta\boldsymbol r_A+\delta\boldsymbol\varphi\times\boldsymbol r'_M,$$

其中 $\delta\boldsymbol r_A$ 为基点平移的虚位移，$\delta\boldsymbol\varphi$ 为绕 $A$ 的虚角位移。这是[刚体运动学与定点转动](rigid-body.md) 中速度场公式的等时变分版本：时间冻结、速度换成虚位移。

!!! abstract "定理 4.1（刚体的平衡方程）"
    设刚体上受力系 $\{\boldsymbol F_i\}$（$i=1,\dots,m$），作用点相对基点 $A$ 的位矢为 $\boldsymbol r'_i$。条件 $\sum_i\boldsymbol F_i\cdot\delta\boldsymbol r_i=0$ 对任意 $\delta\boldsymbol r_A$、$\delta\boldsymbol\varphi$ 成立，当且仅当

    $$\boldsymbol R=\sum_{i=1}^{m}\boldsymbol F_i=0,\qquad \boldsymbol L_A=\sum_{i=1}^{m}\boldsymbol r'_i\times\boldsymbol F_i=0.$$

    即力系的主矢为零，且对任意一点（取 $A$）的主矩为零。

??? note "证明"
    **要证**：虚功条件等价于主矢与主矩同时为零。

    **已知**：（i）刚体上任一点的虚位移分解 $\delta\boldsymbol r_i=\delta\boldsymbol r_A+\delta\boldsymbol\varphi\times\boldsymbol r'_i$；（ii）自由刚体有 6 个自由度，$\delta\boldsymbol r_A$ 的三个分量与 $\delta\boldsymbol\varphi$ 的三个分量相互独立、可任取；（iii）虚位移原理（定理 2.1）：平衡当且仅当主动力总虚功为零对一切虚位移成立。

    **第一步（整理虚功）**：代入（i），有

    $$\sum_i\boldsymbol F_i\cdot\delta\boldsymbol r_i=\Big(\sum_i\boldsymbol F_i\Big)\cdot\delta\boldsymbol r_A+\sum_i\boldsymbol F_i\cdot(\delta\boldsymbol\varphi\times\boldsymbol r'_i).$$

    由标量三重积的轮换 $\boldsymbol a\cdot(\boldsymbol b\times\boldsymbol c)=\boldsymbol b\cdot(\boldsymbol c\times\boldsymbol a)$，第二项等于 $\big(\sum_i\boldsymbol r'_i\times\boldsymbol F_i\big)\cdot\delta\boldsymbol\varphi$，故

    $$\delta W=\boldsymbol R\cdot\delta\boldsymbol r_A+\boldsymbol L_A\cdot\delta\boldsymbol\varphi.$$

    **第二步（取独立虚位移）**：由（iii），$\delta W=0$ 对（ii）中一切独立的 $\delta\boldsymbol r_A$、$\delta\boldsymbol\varphi$ 成立。先取 $\delta\boldsymbol\varphi=0$、$\delta\boldsymbol r_A$ 沿三个坐标轴，得 $\boldsymbol R=0$；再取 $\delta\boldsymbol r_A=0$、$\delta\boldsymbol\varphi$ 沿三个坐标轴，得 $\boldsymbol L_A=0$。反之，若 $\boldsymbol R=\boldsymbol L_A=0$，则对任意虚位移 $\delta W=0$。

    **结论**：虚位移原理给出的正是主矢为零与主矩为零这两个矢量条件，与矢量静力学的平衡方程等价；基点 $A$ 可任选。$\square$

这一推导也说明刚体平衡方程是虚位移原理在刚体上的特殊形式。求未知约束反力时，只要局部解除一个约束，把该反力当作主动力加入，虚位移方程中就只有它一个未知量；求力偶矩时则直接对虚角位移取功。

## 5. 非定常约束与虚位移原理的一般形式

静力学中的平衡不限于静止：在任一惯性系中静止与等速直线平动等价，两者合称平衡。若约束也在同一惯性系中以同一恒速平动，以上关于静止的结论仍然适用；若约束有加速度，则条件必须重新检查。

!!! abstract "定义 5.1（非定常约束的虚位移）"
    对含时约束 $f_j(\boldsymbol r_1,\dots,\boldsymbol r_n;t)=0$，在瞬时 $t$ 冻结时间，虚位移仍由 $\sum_i\frac{\partial f_j}{\partial\boldsymbol r_i}\cdot\delta\boldsymbol r_i=0$ 定义。真实位移 $\mathrm d\boldsymbol r_i$ 沿轨线还要满足全微分条件

    $$\frac{\partial f_j}{\partial t}\mathrm dt+\sum_i\frac{\partial f_j}{\partial\boldsymbol r_i}\cdot\mathrm d\boldsymbol r_i=0,$$

    因而含时约束下实位移一般不属于虚位移集合。

!!! abstract "定理 5.1（虚位移原理的一般形式）"
    质点系受非定常、完整、理想约束

    $$f_j(x_1-u_0t,y_1-v_0t,z_1-w_0t,\dots,x_n-u_0t,y_n-v_0t,z_n-w_0t)=0,\quad j=1,\dots,k,$$

    即所有约束以同一恒定速度 $\boldsymbol v_0=(u_0,v_0,w_0)$ 作等速直线平动。若质点系原来以速度 $\boldsymbol v_0$ 运动而处于平衡，则它继续保持平衡的充要条件为主动力在任何虚位移上的总虚功为零：

    $$\sum_{i=1}^{n}\boldsymbol F_i\cdot\delta\boldsymbol r_i=0.$$

??? note "证明"
    **要证**：在上述条件下，平衡等价于主动力总虚功为零。

    **已知**：（i）伽利略变换 $x'=x-u_0t$、$y'=y-v_0t$、$z'=z-w_0t$ 把约束化为 $f_j(\boldsymbol r'_1,\dots,\boldsymbol r'_n)=0$，随动系 $S'$ 仍是惯性系；（ii）质点系原来速度就是 $\boldsymbol v_0$，故在 $S'$ 中原来静止；（iii）约束理想，在 $S'$ 中 $\sum_i\boldsymbol N_i\cdot\delta\boldsymbol r'_i=0$；（iv）静止形式的虚位移原理（定理 2.1）在 $S'$ 中成立。

    **第一步（虚位移集合相同）**：在固定瞬时 $t$，约束只相差坐标平移，而偏导 $\partial x_i/\partial x'_i=1$，所以两坐标系中的虚位移条件 $\sum_i(\partial f_j/\partial\boldsymbol r_i)\cdot\delta\boldsymbol r_i=0$ 完全相同；取 $\delta\boldsymbol r_i=\delta\boldsymbol r'_i$，由（iii）可知约束在 $S$ 中同样是理想的。

    **第二步（主动力虚功相同）**：同一瞬时冻结位形下，主动力在伽利略变换中不变，作用点的虚位移也相同，故 $\sum_i\boldsymbol F_i\cdot\delta\boldsymbol r_i=\sum_i\boldsymbol F_i\cdot\delta\boldsymbol r'_i$。

    **第三步（应用静止形式）**：由（ii）（iv）与第一步，$S'$ 中保持静止当且仅当主动力虚功为零；再由第二步，这就是 $S$ 中的条件。

    **结论**：当约束整体以同一恒速随系统平动时，平衡的虚功判据与静止情形同形。$\square$

若约束以加速度运动，结论失效。例如质点被约束在光滑电梯地板上，而地板在惯性系中以加速度 $a$ 上升，约束方程为

$$y-\tfrac12at^2=0.$$

冻结时间后得 $\delta y=0$，于是重力在任意允许虚位移上的虚功为零；但质点的加速度不为零，并不处于平衡。这说明约束的平动速度必须恒定且与系统初速度一致；若要在加速参考系中直接使用虚功判据，须引入惯性力，这正是达朗贝尔原理的出发点。

归纳起来：（1）平衡指惯性系中的静止或等速直线平动，两者由伽利略相对性原理等价，不能把受平衡力系的一般惯性运动都归入静力学；（2）系统初速度必须与约束的整体平动速度相同；（3）静止问题中允许出现的含时约束也很特殊：若质点静止于 $(x_0,y_0)$，约束曲线必须始终经过该点，且在该点的一阶切向不随时间改变，否则主动力虚功为零也不能保证静止。

## 例题

!!! example "例 2.1（三铰拱的水平推力）"
    两根长 $l$ 的轻杆在 $C$ 处铰接，$A$、$B$ 为同一水平线上的固定铰支座，$AB=2a$（$a<l$），在 $C$ 处作用铅垂向下的载荷 $P$。用虚位移原理求 $A$ 处支座对拱的水平反力。

??? note "解答"
    解除 $A$ 处的水平约束，代之以水平反力 $N$（设向右为正），其余约束保留。原结构变成一个自由度的机构：$B$ 固定，$A$ 只能沿水平线滑动，$C$ 由两杆长约束。

    取 $A=(-a,0)$、$B=(a,0)$，平衡时 $C=(0,h)$，$h=\sqrt{l^2-a^2}$。设 $A$ 的虚位移为 $\delta x_A=\delta$，则 $C$ 的虚位移 $(\xi,\eta)$ 满足两杆长度不变：

    $$(\boldsymbol r_C-\boldsymbol r_A)\cdot(\delta\boldsymbol r_C-\delta\boldsymbol r_A)=0,\qquad (\boldsymbol r_C-\boldsymbol r_B)\cdot\delta\boldsymbol r_C=0.$$

    即 $a(\xi-\delta)+h\eta=0$、$-a\xi+h\eta=0$，联立得 $\xi=\delta/2$、$\eta=a\delta/(2h)$。

    只有主动力 $P$（向下）与 $N$ 做功：$\delta W=N\delta-P\eta=0$。代入 $\eta$ 得

    $$N=\frac{Pa}{2h}=\frac{Pa}{2\sqrt{l^2-a^2}}.$$

    这就是 $A$ 处的水平反力；$N>0$ 表示支座把左端向右推。

!!! example "例 2.2（曲柄压榨机的压力）"
    两等长轻杆 $AB$、$BC$ 在 $B$ 处铰接，$A$ 为固定铰支座，$C$ 被约束在过 $A$ 的铅垂滑槽内。在 $B$ 处施加水平向左的力 $Q$，机构平衡时 $\angle ABC=2\alpha$。不计摩擦与杆重，求压榨头 $C$ 对其下方物体的压力 $P$。

??? note "解答"
    取 $A$ 为原点、$x$ 轴水平向右、$y$ 轴铅垂向下，$C$ 位于 $y$ 轴上。设 $AB=BC=l$，取 $B$ 的位矢与 $x$ 轴的夹角 $\varphi$ 为广义坐标，则

    $$x_B=l\cos\varphi,\quad y_B=l\sin\varphi,\quad y_C=2l\sin\varphi,\quad \angle ABC=2\varphi.$$

    平衡时 $\varphi=\alpha$。$C$ 处物体对机构的反力为铅垂向上、大小 $P$（与机构对物体的压力等大反向），它做虚功 $-P\,\delta y_C$；$Q$ 向左，它对 $\delta x_B$ 的功为 $-Q\,\delta x_B=Ql\sin\varphi\,\delta\varphi$。于是

    $$Ql\sin\varphi\,\delta\varphi-2Pl\cos\varphi\,\delta\varphi=0,$$

    即 $Q\sin\varphi=2P\cos\varphi$，故

    $$P=\frac{Q}{2}\tan\varphi=\frac{Q}{2}\tan\alpha.$$

!!! example "例 3.1（弹簧倒摆的平衡稳定性）"
    均质细杆长 $L$、质量 $m$，下端 $O$ 为固定铰链，铰链处装有螺旋弹簧，其力偶矩为 $M_s=-k\theta$，$\theta$ 是杆与铅垂向上方向的夹角，$\theta=0$ 时弹簧无形变。求竖直向上位置的平衡条件与稳定性判据。

??? note "解答"
    取 $O$ 为势能零点，杆的质心高度为 $\frac L2\cos\theta$，故

    $$V(\theta)=\tfrac12k\theta^2+\tfrac12mgL\cos\theta.$$

    平衡条件 $V'(\theta)=k\theta-\tfrac12mgL\sin\theta=0$，所以 $\theta=0$ 恒为平衡位置。其二阶导数为

    $$V''(0)=k-\tfrac12mgL.$$

    由定理 3.2：$k>\tfrac12mgL$ 时 $V''(0)>0$，竖直位置势能取严格极小，稳定；$k<\tfrac12mgL$ 时 $V''(0)<0$，势能取极大，不稳定；$k=\tfrac12mgL$ 时 $V''(0)=0$，而

    $$V(\theta)-V(0)=\tfrac{1}{48}mgL\,\theta^4+O(\theta^6)>0\quad(\theta\ne0),$$

    势能仍取极小，故稳定（临界情形，小振动频率为零，恢复力为三次）。若 $k>\tfrac12mgL$，微振动角频率为 $\omega=\sqrt{3(k-\tfrac12mgL)/(mL^2)}$，其中 $I_O=\tfrac13mL^2$。

## 习题

1. 质点被约束在半径随时间变化的圆周 $x^2+y^2=R(t)^2$ 上。写出它的虚位移条件与实位移所满足的微分条件，并说明二者差异。
2. 一螺杆的螺距为 $h$，手柄长为 $a$，手在柄端施加垂直于手柄的力 $F$ 驱动螺杆顶起重物 $P$。用虚位移原理求平衡关系（设螺纹光滑）。
3. 一维势能 $V(x)=V_0\big(\frac{x^4}{4}-\frac{x^2}{2}\big)$（$V_0>0$）。求平衡位置，并用势能判据判断稳定性。

??? note "习题答案"
    **1.** 约束 $f=x^2+y^2-R(t)^2=0$。冻结 $t$ 后取等时变分：$x\delta x+y\delta y=0$，即虚位移沿该瞬时圆周的切线。实位移沿真实轨道，满足全微分 $2x\,\mathrm dx+2y\,\mathrm dy=2R\dot R\,\mathrm dt$，即 $x\,\mathrm dx+y\,\mathrm dy=R\dot R\,\mathrm dt$；当 $\dot R\ne0$ 时右端不为零，实位移有径向分量，不是虚位移。

    **2.** 给手柄一个虚转角 $\delta\varphi$，力 $F$ 作用点沿圆周的虚位移为 $a\delta\varphi$，虚功为 $Fa\delta\varphi$；螺杆上升 $\frac{h}{2\pi}\delta\varphi$，重物势能增加 $P\frac{h}{2\pi}\delta\varphi$，其虚功为 $-P\frac{h}{2\pi}\delta\varphi$。约束理想，令总虚功为零：$Fa\delta\varphi-P\frac{h}{2\pi}\delta\varphi=0$，故 $F=\frac{Ph}{2\pi a}$，或所需力偶矩 $M=Fa=\frac{Ph}{2\pi}$。

    **3.** $V'(x)=V_0(x^3-x)=V_0x(x-1)(x+1)$，平衡位置为 $x=0,\pm1$。$V''(x)=V_0(3x^2-1)$，故 $V''(0)=-V_0<0$，$x=0$ 是极大点，不稳定；$V''(\pm1)=2V_0>0$，$x=\pm1$ 是极小点，稳定。

## 相关页面

- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：约束、广义坐标与广义力的一般框架，链式法则与虚功到广义力的转化在那里给出。
- [刚体静力学：力系简化与平衡](statics.md)：力系简化、力偶与主矢、主矩形式的刚体平衡，对应本页由虚位移原理导出平衡方程一节。
- [刚体运动学与定点转动](rigid-body.md)：虚位移分解 $\delta\boldsymbol r_M=\delta\boldsymbol r_A+\delta\boldsymbol\varphi\times\boldsymbol r'_M$ 的运动学来源。
- [动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)：动能定理用于充分性证明；有加速度的情形见[达朗贝尔原理与动静法](d-alembert.md)。
- [小振动与简正模](oscillations.md)：势能二阶导数判据与稳定平衡附近的小振动频率。
- [物理](../index.md)：本模块总入口与阅读顺序。

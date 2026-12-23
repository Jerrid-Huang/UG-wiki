# 拉格朗日力学与哈密顿正则形式

牛顿力学先分析受力再解矢量方程，遇到约束还要引入未知的约束反力。分析力学用广义坐标吸收完整约束，由一个标量函数写出运动方程，再经勒让德变换得到一阶正则方程，并以泊松括号与对称性读出守恒量。本页沿约束、拉格朗日方程、正则方程、泊松括号、诺特定理、变分原理、乘子、耗散、正则变换与哈密顿–雅可比这十节推进，不重复虚位移原理的静力学证明与中心力场的轨道求解。

!!! tip "前置与后续"
    - 前置：[虚位移原理与分析静力学](virtual-work.md) 与 [达朗贝尔原理与动静法](d-alembert.md) 提供约束、理想约束与虚位移。
    - 后续：[中心力场与开普勒问题](central-force.md) 与 [小振动与简正模](oscillations.md) 是拉格朗日/哈密顿方法的典型应用。

## 1. 约束、广义坐标与虚功

约束把直角坐标绑定成独立方程，约束反力正是维持这些方程的未知量。改用独立参数后，约束被吸进坐标，理想约束反力在虚功中消失；以下均在惯性系中讨论。

!!! abstract "定义 1.1（完整约束与广义坐标）"
    在惯性系 $Oxyz$ 中，$N$ 个质点（质量 $m_i$、位矢 $\boldsymbol r_i$）受 $M$ 个独立完整约束 $f_j(\boldsymbol r_1,\dots,\boldsymbol r_N,t)=0$（$j=1,\dots,M$）。不能积成有限方程的含速度约束称**非完整约束**。取 $s=3N-M$ 个独立参数，使 $\boldsymbol r_i=\boldsymbol r_i(q_1,\dots,q_s,t)$，称 $q_1,\dots,q_s$ 为**广义坐标**，$s$ 为**自由度**；简记 $q=(q_1,\dots,q_s)$。

!!! abstract "定义 1.2（虚位移与理想约束）"
    固定 $t$ 时与约束相容的无穷小位移 $\delta\boldsymbol r_i$ 称**虚位移**；由广义坐标得 $\delta\boldsymbol r_i=\sum_{\alpha=1}^{s}\frac{\partial\boldsymbol r_i}{\partial q_\alpha}\delta q_\alpha$，其中 $\delta t=0$。记约束反力为 $\boldsymbol N_i$。若对任意虚位移都有 $\sum_i\boldsymbol N_i\cdot\delta\boldsymbol r_i=0$，称**理想约束**；光滑面、不可伸长的绳、无摩擦铰链和刚体内部连接均属此类。

!!! abstract "定义 1.3（广义力）"
    主动力 $\boldsymbol F_i$ 的虚功为 $\delta W=\sum_i\boldsymbol F_i\cdot\delta\boldsymbol r_i$。代入虚位移表达式，得 $\delta W=\sum_{\alpha=1}^s Q_\alpha\delta q_\alpha$，其中 $Q_\alpha=\sum_i\boldsymbol F_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}$ 称与 $q_\alpha$ 对应的**广义力**；$q_\alpha$ 是长度时 $Q_\alpha$ 为力，是角度时为力矩。

在惯性系中，对完整、定常、理想约束且原来静止的系统，平衡当且仅当所有 $Q_\alpha=0$；证明与静力学应用见[虚位移原理与分析静力学](virtual-work.md)，本页只用它消去约束力。

## 2. 拉格朗日方程

把动能和势能都写成坐标与速度的函数，无需知道约束反力就能写出 $s$ 个二阶方程；本节从达朗贝尔–拉格朗日原理出发，把牛顿方程投影到独立广义坐标上。以下用点号表示对时间 $t$ 的导数，记 $\boldsymbol v_i=\dot{\boldsymbol r}_i$、$\boldsymbol a_i=\ddot{\boldsymbol r}_i$，并简记 $\dot q=(\dot q_1,\dots,\dot q_s)$。

!!! abstract "定义 2.1（拉格朗日量与广义动量）"
    设系统受完整、理想约束，主动力有势 $V(q,t)$，动能为 $T(q,\dot q,t)$。令 $L(q,\dot q,t)=T-V$，称**拉格朗日量**；与 $q_\alpha$ 共轭的**广义动量**为 $p_\alpha=\partial L/\partial\dot q_\alpha$。定常约束下 $T$ 是 $\dot q$ 的二次齐次函数。

!!! abstract "定理 2.1（拉格朗日方程）"
    在惯性系中，受完整、理想约束且主动力有势的系统，真实轨道满足

    $$\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial L}{\partial q_\alpha}=0,\qquad \alpha=1,\dots,s.$$

??? note "推导"
    **要证**：上式对 $\alpha=1,\dots,s$ 成立。

    **已知**：（i）达朗贝尔–拉格朗日原理 $\sum_i(\boldsymbol F_i-m_i\boldsymbol a_i)\cdot\delta\boldsymbol r_i=0$，约束完整、理想；（ii）定义 1.2、1.3 的虚位移与广义力；（iii）主动力有势，$Q_\alpha=-\partial V/\partial q_\alpha$；（iv）$T=\frac12\sum_i m_i v_i^2$、$\boldsymbol a_i=\dot{\boldsymbol v}_i$。

    **第一步（投影到广义坐标）**：把 $\delta\boldsymbol r_i=\sum_\alpha\frac{\partial\boldsymbol r_i}{\partial q_\alpha}\delta q_\alpha$ 代入原理，并利用定义 1.3，得 $\sum_\alpha\big[Q_\alpha-\sum_i m_i\boldsymbol a_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}\big]\delta q_\alpha=0$。

    **第二步（惯性项与独立性）**：由 $\boldsymbol v_i=\sum_\alpha\frac{\partial\boldsymbol r_i}{\partial q_\alpha}\dot q_\alpha+\frac{\partial\boldsymbol r_i}{\partial t}$ 得 $\sum_i m_i\boldsymbol a_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}=\frac{\mathrm d}{\mathrm dt}\frac{\partial T}{\partial\dot q_\alpha}-\frac{\partial T}{\partial q_\alpha}$；完整约束使 $\delta q_\alpha$ 相互独立，故括号为零。再代入 $Q_\alpha=-\partial V/\partial q_\alpha$ 与 $L=T-V$ 即得。

    **结论**：约束反力不进入方程，真实轨道满足拉格朗日方程。$\square$

有非保守主动力时，拉格朗日方程右端换成相应的广义力；约束反力仍不出现。

## 3. 哈密顿正则方程

拉格朗日方程是二阶的，处理初值问题不便。把独立变量从坐标与速度换成坐标与共轭动量，方程降为一阶且坐标与动量地位对称；代价是方程数目加倍。

!!! abstract "定义 3.1（勒让德变换、哈密顿量与相空间）"
    以下简记 $p=(p_1,\dots,p_s)$。在 $\det(\partial^2L/\partial\dot q_\alpha\partial\dot q_\beta)\neq0$ 时，$\dot q$ 可由 $(q,p,t)$ 反解。定义

    $$H(q,p,t)=\sum_{\alpha=1}^s p_\alpha\dot q_\alpha-L\Big|_{q,\dot q(q,p,t)},$$

    称**哈密顿量**；这一步变量替换称**勒让德变换**；$(q,p)$ 张成的 $2s$ 维空间称**相空间**。

!!! abstract "定理 3.1（哈密顿正则方程）"
    在定义 3.1 的反解条件下，以 $(q,p)$ 为独立变量时，运动方程为

    $$\dot q_\alpha=\frac{\partial H}{\partial p_\alpha},\qquad \dot p_\alpha=-\frac{\partial H}{\partial q_\alpha},\qquad \alpha=1,\dots,s.$$

??? note "推导"
    **要证**：上述两式。

    **已知**：（i）定义 2.1 的 $p_\alpha=\partial L/\partial\dot q_\alpha$ 与定义 3.1 的反解条件；（ii）定理 2.1。

    **第一步（微分 $H$）**：$\mathrm dH=\sum_\alpha(\dot q_\alpha\mathrm dp_\alpha+p_\alpha\mathrm d\dot q_\alpha)-\sum_\alpha\big(\frac{\partial L}{\partial q_\alpha}\mathrm dq_\alpha+\frac{\partial L}{\partial\dot q_\alpha}\mathrm d\dot q_\alpha\big)-\frac{\partial L}{\partial t}\mathrm dt$。由（i）消去 $\mathrm d\dot q_\alpha$，由（ii）把 $\partial L/\partial q_\alpha$ 换成 $\dot p_\alpha$。

    **第二步（比较系数）**：得 $\mathrm dH=\sum_\alpha(\dot q_\alpha\mathrm dp_\alpha-\dot p_\alpha\mathrm dq_\alpha)-\frac{\partial L}{\partial t}\mathrm dt$。与 $\mathrm dH=\sum_\alpha\big(\frac{\partial H}{\partial q_\alpha}\mathrm dq_\alpha+\frac{\partial H}{\partial p_\alpha}\mathrm dp_\alpha\big)+\frac{\partial H}{\partial t}\mathrm dt$ 比较，得两式及 $\partial H/\partial t=-\partial L/\partial t$。

    **结论**：正则方程成立。$\square$

$H$ 不显含 $t$ 时 $\dot H=\partial H/\partial t=0$，故 $H$ 守恒；一般 $H\ne T+V$，只有定常约束、势能与速度无关且不显含时间时才有 $H=T+V$。

## 4. 泊松括号

正则方程中的时间求导可以写成代数运算，这就是泊松括号。它把守恒判据变成括号是否为零，也让两个守恒量的括号仍守恒。

!!! abstract "定义 4.1（泊松括号）"
    对相空间上的函数 $u(q,p,t)$、$v(q,p,t)$，定义

    $$\{u,v\}=\sum_{\alpha=1}^s\left(\frac{\partial u}{\partial q_\alpha}\frac{\partial v}{\partial p_\alpha}-\frac{\partial u}{\partial p_\alpha}\frac{\partial v}{\partial q_\alpha}\right),$$

    称 $\{u,v\}$ 为**泊松括号**。

!!! abstract "定理 4.1（时间演化与守恒判据）"
    对任意 $f(q,p,t)$，沿正则方程有

    $$\frac{\mathrm df}{\mathrm dt}=\frac{\partial f}{\partial t}+\{f,H\},\qquad \{q_\alpha,p_\beta\}=\delta_{\alpha\beta},$$

    其中 $\delta_{\alpha\beta}$ 为 Kronecker 符号。若 $f$ 不显含 $t$，则 $f$ 守恒当且仅当 $\{f,H\}=0$。

??? note "证明"
    **要证**：时间演化式与守恒判据。

    **已知**：（i）正则方程（定理 3.1）；（ii）定义 4.1 与链式法则。

    **第一步（链式法则）**：$\frac{\mathrm df}{\mathrm dt}=\frac{\partial f}{\partial t}+\sum_\alpha\big(\frac{\partial f}{\partial q_\alpha}\dot q_\alpha+\frac{\partial f}{\partial p_\alpha}\dot p_\alpha\big)$。

    **第二步（代入正则方程）**：用（i）换掉 $\dot q_\alpha,\dot p_\alpha$，得 $\frac{\mathrm df}{\mathrm dt}=\frac{\partial f}{\partial t}+\{f,H\}$；取 $f=q_\alpha,p_\beta$ 得基本括号；$\partial f/\partial t=0$ 时 $\dot f=\{f,H\}$，故判据成立。

    **结论**：正则方程与守恒判据都化成括号运算。$\square$

括号反对称、对乘积满足莱布尼茨律并满足 $\{u,\{v,w\}\}+\{v,\{w,u\}\}+\{w,\{u,v\}\}=0$；因此若 $u,v$ 都不显含 $t$ 且 $\{u,H\}=\{v,H\}=0$，则 $\{u,v\}$ 也守恒（泊松定理）。

## 5. 守恒律与对称性

某个坐标不出现时其共轭动量守恒，$L$ 不显含时间时能量守恒；这些守恒律都来自变量不出现的偶然性。诺特定理把这种偶然性推广为连续对称性：只要变换使 $L$ 只差全导数，就有一个守恒量。本页角动量记 $\boldsymbol L$，与拉格朗日量 $L$ 区分。

!!! abstract "定理 5.1（诺特定理，单参数情形）"
    设单参数变换 $q_\alpha\to q_\alpha+\epsilon h_\alpha(q,t)$（$\epsilon$ 为小参数）使 $L\to L+\epsilon\,\mathrm dG/\mathrm dt$。则沿真实轨道 $C=\sum_{\alpha=1}^s p_\alpha h_\alpha-G$ 为运动常数。若 $L$ 在空间平移下不变，则相应的动量分量守恒；若 $L$ 在绕某轴的转动下不变，则角动量 $\boldsymbol L=\sum_i m_i\boldsymbol r_i\times\dot{\boldsymbol r}_i$ 在该轴上的分量守恒。

??? note "证明"
    **要证**：$\dot C=0$。

    **已知**：（i）变换引起的变分 $\delta q_\alpha=\epsilon h_\alpha$、$\delta\dot q_\alpha=\epsilon\dot h_\alpha$；（ii）$\delta L=\epsilon\sum_\alpha\big(\frac{\partial L}{\partial q_\alpha}h_\alpha+\frac{\partial L}{\partial\dot q_\alpha}\dot h_\alpha\big)=\epsilon\dot G$；（iii）定理 2.1 与 $p_\alpha=\partial L/\partial\dot q_\alpha$。

    **第一步（代入拉格朗日方程）**：由（iii）把 $\partial L/\partial q_\alpha$ 换成 $\dot p_\alpha$，得 $\frac1\epsilon\delta L=\sum_\alpha(\dot p_\alpha h_\alpha+p_\alpha\dot h_\alpha)=\frac{\mathrm d}{\mathrm dt}\sum_\alpha p_\alpha h_\alpha$。

    **第二步（与全导数合并）**：由（ii）$\frac1\epsilon\delta L=\dot G$，两式相减得 $\frac{\mathrm d}{\mathrm dt}(\sum_\alpha p_\alpha h_\alpha-G)=0$。

    **结论**：每个使 $L$ 只差全导数的连续变换给出一个守恒量。$\square$

若 $L$ 不显含 $t$，由定理 2.1 得 $\dot E=-\partial L/\partial t$，故 $E=\sum_\alpha p_\alpha\dot q_\alpha-L$ 守恒；若 $L$ 不显含某 $q_\beta$（**循环坐标**），取 $h_\beta=1$、其余 $h_\alpha=0$、$G=0$ 得循环积分 $p_\beta$ 守恒。

## 6. 哈密顿原理与变分

第 2 节从达朗贝尔原理得到拉格朗日方程；这里把作用量本身作为对象，说明真实轨道是作用量的驻值曲线。位形空间（以 $q$ 为坐标的空间）中的等时变分只动坐标，端点固定的条件决定边界项的处理方式。

!!! abstract "定义 6.1（作用量与哈密顿原理）"
    对拉格朗日量 $L(q,\dot q,t)$，定义**作用量**

    $$S[q]=\int_{t_1}^{t_2}L(q,\dot q,t)\,\mathrm dt.$$

    保持时间不变（$\delta t=0$）的变分称**等时变分**。在端点固定 $\delta q_\alpha(t_1)=\delta q_\alpha(t_2)=0$ 的等时变分中，真实轨道使 $\delta S=0$，称**哈密顿原理**；$\delta S=0$ 只保证驻值，不保证极小。

!!! abstract "定理 6.1（作用量的一阶变分）"
    对任意轨道与等时变分，

    $$\delta S=\int_{t_1}^{t_2}\sum_{\alpha=1}^s\left(\frac{\partial L}{\partial q_\alpha}-\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}\right)\delta q_\alpha\,\mathrm dt+\left[\sum_{\alpha=1}^s\frac{\partial L}{\partial\dot q_\alpha}\delta q_\alpha\right]_{t_1}^{t_2}.$$

    因此端点固定时，$\delta S=0$ 对一切允许变分成立，当且仅当拉格朗日方程（定理 2.1）成立。

??? note "推导"
    **要证**：一阶变分公式及等价性。

    **已知**：$\delta q_\alpha$ 端点为零，$\delta\dot q_\alpha=\mathrm d(\delta q_\alpha)/\mathrm dt$，$L$ 二阶连续可微。

    **第一步（变分与分部积分）**：$\delta S=\int_{t_1}^{t_2}\sum_\alpha\big(\frac{\partial L}{\partial q_\alpha}\delta q_\alpha+\frac{\partial L}{\partial\dot q_\alpha}\delta\dot q_\alpha\big)\mathrm dt$；将 $\delta\dot q_\alpha$ 换成 $\frac{\mathrm d}{\mathrm dt}\delta q_\alpha$，对第二项分部积分，得上述公式。

    **第二步（端点与独立性）**：端点固定使边界项为零；$\delta q_\alpha$ 在区间内独立，若某个括号不为零，可在小区间取 $\delta q_\alpha$ 使 $\delta S\ne0$，故 $\delta S=0$ 等价于括号为零，即定理 2.1。

    **结论**：哈密顿原理与拉格朗日方程等价。$\square$

端点固定是关键：若允许端点变动，上式边界项不能丢弃，拉格朗日方程不再由 $\delta S=0$ 单独推出。

## 7. 拉格朗日乘子与约束力

拉格朗日方程只保留位形的切向信息，约束反力沿法向，因而全被投影掉。若想知道约束反力，就解除约束、用多余坐标描述，并用乘子把约束重新写回方程。

!!! abstract "定义 7.1（拉格朗日乘子）"
    设系统受 $M$ 个完整、理想约束 $f_\beta(\boldsymbol r_1,\dots,\boldsymbol r_N,t)=0$（$\beta=1,\dots,M$），解除约束后用 $n=s+M$ 个广义坐标 $q_1,\dots,q_n$ 描述。引入 $M$ 个乘子 $\lambda_\beta$，把约束反力写成

    $$\boldsymbol N_i=\sum_{\beta=1}^M\lambda_\beta\frac{\partial f_\beta}{\partial\boldsymbol r_i},\qquad Q'_k=\sum_{\beta=1}^M\lambda_\beta\frac{\partial f_\beta}{\partial q_k}\quad(k=1,\dots,n),$$

    其中 $\lambda_\beta$ 称**拉格朗日乘子**，$Q'_k$ 是约束反力对第 $k$ 个坐标的广义力。

!!! abstract "定理 7.1（第一类拉格朗日方程）"
    在惯性系中，对完整、理想约束且主动力有势的系统，解除约束后的 $n=s+M$ 个坐标满足

    $$\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_k}-\frac{\partial L}{\partial q_k}=\sum_{\beta=1}^M\lambda_\beta\frac{\partial f_\beta}{\partial q_k},\qquad f_\beta(q,t)=0\ (\beta=1,\dots,M),\qquad k=1,\dots,n.$$

    这组方程称**第一类拉格朗日方程**；与约束方程联立，共 $n+M$ 个方程，可解出 $n$ 个坐标与 $M$ 个乘子。

??? note "推导"
    **要证**：上述方程与约束方程。

    **已知**：（i）牛顿方程 $\boldsymbol F_i+\boldsymbol N_i=m_i\boldsymbol a_i$；（ii）约束反力由定义 7.1 表示；（iii）主动力有势，广义力 $Q_k=-\partial V/\partial q_k$；（iv）$L=T-V$。

    **第一步（投影牛顿方程）**：将（i）点乘 $\partial\boldsymbol r_i/\partial q_k$ 并对 $i$ 求和，左端用 $\sum_i m_i\boldsymbol a_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_k}=\frac{\mathrm d}{\mathrm dt}\frac{\partial T}{\partial\dot q_k}-\frac{\partial T}{\partial q_k}$ 与 $\sum_i\boldsymbol F_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_k}=Q_k$，右端用定义 7.1 得 $Q'_k$，于是 $\frac{\mathrm d}{\mathrm dt}\frac{\partial T}{\partial\dot q_k}-\frac{\partial T}{\partial q_k}-Q_k=Q'_k$。

    **第二步（代入 $L$）**：由（iii）$Q_k=-\partial V/\partial q_k$ 与 $L=T-V$，得 $\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_k}-\frac{\partial L}{\partial q_k}=Q'_k=\sum_\beta\lambda_\beta\frac{\partial f_\beta}{\partial q_k}$；再补上约束方程 $f_\beta(q,t)=0$。

    **结论**：第一类拉格朗日方程成立。$\square$

乘子与坐标同时解出，因此约束力由运动与约束共同确定；若只需求运动，可回到 $s$ 个独立广义坐标的定理 2.1。对线性速度约束 $\sum_k a_{\beta k}\dot q_k+b_\beta=0$（$a_{\beta k}$、$b_\beta$ 为系数），把右端的 $\partial f_\beta/\partial q_k$ 换成 $a_{\beta k}$，方程形式不变。

## 8. 速度相关势能与耗散

电磁力依赖速度，摩擦也依赖速度却不来自势能。前一类可把速度依赖装进广义势能，拉格朗日方程形式不变；后一类则用耗散函数在方程左端添上阻力项。

!!! abstract "定义 8.1（广义势能）"
    若存在 $U(\boldsymbol r_1,\dots,\boldsymbol r_N,\dot{\boldsymbol r}_1,\dots,\dot{\boldsymbol r}_N,t)$ 使每个主动力满足

    $$\boldsymbol F_i=-\frac{\partial U}{\partial\boldsymbol r_i}+\frac{\mathrm d}{\mathrm dt}\frac{\partial U}{\partial\dot{\boldsymbol r}_i},$$

    称 $U$ 为**广义势能**。此时取 $L=T-U$，拉格朗日方程仍保持定理 2.1 的形式（把广义力 $Q_\alpha=-\partial U/\partial q_\alpha+\frac{\mathrm d}{\mathrm dt}\frac{\partial U}{\partial\dot q_\alpha}$ 代入即可验证）；广义动量 $p_\alpha=\partial L/\partial\dot q_\alpha$ 比机械动量多出 $-\partial U/\partial\dot q_\alpha$。

!!! abstract "定义 8.2（耗散函数与瑞利函数）"
    对作用在第 $i$ 个质点上的阻力 $\boldsymbol F_i^D=-g_i(v_i)\hat{\boldsymbol v}_i$，其中 $\boldsymbol v_i=\dot{\boldsymbol r}_i$、$v_i=|\boldsymbol v_i|$、$\hat{\boldsymbol v}_i=\boldsymbol v_i/v_i$、$g_i>0$，定义**耗散函数**

    $$\mathcal F=\sum_i\int_0^{v_i}g_i(z)\,\mathrm dz,$$

    其对应的广义力为 $D_\alpha=-\partial\mathcal F/\partial\dot q_\alpha$。当 $g_i=\beta_i v_i$（黏滞阻力）时 $\mathcal F=\frac12\sum_i\beta_i v_i^2$，称**瑞利函数**。

!!! abstract "定理 8.1（耗散系统的运动方程）"
    对完整、理想约束系统，主动力含广义势能 $U$ 与阻力时，取 $L=T-U$，运动方程为

    $$\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial L}{\partial q_\alpha}+\frac{\partial\mathcal F}{\partial\dot q_\alpha}=0,\qquad \alpha=1,\dots,s.$$

    对瑞利函数，阻力功率 $\sum_i\boldsymbol F_i^D\cdot\boldsymbol v_i=-2\mathcal F$，故 $2\mathcal F$ 量度能量减少速率。

??? note "推导"
    **要证**：耗散方程与阻力功率关系。

    **已知**：（i）阻力 $\boldsymbol F_i^D=-g_i\hat{\boldsymbol v}_i$，$g_i>0$；（ii）$\partial\boldsymbol v_i/\partial\dot q_\alpha=\partial\boldsymbol r_i/\partial q_\alpha$；（iii）广义势能已并入 $L$。

    **第一步（投影阻力）**：$D_\alpha=\sum_i\boldsymbol F_i^D\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}=-\sum_i g_i(v_i)\frac{\partial v_i}{\partial\dot q_\alpha}=-\frac{\partial\mathcal F}{\partial\dot q_\alpha}$。

    **第二步（合并与功率）**：广义形式的拉格朗日方程给出 $\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial L}{\partial q_\alpha}=D_\alpha$，代入第一步即得；对 $g_i=\beta_i v_i$，$\sum_i\boldsymbol F_i^D\cdot\boldsymbol v_i=-\sum_i\beta_i v_i^2=-2\mathcal F$。

    **结论**：耗散力由 $\mathcal F$ 的偏导给出，运动方程多一项 $+\partial\mathcal F/\partial\dot q_\alpha$。$\square$

$\mathcal F$ 的量纲是功率，$\partial\mathcal F/\partial\dot q_\alpha$ 与广义力同量纲；$U$ 含速度时 $p_\alpha$ 不再等于机械动量。电磁场中取 $U=e(\phi-\boldsymbol v\cdot\boldsymbol A)$（电荷 $e$、标势 $\phi$、矢势 $\boldsymbol A$），则 $L=\frac12m\boldsymbol v^2+e\boldsymbol v\cdot\boldsymbol A-e\phi$，$p=m\boldsymbol v+e\boldsymbol A$。

## 9. 正则变换与生成函数

正则方程对 $q$ 与 $p$ 完全对称，因此可以同时变换二者。若变换后新哈密顿量更简单（甚至为零），运动就化为代数关系；正则变换的判据是保持泊松括号，生成函数则给出具体构造。

!!! abstract "定义 9.1（正则变换）"
    简记 $\xi=(q_1,\dots,q_s,p_1,\dots,p_s)$、$\eta=(Q_1,\dots,Q_s,P_1,\dots,P_s)$。把 $H(\xi,t)$ 用新变量表示为 $K(\eta,t)=H(\xi(\eta,t),t)$；若对任意 $H$，变换 $\eta=\eta(\xi,t)$ 后的变量仍满足正则方程

    $$\dot Q_i=\frac{\partial K}{\partial P_i},\qquad \dot P_i=-\frac{\partial K}{\partial Q_i},\qquad i=1,\dots,s,$$

    称该变换为**正则变换**。

!!! abstract "定义 9.2（生成函数与四类变换）"
    若存在 $F$ 使 $\sum_i(p_i\,\mathrm dq_i-P_i\,\mathrm dQ_i)+(K-H)\,\mathrm dt=\mathrm dF$，称 $F$ 为**生成函数**。按独立变量配对，四类生成函数给出

    $$F_1(q,Q,t):\ p_i=\frac{\partial F_1}{\partial q_i},\ P_i=-\frac{\partial F_1}{\partial Q_i};\qquad F_2(q,P,t):\ p_i=\frac{\partial F_2}{\partial q_i},\ Q_i=\frac{\partial F_2}{\partial P_i},$$

    $$F_3(p,Q,t):\ q_i=-\frac{\partial F_3}{\partial p_i},\ P_i=-\frac{\partial F_3}{\partial Q_i};\qquad F_4(p,P,t):\ q_i=-\frac{\partial F_4}{\partial p_i},\ Q_i=\frac{\partial F_4}{\partial P_i},$$

    四种情形均有 $K=H+\partial F_k/\partial t$（$F_k$ 为对应的生成函数）。

正则变换的等价判据是保持基本泊松括号：$\{Q_i,Q_j\}_{q,p}=\{P_i,P_j\}_{q,p}=0$、$\{Q_i,P_j\}_{q,p}=\delta_{ij}$（下标 $q,p$ 表示对旧变量求括号）；这可由定义 9.2 的微分关系直接验证。

## 10. 哈密顿–雅可比方程

再取第二类生成函数并令新哈密顿量 $K=0$，新变量便全是运动常数，所有运动信息都装进该生成函数。把 $K=0$ 写成关于它的偏微分方程，就得到哈密顿–雅可比方程。

!!! abstract "定义 10.1（哈密顿–雅可比方程与主函数）"
    取第二类生成函数 $S(q,P,t)$ 并令 $K=0$。由定义 9.2 的 $K=H+\partial S/\partial t$ 得

    $$\frac{\partial S}{\partial t}+H\left(q,\frac{\partial S}{\partial q},t\right)=0,$$

    此一阶偏微分方程称**哈密顿–雅可比方程**（下称 H-J 方程）。它含 $s+1$ 个自变量；含 $s+1$ 个任意常数的解 $S(q,P,t)$ 称**完全积分**，略去不出现在导数中的可加常数后，其余 $s$ 个常数记作 $P_1,\dots,P_s$，称 $S$ 为**哈密顿主函数**，并要求 $\det(\partial^2S/\partial q_i\partial P_j)\neq0$。

!!! abstract "定理 10.1（雅可比定理）"
    若 $S(q,P,t)$ 是 H-J 方程的非退化完全积分，则由

    $$\frac{\partial S}{\partial P_i}=b_i,\qquad p_i=\frac{\partial S}{\partial q_i},\qquad i=1,\dots,s$$

    解出的 $q_i(t),p_i(t)$ 满足正则方程（定理 3.1），其中 $P_i,b_i$ 为 $2s$ 个积分常数。

??? note "证明"
    **要证**：$\dot q_i=\partial H/\partial p_i$，$\dot p_i=-\partial H/\partial q_i$。

    **已知**：（i）$S$ 满足 H-J 方程；（ii）$b_i=\partial S/\partial P_i$ 不随时间变；（iii）$\det(\partial^2S/\partial q_i\partial P_j)\neq0$；（iv）$p_i=\partial S/\partial q_i$。

    **第一步（求 $\dot q$）**：对 $b_i$ 求时间导数得 $\frac{\partial^2S}{\partial P_i\partial t}+\sum_j\frac{\partial^2S}{\partial P_i\partial q_j}\dot q_j=0$；对 H-J 方程求 $P_i$ 偏导得 $\frac{\partial^2S}{\partial P_i\partial t}+\sum_j\frac{\partial H}{\partial p_j}\frac{\partial^2S}{\partial P_i\partial q_j}=0$。两式相减并利用非退化条件，得 $\dot q_j=\partial H/\partial p_j$。

    **第二步（求 $\dot p$）**：对 $p_i=\partial S/\partial q_i$ 求时间导数，得 $\dot p_i=\frac{\partial^2S}{\partial q_i\partial t}+\sum_j\frac{\partial^2S}{\partial q_i\partial q_j}\dot q_j$；对 H-J 方程求 $q_i$ 偏导得 $\frac{\partial^2S}{\partial q_i\partial t}+\frac{\partial H}{\partial q_i}+\sum_j\frac{\partial H}{\partial p_j}\frac{\partial^2S}{\partial q_i\partial q_j}=0$。用第一步结果代入并比较，得 $\dot p_i=-\partial H/\partial q_i$。

    **结论**：解正则方程化为求 H-J 方程的一个完全积分。$\square$

若 $H$ 不显含 $t$，取 $S=W(q)-Et$，H-J 方程降为 $H(q,\partial W/\partial q)=E$，$W$ 称**哈密顿特征函数**；若 $H=\sum_iH_i(q_i,p_i)$，则进一步化为 $s$ 个常微分方程。

## 例题

!!! example "例 2.1（单摆的拉格朗日方程与小振动）"
    质量 $m=1\,\mathrm{kg}$、摆长 $l=1\,\mathrm m$ 的单摆，取摆线与铅直向下的夹角 $\theta$ 为广义坐标，从 $\theta_0=5^\circ$ 静止释放，取 $g=9.8\,\mathrm{m/s^2}$。写出 $L$、运动方程与小振动周期。

??? note "解答"
    在悬点固定的惯性系中，取悬点为势能零点、铅直向下为 $\theta=0$ 的方向。摆球速度大小为 $l\dot\theta$，故 $L=\frac12ml^2\dot\theta^2+mgl\cos\theta$，$p_\theta=ml^2\dot\theta$。由定理 2.1，$\frac{\mathrm d}{\mathrm dt}(ml^2\dot\theta)=-mgl\sin\theta$，即 $\ddot\theta+\frac gl\sin\theta=0$。小角下 $\sin\theta\approx\theta$（$\theta\ll1$），得 $\ddot\theta+\frac gl\theta=0$，$\omega=\sqrt{g/l}$，周期 $2\pi\sqrt{l/g}\approx2.0\,\mathrm s$。$\theta_0=5^\circ\approx0.087\,\mathrm{rad}\ll1$，小角近似适用；$\theta$ 不是循环坐标，$p_\theta$ 不守恒；$L$ 不显含 $t$ 且约束定常，能量 $E=\dot\theta p_\theta-L=\frac12ml^2\dot\theta^2-mgl\cos\theta$ 守恒。量纲上 $\sqrt{l/g}$ 为时间。

!!! example "例 7.1（斜面上纯滚圆盘的约束力）"
    质量 $m=1\,\mathrm{kg}$、半径 $R=0.2\,\mathrm m$ 的均质圆盘沿倾角 $\theta=30^\circ$ 的斜面纯滚动，取 $g=9.8\,\mathrm{m/s^2}$。取盘心沿斜面向下的坐标 $x$ 与绕盘心顺时针转角 $\varphi$，接触点无滑动给出 $f=x-R\varphi=0$。用乘子法求约束力。

??? note "解答"
    在斜面固定的惯性系中，取沿斜面向下为 $x$ 正方向、顺时针为 $\varphi$ 正方向。解除纯滚动约束但保留接触；均质圆盘对盘心轴的转动惯量 $I=\frac12mR^2$，动能 $T=\frac12m\dot x^2+\frac14mR^2\dot\varphi^2$，势能 $V=-mgx\sin\theta$，故 $L=T-V$。由定理 7.1，$m\ddot x-mg\sin\theta=\lambda$、$\frac12mR^2\ddot\varphi=-\lambda R$；约束 $x=R\varphi$ 给出 $\ddot x=R\ddot\varphi$，解得 $\ddot x=\frac23g\sin\theta$、$\lambda=-\frac13mg\sin\theta$。摩擦力 $Q'_x=\lambda$，大小为 $\frac13mg\sin\theta\approx1.63\,\mathrm N$、方向沿斜面向上。核对：去掉滚动约束（$\lambda=0$）时圆盘只平动，$\ddot x=g\sin\theta$；纯滚动时 $|\ddot x|<g\sin\theta$，势能一部分转为转动动能。

## 习题

1. 质量为 $m$ 的质点在均匀重力场中运动，取 $y$ 轴竖直向下。写出 $L$、$p_x,p_y$、$H$ 与正则方程，并指出循环坐标。
2. 设 $H=\boldsymbol p^2/(2m)+V(r)$，其中 $r=|\boldsymbol r|$、$\boldsymbol p=m\dot{\boldsymbol r}$；角动量 $\boldsymbol L=\boldsymbol r\times\boldsymbol p$，$L_z=xp_y-yp_x$。用定义 4.1 计算 $\{L_z,H\}$，并判断 $L_z$ 是否守恒。

??? note "习题答案"
    **1.** 取 $y$ 向下，$L=\frac12m(\dot x^2+\dot y^2)+mgy$，$p_x=m\dot x$、$p_y=m\dot y$，$H=\frac{p_x^2+p_y^2}{2m}-mgy$。由定理 3.1，$\dot x=p_x/m$、$\dot y=p_y/m$、$\dot p_x=0$、$\dot p_y=mg$；$x$ 是循环坐标，$p_x$ 守恒。

    **2.** 写 $(q_1,q_2,q_3)=(x,y,z)$。$\partial L_z/\partial x=p_y$、$\partial L_z/\partial y=-p_x$、$\partial L_z/\partial p_x=-y$、$\partial L_z/\partial p_y=x$；$\partial H/\partial x=V'(r)x/r$、$\partial H/\partial y=V'(r)y/r$、$\partial H/\partial p_x=p_x/m$、$\partial H/\partial p_y=p_y/m$。代入定义 4.1 得 $\{L_z,H\}=p_y\frac{p_x}{m}+y\frac{V'(r)x}{r}-\frac{p_xp_y}{m}-x\frac{V'(r)y}{r}=0$。因 $L_z$ 不显含 $t$，由定理 4.1 知 $L_z$ 守恒。

## 相关页面

- [虚位移原理与分析静力学](virtual-work.md)：本页约束、理想约束与广义力的起点，含虚位移原理的完整证明与静力学应用。
- [线性方程组](../../math/ode/ode-systems.md)：相空间、轨线与线性化稳定性的数学工具，配合第 3 至 5 节使用。
- [物理](../index.md)：父模块索引，给出经典力学在物理模块中的位置与阅读顺序。

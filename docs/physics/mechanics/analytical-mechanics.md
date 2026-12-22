# 拉格朗日力学与哈密顿正则形式

牛顿力学先分析受力再解矢量方程，遇到约束还要引入未知的约束力。分析力学改用广义坐标吸收完整约束，由一个标量函数写出运动方程，再经勒让德变换得到一阶正则方程，并用泊松括号与对称性读出守恒量。本页沿约束、拉格朗日方程、正则方程、泊松括号、诺特定理、变分原理、乘子、耗散、正则变换与哈密顿–雅可比这条十节链条推进，不重复[虚位移原理与分析静力学](virtual-work.md)的静力学证明与[中心力场与开普勒问题](central-force.md)的轨道求解。

!!! tip "前置与后续"
    - 前置：[虚位移原理与分析静力学](virtual-work.md) 与 [达朗贝尔原理与动静法](d-alembert.md) 提供约束、理想约束与虚位移。
    - 后续：[中心力场与开普勒问题](central-force.md) 与 [小振动与简正模](oscillations.md) 是拉格朗日/哈密顿方法的主要应用。

## 1. 约束、广义坐标与虚功

约束把 $3N$ 个直角坐标绑定成 $k$ 个方程，约束力正是维持这些方程的未知量。改用独立参数后，约束被吸进坐标，约束力在理想约束下自动退出虚功；以下均在惯性系中讨论，本节给出这条链条的起点。

!!! abstract "定义 1.1（完整约束、广义坐标与理想约束）"
    在惯性系 $Oxyz$ 中，记主动力为 $\boldsymbol F_i$、约束力为 $\boldsymbol N_i$。$N$ 个质点的坐标满足 $f_j(\boldsymbol r_1,\dots,\boldsymbol r_N,t)=0$（$j=1,\dots,k$）时称**完整约束**；不能积成有限方程的含速度约束称**非完整约束**。完整约束下取 $s=3N-k$ 个独立参数，使 $\boldsymbol r_i=\boldsymbol r_i(q_1,\dots,q_s,t)$，称**广义坐标**，$s$ 为**自由度**；固定 $t$ 的 $\delta\boldsymbol r_i=\sum_\alpha\frac{\partial\boldsymbol r_i}{\partial q_\alpha}\delta q_\alpha$ 称**虚位移**。若 $\sum_i\boldsymbol N_i\cdot\delta\boldsymbol r_i=0$，称**理想约束**；主动力的**广义力**为
    $$Q_\alpha=\sum_i\boldsymbol F_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha},\qquad \delta W=\sum_{\alpha=1}^sQ_\alpha\delta q_\alpha.$$

在理想约束下，平衡当且仅当各 $Q_\alpha=0$；证明与静力学应用见[虚位移原理与分析静力学](virtual-work.md)，本页只用它消去约束力。

## 2. 拉格朗日方程

把动能和势能都写成 $(q,\dot q)$ 的函数，无需知道约束力就能写出 $s$ 个二阶方程。本节从达朗贝尔–拉格朗日原理出发得到拉格朗日方程。

!!! abstract "定义 2.1（拉格朗日量与广义动量）"
    对具有普通势能 $V(q,t)$ 的系统，记动能为 $T$，令 $L(q,\dot q,t)=T-V$ 称**拉格朗日量**；与 $q_\alpha$ 共轭的**广义动量**为 $p_\alpha=\partial L/\partial\dot q_\alpha$。定常约束下 $T$ 是 $\dot q$ 的二次齐次函数。

!!! abstract "定理 2.1（拉格朗日方程）"
    在惯性系中，对受完整、理想约束且主动力有势的系统，真实轨道满足
    $$\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial L}{\partial q_\alpha}=0,\qquad \alpha=1,\dots,s.$$

??? note "推导"
    **要证**：上式。
    **已知**：（i）达朗贝尔–拉格朗日原理 $\sum_i(\boldsymbol F_i-m_i\boldsymbol a_i)\cdot\delta\boldsymbol r_i=0$；（ii）定义 1.1 的理想约束与虚位移。
    **第一步（投影到广义坐标）**：代入 $\delta\boldsymbol r_i=\sum_\alpha\frac{\partial\boldsymbol r_i}{\partial q_\alpha}\delta q_\alpha$ 并整理，得 $\sum_\alpha\big[Q_\alpha-\sum_im_i\boldsymbol a_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}\big]\delta q_\alpha=0$。
    **第二步（改写惯性项并取独立变分）**：用 $\sum_im_i\boldsymbol a_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}=\frac{\mathrm d}{\mathrm dt}\frac{\partial T}{\partial\dot q_\alpha}-\frac{\partial T}{\partial q_\alpha}$，由 $\delta q_\alpha$ 独立令括号为零；有势时 $Q_\alpha=-\partial V/\partial q_\alpha$，代入 $L=T-V$ 即得。
    **结论**：拉格朗日方程成立，约束力不再出现。$\square$

非保守主动力把方程右端换成广义力 $Q_\alpha$。

## 3. 哈密顿正则方程

拉格朗日方程是二阶的，处理初值问题时不便。把独立变量从 $(q,\dot q)$ 换成 $(q,p)$，方程降为一阶且 $q$ 与 $p$ 地位对称；代价是方程数目加倍。

!!! abstract "定义 3.1（勒让德变换、哈密顿量与相空间）"
    在 $\det(\partial^2L/\partial\dot q_\alpha\partial\dot q_\beta)\neq0$（使 $\dot q$ 可由 $(q,p,t)$ 反解）下定义
    $$H(q,p,t)=\sum_{\alpha=1}^sp_\alpha\dot q_\alpha-L\Big|_{q,\dot q(q,p,t)},$$
    称**哈密顿量**，这步变量替换称**勒让德变换**，$(q,p)$ 张成的 $2s$ 维空间称**相空间**。

!!! abstract "定理 3.1（哈密顿正则方程）"
    以 $(q,p)$ 为独立变量时，运动方程为
    $$\dot q_\alpha=\frac{\partial H}{\partial p_\alpha},\qquad \dot p_\alpha=-\frac{\partial H}{\partial q_\alpha}.$$

??? note "推导"
    **要证**：上述两式。
    **已知**：（i）定义 3.1 的 $p_\alpha=\partial L/\partial\dot q_\alpha$ 与反解条件；（ii）定理 2.1。
    **第一步（对 $H$ 求微分）**：$\mathrm dH=\sum_\alpha(\dot q_\alpha\mathrm dp_\alpha+p_\alpha\mathrm d\dot q_\alpha)-\sum_\alpha(\frac{\partial L}{\partial q_\alpha}\mathrm dq_\alpha+\frac{\partial L}{\partial\dot q_\alpha}\mathrm d\dot q_\alpha)-\frac{\partial L}{\partial t}\mathrm dt$；由（i）消去 $\mathrm d\dot q_\alpha$，由（ii）把 $\partial L/\partial q_\alpha$ 换成 $\dot p_\alpha$。
    **第二步（比较系数）**：得 $\mathrm dH=\sum_\alpha(\dot q_\alpha\mathrm dp_\alpha-\dot p_\alpha\mathrm dq_\alpha)-\frac{\partial L}{\partial t}\mathrm dt$，与 $\mathrm dH=\sum_\alpha(\frac{\partial H}{\partial q_\alpha}\mathrm dq_\alpha+\frac{\partial H}{\partial p_\alpha}\mathrm dp_\alpha)+\frac{\partial H}{\partial t}\mathrm dt$ 比较，得两式及 $\partial H/\partial t=-\partial L/\partial t$。
    **结论**：正则方程成立。$\square$

$H$ 不显含 $t$ 时 $\dot H=\partial H/\partial t=0$，故 $H$ 守恒；一般情形 $H\ne T+V$，只有定常保守系统才有 $H=T+V$。

## 4. 泊松括号

正则方程中的“求导”可以改写成代数运算，这个运算就是泊松括号。它把守恒判据变成括号是否为零，也使两个守恒量的括号仍为守恒量。

!!! abstract "定义 4.1（泊松括号）"
    对相空间上的函数 $u(q,p,t),v(q,p,t)$，定义
    $$\{u,v\}=\sum_{\alpha=1}^s\left(\frac{\partial u}{\partial q_\alpha}\frac{\partial v}{\partial p_\alpha}-\frac{\partial u}{\partial p_\alpha}\frac{\partial v}{\partial q_\alpha}\right).$$

!!! abstract "定理 4.1（时间演化与守恒判据）"
    对任意 $f(q,p,t)$，有 $\frac{\mathrm df}{\mathrm dt}=\frac{\partial f}{\partial t}+\{f,H\}$，且 $\{q_\alpha,p_\beta\}=\delta_{\alpha\beta}$（$\delta_{\alpha\beta}$ 为 Kronecker 符号）；若 $f$ 不显含 $t$，则 $f$ 守恒当且仅当 $\{f,H\}=0$。

??? note "证明"
    **要证**：时间演化式与守恒判据。
    **已知**：（i）正则方程（定理 3.1）；（ii）定义 4.1 与链式法则。
    **第一步（链式法则）**：$\frac{\mathrm df}{\mathrm dt}=\frac{\partial f}{\partial t}+\sum_\alpha(\frac{\partial f}{\partial q_\alpha}\dot q_\alpha+\frac{\partial f}{\partial p_\alpha}\dot p_\alpha)$。
    **第二步（代入正则方程）**：用（i）换掉 $\dot q_\alpha,\dot p_\alpha$，即得 $\frac{\mathrm df}{\mathrm dt}=\frac{\partial f}{\partial t}+\{f,H\}$；取 $f=q_\alpha,p_\beta$ 得基本括号；$\partial f/\partial t=0$ 时 $\dot f=\{f,H\}$，故判据成立。
    **结论**：正则方程与守恒判据都化成了括号运算。$\square$

括号反对称、对乘积满足莱布尼茨律并满足 $\{u,\{v,w\}\}+\{v,\{w,u\}\}+\{w,\{u,v\}\}=0$；因此若 $u,v$ 都不显含 $t$ 且 $\{u,H\}=\{v,H\}=0$，则 $\{u,v\}$ 也守恒（泊松定理）。

## 5. 守恒律与对称性

某个坐标不出现时其共轭动量守恒，$L$ 不显含时间时能量守恒，这些守恒律都来自变量不出现的偶然性。诺特定理把这种偶然性推广为连续对称性：只要变换使 $L$ 只差全导数，就有一个守恒量。本页角动量记 $\boldsymbol L$，与拉格朗日量 $L$ 区分。

!!! abstract "定理 5.1（诺特定理，单参数情形）"
    设单参数变换 $q_\alpha\to q_\alpha+\epsilon h_\alpha(q,t)$ 使 $L\to L+\epsilon\frac{\mathrm dF}{\mathrm dt}$，则沿真实轨道
    $$C=\sum_{\alpha=1}^sp_\alpha h_\alpha-F$$
    为运动常数。平移给出动量守恒，转动给出角动量 $\boldsymbol L$ 的轴向分量守恒，若 $L$ 不显含 $t$，时间平移给出能量 $E=\sum_\alpha p_\alpha\dot q_\alpha-L$ 守恒。

??? note "证明"
    **要证**：$\dot C=0$。
    **已知**：（i）速度变分 $\delta\dot q_\alpha=\epsilon\dot h_\alpha$；（ii）$\delta L=\epsilon\sum_\alpha(\frac{\partial L}{\partial q_\alpha}h_\alpha+\frac{\partial L}{\partial\dot q_\alpha}\dot h_\alpha)=\epsilon\dot F$；（iii）定理 2.1 与 $p_\alpha=\partial L/\partial\dot q_\alpha$。
    **第一步（代入拉格朗日方程）**：由（iii）把 $\partial L/\partial q_\alpha$ 换成 $\dot p_\alpha$，得 $\frac1\epsilon\delta L=\sum_\alpha(\dot p_\alpha h_\alpha+p_\alpha\dot h_\alpha)=\frac{\mathrm d}{\mathrm dt}\sum_\alpha p_\alpha h_\alpha$。
    **第二步（与全导数合并）**：由（ii）$\frac1\epsilon\delta L=\dot F$，两式相减得 $\frac{\mathrm d}{\mathrm dt}(\sum_\alpha p_\alpha h_\alpha-F)=0$。
    **结论**：每个使 $L$ 只差全导数的连续变换给出一个守恒量。$\square$

若 $L$ 不显含某个 $q_\beta$（称**循环坐标**），取 $h_\beta=1$、$F=0$ 得循环积分 $p_\beta$ 守恒；时间平移取 $h_\alpha=\dot q_\alpha$、$F=L$，给出 $E=\sum_\alpha p_\alpha\dot q_\alpha-L$。

## 6. 哈密顿原理与变分

第 2 节从达朗贝尔原理得到拉格朗日方程；这里把作用量本身作为对象，说明真实轨道是作用量的驻值曲线。位形空间中的等时变分只动坐标，端点固定的条件决定边界项的处理方式。

!!! abstract "定义 6.1（作用量与哈密顿原理）"
    对拉格朗日量 $L(q,\dot q,t)$，定义**作用量** $S[q]=\int_{t_1}^{t_2}L(q,\dot q,t)\,\mathrm dt$。保持时间不变（$\delta t=0$）的变分称**等时变分**；在端点固定 $\delta q_\alpha(t_1)=\delta q_\alpha(t_2)=0$ 的等时变分中，真实轨道使 $\delta S=0$，称**哈密顿原理**；$\delta S=0$ 只保证驻值，不保证极小。

!!! abstract "定理 6.1（作用量的一阶变分）"
    对任意轨道与等时变分，
    $$\delta S=\int_{t_1}^{t_2}\sum_{\alpha=1}^s\left(\frac{\partial L}{\partial q_\alpha}-\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}\right)\delta q_\alpha\,\mathrm dt+\left[\sum_{\alpha=1}^s\frac{\partial L}{\partial\dot q_\alpha}\delta q_\alpha\right]_{t_1}^{t_2}.$$
    因此在端点固定的条件下，$\delta S=0$ 对一切允许变分成立当且仅当拉格朗日方程（定理 2.1）成立。

??? note "推导"
    **要证**：一阶变分公式及等价性。
    **已知**：$\delta q_\alpha$ 端点为零，$\delta\dot q_\alpha=\frac{\mathrm d}{\mathrm dt}\delta q_\alpha$，$L$ 二阶连续可微。
    **第一步（变分进积分号）**：$\delta S=\int_{t_1}^{t_2}\sum_\alpha(\frac{\partial L}{\partial q_\alpha}\delta q_\alpha+\frac{\partial L}{\partial\dot q_\alpha}\delta\dot q_\alpha)\mathrm dt$，再把 $\delta\dot q_\alpha$ 换成 $\frac{\mathrm d}{\mathrm dt}\delta q_\alpha$。
    **第二步（分部积分）**：对第二项分部积分，得 $\delta S=\int_{t_1}^{t_2}\sum_\alpha(\frac{\partial L}{\partial q_\alpha}-\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha})\delta q_\alpha\mathrm dt+\Big[\sum_\alpha\frac{\partial L}{\partial\dot q_\alpha}\delta q_\alpha\Big]_{t_1}^{t_2}$。
    **第三步（端点固定与独立性）**：端点固定使边界项为零；$\delta q_\alpha$ 在区间内独立，若某括号不为零可在小区间取 $\delta q_\alpha$ 使 $\delta S\neq0$，故 $\delta S=0$ 等价于括号为零。
    **结论**：哈密顿原理与拉格朗日方程等价。$\square$

## 7. 拉格朗日乘子与约束力

拉格朗日方程只保留位形的切向信息，约束力沿法向，因而全被投影掉。若想知道约束力，就解除约束、用多余坐标描述，并用乘子把约束重新写回方程。

!!! abstract "定义 7.1（拉格朗日乘子与第一类方程）"
    设系统受 $M$ 个完整约束 $f_\alpha(\boldsymbol r,t)=0$（$\alpha=1,\dots,M$），约束后自由度为 $s=3N-M$；解除它们后用 $s+M$ 个广义坐标描述，令 $L$ 用这些坐标表示，则运动方程与约束方程联立为（可由达朗贝尔–拉格朗日原理投影牛顿方程得到）
    $$\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_k}-\frac{\partial L}{\partial q_k}=\sum_{\alpha=1}^M\lambda_\alpha\frac{\partial f_\alpha}{\partial q_k},\qquad f_\alpha(q,t)=0\quad(\alpha=1,\dots,M),$$
    其中 $k=1,\dots,s+M$，$\lambda_\alpha$ 称**拉格朗日乘子**。约束力为
    $$\boldsymbol N_i=\sum_{\alpha=1}^M\lambda_\alpha\frac{\partial f_\alpha}{\partial\boldsymbol r_i},\qquad Q'_k=\sum_{\alpha=1}^M\lambda_\alpha\frac{\partial f_\alpha}{\partial q_k}.$$

联立后有 $s+2M$ 个方程，可解出 $s+M$ 个坐标与 $M$ 个乘子；乘子由运动与约束共同确定，正给出约束力。这组方程也称第一类拉格朗日方程。非完整约束的处理只需把 $\partial f_\alpha/\partial q_k$ 换成速度约束的系数，方程形式不变。

## 8. 速度相关势能与耗散

电磁力依赖速度，摩擦也依赖速度却不来自势能。前一类可把速度依赖装进广义势能，拉格朗日方程形式不变；后一类则用耗散函数在方程左端添上阻力项。

!!! abstract "定义 8.1（广义势能与耗散函数）"
    若存在 $U(\boldsymbol r,\dot{\boldsymbol r},t)$ 使主动力 $\boldsymbol F=-\frac{\partial U}{\partial\boldsymbol r}+\frac{\mathrm d}{\mathrm dt}\frac{\partial U}{\partial\dot{\boldsymbol r}}$，称 $U$ 为**广义势能**；令 $L=T-U$，拉格朗日方程保持定理 2.1 的形式（直接代入拉格朗日方程的广义形式即可验证），广义动量 $p_\alpha=\partial T/\partial\dot q_\alpha-\partial U/\partial\dot q_\alpha$ 比机械动量多出 $-\partial U/\partial\dot q_\alpha$。对阻力 $\boldsymbol F_a^D=-g_a(v_a)\hat{\boldsymbol v}_a$（$g_a>0$，$\hat{\boldsymbol v}_a=\boldsymbol v_a/v_a$）定义**耗散函数** $\mathcal F=\sum_a\int_0^{v_a}g_a(z)\,\mathrm dz$，广义耗散力 $D_\alpha=-\partial\mathcal F/\partial\dot q_\alpha$；$g_a=\beta_av_a$（黏滞阻力）时 $\mathcal F=\frac12\sum_a\beta_av_a^2$，称**瑞利函数**。

!!! abstract "定理 8.1（耗散系统的运动方程）"
    主动力含广义势能 $U$ 与阻力时，运动方程为
    $$\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial L}{\partial q_\alpha}+\frac{\partial\mathcal F}{\partial\dot q_\alpha}=0,\qquad \alpha=1,\dots,s.$$
    对瑞利函数，阻力功率 $\sum_a\boldsymbol F_a^D\cdot\boldsymbol v_a=-2\mathcal F$，故 $2\mathcal F$ 量度能量减少速率。

??? note "推导"
    **要证**：耗散方程。
    **已知**：$\boldsymbol F_a^D=-g_a\hat{\boldsymbol v}_a$；$\frac{\partial\boldsymbol v_a}{\partial\dot q_\alpha}=\frac{\partial\boldsymbol r_a}{\partial q_\alpha}$；广义势能已并入 $L$。
    **第一步（投影阻力）**：$D_\alpha=\sum_a\boldsymbol F_a^D\cdot\frac{\partial\boldsymbol r_a}{\partial q_\alpha}=-\sum_ag_a(v_a)\frac{\partial v_a}{\partial\dot q_\alpha}=-\frac{\partial\mathcal F}{\partial\dot q_\alpha}$。
    **第二步（合并方程）**：拉格朗日方程的广义形式给出 $\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial L}{\partial q_\alpha}=D_\alpha$，代入第一步即得；$g_a=\beta_av_a$ 时 $\sum_a\boldsymbol F_a^D\cdot\boldsymbol v_a=-\sum_a\beta_av_a^2=-2\mathcal F$。
    **结论**：耗散力由 $\mathcal F$ 的偏导给出，运动方程多一项 $+\partial\mathcal F/\partial\dot q_\alpha$。$\square$

$\mathcal F$ 的量纲是功率，$\partial\mathcal F/\partial\dot q_\alpha$ 与广义力 $Q_\alpha$ 同量纲；$U$ 含速度时 $p_\alpha$ 不再等于机械动量。电磁场中取 $U=e(\phi-\boldsymbol v\cdot\boldsymbol A)$（电荷 $e$，标势 $\phi$、矢势 $\boldsymbol A$），则 $L=\frac12m\boldsymbol v^2+e\boldsymbol v\cdot\boldsymbol A-e\phi$，$p=m\boldsymbol v+e\boldsymbol A$。

## 9. 正则变换与生成函数

正则方程对 $q$ 与 $p$ 完全对称，因此可以同时变换二者。若变换后新哈密顿量更简单（甚至为零），运动就化为代数关系；正则变换的判据是保持泊松括号，生成函数则给出具体构造。

!!! abstract "定义 9.1（正则变换）"
    记 $\xi=(q_1,\dots,q_s,p_1,\dots,p_s)$、$\eta=(Q_1,\dots,Q_s,P_1,\dots,P_s)$。把 $H(\xi,t)$ 用新变量表示为 $K(\eta,t)=H(\xi(\eta,t),t)$；若对任意 $H$，变换 $\eta=\eta(\xi,t)$ 后的变量仍满足正则方程 $\dot Q_i=\partial K/\partial P_i$、$\dot P_i=-\partial K/\partial Q_i$，称该变换为**正则变换**。

!!! abstract "定义 9.2（生成函数与四类变换）"
    若存在 $F$ 使
    $$\sum_i(p_i\,\mathrm dq_i-P_i\,\mathrm dQ_i)+(K-H)\,\mathrm dt=\mathrm dF,$$
    称 $F$ 为**生成函数**。按独立变量配对，四类生成函数给出
    $$F_1(q,Q,t):\ p_i=\frac{\partial F_1}{\partial q_i},\ P_i=-\frac{\partial F_1}{\partial Q_i};\qquad F_2(q,P,t):\ p_i=\frac{\partial F_2}{\partial q_i},\ Q_i=\frac{\partial F_2}{\partial P_i},$$
    $$F_3(p,Q,t):\ q_i=-\frac{\partial F_3}{\partial p_i},\ P_i=-\frac{\partial F_3}{\partial Q_i};\qquad F_4(p,P,t):\ q_i=-\frac{\partial F_4}{\partial p_i},\ Q_i=\frac{\partial F_4}{\partial P_i},$$
    四种情形均有 $K=H+\partial F/\partial t$。

正则变换的等价判据是保持基本泊松括号：$\{Q_i,Q_j\}_{q,p}=\{P_i,P_j\}_{q,p}=0$、$\{Q_i,P_j\}_{q,p}=\delta_{ij}$（下标 $q,p$ 表示对旧变量求括号）；这可由定义 9.2 的微分关系直接验证。

## 10. 哈密顿–雅可比方程

再取第二类生成函数 $S(q,P,t)$ 并令新哈密顿量 $K=0$，新变量便全是运动常数，所有运动信息都装进 $S$。把 $K=0$ 写成关于 $S$ 的偏微分方程，就得到哈密顿–雅可比方程。

!!! abstract "定义 10.1（哈密顿–雅可比方程与主函数）"
    取第二类生成函数 $S(q,P,t)$ 并令 $K=0$，由定义 9.2 的 $K=H+\partial S/\partial t$ 得
    $$\frac{\partial S}{\partial t}+H\left(q,\frac{\partial S}{\partial q},t\right)=0,$$
    此一阶偏微分方程称**哈密顿–雅可比方程**（下称 H-J 方程）。它含 $s+1$ 个自变量，含 $s+1$ 个任意常数的解 $S(q,P,t)$ 称**完全积分**；略去不出现在导数中的可加常数，其余 $s$ 个常数记作 $P_1,\dots,P_s$，称 $S$ 为**哈密顿主函数**，并要求 $\det(\partial^2S/\partial q_i\partial P_j)\neq0$。

!!! abstract "定理 10.1（雅可比定理）"
    若 $S(q,P,t)$ 是 H-J 方程的非退化完全积分，则由
    $$\frac{\partial S}{\partial P_i}=b_i,\qquad p_i=\frac{\partial S}{\partial q_i}\qquad(i=1,\dots,s)$$
    解出的 $q_i(t),p_i(t)$ 满足正则方程（定理 3.1），其中 $P_i,b_i$ 为 $2s$ 个积分常数。

??? note "证明"
    **要证**：$\dot q_i=\partial H/\partial p_i$，$\dot p_i=-\partial H/\partial q_i$。
    **已知**：（i）$S$ 满足 H-J 方程；（ii）$b_i=\partial S/\partial P_i$ 不随时间变；（iii）$\det(\partial^2S/\partial q_i\partial P_j)\neq0$。
    **第一步（对 $b_i$ 求导）**：$\frac{\partial^2S}{\partial P_i\partial t}+\sum_j\frac{\partial^2S}{\partial P_i\partial q_j}\dot q_j=0$；对 H-J 方程求 $P_i$ 偏导，得 $\frac{\partial^2S}{\partial P_i\partial t}+\sum_j\frac{\partial H}{\partial p_j}\frac{\partial^2S}{\partial P_i\partial q_j}=0$。
    **第二步（相减用非退化）**：两式相减得 $\sum_j\frac{\partial^2S}{\partial P_i\partial q_j}(\dot q_j-\frac{\partial H}{\partial p_j})=0$，由非退化条件得 $\dot q_j=\partial H/\partial p_j$。
    **第三步（求 $\dot p$）**：对 $p_i=\partial S/\partial q_i$ 求时间导数，得 $\dot p_i=\frac{\partial^2S}{\partial q_i\partial t}+\sum_j\frac{\partial^2S}{\partial q_i\partial q_j}\dot q_j$；对 H-J 方程求 $q_i$ 偏导，得 $\frac{\partial^2S}{\partial q_i\partial t}+\frac{\partial H}{\partial q_i}+\sum_j\frac{\partial H}{\partial p_j}\frac{\partial^2S}{\partial q_i\partial q_j}=0$。用第二步的 $\dot q_j=\partial H/\partial p_j$ 代入第一式，与第二式比较，即得 $\dot p_i=-\partial H/\partial q_i$。
    **结论**：解正则方程化为求 H-J 方程的一个完全积分。$\square$

$H$ 不显含 $t$ 时取 $S=W(q)-Et$，H-J 方程降为 $H(q,\partial W/\partial q)=E$，$W$ 称**哈密顿特征函数**；若 $H=\sum_iH_i(q_i,p_i)$，则进一步化为 $s$ 个常微分方程。

## 例题

!!! example "例 2.1（单摆的拉格朗日方程与小振动）"
    质量 $m=1\,\mathrm{kg}$、摆长 $l=1\,\mathrm m$ 的单摆，取摆线与铅直向下的夹角 $\theta$ 为广义坐标，从 $\theta_0=5^\circ$ 静止释放，取 $g=9.8\,\mathrm{m/s^2}$。写出 $L$、运动方程与小振动周期。

??? note "解答"
    在悬点固定的惯性系中，取悬点为势能零点、铅直向下为 $\theta=0$ 的方向。摆球速度大小为 $l\dot\theta$，故
    $$L=\frac12ml^2\dot\theta^2+mgl\cos\theta,\qquad p_\theta=ml^2\dot\theta.$$
    由定理 2.1，$\frac{\mathrm d}{\mathrm dt}(ml^2\dot\theta)=-mgl\sin\theta$，即 $\ddot\theta+\frac gl\sin\theta=0$。小角下 $\sin\theta\approx\theta$，得 $\ddot\theta+\frac gl\theta=0$，$\omega=\sqrt{g/l}$，周期 $2\pi\sqrt{l/g}\approx2.0\,\mathrm s$。
    $\theta_0=5^\circ\approx0.087\,\mathrm{rad}\ll1$，小角近似适用；$\theta$ 不是循环坐标，$p_\theta$ 不守恒；$L$ 不显含 $t$ 且约束定常，能量 $E=\dot\theta p_\theta-L=\frac12ml^2\dot\theta^2-mgl\cos\theta$ 守恒。量纲上 $\sqrt{l/g}$ 为时间。

!!! example "例 7.1（斜面上纯滚圆盘的约束力）"
    质量 $m=1\,\mathrm{kg}$、半径 $R=0.2\,\mathrm m$ 的均质圆盘沿倾角 $\theta=30^\circ$ 的斜面纯滚动，取 $g=9.8\,\mathrm{m/s^2}$。取盘心沿斜面向下的坐标 $x$ 与绕盘心顺时针转角 $\varphi$，接触点无滑动给出 $f=x-R\varphi=0$。用乘子法求约束力。

??? note "解答"
    在斜面固定的惯性系中，取沿斜面向下为 $x$ 正方向、顺时针为 $\varphi$ 正方向。解除纯滚动约束但保留接触，圆盘动能 $T=\frac12m\dot x^2+\frac14mR^2\dot\varphi^2$，势能 $V=-mgx\sin\theta$，故 $L=T-V$。由定义 7.1，$m\ddot x-mg\sin\theta=\lambda$、$\frac12mR^2\ddot\varphi=-\lambda R$；约束 $x=R\varphi$ 给出 $\ddot x=R\ddot\varphi$。解得
    $$\ddot x=\frac23g\sin\theta,\qquad \lambda=-\frac13mg\sin\theta.$$
    摩擦力 $Q'_x=\lambda$，大小为 $\frac13mg\sin\theta\approx1.63\,\mathrm N$、方向沿斜面向上。核对：去掉滚动约束（$\lambda=0$）时圆盘只平动，$\ddot x=g\sin\theta$；纯滚动时 $|\ddot x|<g\sin\theta$，势能一部分转为转动动能。

## 习题

1. 质量为 $m$ 的质点在均匀重力场中运动，取 $y$ 轴竖直向下；从原点以初速 $v_0$ 与 $x$ 轴成 $\theta_0$ 角抛出。写出 $L$、$p_x,p_y$、$H$ 与正则方程。
2. 设 $H=\boldsymbol p^2/(2m)+V(r)$，其中 $r=|\boldsymbol r|$、$\boldsymbol p=m\dot{\boldsymbol r}$；角动量 $\boldsymbol L=\boldsymbol r\times\boldsymbol p$，$L_z=xp_y-yp_x$。用定义 4.1 计算 $\{L_z,H\}$，并判断 $L_z$ 是否守恒。
3. 对一维谐振子 $H=\frac{p^2}{2m}+\frac12m\omega^2q^2$，作变换 $Q=\sqrt{m\omega}\,q$、$P=p/\sqrt{m\omega}$。验证它为正则变换，求 $K$，并写出 $Q$ 的方程。

??? note "习题答案"
    **1.** 取 $y$ 向下，$L=\frac12m(\dot x^2+\dot y^2)+mgy$，$p_x=m\dot x$、$p_y=m\dot y$，$H=\frac{p_x^2+p_y^2}{2m}-mgy$。由定理 3.1，$\dot x=p_x/m$、$\dot y=p_y/m$、$\dot p_x=0$、$\dot p_y=mg$；故 $p_x$ 守恒、$p_y=mg t$，与抛体运动一致。
    **2.** 写 $(q_1,q_2,q_3)=(x,y,z)$。$\partial L_z/\partial x=p_y$、$\partial L_z/\partial y=-p_x$、$\partial L_z/\partial p_x=-y$、$\partial L_z/\partial p_y=x$；$\partial H/\partial x=V'(r)x/r$、$\partial H/\partial y=V'(r)y/r$、$\partial H/\partial p_x=p_x/m$、$\partial H/\partial p_y=p_y/m$。代入定义 4.1 得 $\{L_z,H\}=p_y\frac{p_x}{m}+y\frac{V'(r)x}{r}-\frac{p_xp_y}{m}-x\frac{V'(r)y}{r}=0$。因 $L_z$ 不显含 $t$，由定理 4.1 知 $L_z$ 守恒。
    **3.** 一维情形 $\{Q,P\}_{q,p}=\frac{\partial Q}{\partial q}\frac{\partial P}{\partial p}-\frac{\partial Q}{\partial p}\frac{\partial P}{\partial q}=\sqrt{m\omega}\cdot\frac1{\sqrt{m\omega}}=1$，故为正则变换；反解得 $K=H=\frac\omega2(P^2+Q^2)$。正则方程给出 $\dot Q=\omega P$、$\dot P=-\omega Q$，故 $\ddot Q+\omega^2Q=0$。

## 相关页面

- [虚位移原理与分析静力学](virtual-work.md)：本页约束、理想约束与广义力的力学起点，含虚功原理的完整证明与静力学应用。
- [中心力场与开普勒问题](central-force.md)：用拉格朗日方程、泊松括号与哈密顿–雅可比方法处理平方反比力，是第 4、10 节的典型应用。
- [小振动与简正模](oscillations.md)：在稳定平衡点附近展开拉格朗日量，得到简正模；阻尼用第 8 节的耗散函数处理。
- [线性方程组](../../math/ode/ode-systems.md)：相空间、轨线与线性化稳定性，是本页正则方程与相流的数学工具。
- [物理](../index.md)：本模块总入口与阅读顺序。

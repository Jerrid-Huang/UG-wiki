# 拉格朗日力学与哈密顿正则形式

牛顿力学的做法是先分析受力、再解矢量方程，一遇约束就只能引入未知的约束力。分析力学把顺序倒过来：用广义坐标把约束消掉，只凭一个标量函数（拉格朗日函数）写出全部运动方程；再把广义速度换成广义动量，得到一阶且高度对称的正则方程；然后用泊松括号把运动方程、守恒量与对称性统一成一串代数恒等式。本页沿这条链展开十个环节：约束与广义坐标、拉格朗日方程、哈密顿正则方程、泊松括号、守恒律与对称性、哈密顿原理与变分、乘子与约束力、速度相关势能与耗散、正则变换与生成函数、哈密顿–雅可比方程。前置是矢量微积分、分部积分与多元函数的偏导。

!!! tip "前置与后续"
    - 前置：[虚位移原理](virtual-work.md) 与 [达朗贝尔原理](d-alembert.md) 提供约束与理想约束的概念；[数学物理方法](../../math/math-physics/index.md) 中的泛函与变分；[常微分方程](../../math/ode/ode-systems.md) 中的线性方程组与相平面。
    - 后续：[刚体运动学与定点转动](rigid-body.md) 把欧拉角当广义坐标；[中心力场运动](central-force.md) 与 [振动](oscillations.md) 是拉格朗日/哈密顿方法的应用；[形式体系与态矢量](../qm/formalism.md) 中的对易子是泊松括号的量子对应；[角动量与对称性](../qm/angular-momentum.md) 把转动对称性讲全。

## 1. 约束、广义坐标与虚功

约束把 $3N$ 个坐标绑定在一起，牛顿方程中的约束力正是为维持这些等式而出现的未知量。若能换个坐标把约束直接吸进参数里，约束力就再也不必出现——这是分析力学的第一个技术要点。

!!! abstract "定义 1.1（约束、完整约束与广义坐标）"
    若 $3N$ 个直角坐标必须满足 $k$ 个方程 $f_j(\mathbf r_1,\dots,\mathbf r_N,t)=0$（$j=1,\dots,k$），称**完整约束**（几何约束）；若约束只能写成含速度的微分关系而不能积成有限方程，称**非完整约束**。约束中不显含 $t$ 者称**定常约束**。在完整约束下可取 $s=3N-k$ 个独立参数 $q_1,\dots,q_s$ 使 $\mathbf r_i=\mathbf r_i(q_1,\dots,q_s,t)$，称**广义坐标**，$s$ 称**自由度**。在固定时刻与约束相容的无穷小位移 $\delta\mathbf r_i=\sum_\alpha\frac{\partial\mathbf r_i}{\partial q_\alpha}\delta q_\alpha$ 称**虚位移**；若约束力不做虚功 $\sum_i\mathbf N_i\cdot\delta\mathbf r_i=0$（光滑面、刚性杆、不可伸长的绳），称**理想约束**。

!!! abstract "定理 1.1（虚功与广义力的等价性）"
    设主动力 $\mathbf F_i$ 的总虚功为 $\delta W=\sum_i\mathbf F_i\cdot\delta\mathbf r_i$，则 $\delta W=\sum_{\alpha=1}^sQ_\alpha\delta q_\alpha$，其中 $Q_\alpha=\sum_i\mathbf F_i\cdot\frac{\partial\mathbf r_i}{\partial q_\alpha}$ 称**广义力**。在理想约束下，系统平衡当且仅当 $Q_1=\dots=Q_s=0$。

??? note "证明"
    **要证**：$\delta W=\sum_\alpha Q_\alpha\delta q_\alpha$，以及平衡与 $Q_\alpha=0$ 等价。

    **已知**：（i）$\mathbf r_i=\mathbf r_i(q,t)$ 与定义 1.1 的虚位移表达式；（ii）完整约束下 $\delta q_1,\dots,\delta q_s$ 可独立任取；（iii）理想约束的约束力虚功为零；（iv）虚功原理：平衡时各质点所受合力为零，故总虚功为零。

    **第一步（链式法则）**：把（i）代入虚功，交换求和次序得 $\delta W=\sum_i\mathbf F_i\cdot\sum_\alpha\frac{\partial\mathbf r_i}{\partial q_\alpha}\delta q_\alpha=\sum_\alpha Q_\alpha\delta q_\alpha$。

    **第二步（充分性）**：若 $Q_\alpha=0$ 对一切 $\alpha$ 成立，则对任意允许的虚位移 $\delta W=0$；反之若 $\delta W=0$ 对一切允许的虚位移成立，由（ii）取 $\delta q_\alpha\ne0$、其余为零，得 $Q_\alpha=0$。此时主动力沿每个广义方向都无分量，配合（iii）即平衡。

    **第三步（必要性）**：若平衡，由（iv）$\delta W=0$，再由第二步的后半段得 $Q_\alpha=0$。

    **结论**：$s$ 个独立的标量条件代替了 $3N$ 个矢量方程，约束力被消去。$\square$

## 2. 拉格朗日方程

把动能写成广义坐标与广义速度的函数，再用哈密顿原理（或达朗贝尔原理）就能得到与牛顿方程等价的 $s$ 个二阶方程。这一步的关键是：$T$ 中的虚速度用 $\delta\dot q_\alpha=\frac{\mathrm d}{\mathrm dt}\delta q_\alpha$ 与端点固定条件处理掉。

!!! abstract "定义 2.1（拉格朗日函数与广义动量）"
    对受保守力作用的系统，令 $L(q,\dot q,t)=T-V$，称**拉格朗日函数**，其中 $T$ 用广义坐标改写后是 $\dot q$ 的二次多项式 $T=T_2+T_1+T_0$（定常约束时只剩 $T_2$，$T_2$ 是 $\dot q$ 的二次齐次函数）。$p_\alpha=\frac{\partial L}{\partial\dot q_\alpha}$ 称与 $q_\alpha$ 共轭的**广义动量**。

!!! abstract "定理 2.1（拉格朗日方程）"
    对受完整、理想约束的保守系统，真实轨道满足

    $$\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial L}{\partial q_\alpha}=0,\qquad \alpha=1,\dots,s.$$

??? note "证明"
    **要证**：上式。

    **已知**：（i）哈密顿原理：真实轨道使作用量 $S=\int_{t_1}^{t_2}L\,\mathrm dt$ 取驻值，且端点处 $\delta q_\alpha(t_1)=\delta q_\alpha(t_2)=0$；（ii）$L$ 对 $(q,\dot q,t)$ 二阶连续可微，故变分与求导可交换、可分部积分；（iii）完整约束下区间内部的 $\delta q_\alpha$ 相互独立。

    **第一步（变分进积分号）**：$\delta S=\int_{t_1}^{t_2}\sum_\alpha\Big(\frac{\partial L}{\partial q_\alpha}\delta q_\alpha+\frac{\partial L}{\partial\dot q_\alpha}\delta\dot q_\alpha\Big)\mathrm dt$，其中由（ii）有 $\delta\dot q_\alpha=\frac{\mathrm d}{\mathrm dt}\delta q_\alpha$。

    **第二步（分部积分消去 $\delta\dot q$）**：对第二项分部积分，边界项含 $\delta q_\alpha(t_{1,2})$，由（i）为零，故

    $$\delta S=\int_{t_1}^{t_2}\sum_\alpha\Big(\frac{\partial L}{\partial q_\alpha}-\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}\Big)\delta q_\alpha\,\mathrm dt.$$

    **第三步（用独立性取系数为零）**：若某个括号在区间内某点不为零，由连续性它在一个小区间上有定号；取（iii）允许的 $\delta q_\alpha$ 只在该小区间内非零，则 $\delta S\ne0$，与（i）矛盾。故每个括号恒为零。

    **结论**：得拉格朗日方程，它与牛顿方程等价而无需知道约束力。$\square$

若主动力非保守、但虚功仍可写成 $\delta W=\sum_\alpha Q_\alpha\delta q_\alpha$，则把 $\frac{\partial V}{\partial q_\alpha}$ 换成 $-Q_\alpha$ 即可：$\frac{\mathrm d}{\mathrm dt}\frac{\partial T}{\partial\dot q_\alpha}-\frac{\partial T}{\partial q_\alpha}=Q_\alpha$；当 $Q_\alpha=-\partial V/\partial q_\alpha$ 时退化为定理 2.1。

!!! abstract "定理 2.2（循环积分与能量积分）"
    （1）若 $L$ 不显含某个 $q_\beta$（称**循环坐标**），则 $p_\beta$ 为运动常数。（2）令 $E=\sum_\alpha\dot q_\alpha\frac{\partial L}{\partial\dot q_\alpha}-L$，则 $\frac{\mathrm dE}{\mathrm dt}=-\frac{\partial L}{\partial t}$；特别地，若 $L$ 不显含 $t$ 且约束定常，则 $E=T+V$ 守恒。

??? note "证明"
    **要证**：（1）$\dot p_\beta=0$；（2）$\dot E=-\partial L/\partial t$，以及定常时 $E=T+V$。

    **已知**：（i）拉格朗日方程（定理 2.1）；（ii）欧拉齐次函数定理：若 $f$ 是变量的 $n$ 次齐次函数，则 $\sum_ix_i\partial f/\partial x_i=nf$；（iii）定常约束下 $T=T_2$（定义 2.1）。

    **第一步（循环积分）**：由（i）$\dot p_\beta=\frac{\partial L}{\partial q_\beta}=0$，即 $p_\beta$ 为常数。

    **第二步（求 $\dot E$）**：由（i）把 $\partial L/\partial q_\alpha$ 写成 $\dot p_\alpha$，得 $\dot L=\sum_\alpha\big(\dot p_\alpha\dot q_\alpha+p_\alpha\ddot q_\alpha\big)+\frac{\partial L}{\partial t}$；而 $\dot E=\sum_\alpha\big(\ddot q_\alpha p_\alpha+\dot q_\alpha\dot p_\alpha\big)-\dot L$，相减即 $\dot E=-\frac{\partial L}{\partial t}$。

    **第三步（认出能量）**：定常时 $\sum_\alpha\dot q_\alpha\frac{\partial L}{\partial\dot q_\alpha}=\sum_\alpha\dot q_\alpha\frac{\partial T}{\partial\dot q_\alpha}=2T$（由（ii）（iii）），故 $E=2T-(T-V)=T+V$。

    **结论**：$L$ 的每一个不显含的变量都换回一个守恒量，$E$ 的不显含 $t$ 换回能量守恒。$\square$

## 3. 哈密顿正则方程

拉格朗日方程是 $s$ 个二阶方程，二阶导数不易处理。若把独立变量从 $(q,\dot q)$ 换成 $(q,p)$，方程降为一阶；代价是方程数目翻倍，好处是 $q$ 与 $p$ 的地位变得完全对称。

!!! abstract "定义 3.1（勒让德变换与哈密顿函数）"
    在 $\det\big(\partial^2L/\partial\dot q_\alpha\partial\dot q_\beta\big)\ne0$（从而 $\dot q$ 可由 $(q,p,t)$ 反解）的前提下，令

    $$H(q,p,t)=\sum_{\alpha=1}^sp_\alpha\dot q_\alpha-L\Big|_{q,\,\dot q(q,p,t)},$$

    称 $H$ 为**哈密顿函数**，这步变量替换称**勒让德变换**。$(q,p)$ 张成的 $2s$ 维空间称**相空间**。

!!! abstract "定理 3.1（哈密顿正则方程）"
    以 $(q,p)$ 为独立变量时，运动方程为

    $$\dot q_\alpha=\frac{\partial H}{\partial p_\alpha},\qquad \dot p_\alpha=-\frac{\partial H}{\partial q_\alpha},\qquad \frac{\partial H}{\partial t}=-\frac{\partial L}{\partial t}.$$

??? note "证明"
    **要证**：上述三式。

    **已知**：（i）$p_\alpha=\partial L/\partial\dot q_\alpha$ 且 $\det(\partial p_\alpha/\partial\dot q_\beta)\ne0$，故 $\dot q$ 可解为 $(q,p,t)$ 的函数；（ii）拉格朗日方程 $\dot p_\alpha=\partial L/\partial q_\alpha$（定理 2.1）；（iii）$H$ 按定义 3.1 是 $(q,p,t)$ 的函数。

    **第一步（对定义式求微分）**：$\mathrm dH=\sum_\alpha\big(\dot q_\alpha\mathrm dp_\alpha+p_\alpha\mathrm d\dot q_\alpha\big)-\sum_\alpha\Big(\frac{\partial L}{\partial q_\alpha}\mathrm dq_\alpha+\frac{\partial L}{\partial\dot q_\alpha}\mathrm d\dot q_\alpha\Big)-\frac{\partial L}{\partial t}\mathrm dt$；由（i）$p_\alpha=\partial L/\partial\dot q_\alpha$，所有 $\mathrm d\dot q_\alpha$ 项相消。

    **第二步（代入拉格朗日方程）**：由（ii）$\frac{\partial L}{\partial q_\alpha}=\dot p_\alpha$，故 $\mathrm dH=\sum_\alpha\big(\dot q_\alpha\mathrm dp_\alpha-\dot p_\alpha\mathrm dq_\alpha\big)-\frac{\partial L}{\partial t}\mathrm dt$。

    **第三步（比较系数）**：另一方面由（iii）$\mathrm dH=\sum_\alpha\big(\frac{\partial H}{\partial q_\alpha}\mathrm dq_\alpha+\frac{\partial H}{\partial p_\alpha}\mathrm dp_\alpha\big)+\frac{\partial H}{\partial t}\mathrm dt$；$\mathrm dq,\mathrm dp,\mathrm dt$ 线性无关，逐项比较系数即得三式。

    **结论**：正则方程把 $2s$ 个二阶方程换成 $2s$ 个一阶方程，且形式对 $(q,p)$ 对称。$\square$

由于 $\mathrm dH/\mathrm dt=\partial H/\partial t$，若 $H$ 不显含 $t$ 则 $H$ 守恒；在定常保守情形 $H=E=T+V$（与定理 2.2 一致）。相空间的每个点给出一个确定状态，正则方程在相空间定义一族曲线，称**相流**；给定初值后轨道唯一。

!!! abstract "定理 3.2（刘维尔定理：相体积守恒）"
    设 $\dot z=(\dot q_1,\dots,\dot q_s,\dot p_1,\dots,\dot p_s)$ 由正则方程给出，$\mathcal D_t$ 是随相流演化的区域，则 $\frac{\mathrm d}{\mathrm dt}\mathrm{vol}(\mathcal D_t)=0$：相流不可压缩。

??? note "证明"
    **要证**：$\frac{\mathrm d}{\mathrm dt}\int_{\mathcal D_t}\mathrm dz=0$。

    **已知**：（i）正则方程（定理 3.1）；（ii）输运公式 $\frac{\mathrm d}{\mathrm dt}\int_{\mathcal D_t}f\,\mathrm dz=\int_{\mathcal D_t}\big(\partial_tf+f\,\nabla\cdot\dot z\big)\mathrm dz$；（iii）$H$ 二阶连续可微，混合偏导可交换。

    **第一步（取 $f=1$）**：由（ii），$\frac{\mathrm d}{\mathrm dt}\mathrm{vol}(\mathcal D_t)=\int_{\mathcal D_t}\nabla\cdot\dot z\,\mathrm dz$。

    **第二步（散度为零）**：由（i）$\nabla\cdot\dot z=\sum_\alpha\Big(\frac{\partial^2H}{\partial q_\alpha\partial p_\alpha}-\frac{\partial^2H}{\partial p_\alpha\partial q_\alpha}\Big)=0$，由（iii）两个混合偏导相等。

    **结论**：被积函数恒为零，故体积不随时间改变。$\square$

## 4. 泊松括号

正则方程可以用一个二元的运算写成，这个运算就是泊松括号。它的好处是把「求导」换成纯代数运算：守恒判据变成括号是否为零，而括号自身的恒等式又保证守恒量可以相互生成。

!!! abstract "定义 4.1（泊松括号）"
    对相空间上的函数 $u(q,p,t),v(q,p,t)$，定义

    $$[u,v]=\sum_{\alpha=1}^s\Big(\frac{\partial u}{\partial q_\alpha}\frac{\partial v}{\partial p_\alpha}-\frac{\partial u}{\partial p_\alpha}\frac{\partial v}{\partial q_\alpha}\Big).$$

!!! abstract "定理 4.1（运动方程与守恒判据）"
    对任意 $f(q,p,t)$ 有 $\frac{\mathrm df}{\mathrm dt}=\frac{\partial f}{\partial t}+[f,H]$；特别地 $\dot q_\alpha=[q_\alpha,H]$，$\dot p_\alpha=[p_\alpha,H]$。若 $f$ 不显含 $t$，则 $f$ 为运动常数当且仅当 $[f,H]=0$。

??? note "证明"
    **要证**：恒等式、两个特例与守恒判据。

    **已知**：（i）正则方程（定理 3.1）；（ii）定义 4.1；（iii）多元复合函数求导（链式法则）。

    **第一步（链式法则）**：由（iii）$\frac{\mathrm df}{\mathrm dt}=\frac{\partial f}{\partial t}+\sum_\alpha\big(\frac{\partial f}{\partial q_\alpha}\dot q_\alpha+\frac{\partial f}{\partial p_\alpha}\dot p_\alpha\big)$。

    **第二步（代入正则方程）**：由（i）把 $\dot q_\alpha,\dot p_\alpha$ 换掉，得 $\frac{\mathrm df}{\mathrm dt}=\frac{\partial f}{\partial t}+\sum_\alpha\big(\frac{\partial f}{\partial q_\alpha}\frac{\partial H}{\partial p_\alpha}-\frac{\partial f}{\partial p_\alpha}\frac{\partial H}{\partial q_\alpha}\big)=\frac{\partial f}{\partial t}+[f,H]$。

    **第三步（特例与判据）**：取 $f=q_\alpha$，由（ii）$[q_\alpha,H]=\frac{\partial H}{\partial p_\alpha}=\dot q_\alpha$；取 $f=p_\alpha$ 得 $[p_\alpha,H]=-\frac{\partial H}{\partial q_\alpha}=\dot p_\alpha$。若 $\partial f/\partial t=0$，则 $\dot f=[f,H]$，故 $\dot f\equiv0$ 当且仅当 $[f,H]=0$。

    **结论**：正则方程与守恒判据都化成了括号运算。$\square$

!!! abstract "定理 4.2（泊松括号的代数性质与泊松恒等式）"
    （1）$[u,v]=-[v,u]$；（2）对每个变元线性，且 $[u,vw]=[u,v]w+v[u,w]$；（3）$[q_\alpha,q_\beta]=[p_\alpha,p_\beta]=0$，$[q_\alpha,p_\beta]=\delta_{\alpha\beta}$；（4）**泊松恒等式**：$[u,[v,w]]+[v,[w,u]]+[w,[u,v]]=0$。

??? note "证明"
    **要证**：（1）（3）（4）（（2）由定义 4.1 的求导法则直接看出：括号对每个因子线性，对乘积按乘积法则作用）。

    **已知**：（i）定义 4.1；（ii）记 $\partial_\alpha=\partial/\partial q_\alpha$、$\bar\partial_\alpha=\partial/\partial p_\alpha$，则 $[u,v]=\sum_\alpha(\partial_\alpha u\,\bar\partial_\alpha v-\bar\partial_\alpha u\,\partial_\alpha v)$；（iii）乘积的求导法则；（iv）定义 $J(u,v,w)=[u,[v,w]]+[v,[w,u]]+[w,[u,v]]$。

    **第一步（反对称与基本括号）**：由（ii），交换 $u,v$ 时每一项变号，得（1）。取 $u=q_\alpha,v=q_\beta$，则 $\partial_\alpha u=\delta_{\alpha\alpha'}$ 而 $\bar\partial_\alpha u=0$，两项均为零；取 $u=q_\alpha,v=p_\beta$，则只剩 $\sum_{\alpha'}\delta_{\alpha\alpha'}\delta_{\beta\alpha'}=\delta_{\alpha\beta}$，同法得 $[p_\alpha,p_\beta]=0$，即（3）。

    **第二步（$J$ 对每个变元的乘法法则）**：由（1）（3），把 $[fu,v]=f[u,v]+u[f,v]$ 代入（iv）的三项，得 $J(fu,v,w)=fJ(u,v,w)+uJ(f,v,w)+$ 四个交叉项；这四个交叉项两两配成 $[w,u]\big([f,v]+[v,f]\big)$ 与 $[w,f]\big([u,v]+[v,u]\big)$，由（1）都为零。故 $J(fu,v,w)=fJ(u,v,w)+uJ(f,v,w)$。

    **第三步（多项式情形化为坐标三元组）**：反复用第二步（对第二、三个变元由 $J$ 的循环不变性同法可得）把 $u,v,w$ 拆成坐标函数的乘积，每次拆分总次数下降，最终 $J$ 是若干系数乘以形如 $J(q_\alpha,q_\beta,q_\gamma)$ 的组合；而坐标之间的括号都是常数，常数的括号为零，故这些项全为零，$J=0$。

    **第四步（光滑情形）**：$J$ 在某点的值只依赖 $u,v,w$ 在该点的二阶 jet（一阶与二阶偏导），而任一 jet 都可由坐标函数的多项式（Taylor 截断）精确复现，故由第三步得 $J=0$。

    **结论**：泊松恒等式成立，泊松括号因此构成一个李代数结构。$\square$

!!! abstract "定理 4.3（泊松定理）"
    若 $u,v$ 都不显含 $t$，且沿运动 $[u,H]=[v,H]=0$，则 $[u,v]$ 也不显含 $t$ 且沿运动守恒。

??? note "证明"
    **要证**：$\frac{\mathrm d}{\mathrm dt}[u,v]=0$。

    **已知**：（i）定理 4.1：若 $f$ 不显含 $t$ 则 $\dot f=[f,H]$；（ii）$u,v$ 不显含 $t$ 且 $[u,H]=[v,H]=0$；（iii）泊松恒等式（定理 4.2）。

    **第一步（对括号求时间导数）**：$[u,v]$ 由 $u,v$ 构成，不显含 $t$，由（i）$\frac{\mathrm d}{\mathrm dt}[u,v]=[[u,v],H]$。

    **第二步（用泊松恒等式）**：由（iii）取三元组 $(u,v,H)$，得 $[[u,v],H]+[[v,H],u]+[[H,u],v]=0$，故 $[[u,v],H]=-[[v,H],u]-[[H,u],v]$。由（ii）$[v,H]=0$ 且 $[H,u]=-[u,H]=0$，右端两项均为零。

    **结论**：$[u,v]$ 是运动常数；两个守恒量的括号给出第三个守恒量，无需再解方程。$\square$

## 5. 守恒律与对称性

定理 2.2 与定理 4.1 已经给出守恒律的判据，但它们都建立在「某个坐标不出现」这种偶然性上。诺特定理把这种偶然性换成对称性：拉格朗日函数在某个连续变换下不变，就有一个守恒量。

!!! abstract "定理 5.1（诺特定理，单参数情形）"
    设单参数变换 $q_\alpha\to q_\alpha+\epsilon h_\alpha(q,t)$ 使 $L\to L+\epsilon\frac{\mathrm dF}{\mathrm dt}$（相差一个全导数），则沿真实轨道

    $$C=\sum_{\alpha=1}^sp_\alpha h_\alpha-F$$

    为运动常数。

??? note "证明"
    **要证**：$\dot C=0$。

    **已知**：（i）$\delta q_\alpha=\epsilon h_\alpha$ 给出的速度变分为 $\delta\dot q_\alpha=\epsilon\dot h_\alpha$，由链式法则 $\delta L=\epsilon\sum_\alpha\big(\frac{\partial L}{\partial q_\alpha}h_\alpha+\frac{\partial L}{\partial\dot q_\alpha}\dot h_\alpha\big)$；（ii）由假设 $\delta L=\epsilon\dot F$；（iii）拉格朗日方程（定理 2.1）与 $p_\alpha=\partial L/\partial\dot q_\alpha$。

    **第一步（把 $\partial L/\partial q_\alpha$ 换成 $\dot p_\alpha$）**：由（iii），（i）中的 $\frac{\partial L}{\partial q_\alpha}$ 等于 $\dot p_\alpha$，于是 $\epsilon^{-1}\delta L=\sum_\alpha\big(\dot p_\alpha h_\alpha+p_\alpha\dot h_\alpha\big)=\frac{\mathrm d}{\mathrm dt}\sum_\alpha p_\alpha h_\alpha$。

    **第二步（与 $\dot F$ 合并）**：由（ii）$\epsilon^{-1}\delta L=\dot F$，两式相减得 $\frac{\mathrm d}{\mathrm dt}\big(\sum_\alpha p_\alpha h_\alpha-F\big)=0$。

    **结论**：每个使 $L$ 只差全导数的连续变换给出一个守恒量。$\square$

三种常见情形可以并成一张表：变换取空间平移得动量守恒，取转动得角动量守恒，取时间平移（$h_\alpha=\dot q_\alpha$、$F=L$）得能量守恒。

| 变换 | $h_\alpha$ | $F$ | 守恒量 |
| :--- | :--- | :--- | :--- |
| 沿 $x$ 方向平移 | $\delta_{\alpha x}$ | $0$ | $p_x$ |
| 绕 $z$ 轴转小角 | $\hat{\mathbf z}\times\mathbf r_\alpha$ 的分量 | $0$ | $L_z=\sum_\alpha(\mathbf r_\alpha\times\mathbf p_\alpha)_z$ |
| 时间平移 | $\dot q_\alpha$ | $L$ | $E=\sum_\alpha p_\alpha\dot q_\alpha-L$ |

## 6. 哈密顿原理与变分

第 2 节由哈密顿原理推出拉格朗日方程；这里把作用量本身作为对象，补上端点条件与相空间版本。位形空间中的变分只动坐标，相空间中的变分把坐标与动量暂时视为独立；两种驻值条件分别给出拉格朗日方程与正则方程。

!!! abstract "定义 6.1（作用量、等时变分与哈密顿原理）"
    取 $s$ 个广义坐标 $q=(q_1,\dots,q_s)$。泛函 $S[q]=\int_{t_1}^{t_2}L(q,\dot q,t)\,\mathrm dt$ 称**作用量**；保持时间不变（$\delta t=0$）的变分称**等时变分**。哈密顿原理只比较端点相同、即 $\delta q_\alpha(t_1)=\delta q_\alpha(t_2)=0$ 的轨道：真实轨道使 $\delta S=0$；$\delta S=0$ 只保证驻值，不保证极小。若改用相空间变量 $(q,p)$，相应泛函为

    $$S_H[q,p]=\int_{t_1}^{t_2}\Big(\sum_{\alpha=1}^sp_\alpha\dot q_\alpha-H(q,p,t)\Big)\mathrm dt,$$

    变分时取 $\delta q_\alpha(t_1)=\delta q_\alpha(t_2)=0$，而 $\delta p_\alpha$ 在区间内任意独立。

!!! abstract "定理 6.1（作用量的一阶变分）"
    对任意轨道 $q(t)$ 与等时变分 $\delta q(t)$，

    $$\delta S=\int_{t_1}^{t_2}\sum_{\alpha=1}^s\Big(\frac{\partial L}{\partial q_\alpha}-\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}\Big)\delta q_\alpha\,\mathrm dt+\Big[\sum_{\alpha=1}^s\frac{\partial L}{\partial\dot q_\alpha}\delta q_\alpha\Big]_{t_1}^{t_2}.$$

    因此，在端点变分为零的条件下，$\delta S=0$ 对一切允许变分成立当且仅当拉格朗日方程成立。

??? note "证明"
    **要证**：上述一阶变分公式及它与拉格朗日方程的等价性。

    **已知**：（i）$L$ 对 $(q,\dot q,t)$ 二阶连续可微，故变分与求导、积分可交换，且 $\delta\dot q_\alpha=\frac{\mathrm d}{\mathrm dt}\delta q_\alpha$；（ii）$\delta q_\alpha(t_1)=\delta q_\alpha(t_2)=0$；（iii）区间内部 $\delta q_\alpha$ 相互独立（完整约束已用广义坐标吸收）。

    **第一步（变分进积分号）**：由（i），$\delta S=\int_{t_1}^{t_2}\sum_\alpha\big(\frac{\partial L}{\partial q_\alpha}\delta q_\alpha+\frac{\partial L}{\partial\dot q_\alpha}\delta\dot q_\alpha\big)\mathrm dt$，并把 $\delta\dot q_\alpha$ 换成 $\frac{\mathrm d}{\mathrm dt}\delta q_\alpha$。

    **第二步（分部积分）**：对第二项分部积分，端点项保留：

    $$\delta S=\int_{t_1}^{t_2}\sum_\alpha\Big(\frac{\partial L}{\partial q_\alpha}-\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}\Big)\delta q_\alpha\,\mathrm dt+\Big[\sum_\alpha\frac{\partial L}{\partial\dot q_\alpha}\delta q_\alpha\Big]_{t_1}^{t_2}.$$

    **第三步（取系数为零）**：由（ii）端点项为零。若某个欧拉–拉格朗日括号在区间内某点非零，由连续性可在小邻域取只在该处非零的 $\delta q_\alpha$（其余为零），使 $\delta S\neq0$，与 $\delta S=0$ 矛盾；反之若各括号恒为零则 $\delta S=0$。故等价性成立。

    **结论**：$\delta S=0$ 的变分方程就是拉格朗日方程，而端点项正是端点条件进入变分问题的通道。$\square$

!!! abstract "定理 6.2（相空间形式的哈密顿原理）"
    设 $L=\sum_\alpha p_\alpha\dot q_\alpha-H$（$p$ 与 $\dot q$ 由勒让德变换互换）。相空间作用量 $S_H$ 取驻值、且 $\delta q_\alpha(t_1)=\delta q_\alpha(t_2)=0$、$\delta p_\alpha$ 任意独立，则

    $$\dot q_\alpha=\frac{\partial H}{\partial p_\alpha},\qquad \dot p_\alpha=-\frac{\partial H}{\partial q_\alpha},\qquad \alpha=1,\dots,s.$$

??? note "证明"
    **要证**：上述两式。

    **已知**：（i）$H$ 对 $(q,p,t)$ 二阶连续可微；（ii）$\delta q_\alpha,\delta p_\alpha$ 在区间内相互独立，端点只固定 $\delta q_\alpha$；（iii）等时变分使 $\delta\dot q_\alpha=\frac{\mathrm d}{\mathrm dt}\delta q_\alpha$；（iv）$L=\sum_\alpha p_\alpha\dot q_\alpha-H$。

    **第一步（取一阶变分）**：由（iv），$\delta S_H=\int_{t_1}^{t_2}\sum_\alpha\big(p_\alpha\delta\dot q_\alpha+\dot q_\alpha\delta p_\alpha-\frac{\partial H}{\partial q_\alpha}\delta q_\alpha-\frac{\partial H}{\partial p_\alpha}\delta p_\alpha\big)\mathrm dt$。

    **第二步（分部积分）**：由（iii），$\int\sum_\alpha p_\alpha\delta\dot q_\alpha\mathrm dt=\big[\sum_\alpha p_\alpha\delta q_\alpha\big]_{t_1}^{t_2}-\int\sum_\alpha\dot p_\alpha\delta q_\alpha\mathrm dt$；由（ii）端点项为零，于是

    $$\delta S_H=\int_{t_1}^{t_2}\sum_\alpha\Big[\Big(\dot q_\alpha-\frac{\partial H}{\partial p_\alpha}\Big)\delta p_\alpha-\Big(\dot p_\alpha+\frac{\partial H}{\partial q_\alpha}\Big)\delta q_\alpha\Big]\mathrm dt.$$

    **第三步（用独立性）**：由（ii），$\delta q_\alpha,\delta p_\alpha$ 任意，被积函数中各系数必须为零，即得两式。

    **结论**：位形空间的驻值条件给二阶拉格朗日方程，相空间的驻值条件给一阶正则方程；两者通过勒让德变换等价。$\square$

把 $L=T-U$ 代入对 $L$ 的变分导数，并用 $\partial\dot\boldsymbol r_i/\partial\dot q_\alpha=\partial\boldsymbol r_i/\partial q_\alpha$ 与 $\partial\dot\boldsymbol r_i/\partial q_\alpha=\frac{\mathrm d}{\mathrm dt}\frac{\partial\boldsymbol r_i}{\partial q_\alpha}$，可得

$$\frac{\delta L}{\delta q_\alpha}=\sum_{i=1}^N\big(\boldsymbol F_i-\dot\boldsymbol p_i\big)\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}.$$

在理想约束下 $\boldsymbol N_i\cdot\partial\boldsymbol r_i/\partial q_\alpha=0$，所以拉格朗日方程正是牛顿方程 $\boldsymbol F_i+\boldsymbol N_i-\dot\boldsymbol p_i=0$ 在 $s$ 个切向 $\partial\boldsymbol r_i/\partial q_\alpha$ 上的投影；反之这些投影不足以确定法向的 $\boldsymbol N_i$，这正是第 7 节乘子法的起点。


## 7. 拉格朗日乘子与第一类方程

第 2 节的拉格朗日方程只保留位形切向的信息，约束力沿法向，因此全被投影掉。要问约束力多大，就得把法向信息请回来：解除若干约束、用多余坐标描述，再引入乘子把约束重新写上。乘子既是待定系数，也正好是约束反力。

!!! abstract "定义 7.1（非完整约束的广义坐标形式与自由度）"
    设 $N$ 个质点受 $k$ 个完整约束，已用 $s=3N-k$ 个广义坐标 $q_\alpha$ 描述位形。若还有 $l$ 个速度线性的非完整约束 $\sum_{\alpha=1}^sA_{\beta\alpha}\dot q_\alpha+B_\beta=0$（$\beta=1,\dots,l$），则独立广义速度只有 $s-l$ 个，自由度数为 $s-l$；而位形仍需 $s$ 个广义坐标。不可由约束方程直接积分为 $f(q,t)=0$ 的速度关系才是非完整约束。

!!! abstract "定理 7.1（拉格朗日乘子与第一类方程）"
    设系统原有 $m$ 个约束 $f_\alpha(\boldsymbol r,t)=0$。解除它们后取 $s+m$ 个广义坐标 $q_1,\dots,q_{s+m}$，令 $L$ 用这些坐标表示。则运动方程与约束方程联立为

    $$\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_k}-\frac{\partial L}{\partial q_k}=\sum_{\alpha=1}^m\lambda_\alpha\frac{\partial f_\alpha}{\partial q_k},\quad k=1,\dots,s+m;\qquad f_\alpha(q,t)=0,\quad \alpha=1,\dots,m.$$

    其中 $\lambda_\alpha$ 称**拉格朗日乘子**；约束 $f_\alpha=0$ 给出的广义约束力与质点约束反力分别为

    $$Q'_k=\sum_{\alpha=1}^m\lambda_\alpha\frac{\partial f_\alpha}{\partial q_k},\qquad \boldsymbol N_i=\sum_{\alpha=1}^m\lambda_\alpha\frac{\partial f_\alpha}{\partial\boldsymbol r_i}.$$

    在直角坐标中，当约束不含速度时，乘子方程就是第一类拉格朗日方程 $m_i\boldsymbol a_i=\boldsymbol F_i+\sum_\alpha\lambda_\alpha\partial f_\alpha/\partial\boldsymbol r_i$；含速度线性项时再另乘乘子 $\mu_\beta$ 加上其系数项。

??? note "证明"
    **要证**：乘子方程及约束力公式。

    **已知**：（i）牛顿方程 $\boldsymbol F_i+\boldsymbol N_i-\dot\boldsymbol p_i=0$；（ii）解除后的约束力是相应约束超曲面的法向力 $\boldsymbol N_i=\sum_\alpha\lambda_\alpha\partial f_\alpha/\partial\boldsymbol r_i$；（iii）$\boldsymbol r_i=\boldsymbol r_i(q,t)$，虚位移满足 $\delta f_\alpha=\sum_k\frac{\partial f_\alpha}{\partial q_k}\delta q_k=0$；（iv）第 6 节的恒等式 $\frac{\delta L}{\delta q_k}=\big(\boldsymbol F-\dot\boldsymbol p\big)\cdot\frac{\partial\boldsymbol r}{\partial q_k}$。

    **第一步（投影牛顿方程）**：把（i）与 $\partial\boldsymbol r_i/\partial q_k$ 作点积并求和。由（iv）第一项为 $\frac{\partial L}{\partial q_k}-\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_k}$，第二项为 $Q'_k=\boldsymbol N_i\cdot\partial\boldsymbol r_i/\partial q_k$；两者相加为零，故 $\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_k}-\frac{\partial L}{\partial q_k}=Q'_k$。

    **第二步（用乘子写约束力）**：由（ii）与链式法则，$Q'_k=\sum_\alpha\lambda_\alpha\frac{\partial f_\alpha}{\partial\boldsymbol r_i}\cdot\frac{\partial\boldsymbol r_i}{\partial q_k}=\sum_\alpha\lambda_\alpha\frac{\partial f_\alpha}{\partial q_k}$。

    **第三步（联立计数）**：代入得乘子方程。它与 $m$ 个 $f_\alpha(q,t)=0$ 共 $s+2m$ 个方程，正好解出 $s+m$ 个坐标与 $m$ 个乘子；乘子由运动与约束共同确定，因而给出了约束力。

    **结论**：乘子法是“在位形法向投影”的记录；第 6 节丢掉的法向信息在这里以 $\lambda_\alpha$ 的形式回来。$\square$

!!! abstract "定理 7.2（罗兹方程）"
    设非完整约束如定义 7.1，令 $A_{\beta\alpha}=\sum_i\big(a_{\beta i}\frac{\partial x_i}{\partial q_\alpha}+b_{\beta i}\frac{\partial y_i}{\partial q_\alpha}+c_{\beta i}\frac{\partial z_i}{\partial q_\alpha}\big)$ 为原始速度约束 $\sum_i(a_{\beta i}\dot x_i+b_{\beta i}\dot y_i+c_{\beta i}\dot z_i)+d_\beta=0$ 用广义坐标改写后的系数。则运动方程为

    $$\frac{\mathrm d}{\mathrm dt}\frac{\partial T}{\partial\dot q_\alpha}-\frac{\partial T}{\partial q_\alpha}=Q_\alpha+\sum_{\beta=1}^l\lambda_\beta A_{\beta\alpha},\qquad \alpha=1,\dots,s,$$

    连同 $l$ 个约束方程 $\sum_\alpha A_{\beta\alpha}\dot q_\alpha+B_\beta=0$，可解出 $s$ 个 $q_\alpha$ 与 $l$ 个乘子 $\lambda_\beta$。这里 $Q_\alpha$ 是主动广义力；若主动力有势，$Q_\alpha=-\partial U/\partial q_\alpha$，可把 $T$ 换成 $L=T-U$。

??? note "推导"
    **要证**：罗兹方程。

    **已知**：（i）广义坐标下的达朗贝尔–拉格朗日方程 $\sum_\alpha\big\{Q_\alpha-\big[\frac{\mathrm d}{\mathrm dt}\frac{\partial T}{\partial\dot q_\alpha}-\frac{\partial T}{\partial q_\alpha}\big]\big\}\delta q_\alpha=0$；（ii）非完整约束对虚位移的限制 $\sum_\alpha A_{\beta\alpha}\delta q_\alpha=0$（$\beta=1,\dots,l$）；（iii）只有 $s-l$ 个 $\delta q_\alpha$ 独立。

    **第一步（乘子并入虚功）**：将（ii）中每个方程乘 $\lambda_\beta$ 后求和，再加到（i）上，得

    $$\sum_{\alpha=1}^s\Big\{Q_\alpha-\frac{\mathrm d}{\mathrm dt}\frac{\partial T}{\partial\dot q_\alpha}+\frac{\partial T}{\partial q_\alpha}+\sum_{\beta=1}^l\lambda_\beta A_{\beta\alpha}\Big\}\delta q_\alpha=0.$$

    **第二步（消去不独立变分）**：由（iii），任取 $s-l$ 个独立变分，并选 $l$ 个乘子使其余 $l$ 个系数为零；于是全部 $s$ 个括号均为零。

    **第三步（整理）**：移项即得罗兹方程；与约束方程联立，未知量与方程数同为 $s+l$。

    **结论**：罗兹方程是“乘子法 + 广义坐标”的合成；当 $l=0$ 时自动退化为第 2 节的拉格朗日方程。$\square$

## 8. 速度相关势能与耗散函数

主动力不一定是坐标的函数：洛伦兹力依赖速度，摩擦也依赖速度且不来自势能。前一类若能把“速度依赖”装进一个标量 $U(\boldsymbol r,\dot\boldsymbol r,t)$，拉格朗日方程仍原封不动；后一类则需另加耗散函数，方程右边多出一项阻力。

!!! abstract "定义 8.1（广义势能）"
    若存在 $U(\boldsymbol r,\dot\boldsymbol r,t)$ 使主动力写成 $\boldsymbol F=-\frac{\delta U}{\delta\boldsymbol r}:=-\frac{\partial U}{\partial\boldsymbol r}+\frac{\mathrm d}{\mathrm dt}\frac{\partial U}{\partial\dot\boldsymbol r}$，则称 $U$ 为**广义势能**；对应的广义主动力为 $Q_\alpha=-\frac{\delta U}{\delta q_\alpha}=-\frac{\partial U}{\partial q_\alpha}+\frac{\mathrm d}{\mathrm dt}\frac{\partial U}{\partial\dot q_\alpha}$。当 $U$ 不依赖速度时，上式退化为普通势能关系 $Q_\alpha=-\partial U/\partial q_\alpha$。

!!! abstract "定理 8.1（广义势能下的拉格朗日方程）"
    若主动力由广义势能 $U$ 给出、约束完整理想，则令 $L=T-U$ 后，第 2 节的拉格朗日方程仍成立：$\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial L}{\partial q_\alpha}=0$（$\alpha=1,\dots,s$）。

??? note "证明"
    **要证**：上式。

    **已知**：（i）$\boldsymbol F_i=-\delta U/\delta\boldsymbol r_i$ 且 $Q_\alpha=-\delta U/\delta q_\alpha$；（ii）理想约束使 $\boldsymbol N_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}=0$，而牛顿方程投影为 $\big(\boldsymbol F_i+\boldsymbol N_i-\dot\boldsymbol p_i\big)\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}=0$；（iii）对任意状态量 $F(\boldsymbol r,\dot\boldsymbol r,t)$ 有 $\frac{\delta F}{\delta q_\alpha}=\big(\frac{\partial F}{\partial\boldsymbol r_i}-\frac{\mathrm d}{\mathrm dt}\frac{\partial F}{\partial\dot\boldsymbol r_i}\big)\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}$。

    **第一步（对 $T$ 与 $U$ 分别用链式法则）**：由（iii）并注意 $T=\frac12\sum_i m_i\dot\boldsymbol r_i^2$ 不显含 $\boldsymbol r_i$，得 $\frac{\delta T}{\delta q_\alpha}=-\dot\boldsymbol p_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}$；对 $U$ 用（i）得 $\frac{\delta U}{\delta q_\alpha}=-\boldsymbol F_i\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}$。

    **第二步（合并并用约束投影）**：于是 $\frac{\delta L}{\delta q_\alpha}=\big(\boldsymbol F_i-\dot\boldsymbol p_i\big)\cdot\frac{\partial\boldsymbol r_i}{\partial q_\alpha}$；由（ii）与 $\boldsymbol N_i\cdot\partial\boldsymbol r_i/\partial q_\alpha=0$，该项为零，故 $\frac{\partial L}{\partial q_\alpha}-\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}=0$。

    **结论**：$U$ 依赖速度并不破坏方程形式；变化的是 $p_\alpha=\partial L/\partial\dot q_\alpha$ 里多出 $\partial U/\partial\dot q_\alpha$。$\square$

电磁场是一例：取标势 $\varphi$、矢势 $\boldsymbol A$，则 $U=e(\varphi-\boldsymbol v\cdot\boldsymbol A)$，于是

$$L=\frac12m\boldsymbol v^2+e\boldsymbol v\cdot\boldsymbol A-e\varphi,\qquad p_k=m\dot x_k+eA_k,\qquad h=\sum_k\dot x_kp_k-L=\frac12m\boldsymbol v^2+e\varphi.$$

$p_k$ 比机械动量多出“电磁动量” $eA_k$；$h$ 是能量函数，场不显含时间时守恒。作规范变换 $\varphi'=\varphi-\partial_t\psi$、$\boldsymbol A'=\boldsymbol A+\nabla\psi$ 时 $L'=L+e\frac{\mathrm d\psi}{\mathrm dt}$，故 $p'_k=p_k+e\frac{\partial\psi}{\partial x_k}$、$h'=h-e\frac{\partial\psi}{\partial t}$，而运动方程不变。

!!! abstract "定义 8.2（耗散函数与瑞利函数）"
    把主动力写成 $\boldsymbol F^p+\boldsymbol F^D$，其中 $\boldsymbol F^p$ 有广义势能，$\boldsymbol F^D$ 满足 $\boldsymbol F_a^D=-g_a(v_a)\hat\boldsymbol v_a$（$g_a>0$）。定义**耗散函数** $\mathcal F=\sum_{a=1}^n\int_0^{v_a}g_a(z)\,\mathrm dz=\mathcal F(q,\dot q,t)$；若 $g_a=\beta_av_a$（黏滞阻力），则 $\mathcal F=\frac12\sum_{a=1}^n\beta_av_a^2$，称**瑞利函数**。

!!! abstract "定理 8.2（耗散系统的运动方程）"
    广义耗散力为 $D_\alpha=-\partial\mathcal F/\partial\dot q_\alpha$；运动方程为 $\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial L}{\partial q_\alpha}+\frac{\partial\mathcal F}{\partial\dot q_\alpha}=0$（$\alpha=1,\dots,s$）。对瑞利函数还有 $\sum_a\boldsymbol F_a^D\cdot\boldsymbol v_a=-2\mathcal F$。

??? note "推导"
    **要证**：$D_\alpha=-\partial\mathcal F/\partial\dot q_\alpha$ 与耗散方程。

    **已知**：（i）$\boldsymbol F_a^D=-g_a(v_a)\hat\boldsymbol v_a$；（ii）$\frac{\partial\boldsymbol r_a}{\partial q_\alpha}=\frac{\partial\dot\boldsymbol r_a}{\partial\dot q_\alpha}=\frac{\partial\boldsymbol v_a}{\partial\dot q_\alpha}$；（iii）$\frac{\partial v_a}{\partial\dot q_\alpha}=\frac{\boldsymbol v_a}{v_a}\cdot\frac{\partial\boldsymbol v_a}{\partial\dot q_\alpha}$；（iv）广义势能部分与约束已并入 $L$，牛顿方程的切向投影为 $\frac{\delta L}{\delta q_\alpha}+D_\alpha=0$。

    **第一步（把力投影成广义力）**：$D_\alpha=\sum_a\boldsymbol F_a^D\cdot\frac{\partial\boldsymbol r_a}{\partial q_\alpha}=-\sum_ag_a\frac{\boldsymbol v_a}{v_a}\cdot\frac{\partial\boldsymbol v_a}{\partial\dot q_\alpha}=-\sum_ag_a\frac{\partial v_a}{\partial\dot q_\alpha}$。

    **第二步（认出偏导）**：由定义 8.2，$\frac{\partial\mathcal F}{\partial\dot q_\alpha}=\sum_ag_a(v_a)\frac{\partial v_a}{\partial\dot q_\alpha}$，故 $D_\alpha=-\frac{\partial\mathcal F}{\partial\dot q_\alpha}$。

    **第三步（代入运动方程）**：由（iv），$\frac{\delta L}{\delta q_\alpha}+D_\alpha=0$ 即 $\frac{\partial L}{\partial q_\alpha}-\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q_\alpha}-\frac{\partial\mathcal F}{\partial\dot q_\alpha}=0$；移项得定理中的方程。对瑞利函数，$-\sum_a\boldsymbol F_a^D\cdot\boldsymbol v_a=\sum_a\beta_av_a^2=2\mathcal F$。

    **结论**：耗散力由耗散函数的一个偏导给出，就像保守力由势能的偏导给出；$2\mathcal F$ 则量度能量减少速率。$\square$


## 9. 正则变换与生成函数

正则方程里 $q$ 与 $p$ 的地位对称，故可以同时变换二者。若能找到变换使新哈密顿函数更简单（甚至为零），就等于把运动积分出来。正则变换的判据是保持泊松括号结构；生成函数则给出具体构造。

!!! abstract "定义 9.1（正则变换）"
    在相空间上作可逆变换 $\eta=\eta(\xi,t)$，其中 $\xi=(q_1,\dots,q_s,p_1,\dots,p_s)$、$\eta=(Q_1,\dots,Q_s,P_1,\dots,P_s)$。把 $H(\xi,t)$ 用新变量表示为 $K(\eta,t)$。若 $\eta$ 仍满足正则方程 $\dot Q_i=\frac{\partial K}{\partial P_i}$、$\dot P_i=-\frac{\partial K}{\partial Q_i}$（$i=1,\dots,s$），则称该变换为**正则变换**，$K$ 称**新哈密顿函数**。

!!! abstract "定理 9.1（正则变换的判据）"
    记 $M=\partial\eta/\partial\xi$，并令 $\Omega=\begin{pmatrix}0&\mathbb 1\\-\mathbb 1&0\end{pmatrix}$。则以下三条件等价，任一成立即为正则变换：（1）基本括号不变 $[Q_i,Q_j]_\xi=[P_i,P_j]_\xi=0$、$[Q_i,P_j]_\xi=\delta_{ij}$；（2）任意力学量的括号不变 $[u,v]_\eta=[u,v]_\xi$；（3）辛条件 $M\Omega M^{\mathsf T}=\Omega$。

??? note "证明"
    **要证**：（1）$\Leftrightarrow$（3）$\Leftrightarrow$（2）。

    **已知**：（i）括号定义 $[u,v]=\sum_\alpha\left(\frac{\partial u}{\partial q_\alpha}\frac{\partial v}{\partial p_\alpha}-\frac{\partial u}{\partial p_\alpha}\frac{\partial v}{\partial q_\alpha}\right)$，且 $[\xi_\alpha,\xi_\beta]_\xi=\Omega_{\alpha\beta}$；（ii）$M$ 可逆，$M_{\alpha\rho}=\frac{\partial\eta_\alpha}{\partial\xi_\rho}$；（iii）链式法则 $\frac{\partial}{\partial\eta_\alpha}=\sum_\rho\frac{\partial\xi_\rho}{\partial\eta_\alpha}\frac{\partial}{\partial\xi_\rho}$。

    **第一步（基本括号就是辛条件）**：由（i）（ii），$[\eta_\alpha,\eta_\beta]_\xi=M_{\alpha\rho}\Omega_{\rho\sigma}M_{\beta\sigma}=(M\Omega M^{\mathsf T})_{\alpha\beta}$。取 $\eta=(Q,P)$ 即见（1）与（3）等价。

    **第二步（辛条件给括号不变性）**：由（3）左乘 $M^{-1}$、右乘 $(M^{\mathsf T})^{-1}$，得 $M^{-1}\Omega(M^{\mathsf T})^{-1}=\Omega$。对任意 $u,v$，由（iii）$\frac{\partial u}{\partial\eta}=\frac{\partial u}{\partial\xi}M^{-1}$，故 $[u,v]_\eta=\frac{\partial u}{\partial\eta}\Omega\left(\frac{\partial v}{\partial\eta}\right)^{\mathsf T}=\frac{\partial u}{\partial\xi}\Omega\left(\frac{\partial v}{\partial\xi}\right)^{\mathsf T}=[u,v]_\xi$。反向取 $u=\eta_\alpha,v=\eta_\beta$ 即从（2）回到（1）。

    **结论**：正则性只取决于变换的数学结构，与具体的 $H$ 无关；泊松括号、辛矩阵与基本括号三种说法是同一件事。$\square$

!!! abstract "定理 9.2（生成函数与四类变换）"
    正则变换等价于存在母函数 $F$ 使 $\sum_i(p_i\,\mathrm dq_i-P_i\,\mathrm dQ_i)+(K-H)\,\mathrm dt=\mathrm dF$。四类母函数给出

    $$\begin{aligned}
    F_1(q,Q,t):&\quad p_i=\frac{\partial F_1}{\partial q_i},\quad P_i=-\frac{\partial F_1}{\partial Q_i},\quad K=H+\frac{\partial F_1}{\partial t};\\
    F_2(q,P,t):&\quad p_i=\frac{\partial F_2}{\partial q_i},\quad Q_i=\frac{\partial F_2}{\partial P_i},\quad K=H+\frac{\partial F_2}{\partial t};\\
    F_3(p,Q,t):&\quad q_i=-\frac{\partial F_3}{\partial p_i},\quad P_i=-\frac{\partial F_3}{\partial Q_i},\quad K=H+\frac{\partial F_3}{\partial t};\\
    F_4(p,P,t):&\quad q_i=-\frac{\partial F_4}{\partial p_i},\quad Q_i=\frac{\partial F_4}{\partial P_i},\quad K=H+\frac{\partial F_4}{\partial t}.
    \end{aligned}$$

    四类之间由 $F_2=F_1+\sum_iP_iQ_i$、$F_3=F_1-\sum_ip_iq_i$、$F_4=F_1-\sum_ip_iq_i+\sum_iP_iQ_i$ 联系。

??? note "推导"
    **要证**：四类变换式。

    **已知**：（i）$p_i\,\mathrm dq_i-P_i\,\mathrm dQ_i+(K-H)\,\mathrm dt=\mathrm dF$；（ii）$F_1=F_1(q,Q,t)$ 且 $\mathrm dF_1=\frac{\partial F_1}{\partial q_i}\mathrm dq_i+\frac{\partial F_1}{\partial Q_i}\mathrm dQ_i+\frac{\partial F_1}{\partial t}\mathrm dt$；（iii）$F_2,F_3,F_4$ 与 $F_1$ 的勒让德关系。

    **第一步（第一类）**：比较（i）与（ii）中 $\mathrm dq_i,\mathrm dQ_i,\mathrm dt$ 的系数，得 $p_i=\frac{\partial F_1}{\partial q_i}$、$P_i=-\frac{\partial F_1}{\partial Q_i}$、$K=H+\frac{\partial F_1}{\partial t}$。

    **第二步（第二类）**：令 $F_2=F_1+\sum_iP_iQ_i$，由（i）得 $\mathrm dF_2=p_i\,\mathrm dq_i+\sum_iQ_i\,\mathrm dP_i+(K-H)\,\mathrm dt$；以 $(q,P,t)$ 为独立变量比较系数得 $p_i=\frac{\partial F_2}{\partial q_i}$、$Q_i=\frac{\partial F_2}{\partial P_i}$、$K=H+\frac{\partial F_2}{\partial t}$。

    **第三步（第三、四类）**：同理作 $F_3=F_1-\sum_ip_iq_i$ 与 $F_4=F_1-\sum_ip_iq_i+\sum_iP_iQ_i$，比较 $\mathrm dp_i$ 与 $\mathrm dQ_i$（或 $\mathrm dP_i$）的系数即得其余两行。

    **结论**：选母函数就是选独立变量；四种类型覆盖所有正则变换，母函数显含时间时新哈密顿函数多出 $\partial_tF$。$\square$

## 10. 哈密顿–雅可比方程

再走一步：取第二类母函数 $S(q,P,t)$，并要求新哈密顿函数 $K=0$。于是新变量全为运动常数，所有运动信息都装在 $S$ 里；把 $K=0$ 写成关于 $S$ 的偏微分方程，就是哈密顿–雅可比方程。

!!! abstract "定义 10.1（哈密顿–雅可比方程与主函数）"
    取第二类生成函数 $S(q,P,t)$，令新哈密顿函数为零，由定理 9.2 得 $K=H\big(q,\frac{\partial S}{\partial q},t\big)+\frac{\partial S}{\partial t}=0$，即

    $$\frac{\partial S}{\partial t}+H\Big(q,\frac{\partial S}{\partial q},t\Big)=0.$$

    这个一阶偏微分方程称**哈密顿–雅可比方程**，其解 $S$ 称**哈密顿主函数**。方程含 $s+1$ 个自变量 $(q_1,\dots,q_s,t)$，完全积分含 $s+1$ 个任意常数；其中可加常数不进入导数，可略去，其余 $s$ 个记作 $P_1,\dots,P_s$，并要求 $\det\big(\partial^2S/\partial q_i\partial P_j\big)\neq0$。

!!! abstract "定理 10.1（雅可比定理）"
    若 $S(q,P,t)$ 是上述完全积分且非退化条件成立，则取常数 $b_1,\dots,b_s$，由 $\frac{\partial S}{\partial P_i}=b_i$、$\frac{\partial S}{\partial q_i}=p_i$（$i=1,\dots,s$）解出的 $q_i$ 与 $p_i$ 随 $t$ 的演化满足正则方程，$P_i,b_i$ 即 $2s$ 个积分常数。

??? note "证明"
    **要证**：由两式定义的 $q_i(t),p_i(t)$ 满足 $\dot q_i=\partial H/\partial p_i$、$\dot p_i=-\partial H/\partial q_i$。

    **已知**：（i）$S$ 满足 H-J 方程 $\partial_tS+H(q,\partial_qS,t)=0$；（ii）$b_i$ 为常数且 $\partial S/\partial P_i=b_i$；（iii）$H$ 对各变量二阶连续可微；（iv）$\det(\partial^2S/\partial q_i\partial P_j)\neq0$。

    **第一步（对 $b_i$ 式求时间导数）**：由（ii），$\frac{\partial^2S}{\partial P_i\partial t}+\sum_j\frac{\partial^2S}{\partial P_i\partial q_j}\dot q_j=0$。

    **第二步（对 H-J 方程求 $P_i$ 偏导并相减）**：把 $p_j=\partial S/\partial q_j$ 代入，对 $P_i$ 求偏导得 $\frac{\partial^2S}{\partial P_i\partial t}+\sum_j\frac{\partial H}{\partial p_j}\frac{\partial^2S}{\partial P_i\partial q_j}=0$；与第一步相减得 $\sum_j\frac{\partial^2S}{\partial P_i\partial q_j}\big(\dot q_j-\frac{\partial H}{\partial p_j}\big)=0$。由（iv）该线性齐次方程组只有零解，故 $\dot q_j=\frac{\partial H}{\partial p_j}$。

    **第三步（求 $\dot p_i$）**：对 $p_i=\partial S/\partial q_i$ 求时间导数；对 H-J 方程求 $q_i$ 偏导得 $\frac{\partial^2S}{\partial q_i\partial t}+\frac{\partial H}{\partial q_i}+\sum_j\frac{\partial H}{\partial p_j}\frac{\partial^2S}{\partial q_i\partial q_j}=0$。两式合并，并代入第二步结果，得 $\dot p_i=-\frac{\partial H}{\partial q_i}$。

    **结论**：$2s$ 个积分常数就是 $P_i$ 与 $b_i$；解正则方程化为求 H-J 方程的一个完全积分。$\square$

!!! abstract "定理 10.2（特征函数与时间分离）"
    若 $H=H(q,p)$ 不显含 $t$，令 $S=W(q)-Et$，则 H-J 方程等价于 $H(q,\partial W/\partial q)=E$，称 $W$ 为**哈密顿特征函数**。若 $H=\sum_{i=1}^sH_i(q_i,p_i)$，则可取 $W=\sum_iW_i(q_i)$，其中每个 $H_i(q_i,\partial W_i/\partial q_i)=E_i$ 为常数，且 $\sum_iE_i=E$。

??? note "证明"
    **要证**：时间分离后的方程，以及可加分离形式。

    **已知**：（i）$H=H(q,p)$ 不显含 $t$；（ii）$S=W(q)-Et$；（iii）H-J 方程 $\partial_tS+H(q,\partial_qS)=0$；（iv）在可加分离情形 $H=\sum_iH_i(q_i,p_i)$。

    **第一步（代入时间分离式）**：由（ii）$\partial_tS=-E$、$\partial_qS=\partial_qW$，故 H-J 方程变为 $-E+H(q,\partial_qW)=0$，即 $H(q,\partial_qW)=E$。这将关于 $S(q,t)$ 的偏微分方程降为关于 $W(q)$ 的方程。

    **第二步（空间分离）**：由（iv），代入 $W=\sum_iW_i(q_i)$，得 $\sum_iH_i(q_i,\mathrm dW_i/\mathrm dq_i)=E$。各 $H_i$ 只依赖各自的 $q_i$，而 $q_i$ 相互独立，故每个 $H_i$ 都必须为常数 $E_i$，且 $\sum_iE_i=E$。

    **结论**：不显含时间的哈密顿量用特征函数 $W$ 求解，维数从 $s+1$ 降到 $s$；若 $H$ 可加，则进一步降为 $s$ 个常微分方程。$\square$


## 例题

!!! example "例 2.1（单摆的拉格朗日方程与能量）"
    质量为 $m$、摆长为 $l$ 的单摆，取摆线与铅直方向的夹角 $\theta$ 为广义坐标。写出 $L$、运动方程与能量积分，并求小振动频率。

??? note "解答"
    摆球位矢长 $l$，速度大小为 $l\dot\theta$，故 $T=\frac12ml^2\dot\theta^2$；取悬点为势能零点，$V=-mgl\cos\theta$，于是

    $$L=\tfrac12ml^2\dot\theta^2+mgl\cos\theta,\qquad p_\theta=ml^2\dot\theta.$$

    由定理 2.1，$\frac{\mathrm d}{\mathrm dt}(ml^2\dot\theta)=-mgl\sin\theta$，即 $\ddot\theta+\frac gl\sin\theta=0$。$L$ 不显含 $t$ 且约束定常，由定理 2.2 能量积分

    $$E=\dot\theta p_\theta-L=\tfrac12ml^2\dot\theta^2-mgl\cos\theta$$

    守恒。小角下 $\sin\theta\approx\theta$，得 $\ddot\theta+\frac gl\theta=0$，简谐频率 $\omega=\sqrt{g/l}$。这里 $\theta$ 是循环坐标吗？不是：$\theta$ 出现在 $\cos\theta$ 中，故 $p_\theta$ 不守恒——单摆的角动量随时间变化，正说明「坐标不出现」才是守恒的前提。

!!! example "例 3.1（中心力场的正则方程与循环坐标）"
    质量 $m$ 的质点在中心势 $V(r)$ 中运动，取极坐标 $(r,\varphi)$ 为广义坐标。求哈密顿函数与正则方程，并指出哪一个广义动量守恒。

??? note "解答"
    速度分量为 $\dot r$ 与 $r\dot\varphi$，故 $T=\frac12m(\dot r^2+r^2\dot\varphi^2)$，$L=T-V(r)$。广义动量为

    $$p_r=m\dot r,\qquad p_\varphi=mr^2\dot\varphi,$$

    由定义 3.1，$H=p_r\dot r+p_\varphi\dot\varphi-L=\frac{p_r^2}{2m}+\frac{p_\varphi^2}{2mr^2}+V(r)$（约束定常，故 $H=T+V$）。由定理 3.1，

    $$\dot r=\frac{p_r}{m},\quad \dot p_r=\frac{p_\varphi^2}{mr^3}-V'(r),\quad \dot\varphi=\frac{p_\varphi}{mr^2},\quad \dot p_\varphi=0.$$

    $\varphi$ 是循环坐标，$p_\varphi$ 守恒，且 $p_\varphi=mr^2\dot\varphi$ 正是角动量；于是问题化为 $r$ 的一维问题，等效势为 $V(r)+\frac{p_\varphi^2}{2mr^2}$，其中第二项就是离心势垒。由定理 4.1 也直接得到 $\dot p_\varphi=[p_\varphi,H]=-\partial H/\partial\varphi=0$。

!!! example "例 7.1（斜面上纯滚圆盘的约束力）"
    质量为 $m$、半径为 $R$ 的均质圆盘沿倾角为 $\alpha$ 的斜面纯滚动。取圆盘中心沿斜面向下的坐标 $x$ 与绕中心顺时针转角 $\theta$，接触点无滑动给出 $f=x-R\theta=0$。用乘子法求约束力。

??? note "解答"
    解除纯滚动约束但保留接触，圆盘动能 $T=\frac12m\dot x^2+\frac14mR^2\dot\theta^2$，势能 $U=-mgx\sin\alpha$，故 $L=\frac12m\dot x^2+\frac14mR^2\dot\theta^2+mgx\sin\alpha$。由定理 7.1，$\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot x}-\frac{\partial L}{\partial x}=\lambda\frac{\partial f}{\partial x}$ 与 $\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot\theta}-\frac{\partial L}{\partial\theta}=\lambda\frac{\partial f}{\partial\theta}$ 给出

    $$m\ddot x-mg\sin\alpha=\lambda,\qquad \frac12mR^2\ddot\theta=-\lambda R.$$

    约束 $x=R\theta$ 给出 $\ddot x=R\ddot\theta$。由第二式 $\lambda=-\frac12m\ddot x$，代入第一式得 $\ddot x=\frac23g\sin\alpha$，$\lambda=-\frac13mg\sin\alpha$。约束力 $Q'_x=\lambda\partial f/\partial x=\lambda$ 即摩擦力，大小为 $\frac13mg\sin\alpha$、方向沿斜面向上；圆盘质心加速度为无摩擦情形的 $2/3$。

!!! example "例 9.1（谐振子的作用量–角变量变换）"
    质量为 $m$、频率为 $\omega$ 的谐振子 $H=\frac{p^2}{2m}+\frac12m\omega^2q^2$。取第一类母函数 $F_1(q,Q)=\frac12m\omega q^2\cot Q$，求变换后的正则方程及其解。

??? note "解答"
    由定理 9.2 的第一种变换式，$p=\frac{\partial F_1}{\partial q}=m\omega q\cot Q$、$P=-\frac{\partial F_1}{\partial Q}=\frac12m\omega q^2\csc^2Q$。解得

    $$q=\sqrt{\frac{2P}{m\omega}}\sin Q,\qquad p=\sqrt{2m\omega P}\cos Q.$$

    于是 $H=\frac{p^2}{2m}+\frac12m\omega^2q^2=\omega P$，故取 $K=H=\omega P$。正则方程给出 $\dot Q=\frac{\partial K}{\partial P}=\omega$、$\dot P=0$，即 $Q=\omega t+Q_0$、$P=E/\omega$（$E$ 为能量）。代回得

    $$q(t)=\sqrt{\frac{2E}{m\omega^2}}\sin(\omega t+Q_0),\qquad p(t)=\sqrt{2mE}\cos(\omega t+Q_0).$$

    $Q$ 是角变量；$P=\oint p\,\mathrm dq/(2\pi)$ 是作用量变量，相轨道围成的面积 $\oint p\,\mathrm dq=2\pi E/\omega$。

!!! example "例 10.1（谐振子的哈密顿–雅可比分离变量）"
    用哈密顿–雅可比方程求一维谐振子 $H=\frac{p^2}{2m}+\frac12m\omega^2q^2$ 的运动，并与例 9.1 比较。

??? note "解答"
    因 $H$ 不显含 $t$，由定理 10.2 设 $S=W(q)-Et$，则 $\frac{1}{2m}\big(\frac{\mathrm dW}{\mathrm dq}\big)^2+\frac12m\omega^2q^2=E$，故 $\frac{\mathrm dW}{\mathrm dq}=\sqrt{2mE-m^2\omega^2q^2}$。由雅可比定理，$\frac{\partial S}{\partial E}=b$ 为常数：

    $$\frac{\partial S}{\partial E}=\int_0^q\frac{m\,\mathrm dq'}{\sqrt{2mE-m^2\omega^2q'^2}}-t=\frac1\omega\arcsin\Big(\sqrt{\frac{m\omega^2}{2E}}q\Big)-t=b.$$

    记 $t_0=-b$，解得

    $$q(t)=\sqrt{\frac{2E}{m\omega^2}}\sin\omega(t-t_0),\qquad p(t)=\sqrt{2mE}\cos\omega(t-t_0).$$

    结果与例 9.1 一致：$Q_0=-\omega t_0$。这里用能量 $E$ 作为新动量、用 $b=\partial S/\partial E$ 给出初始相位常数；H-J 方法把运动方程化成了对一个完全积分的求导。

## 习题

1. 一圆盘以恒定角速度 $\Omega$ 绕竖直轴转动，盘上有一条沿径向的光滑细杆，质量为 $m$ 的小环套在杆上、距轴 $r$。写出拉格朗日函数与运动方程，并说明 $T_0$ 项的作用。
2. 谐振子 $H=\frac{p^2}{2m}+\frac12m\omega^2q^2$：写出正则方程，求相轨迹方程与所围面积，并用定理 3.2 说明面积为什么不随时间改变。
3. 设 $H=\frac{\mathbf p^2}{2m}+V(r)$，$L_z=xp_y-yp_x$。用定义 4.1 计算 $[L_z,H]$，并由此说明 $L_z$ 守恒。
4. 带电粒子在电磁场中的广义势能：势为 $(\varphi,\boldsymbol A)$，场强 $\boldsymbol E=-\nabla\varphi-\partial_t\boldsymbol A$、$\boldsymbol B=\nabla\times\boldsymbol A$。写出 $L$、$p_k$ 与 $h$，并说明规范变换下 $L$、$p_k$、$h$ 的变化。
5. 对一维谐振子 $H=\frac{p^2}{2m}+\frac12m\omega^2q^2$，作变换 $Q=\sqrt{m\omega}\,q$、$P=p/\sqrt{m\omega}$。验证它是正则变换，求 $K(Q,P)$，并写出 $Q$ 的运动方程。

??? note "习题答案"
    **1.** 环的速度有径向分 $\dot r$ 与随盘转动的横向分 $\Omega r$，故 $T=\frac12m(\dot r^2+\Omega^2r^2)$，$V=0$，$L=\frac12m\dot r^2+\frac12m\Omega^2r^2$。由定理 2.1 得 $m\ddot r=m\Omega^2r$，即 $\ddot r=\Omega^2r$，解为 $r=A\mathrm e^{\Omega t}+B\mathrm e^{-\Omega t}$：环被甩向盘缘。$T_0=\frac12m\Omega^2r^2$ 在 $L$ 中带正号，进入方程后变成 $+m\Omega^2r$，正是旋转系中的离心力；注意此处约束非定常，$H\ne T+V$。

    **2.** 由定理 3.1，$\dot q=p/m$、$\dot p=-m\omega^2q$，消去 $p$ 得 $\ddot q=-\omega^2q$。由能量守恒 $E=\frac{p^2}{2m}+\frac12m\omega^2q^2$ 为常数，相轨迹是椭圆

    $$\frac{q^2}{2E/(m\omega^2)}+\frac{p^2}{2mE}=1,$$

    半轴为 $\sqrt{2E/(m\omega^2)}$ 与 $\sqrt{2mE}$，面积 $\pi\cdot\sqrt{2E/(m\omega^2)}\cdot\sqrt{2mE}=2\pi E/\omega$。由定理 3.2，任一族轨道围成的区域在相流演化下体积不变；这里每条轨道本身就是不动的闭合曲线，面积自然不变。

    **3.** 记 $(q_1,q_2,q_3)=(x,y,z)$，$H$ 只通过 $r$ 依赖坐标，故 $\partial H/\partial x=V'(r)x/r$，同理 $\partial H/\partial y=V'(r)y/r$，而 $\partial H/\partial p_x=p_x/m$。又 $\partial L_z/\partial x=p_y$、$\partial L_z/\partial y=-p_x$、$\partial L_z/\partial p_x=-y$、$\partial L_z/\partial p_y=x$，其余为零。代入定义 4.1：

    $$[L_z,H]=p_y\frac{p_x}{m}-p_x\frac{p_y}{m}+y\frac{V'(r)x}{r}-x\frac{V'(r)y}{r}=0.$$

    第一对项因 $\dot x=p_x/m$、$\dot y=p_y/m$ 相消，第二对项因 $\partial H/\partial x$ 与 $\partial H/\partial y$ 的对称形式相消。由定理 4.1（$L_z$ 不显含 $t$），$[L_z,H]=0$ 即 $L_z$ 守恒：中心力的各向同性对应角动量守恒。

    **4.** 取 $U=e(\varphi-\boldsymbol v\cdot\boldsymbol A)$，则 $L=T-U=\frac12m\boldsymbol v^2+e\boldsymbol v\cdot\boldsymbol A-e\varphi$，$p_k=m\dot x_k+eA_k$。直接计算 $h=\sum_k\dot x_kp_k-L=\frac12m\boldsymbol v^2+e\varphi$；它是能量函数，场不显含时间时守恒。规范变换 $\varphi'=\varphi-\partial_t\psi$、$\boldsymbol A'=\boldsymbol A+\nabla\psi$ 使 $U'=U-e\frac{\mathrm d\psi}{\mathrm dt}$，故 $L'=L+e\frac{\mathrm d\psi}{\mathrm dt}$，$p'_k=p_k+e\frac{\partial\psi}{\partial x_k}$，$h'=h-e\frac{\partial\psi}{\partial t}$：拉格朗日函数只差全导数，运动方程不变。

    **5.** 一维情形 $[Q,P]_{q,p}=\frac{\partial Q}{\partial q}\frac{\partial P}{\partial p}-\frac{\partial Q}{\partial p}\frac{\partial P}{\partial q}=\sqrt{m\omega}\cdot\frac{1}{\sqrt{m\omega}}=1$，故满足正则条件。反解 $q=Q/\sqrt{m\omega}$、$p=\sqrt{m\omega}P$，得 $K=H=\frac{\omega}{2}(P^2+Q^2)$。正则方程 $\dot Q=\frac{\partial K}{\partial P}=\omega P$、$\dot P=-\frac{\partial K}{\partial Q}=-\omega Q$，消去 $P$ 得 $\ddot Q+\omega^2Q=0$，故 $Q=A\cos\omega t+B\sin\omega t$，频率与原来的谐振子相同。

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：把三个欧拉角当广义坐标，用拉格朗日方程得到同一组欧拉方程，是本页方法在刚体上的落地。
- [中心力场运动](central-force.md)：用拉格朗日方程、泊松括号与哈密顿–雅可比方法处理平方反比力，是第 9、10 节的典型应用。
- [振动](oscillations.md)：谐振子的拉格朗日/哈密顿描述、阻尼与受迫振动是第 8 节与例题的直接延伸。
- [虚位移原理](virtual-work.md) 与 [达朗贝尔原理](d-alembert.md)：本页约束、理想约束与乘子法的力学起点。
- [形式体系与态矢量](../qm/formalism.md)：对易子 $[\hat q,\hat p]=\mathrm i\hbar$ 正是本页 $[q,p]=1$ 的量子版本，泊松括号到对易子的替换是正则量子化的入口。
- [角动量与对称性](../qm/angular-momentum.md)：定理 5.1 中「转动不变给出角动量守恒」在量子力学中的完整版本，包括角动量的谱与选择定则。
- [常微分方程](../../math/ode/ode-systems.md)：相平面、轨线与线性化稳定性，是本页相空间与正则方程的数学工具。
- [物理](../index.md)：本模块的总入口。

# 拉格朗日力学与哈密顿正则形式

牛顿力学的做法是先分析受力、再解矢量方程，一遇约束就只能引入未知的约束力。分析力学把顺序倒过来：用广义坐标把约束消掉，只凭一个标量函数（拉格朗日函数）写出全部运动方程；再把广义速度换成广义动量，得到一阶且高度对称的正则方程；最后用泊松括号把运动方程、守恒量与对称性统一成一串代数恒等式。本页给出这条链的五个环节：约束与广义坐标、拉格朗日方程、哈密顿正则方程、泊松括号、守恒律与对称性。前置是矢量微积分、分部积分与多元函数的偏导。

!!! tip "前置与后续"
    - 前置：[数学物理方法](../../math/math-physics/index.md) 中的泛函与变分、[常微分方程](../../math/ode/ode-systems.md) 中的线性方程组与相平面。
    - 后续：[刚体运动学与定点转动](rigid-body.md) 把欧拉角当广义坐标推导欧拉方程；[形式体系与态矢量](../qm/formalism.md) 中的对易子是本页泊松括号的量子对应。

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

## 习题

1. 一圆盘以恒定角速度 $\Omega$ 绕竖直轴转动，盘上有一条沿径向的光滑细杆，质量为 $m$ 的小环套在杆上、距轴 $r$。写出拉格朗日函数与运动方程，并说明 $T_0$ 项的作用。
2. 谐振子 $H=\frac{p^2}{2m}+\frac12m\omega^2q^2$：写出正则方程，求相轨迹方程与所围面积，并用定理 3.2 说明面积为什么不随时间改变。
3. 设 $H=\frac{\mathbf p^2}{2m}+V(r)$，$L_z=xp_y-yp_x$。用定义 4.1 计算 $[L_z,H]$，并由此说明 $L_z$ 守恒。

??? note "习题答案"
    **1.** 环的速度有径向分 $\dot r$ 与随盘转动的横向分 $\Omega r$，故 $T=\frac12m(\dot r^2+\Omega^2r^2)$，$V=0$，$L=\frac12m\dot r^2+\frac12m\Omega^2r^2$。由定理 2.1 得 $m\ddot r=m\Omega^2r$，即 $\ddot r=\Omega^2r$，解为 $r=A\mathrm e^{\Omega t}+B\mathrm e^{-\Omega t}$：环被甩向盘缘。$T_0=\frac12m\Omega^2r^2$ 在 $L$ 中带正号，进入方程后变成 $+m\Omega^2r$，正是旋转系中的离心力；注意此处约束非定常，$H\ne T+V$。

    **2.** 由定理 3.1，$\dot q=p/m$、$\dot p=-m\omega^2q$，消去 $p$ 得 $\ddot q=-\omega^2q$。由能量守恒 $E=\frac{p^2}{2m}+\frac12m\omega^2q^2$ 为常数，相轨迹是椭圆

    $$\frac{q^2}{2E/(m\omega^2)}+\frac{p^2}{2mE}=1,$$

    半轴为 $\sqrt{2E/(m\omega^2)}$ 与 $\sqrt{2mE}$，面积 $\pi\cdot\sqrt{2E/(m\omega^2)}\cdot\sqrt{2mE}=2\pi E/\omega$。由定理 3.2，任一族轨道围成的区域在相流演化下体积不变；这里每条轨道本身就是不动的闭合曲线，面积自然不变。

    **3.** 记 $(q_1,q_2,q_3)=(x,y,z)$，$H$ 只通过 $r$ 依赖坐标，故 $\partial H/\partial x=V'(r)x/r$，同理 $\partial H/\partial y=V'(r)y/r$，而 $\partial H/\partial p_x=p_x/m$。又 $\partial L_z/\partial x=p_y$、$\partial L_z/\partial y=-p_x$、$\partial L_z/\partial p_x=-y$、$\partial L_z/\partial p_y=x$，其余为零。代入定义 4.1：

    $$[L_z,H]=p_y\frac{p_x}{m}-p_x\frac{p_y}{m}+y\frac{V'(r)x}{r}-x\frac{V'(r)y}{r}=0.$$

    第一对项因 $\dot x=p_x/m$、$\dot y=p_y/m$ 相消，第二对项因 $\partial H/\partial x$ 与 $\partial H/\partial y$ 的对称形式相消。由定理 4.1（$L_z$ 不显含 $t$），$[L_z,H]=0$ 即 $L_z$ 守恒：中心力的各向同性对应角动量守恒。

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：把三个欧拉角当广义坐标，用拉格朗日方程得到同一组欧拉方程，是本页方法在刚体上的落地。
- [形式体系与态矢量](../qm/formalism.md)：对易子 $[\hat q,\hat p]=\mathrm i\hbar$ 正是本页 $[q,p]=1$ 的量子版本，泊松括号到对易子的替换是正则量子化的入口。
- [角动量与对称性](../qm/angular-momentum.md)：定理 5.1 中「转动不变给出角动量守恒」在量子力学中的完整版本，包括角动量的谱与选择定则。
- [常微分方程](../../math/ode/ode-systems.md)：相平面、轨线与线性化稳定性，是本页相空间与正则方程的数学工具。
- [物理](../index.md)：本模块的总入口。

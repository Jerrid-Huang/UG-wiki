# 形式体系与态矢量

量子力学区别于经典力学的第一步，是把“系统处于什么状态”从相空间的一个点改成复希尔伯特空间中的一个矢量。本页建立这套形式体系的五块基石：态矢量与叠加、厄米算符与谱分解、测量假设、不确定关系，以及由幺正演化给出的薛定谔方程。后面角动量、微扰与散射的全部计算，都只是这五块基石在不同对称性与不同哈密顿量下的展开。

!!! tip "前置与后续"
    前置：线性代数中的复向量空间、内积、厄米矩阵与酉矩阵；[波粒二象性与不确定关系](../quantum/wave-particle.md) 中的波函数统计诠释。后续：本页的算符语言直接用于[角动量与对称性](angular-momentum.md)与[定态微扰与散射](perturbation-scattering.md)；更接近波动力学的入门处理见[薛定谔方程与一维定态问题](../quantum/schrodinger.md)。

## 1. 态矢量与叠加原理

经典力学用位置与动量的一组数描述状态，量子力学则用一个复矢量描述。矢量本身不是波函数：波函数只是它在坐标表象下的分量。把态从具体表象中抽出来，叠加原理、测量与时间演化才能写成与表象无关的算符语句。

!!! abstract "定义 1.1（态矢量、内积与射线）"
    量子系统的**纯态**（pure state）由复希尔伯特空间 $\mathcal H$ 中的非零矢量 $|\psi\rangle$ 描述，称为**态矢量**（state vector）或 **ket**。每个 ket 有对偶的 bra $\langle\psi|$，内积 $\langle\phi|\psi\rangle$ 是复数并满足 $\langle\phi|\psi\rangle=\langle\psi|\phi\rangle^*$，范数记作 $\lVert|\psi\rangle\rVert=\sqrt{\langle\psi|\psi\rangle}$。归一化的 $|\psi\rangle$ 与 $e^{i\alpha}|\psi\rangle$（$\alpha\in\mathbb R$）描述同一物理态，二者构成一条**射线**（ray）。

!!! abstract "定义 1.2（正交归一基与完备性）"
    若矢量组 $\{|n\rangle\}$ 满足 $\langle m|n\rangle=\delta_{mn}$，且任意 $|\psi\rangle$ 都可写成 $|\psi\rangle=\sum_n c_n|n\rangle$，则称它为一组**正交归一基**（orthonormal basis），展开系数为 $c_n=\langle n|\psi\rangle$。等价的**完备性关系**（completeness relation）是
    
    $$\sum_n |n\rangle\langle n|=1.$$

**叠加原理**说的正是第一条假设中的线性性：若 $|\psi_1\rangle$ 与 $|\psi_2\rangle$ 都是可能的态，则 $\alpha|\psi_1\rangle+\beta|\psi_2\rangle$ 也是可能的态。它不是“系统同时处于两个态”这种经典式的无知，而是概率幅的线性叠加：干涉项来自 $|\alpha|^2$、$|\beta|^2$ 之外的交叉项 $2\operatorname{Re}(\alpha^*\beta\langle\psi_1|\psi_2\rangle)$，相位因此可以被实验观察到。

!!! abstract "命题 1.1（展开系数的统计解释）"
    设 $|\psi\rangle=\sum_n c_n|n\rangle$ 且 $\langle\psi|\psi\rangle=1$，则 $\sum_n|c_n|^2=1$；对任意 $|\phi\rangle=\sum_n d_n|n\rangle$，有 $\langle\phi|\psi\rangle=\sum_n d_n^*c_n$。

??? note "证明"
    **要证**：$\sum_n|c_n|^2=1$，且 $\langle\phi|\psi\rangle=\sum_n d_n^*c_n$。
    
    **已知**：$\langle m|n\rangle=\delta_{mn}$；$c_n=\langle n|\psi\rangle$，$d_n=\langle n|\phi\rangle$；$\langle\psi|\psi\rangle=1$。
    
    **第一步（把内积展开成系数）**：把 $|\psi\rangle=\sum_n c_n|n\rangle$ 代入 $\langle\psi|\psi\rangle$，利用 bra 的共轭线性与基的正交性：
    
    $$\langle\psi|\psi\rangle=\sum_{m,n}c_m^*c_n\langle m|n\rangle=\sum_n|c_n|^2.$$
    
    **第二步（归一化）**：由 $\langle\psi|\psi\rangle=1$ 即得 $\sum_n|c_n|^2=1$，故 $|c_n|^2$ 可以解释为概率。
    
    **第三步（两个态的 overlap）**：同理，
    
    $$\langle\phi|\psi\rangle=\sum_{m,n}d_m^*c_n\langle m|n\rangle=\sum_n d_n^*c_n.$$
    
    **结论**：系数模方构成归一化的概率分布，两个态的内积等于系数向量的厄米内积。$\square$

## 2. 算符与可观测量

测量一个物理量，实际上是在问“态在这个量的本征态上怎么分解”。可观测量因此必须是厄米的：厄米性保证本征值为实数，也保证不同结果对应的本征态正交。

!!! abstract "定义 2.1（线性算符、厄米算符与可观测量）"
    算符 $A$ 若满足 $A(\alpha|\psi\rangle+\beta|\phi\rangle)=\alpha A|\psi\rangle+\beta A|\phi\rangle$，称为**线性算符**。其**厄米共轭**（Hermitian adjoint）$A^\dagger$ 由 $\langle\phi|A\psi\rangle=\langle A^\dagger\phi|\psi\rangle$ 定义；当 $A=A^\dagger$ 时称 $A$ 为**厄米算符**（Hermitian operator）。量子力学假设每个可测量由厄米算符表示，称为**可观测量**（observable）。$A$ 在 $|\psi\rangle$ 中的**期望值**为 $\langle A\rangle_\psi=\langle\psi|A|\psi\rangle$。

!!! abstract "定理 2.1（厄米算符的谱与正交性）"
    设 $A=A^\dagger$。则 $A$ 的本征值全为实数；属于不同本征值的本征矢量相互正交；在有限维空间中，$A$ 的本征矢量可选取为一组正交归一基，从而有**谱分解**（spectral decomposition）
    
    $$A=\sum_a a\,|a\rangle\langle a|.$$

??? note "证明"
    **要证**：$A$ 的本征值为实数，不同本征值的本征矢量正交，且本征矢量可组成正交归一基。
    
    **已知**：$A|a\rangle=a|a\rangle$、$A|b\rangle=b|b\rangle$、$A=A^\dagger$；有限维厄米矩阵可酉对角化（线性代数谱定理）。
    
    **第一步（本征值为实数）**：由 $A=A^\dagger$，
    
    $$a\langle a|a\rangle=\langle a|A|a\rangle=\langle Aa|a\rangle=a^*\langle a|a\rangle,$$
    
    而 $\langle a|a\rangle>0$，故 $a=a^*$，即 $a\in\mathbb R$。
    
    **第二步（不同本征值的本征矢量正交）**：若 $a\ne b$，则
    
    $$b\langle a|b\rangle=\langle a|A|b\rangle=\langle Aa|b\rangle=a\langle a|b\rangle,$$
    
    移项得 $(b-a)\langle a|b\rangle=0$；因 $a\ne b$，故 $\langle a|b\rangle=0$。
    
    **第三步（组成基）**：对每个本征值取本征子空间，子空间内用 Gram–Schmidt 正交化得到正交归一基，再把各本征值的基合并。不同本征值的子空间已由第二步互相正交，故合并后仍是正交归一组；有限维谱定理保证这些子空间张成整个空间。
    
    **结论**：厄米算符的本征值实、本征矢量正交，并可合成完备正交归一基，于是谱分解成立。$\square$

若 $|\psi\rangle=\sum_a c_a|a\rangle$，把谱分解代入期望值便得

$$\langle A\rangle_\psi=\sum_a a\,|c_a|^2.$$

这正是下一节测量假设的代数内容：一次测量只能给出某个本征值 $a$，而 $|c_a|^2$ 是这个结果出现的概率。

## 3. 测量假设

量子力学的统计性与经典统计不同：不是“量本来有值，只是我们不知道”，而是测量结果与测量方式共同决定了哪个可观测量被提问。测量假设把“提问—回答—更新”写成一条可计算的规则。

!!! abstract "假设 3.1（测量假设与投影更新）"
    对归一化态 $|\psi\rangle$ 测量可观测量 $A$，单次结果只能是 $A$ 的某个本征值 $a$。设 $P_a$ 是 $A$ 属于 $a$ 的投影算子，则得到 $a$ 的概率为
    
    $$p_\psi(a)=\langle\psi|P_a|\psi\rangle.$$
    
    得到 $a$ 后，系统的态更新为 $P_a|\psi\rangle/\sqrt{p_\psi(a)}$。当 $a$ 非简并、$A|a\rangle=a|a\rangle$ 时，$p_\psi(a)=|\langle a|\psi\rangle|^2$，更新后的态就是 $|a\rangle$。

!!! abstract "定理 3.1（测量的可重复性）"
    在假设 3.1 下，若对 $|\psi\rangle$ 测量 $A$ 得到 $a$，则立即再次测量 $A$ 仍得 $a$ 的概率为 $1$，且条件期望为 $a$。

??? note "证明"
    **要证**：更新后的态再次测到 $a$ 的概率为 $1$，且条件期望等于 $a$。
    
    **已知**：$p(a)=\langle\psi|P_a|\psi\rangle>0$；更新态 $|\psi_a\rangle=P_a|\psi\rangle/\sqrt{p(a)}$；投影算子满足 $P_a^2=P_a$、$P_a^\dagger=P_a$，且 $AP_a=aP_a$。
    
    **第一步（再次测到 $a$ 的概率）**：把更新态代入假设 3.1，
    
    $$p_{\psi_a}(a)=\langle\psi_a|P_a|\psi_a\rangle=\frac{\langle\psi|P_a^2|\psi\rangle}{p(a)}=\frac{\langle\psi|P_a|\psi\rangle}{p(a)}=1.$$
    
    **第二步（条件期望）**：同理，
    
    $$\langle A\rangle_{\psi_a}=\frac{\langle\psi|P_aAP_a|\psi\rangle}{p(a)}=\frac{a\langle\psi|P_a|\psi\rangle}{p(a)}=a.$$
    
    **第三步（其余结果消失）**：对 $a'\ne a$，$P_{a'}P_a=0$，故 $p_{\psi_a}(a')=0$；概率总和仍为 $1$。
    
    **结论**：一次测量把态投影到对应本征子空间，立即重测不改变结果，测量因此是可重复的。$\square$

若两个可观测量不对易，$[A,B]\ne0$，一般不存在同时取值的联合概率分布。先测 $A$ 再测 $B$，与先测 $B$ 再测 $A$，得到的结果分布不同；这正是“测量会改变态”的代数表现，也是第 4 节不确定关系的物理来源。

纯态之外还有**混合态**（mixed state）：若系统以概率 $p_i$ 处于纯态 $|\psi_i\rangle$，则用**密度矩阵**（density matrix）$\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|$ 描述，期望值为 $\langle A\rangle=\operatorname{Tr}(\rho A)$，且 $\operatorname{Tr}\rho^2\le1$，等号当且仅当 $\rho$ 是纯态的投影算子。

## 4. 不确定关系

不确定度不是仪器误差，而是同一态上多次测量同一可观测量的统计散布。对易子给出两个量能否同时取确定值：对易则可同时对角化，不对易则散布之间存在由代数结构决定的下界。

!!! abstract "定义 4.1（不确定度）"
    对归一化态 $|\psi\rangle$，可观测量 $A$ 的**不确定度**（dispersion）定义为
    
    $$\Delta_\psi A=\sqrt{\big\langle(A-\langle A\rangle_\psi)^2\big\rangle_\psi}=\sqrt{\langle A^2\rangle_\psi-\langle A\rangle_\psi^2}.$$

!!! abstract "定理 4.1（Robertson 不确定关系）"
    设 $A,B$ 为厄米算符，$|\psi\rangle$ 为任意归一化态，则
    
    $$\Delta_\psi A\,\Delta_\psi B\ge\frac12\left|\langle[A,B]\rangle_\psi\right|.$$
    
    特别地，$[x,p]=i\hbar$ 给出 $\Delta x\,\Delta p\ge\hbar/2$。

??? note "证明"
    **要证**：$\Delta A\,\Delta B\ge\frac12|\langle[A,B]\rangle|$。
    
    **已知**：Schwarz 不等式 $\langle f|f\rangle\langle g|g\rangle\ge|\langle f|g\rangle|^2$；$[A,B]$ 是反厄米算符，其期望值为纯虚数；$\{A',B'\}$ 是厄米算符，其期望值为实数。
    
    **第一步（平移与造向量）**：令 $A'=A-\langle A\rangle$、$B'=B-\langle B\rangle$，并令
    
    $$|f\rangle=A'|\psi\rangle,\qquad |g\rangle=B'|\psi\rangle.$$
    
    则 $\langle f|f\rangle=\Delta A^2$、$\langle g|g\rangle=\Delta B^2$，且 $[A',B']=[A,B]$。
    
    **第二步（Schwarz 不等式）**：
    
    $$\Delta A^2\Delta B^2=\langle f|f\rangle\langle g|g\rangle\ge|\langle f|g\rangle|^2.$$
    
    **第三步（分解实部与虚部）**：把乘积写成对易子与反对易子之和，
    
    $$\langle f|g\rangle=\langle\psi|A'B'|\psi\rangle=\frac12\langle[A,B]\rangle+\frac12\langle\{A',B'\}\rangle.$$
    
    两项分别是纯虚数与实数，故
    
    $$|\langle f|g\rangle|^2=\frac14|\langle[A,B]\rangle|^2+\frac14|\langle\{A',B'\}\rangle|^2\ge\frac14|\langle[A,B]\rangle|^2.$$
    
    开方即得 $\Delta A\,\Delta B\ge\frac12|\langle[A,B]\rangle|$。对 $[x,p]=i\hbar$，右端为 $\hbar/2$。
    
    **结论**：不确定关系的下界完全由两个算符的对易子与态上的期望值决定。$\square$

时间与能量没有同等的地位：时间不是某个厄米算符的本征值，因此不存在与上式完全平行的 $\Delta t\,\Delta E\ge\hbar/2$ 定理。Gottfried 在第 2.4 节把“时间—能量不确定关系”作为一个依赖具体时钟与态的定义来讨论，其意义与位置—动量关系不同。

## 5. 时间演化与薛定谔方程

态随时间怎样变？如果叠加原理是基本的，演化必须是线性的；如果概率总和始终为 $1$，演化必须是幺正的。把这两条合成一条，就得到以哈密顿量为生成元的演化。

!!! abstract "公理 5.1（时间演化与薛定谔方程）"
    孤立系统的时间演化由幺正算符 $U(t,t_0)$ 给出：
    
    $$|\psi(t)\rangle=U(t,t_0)|\psi(t_0)\rangle,$$
    
    且 $U(t_0,t_0)=1$、$U(t_2,t_0)=U(t_2,t_1)U(t_1,t_0)$。对时间无关的哈密顿量 $H$，$U(t,t_0)=e^{-iH(t-t_0)/\hbar}$，态矢量满足**薛定谔方程**
    
    $$i\hbar\frac{\partial}{\partial t}|\psi(t)\rangle=H|\psi(t)\rangle.$$

若 $H|E\rangle=E|E\rangle$，则 $|\psi(t)\rangle=e^{-iEt/\hbar}|E\rangle$：定态只多一个整体相位，所有不含时的可观测量的期望值与概率分布都不随时间改变。这也是“定态”一词的来源。

!!! abstract "定理 5.1（Ehrenfest 定理）"
    设 $A$ 可以显含时间，$|\psi(t)\rangle$ 满足公理 5.1 的薛定谔方程，则
    
    $$\frac{d}{dt}\langle A\rangle=\frac{1}{i\hbar}\langle[A,H]\rangle+\left\langle\frac{\partial A}{\partial t}\right\rangle.$$
    
    若 $A$ 不显含时间且 $[A,H]=0$，则 $\langle A\rangle$ 不随时间改变；此时 $A$ 与 $H$ 可同时对角化。

??? note "证明"
    **要证**：$\frac{d}{dt}\langle A\rangle=\frac{1}{i\hbar}\langle[A,H]\rangle+\langle\partial_tA\rangle$，且 $[A,H]=0$ 时 $\langle A\rangle$ 守恒。
    
    **已知**：$i\hbar\partial_t|\psi\rangle=H|\psi\rangle$；取其厄米共轭得 $-i\hbar\partial_t\langle\psi|=\langle\psi|H$，即 $\partial_t\langle\psi|=-\frac{1}{i\hbar}\langle\psi|H$；$H$ 厄米。
    
    **第一步（对期望值求导）**：由乘积法则，
    
    $$\frac{d}{dt}\langle A\rangle=(\partial_t\langle\psi|)A|\psi\rangle+\langle\psi|A(\partial_t|\psi\rangle)+\langle\psi|(\partial_tA)|\psi\rangle.$$
    
    **第二步（代入薛定谔方程）**：把两个时间导数代入，
    
    $$\frac{d}{dt}\langle A\rangle=-\frac{1}{i\hbar}\langle\psi|HA|\psi\rangle+\frac{1}{i\hbar}\langle\psi|AH|\psi\rangle+\left\langle\frac{\partial A}{\partial t}\right\rangle=\frac{1}{i\hbar}\langle[A,H]\rangle+\left\langle\frac{\partial A}{\partial t}\right\rangle.$$
    
    **第三步（守恒情形）**：若 $[A,H]=0$ 且 $\partial_tA=0$，则右端为零，故 $\langle A\rangle$ 为常数；对易的厄米算符存在共同本征基，故 $A$ 与 $H$ 可同时对角化。
    
    **结论**：期望值的变化率由对易子控制；与哈密顿量对易的显含时间无关算符是守恒量。$\square$

把时间依赖从态搬到算符上，就得到**海森堡绘景**（Heisenberg picture）：$A_H(t)=U^\dagger(t)A_SU(t)$，而态固定不动。海森堡方程 $\frac{d}{dt}A_H(t)=\frac{1}{i\hbar}[A_H,H]$ 与定理 5.1 是同一件事的两种写法；在散射问题中还会用到把 $H_0$ 的演化先分离出去的**相互作用绘景**（interaction picture）。

## 例题

!!! example "例 1（自旋 1/2 的测量概率）"
    取 $|\psi\rangle=\cos\frac{\theta}{2}|+\rangle+e^{i\varphi}\sin\frac{\theta}{2}|-\rangle$，其中 $|+\rangle,|-\rangle$ 是 $S_z$ 的本征态，本征值为 $\pm\hbar/2$。令 $\theta=\pi/3$、$\varphi=0$。求 $S_z$ 取 $\pm\hbar/2$ 的概率、$\langle S_z\rangle$，以及在测得 $+\hbar/2$ 后再测 $S_x$ 得 $+\hbar/2$ 的概率。

??? note "解答"
    概率由 $|c_\pm|^2$ 给出：$p_+=\cos^2(\pi/6)=3/4$，$p_-=\sin^2(\pi/6)=1/4$。于是
    
    $$\langle S_z\rangle=\frac{\hbar}{2}\left(\frac34-\frac14\right)=\frac{\hbar}{4}.$$
    
    测得 $S_z=+\hbar/2$ 后态更新为 $|+\rangle$。$S_x$ 的本征态为 $|\pm_x\rangle=(|+\rangle\pm|-\rangle)/\sqrt2$，故
    
    $$|\langle +_x|+\rangle|^2=\frac12.$$
    
    注意：若没有先测 $S_z$，初态上 $S_x$ 取 $+\hbar/2$ 的概率是 $\frac12(1+\sin\theta)=\frac12+\frac{\sqrt3}{4}\approx0.933$；测量 $S_z$ 之后这个概率被改写成 $1/2$，这正是不可对易观测量不能同时取确定值的具体表现。

!!! example "例 2（两能级系统的振荡）"
    设 $H=\frac{\hbar\omega}{2}\sigma_z$，初态 $|\psi(0)\rangle=|+_x\rangle=\frac{1}{\sqrt2}(|+\rangle+|-\rangle)$。求 $|\psi(t)\rangle$、回到初态的概率 $P_{|+_x\rangle}(t)$ 与 $\langle\sigma_x\rangle_t$，并给出振荡周期。

??? note "解答"
    $H$ 在 $|\pm\rangle$ 上对角，故 $U(t)=e^{-i\omega t\sigma_z/2}$，
    
    $$|\psi(t)\rangle=\frac{1}{\sqrt2}\left(e^{-i\omega t/2}|+\rangle+e^{i\omega t/2}|-\rangle\right).$$
    
    因此 $\langle+_x|\psi(t)\rangle=\frac12(e^{-i\omega t/2}+e^{i\omega t/2})=\cos(\omega t/2)$，回到初态的概率为 $P_{|+_x\rangle}(t)=\cos^2(\omega t/2)$；而 $S_z$ 取 $+\hbar/2$ 的概率始终是 $1/2$。对 $\sigma_x$，
    
    $$\langle\sigma_x\rangle_t=2\operatorname{Re}\left(\frac{e^{i\omega t/2}}{\sqrt2}\cdot\frac{e^{i\omega t/2}}{\sqrt2}\right)=\cos\omega t.$$
    
    态在 $|+_x\rangle$ 与 $|-_x\rangle$ 之间来回振荡，周期为 $2\pi/\omega$；$\langle\sigma_z\rangle_t=0$ 始终不变，因为 $[H,\sigma_z]=0$。

!!! example "例 3（Robertson 界的等号）"
    对 $|+\rangle$（$\sigma_z$ 的本征态）计算 $\Delta\sigma_x$、$\Delta\sigma_y$，并与定理 4.1 的界比较。

??? note "解答"
    在 $|+\rangle$ 上 $\langle\sigma_x\rangle=\langle\sigma_y\rangle=0$，而 $\sigma_x^2=\sigma_y^2=1$，故 $\Delta\sigma_x=\Delta\sigma_y=1$。又 $[\sigma_x,\sigma_y]=2i\sigma_z$，于是定理 4.1 的右端为
    
    $$\frac12|\langle 2i\sigma_z\rangle|=|\langle\sigma_z\rangle|=1,$$
    
    与 $\Delta\sigma_x\Delta\sigma_y=1$ 相等，说明该态使 Robertson 界取到等号。等号条件与 $|f\rangle$ 和 $|g\rangle$ 共线等价，即 $(\sigma_x-\langle\sigma_x\rangle)|\psi\rangle\propto(\sigma_y-\langle\sigma_y\rangle)|\psi\rangle$。

## 习题

1. 设 $A$ 的本征值为 $a_1=1$、$a_2=3$，态 $|\psi\rangle=\frac{1}{\sqrt3}|1\rangle+\sqrt{\frac23}e^{i\pi/4}|2\rangle$。求 $p(a_1)$、$p(a_2)$、$\langle A\rangle$ 与 $\Delta A$。
2. 设 $H=\begin{pmatrix}0&\Delta\\ \Delta&0\end{pmatrix}$，初态为 $|1\rangle=(1,0)^{\mathsf T}$。求能量本征值与本征态，并求 $|\psi(t)\rangle$ 以及 $t$ 时刻处于 $|2\rangle$ 的概率。
3. 证明：若 $[A,H]=0$ 且 $A$ 不显含时间，则 $\langle A\rangle$ 守恒；并证明 $\Delta_\psi A=0$ 当且仅当 $|\psi\rangle$ 是 $A$ 的本征态。

??? note "习题答案"
    **1.** $p(a_1)=1/3$，$p(a_2)=2/3$；$\langle A\rangle=\frac13\cdot1+\frac23\cdot3=\frac73$；$\langle A^2\rangle=\frac13\cdot1+\frac23\cdot9=\frac{19}{3}$，故
    
    $$\Delta A=\sqrt{\frac{19}{3}-\frac{49}{9}}=\sqrt{\frac{8}{9}}=\frac{2\sqrt2}{3}.$$
    
    **2.** 解 $\det(H-E I)=E^2-\Delta^2=0$ 得 $E_\pm=\pm\Delta$，本征态 $|\pm\rangle=(|1\rangle\pm|2\rangle)/\sqrt2$。于是
    
    $$|\psi(t)\rangle=\cos\frac{\Delta t}{\hbar}|1\rangle-i\sin\frac{\Delta t}{\hbar}|2\rangle,\qquad P_{|2\rangle}(t)=\sin^2\frac{\Delta t}{\hbar}.$$
    
    **3.** 由定理 5.1，$[A,H]=0$ 且 $\partial_tA=0$ 时 $d\langle A\rangle/dt=0$。另一方面，
    
    $$\Delta_\psi A^2=\langle(A-\langle A\rangle)^2\rangle=\|(A-\langle A\rangle)|\psi\rangle\|^2\ge0,$$
    
    且范数为零当且仅当 $(A-\langle A\rangle)|\psi\rangle=0$，即 $A|\psi\rangle=\langle A\rangle|\psi\rangle$，这正是本征方程。

## 相关页面

- [波粒二象性与不确定关系](../quantum/wave-particle.md)：不确定关系的物理来源与双缝干涉，本页第 1、4 节的概念前身。
- [薛定谔方程与一维定态问题](../quantum/schrodinger.md)：把本页的抽象方程落到具体势场中求解。
- [物理量的测量与算符](../quantum/measurement.md)：测量假设与算符代数的入门版本，可对照阅读。
- [角动量与对称性](angular-momentum.md)：本页的对易关系与谱分解在转动群上的第一个重要应用。
- [定态微扰与散射](perturbation-scattering.md)：本页的本征值问题在近似方法与连续谱中的推广。
- [线性代数](../../math/linear-algebra/index.md)：内积空间、厄米矩阵与酉对角化的数学基础。

## 教材出处

教材：*Quantum Mechanics: Fundamentals*（Gottfried & Yan，2nd ed., Springer 2003），第 1 章（PDF p.17–42）与第 2 章（PDF p.44–85）。第 1 章 §1.2 给出叠加原理与双缝干涉的物理图像；第 2 章 §2.1–2.2 建立希尔伯特空间、算符、测量与密度矩阵，§2.3–2.4 给出对易关系、不确定关系、薛定谔方程与海森堡绘景。
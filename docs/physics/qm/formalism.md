# 形式体系与态矢量

经典力学用相空间的一个点描述系统，量子力学改用复希尔伯特空间中的射线，把测量与演化都写成与表象无关的算符语句。本页建立五块基石：态矢量与叠加、厄米算符与谱分解、测量假设、不确定关系、薛定谔方程。后面的角动量、微扰与散射，都是这套语言在不同模型中的展开。

!!! tip "前置与后续"
    前置：[线性代数](../../math/linear-algebra/index.md) 的复向量空间与厄米矩阵；[波粒二象性与不确定关系](../quantum/wave-particle.md) 的统计诠释。

    后续：[对称性与守恒律](symmetry-conservation.md) 把算符语言用于对称变换；[角动量与对称性](angular-momentum.md) 展开对易关系与谱。

## 1. 态矢量与叠加原理

量子系统的状态由态矢量描述；波函数只是它在位置基下的分量，不是另一层次的对象。态空间的线性给出叠加原理，而概率幅的交叉项把相对相位变成可观测的干涉效应。

!!! abstract "定义 1.1（态矢量、内积与射线）"
    量子系统的**纯态**（pure state）由复希尔伯特空间 $\mathcal H$ 中的非零矢量 $|\psi\rangle$ 描述，称为**态矢量**（state vector）或 **ket**；对偶的 bra 记作 $\langle\psi|$。内积 $\langle\varphi|\psi\rangle$ 对右变元线性，并满足 $\langle\varphi|\psi\rangle=\langle\psi|\varphi\rangle^*$。归一化的 $|\psi\rangle$ 与 $\mathrm e^{\mathrm i\alpha}|\psi\rangle$（$\alpha\in\mathbb R$）描述同一物理态，称为一条**射线**（ray）。

!!! abstract "定义 1.2（正交归一基与封闭关系）"
    若 $\{|n\rangle\}$ 满足 $\langle m|n\rangle=\delta_{mn}$，且任意 $|\psi\rangle$ 可展开为

    $$|\psi\rangle=\sum_n c_n|n\rangle,\qquad c_n=\langle n|\psi\rangle,$$

    则称它为一组**正交归一基**（orthonormal basis）。等价地，**封闭关系**（closure relation）为

    $$\sum_n |n\rangle\langle n|=I.$$

    其中 $I$ 为单位算符。连续基把求和换为积分；坐标表象与基变换见[态矢量与表象](cohen-states-vectors.md)。

!!! abstract "命题 1.1（展开系数的统计解释）"
    设 $|\psi\rangle=\sum_n c_n|n\rangle$ 已归一化，则 $\sum_n|c_n|^2=1$；对任意 $|\phi\rangle=\sum_n d_n|n\rangle$，有 $\langle\phi|\psi\rangle=\sum_n d_n^*c_n$。

??? note "证明"
    **要证**：$\sum_n|c_n|^2=1$，且 $\langle\phi|\psi\rangle=\sum_n d_n^*c_n$。

    **已知**：$\langle m|n\rangle=\delta_{mn}$；$c_n=\langle n|\psi\rangle$、$d_n=\langle n|\phi\rangle$；$\langle\psi|\psi\rangle=1$。

    **第一步（展开归一化条件）**：把 $|\psi\rangle=\sum_n c_n|n\rangle$ 代入并用基的正交性，

    $$\langle\psi|\psi\rangle=\sum_{m,n}c_m^*c_n\langle m|n\rangle=\sum_n|c_n|^2.$$

    **第二步（归一化）**：由 $\langle\psi|\psi\rangle=1$ 得 $\sum_n|c_n|^2=1$。

    **第三步（两个态的内积）**：对 $|\phi\rangle$ 同样展开，得 $\langle\phi|\psi\rangle=\sum_{m,n}d_m^*c_n\langle m|n\rangle=\sum_n d_n^*c_n$。

    **结论**：展开系数的模方之和为 $1$，内积等于系数向量的厄米内积。$\square$

因此 $|c_n|^2$ 是测得 $|n\rangle$ 的概率，$c_n$ 本身是概率幅。若 $|\psi\rangle=\alpha|\psi_1\rangle+\beta|\psi_2\rangle$，则模方中的交叉项含相对相位，故整体相位不可观测而相对相位可观测。

## 2. 算符与谱分解

测量一个物理量，是在问态沿哪些本征态分解；这个提问由一个厄米算符表示。下面先定义算符的代数，再给出可观测量的假设与有限维谱定理。

!!! abstract "定义 2.1（线性算符、厄米共轭与期望值）"
    对任意复数 $\alpha,\beta$，若 $A(\alpha|\psi\rangle+\beta|\phi\rangle)=\alpha A|\psi\rangle+\beta A|\phi\rangle$，则称 $A$ 为**线性算符**。其**厄米共轭**（Hermitian adjoint）$A^\dagger$ 由 $\langle\phi|A|\psi\rangle=\langle A^\dagger\phi|\psi\rangle$ 定义；当 $A=A^\dagger$ 时称 $A$ 为**厄米算符**（Hermitian operator）。对归一化态 $|\psi\rangle$，$A$ 的**期望值**为 $\langle A\rangle_\psi=\langle\psi|A|\psi\rangle$。对易子记为 $[A,B]=AB-BA$，反对易子记为 $\{A,B\}=AB+BA$。

!!! abstract "假设 2.1（可观测量由厄米算符表示）"
    量子力学中每个可测量的物理量由一个厄米算符表示，称为**可观测量**（observable）。

!!! abstract "定理 2.1（厄米算符的谱与正交性）"
    设 $\mathcal H$ 为有限维复希尔伯特空间，$A=A^\dagger$。则 $A$ 的本征值全为实数，属于不同本征值的本征矢相互正交；存在由本征矢组成的正交归一基 $\{|n\rangle\}$，并有**谱分解**（spectral decomposition）

    $$A=\sum_n a_n|n\rangle\langle n|,\qquad A|n\rangle=a_n|n\rangle.$$

??? note "证明"
    **要证**：$A$ 的本征值为实数，不同本征值的本征矢正交，且存在由本征矢构成的正交归一基。

    **已知**：$A=A^\dagger$；有限维厄米矩阵可酉对角化（线性代数谱定理）；$A|a\rangle=a|a\rangle$、$A|b\rangle=b|b\rangle$，$|a\rangle,|b\rangle\ne0$。

    **第一步（本征值实）**：由 $A=A^\dagger$，

    $$a\langle a|a\rangle=\langle a|A|a\rangle=\langle A a|a\rangle=a^*\langle a|a\rangle,$$

    因 $\langle a|a\rangle>0$，故 $a=a^*\in\mathbb R$。

    **第二步（不同本征值正交）**：若 $a\ne b$，则

    $$b\langle a|b\rangle=\langle a|A|b\rangle=\langle A a|b\rangle=a\langle a|b\rangle,$$

    移项得 $(b-a)\langle a|b\rangle=0$，故 $\langle a|b\rangle=0$。

    **第三步（正交归一基与谱分解）**：有限维厄米矩阵可酉对角化，故存在由本征矢组成的正交归一基 $\{|n\rangle\}$；在其中 $A$ 为对角矩阵，即 $A=\sum_n a_n|n\rangle\langle n|$。

    **结论**：本征值实、不同本征值的本征矢正交，且 $A$ 有谱分解。$\square$

若 $|\psi\rangle=\sum_n c_n|n\rangle$，则 $\langle A\rangle_\psi=\sum_n a_n|c_n|^2$：期望值是各本征值以概率 $|c_n|^2$ 加权的平均。连续谱把求和换成积分。

## 3. 测量假设与投影更新

一次测量既不预先确定读数，也不只是“读取”一个已经存在的值：它按概率幅的模方给出各本征值的概率，并让态更新到对应的本征子空间。下面把这一过程写成投影规则。

!!! abstract "假设 3.1（测量假设与投影更新）"
    对归一化态 $|\psi\rangle$ 测量可观测量 $A$。单次结果只能是 $A$ 的某个本征值 $a$；记 $P_a$ 为 $A$ 属于 $a$ 的投影算子，$p_\psi(a)=\langle\psi|P_a|\psi\rangle>0$，则

    $$p_\psi(a)=\langle\psi|P_a|\psi\rangle,\qquad |\psi\rangle\longmapsto\frac{P_a|\psi\rangle}{\sqrt{p_\psi(a)}}.$$

    非简并时 $p_\psi(a)=|\langle a|\psi\rangle|^2$，更新后的态为 $|a\rangle$。

!!! abstract "定理 3.1（测量的可重复性）"
    在假设 3.1 下，若对 $|\psi\rangle$ 测量 $A$ 得到 $a$，则立即再测 $A$ 仍得 $a$ 的概率为 $1$，条件期望也为 $a$。

??? note "证明"
    **要证**：更新后再测 $A$ 得 $a$ 的概率为 $1$，且条件期望为 $a$。

    **已知**：$p_\psi(a)=\langle\psi|P_a|\psi\rangle>0$；$|\psi_a\rangle=P_a|\psi\rangle/\sqrt{p_\psi(a)}$；$P_a^2=P_a$；$AP_a=aP_a$；由定理 2.1，$a\in\mathbb R$，且对任意其他本征值 $a'$ 有 $P_{a'}P_a=0$。

    **第一步（再测概率）**：把更新态代入假设 3.1，

    $$p_{\psi_a}(a)=\langle\psi_a|P_a|\psi_a\rangle=\frac{\langle\psi|P_a^2|\psi\rangle}{p_\psi(a)}=\frac{\langle\psi|P_a|\psi\rangle}{p_\psi(a)}=1.$$

    **第二步（条件期望）**：由 $AP_a=aP_a$ 得 $P_aAP_a=aP_a^2=aP_a$，故

    $$\langle A\rangle_{\psi_a}=\frac{\langle\psi|P_aAP_a|\psi\rangle}{p_\psi(a)}=\frac{a\langle\psi|P_a|\psi\rangle}{p_\psi(a)}=a.$$

    **第三步（其余结果为零）**：对 $a'\ne a$，定理 2.1 给出本征子空间正交，故 $P_{a'}P_a=0$，于是 $p_{\psi_a}(a')=0$。

    **结论**：测量把态投影到本征子空间，立即重测会重复同一结果。$\square$

测量改变态，因此若 $[A,B]\ne0$，先测 $A$ 再测 $B$ 与反序给出的联合分布一般不同。

!!! abstract "定义 3.1（混合态与密度矩阵）"
    若系统以概率 $p_i$ 处于归一化纯态 $|\psi_i\rangle$（$\sum_i p_i=1$），则称它为**混合态**（mixed state），并用**密度矩阵**（density matrix）

    $$\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|$$

    描述。对任意可观测量 $A$，$\langle A\rangle=\operatorname{Tr}(\rho A)$（$\operatorname{Tr}$ 为迹）；纯态的判据是 $\operatorname{Tr}\rho^2=1$。

## 4. 不确定关系

不确定度是同一态上多次测量结果的统计散布，而不是仪器误差。两量的对易子决定它们能否同时确定，Robertson 界给出乘积的下界。

!!! abstract "定义 4.1（不确定度）"
    对归一化态 $|\psi\rangle$，可观测量 $A$ 的**不确定度**（dispersion）定义为

    $$\Delta_\psi A=\sqrt{\langle(A-\langle A\rangle_\psi)^2\rangle_\psi}=\sqrt{\langle A^2\rangle_\psi-\langle A\rangle_\psi^2}.$$

!!! abstract "定理 4.1（Robertson 不确定关系）"
    设 $A,B$ 为厄米算符，$|\psi\rangle$ 为任意归一化态，则

    $$\Delta_\psi A\,\Delta_\psi B\ge\frac12\left|\langle[A,B]\rangle_\psi\right|.$$

    特别地，位置算符 $x$ 与动量算符 $p$ 满足 $[x,p]=\mathrm i\hbar$，故 $\Delta_\psi x\,\Delta_\psi p\ge\hbar/2$。

??? note "证明"
    **要证**：$\Delta_\psi A\,\Delta_\psi B\ge\frac12|\langle[A,B]\rangle_\psi|$。

    **已知**：Schwarz 不等式 $\langle f|f\rangle\langle g|g\rangle\ge|\langle f|g\rangle|^2$；对厄米算符，对易子反厄米、期望值为纯虚数，反对易子厄米、期望值为实数。

    **第一步（平移并造向量）**：令 $A'=A-\langle A\rangle_\psi$、$B'=B-\langle B\rangle_\psi$，并记

    $$|f\rangle=A'|\psi\rangle,\qquad |g\rangle=B'|\psi\rangle.$$

    则 $\langle f|f\rangle=(\Delta_\psi A)^2$、$\langle g|g\rangle=(\Delta_\psi B)^2$，且 $[A',B']=[A,B]$。

    **第二步（Schwarz 不等式）**：$\Delta_\psi A^2\Delta_\psi B^2=\langle f|f\rangle\langle g|g\rangle\ge|\langle f|g\rangle|^2$。

    **第三步（分解实部与虚部）**：把乘积写成对易子与反对易子之和，

    $$\langle f|g\rangle=\frac12\langle[A',B']\rangle_\psi+\frac12\langle\{A',B'\}\rangle_\psi.$$

    两项分别为纯虚数与实数，故

    $$|\langle f|g\rangle|^2=\frac14|\langle[A,B]\rangle_\psi|^2+\frac14|\langle\{A',B'\}\rangle_\psi|^2\ge\frac14|\langle[A,B]\rangle_\psi|^2,$$

    开方即得结论。

    **结论**：下界由对易子在该态上的期望值决定。$\square$

等号成立要求 $A'|\psi\rangle$ 与 $B'|\psi\rangle$ 成比例且 $\{A',B'\}$ 的期望值为零，这样的态称为最小不确定态；例 1 的自旋本征态取到这个界。时间不是与能量配对的厄米算符，故不存在同型的 $\Delta t\,\Delta E\ge\hbar/2$ 定理。

## 5. 时间演化与薛定谔方程

叠加原理要求时间演化线性，概率守恒要求它保持内积，二者合起来给出保持内积的幺正演化。若哈密顿量不显含时间，演化由 $H$ 的指数直接生成。

!!! abstract "公理 5.1（时间演化与薛定谔方程）"
    孤立系统的态按 $|\psi(t)\rangle=U(t,t_0)|\psi(t_0)\rangle$ 演化，$U(t,t_0)$ 为幺正算符，且 $U(t_0,t_0)=I$、$U(t_2,t_0)=U(t_2,t_1)U(t_1,t_0)$。若哈密顿量 $H$ 不显含时间，则 $U(t,t_0)=\mathrm e^{-\mathrm iH(t-t_0)/\hbar}$，态矢量满足**薛定谔方程**

    $$\mathrm i\hbar\frac{\partial}{\partial t}|\psi(t)\rangle=H|\psi(t)\rangle.$$

    若 $H$ 显含时间，态的演化仍由薛定谔方程给出。

若 $H|E\rangle=E|E\rangle$，则 $|\psi(t)\rangle=\mathrm e^{-\mathrm iEt/\hbar}|E\rangle$：定态只多一个整体相位，故不显含时间的可观测量其概率分布与期望值均不随时间改变。

!!! abstract "定理 5.1（Ehrenfest 定理）"
    设 $A$ 可以显含时间（记 $\partial_t=\partial/\partial t$），$|\psi(t)\rangle$ 满足公理 5.1，则

    $$\frac{\mathrm d}{\mathrm dt}\langle A\rangle=\frac{1}{\mathrm i\hbar}\langle[A,H]\rangle+\left\langle\frac{\partial A}{\partial t}\right\rangle.$$

    若 $A$ 不显含时间且 $[A,H]=0$，则 $\langle A\rangle$ 不随时间改变；此时 $A$ 与 $H$ 可同时对角化。

??? note "证明"
    **要证**：上述 Ehrenfest 公式成立，且 $[A,H]=0$、$\partial_tA=0$ 时 $\langle A\rangle$ 守恒。

    **已知**：$\mathrm i\hbar\partial_t|\psi\rangle=H|\psi\rangle$，及其厄米共轭 $\partial_t\langle\psi|=-\frac{1}{\mathrm i\hbar}\langle\psi|H$；$H$ 厄米。

    **第一步（对期望值求导）**：由乘积法则，

    $$\frac{\mathrm d}{\mathrm dt}\langle A\rangle=(\partial_t\langle\psi|)A|\psi\rangle+\langle\psi|A(\partial_t|\psi\rangle)+\langle\psi|(\partial_tA)|\psi\rangle.$$

    **第二步（代入薛定谔方程）**：把两个时间导数代入，

    $$\frac{\mathrm d}{\mathrm dt}\langle A\rangle=-\frac{1}{\mathrm i\hbar}\langle\psi|HA|\psi\rangle+\frac{1}{\mathrm i\hbar}\langle\psi|AH|\psi\rangle+\left\langle\frac{\partial A}{\partial t}\right\rangle=\frac{1}{\mathrm i\hbar}\langle[A,H]\rangle+\left\langle\frac{\partial A}{\partial t}\right\rangle.$$

    **第三步（守恒情形）**：若 $[A,H]=0$ 且 $\partial_tA=0$，右端为零，故 $\langle A\rangle$ 为常数；对易的厄米算符存在共同本征基，故 $A$ 与 $H$ 可同时对角化。

    **结论**：变化率由对易子给出；与 $H$ 对易的可观测量守恒。$\square$

把时间依赖从态搬到算符上，令 $A_H(t)=U^\dagger(t,t_0)A_SU(t,t_0)$，其中 $A_S$ 为薛定谔绘景中的算符，就得到**海森堡绘景**（Heisenberg picture）。

## 例题

记 $S_i=\frac{\hbar}{2}\sigma_i$（$i=x,y,z$）；Pauli 矩阵满足 $\sigma_i^2=I$、$[\sigma_x,\sigma_y]=2\mathrm i\sigma_z$。$|+\rangle,|-\rangle$ 是 $S_z$ 的本征态，$|\pm_x\rangle=(|+\rangle\pm|-\rangle)/\sqrt2$ 是 $S_x$ 的本征态。

!!! example "例 1（自旋 1/2 的测量与 Robertson 界）"
    取 $|\psi\rangle=\cos\frac{\theta}{2}|+\rangle+\mathrm e^{\mathrm i\varphi}\sin\frac{\theta}{2}|-\rangle$，令 $\theta=\pi/3$、$\varphi=0$。(1) 求 $S_z$ 取 $\pm\hbar/2$ 的概率与 $\langle S_z\rangle$；(2) 在测得 $+\hbar/2$ 后再测 $S_x$，求测得 $+\hbar/2$ 的概率；(3) 对 $|+\rangle$ 计算 $\Delta S_x$、$\Delta S_y$，并与定理 4.1 的界比较。

??? note "解答"
    **（1）** $p_+=\cos^2(\pi/6)=3/4$，$p_-=\sin^2(\pi/6)=1/4$（$p_++p_-=1$），故

    $$\langle S_z\rangle=\frac{\hbar}{2}\left(\frac34-\frac14\right)=\frac{\hbar}{4}.$$

    **（2）** 测得 $S_z=+\hbar/2$ 后态更新为 $|+\rangle$，而 $|\langle +_x|+\rangle|^2=\frac12$，故再测 $S_x$ 得 $+\hbar/2$ 的概率为 $1/2$。

    **（3）** 在 $|+\rangle$ 上 $\langle\sigma_x\rangle=\langle\sigma_y\rangle=0$，且 $\sigma_x^2=\sigma_y^2=I$，故 $\Delta S_x=\Delta S_y=\hbar/2$，$\Delta S_x\Delta S_y=\hbar^2/4$。又 $[S_x,S_y]=\mathrm i\hbar S_z$，定理 4.1 的右端为

    $$\frac12\left|\langle \mathrm i\hbar S_z\rangle\right|=\frac12\cdot\hbar\cdot\frac{\hbar}{2}=\frac{\hbar^2}{4},$$

    与左端相等，故此态使 Robertson 界取等号。

## 习题

1. 设可观测量 $A$ 的本征值为 $a_1=1$、$a_2=3$，归一化态 $|\psi\rangle=\frac{1}{\sqrt3}|1\rangle+\sqrt{\frac23}\mathrm e^{\mathrm i\pi/4}|2\rangle$。求 $p(a_1)$、$p(a_2)$、$\langle A\rangle$ 与 $\Delta A$。

2. 设 $\Delta>0$，$H=\begin{pmatrix}0&\Delta\\\Delta&0\end{pmatrix}$，初态 $|\psi(0)\rangle=|1\rangle=(1,0)^{\mathsf T}$，其中 $|2\rangle=(0,1)^{\mathsf T}$。求能量本征值与本征态，并求 $|\psi(t)\rangle$ 以及 $t$ 时刻处于 $|2\rangle$ 的概率。

??? note "习题答案"
    **1.** $p(a_1)=|c_1|^2=1/3$，$p(a_2)=|c_2|^2=2/3$；$\langle A\rangle=\frac13\cdot1+\frac23\cdot3=\frac73$；$\langle A^2\rangle=\frac13\cdot1+\frac23\cdot9=\frac{19}{3}$，故

    $$\Delta A=\sqrt{\frac{19}{3}-\frac{49}{9}}=\sqrt{\frac{8}{9}}=\frac{2\sqrt2}{3}.$$

    **2.** 解 $\det(H-EI)=E^2-\Delta^2=0$ 得 $E_\pm=\pm\Delta$，本征态 $|\chi_\pm\rangle=(|1\rangle\pm|2\rangle)/\sqrt2$。于是

    $$|\psi(t)\rangle=\cos\frac{\Delta t}{\hbar}|1\rangle-\mathrm i\sin\frac{\Delta t}{\hbar}|2\rangle,\qquad P_{|2\rangle}(t)=\sin^2\frac{\Delta t}{\hbar}.$$

## 相关页面

- 入门图像：[薛定谔方程与一维定态问题](../quantum/schrodinger.md)——波函数与一维定态的具体化。
- 入门图像：[物理量的测量与算符](../quantum/measurement.md)——测量假设与算符代数的入门版本。
- 后续：[定态微扰与散射](perturbation-scattering.md)——本页的本征值问题在近似方法与连续谱中的推广。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。

# 物理量的测量与算符

经典力学中位置、动量与能量都是数，量子力学中它们由作用在波函数上的算符表示，测量结果由本征展开给出。本页建立算符、本征方程、对易关系与测量假设的形式体系，并用它判定哪些物理量可以同时确定、哪些量随时间守恒。这些结论是后续原子结构、自旋与量子信息各页的共同工具。

!!! tip "前置与后续"
    前置：[波粒二象性与不确定关系](wave-particle.md) 的波函数统计诠释与叠加；[薛定谔方程与一维定态问题](schrodinger.md) 的定态和本征方程。
    后续：[氢原子与角动量](hydrogen.md)、[自旋与泡利矩阵](spin.md)、[二能级体系与量子信息](qubit.md) 中的共同本征态与测量结论。

## 1. 算符与本征方程

位置表象中记内积 $(\psi,\phi)=\int\psi^*\phi\,d^3r$，归一化波函数满足 $(\psi,\psi)=1$；记约化 Planck 常量 $\hbar=h/(2\pi)$，$h=6.62607015\times10^{-34}\ \mathrm{J\,s}$，记粒子质量为 $m$、势能为 $V(\boldsymbol r)$。常用算符如下，其中 $\hat H$ 为哈密顿算符（Hamiltonian）：

$$\hat{\boldsymbol r}=\boldsymbol r,\qquad \hat{\boldsymbol p}=-i\hbar\nabla,\qquad \hat H=-\frac{\hbar^2}{2m}\nabla^2+V(\boldsymbol r),\qquad \hat{\boldsymbol L}=\hat{\boldsymbol r}\times\hat{\boldsymbol p}.$$

!!! abstract "定义 1.1（线性算符与本征方程）"
    若算符 $\hat A$ 满足 $\hat A(c_1\psi_1+c_2\psi_2)=c_1\hat A\psi_1+c_2\hat A\psi_2$，则称它为**线性算符**（linear operator）。若存在数 $\lambda_a$ 与非零函数 $\psi_a$ 使

    $$\hat A\psi_a=\lambda_a\psi_a,$$

    则称 $\lambda_a$ 为**本征值**（eigenvalue）、$\psi_a$ 为对应的**本征函数**（eigenfunction，常称本征态 eigenstate），本征值的集合称为**谱**（spectrum）。

!!! abstract "定义 1.2（厄密算符与可观测量假设）"
    对算符 $\hat A$，其伴随算符 $\hat A^\dagger$ 由 $(\psi,\hat A\phi)=(\hat A^\dagger\psi,\phi)$ 定义。若 $\hat A^\dagger=\hat A$，即 $(\psi,\hat A\phi)=(\hat A\psi,\phi)$，则称 $\hat A$ 为**厄密算符**（Hermitian operator）。量子力学假定每个可观测量都由一个厄密算符表示。

!!! abstract "定理 1.1（厄密算符的本征值与本征态）"
    设 $\hat A$ 为具有分立谱的厄密算符。则其本征值为实数，且属于不同本征值的本征函数相互正交。

??? note "证明"
    **要证**：$\hat A$ 的本征值均为实数，不同本征值的本征函数正交。

    设 $\hat A\psi_a=\lambda_a\psi_a$。由厄密性 $(\psi_a,\hat A\psi_a)=(\hat A\psi_a,\psi_a)$ 得 $\lambda_a(\psi_a,\psi_a)=\lambda_a^*(\psi_a,\psi_a)$；因 $(\psi_a,\psi_a)\ne0$，故 $\lambda_a=\lambda_a^*$。

    再设 $\hat A\psi_b=\lambda_b\psi_b$ 且 $\lambda_b\ne\lambda_a$。同理由 $(\psi_a,\hat A\psi_b)=(\hat A\psi_a,\psi_b)$ 得 $(\lambda_b-\lambda_a)(\psi_a,\psi_b)=0$，故 $(\psi_a,\psi_b)=0$。

    **结论**：厄密算符的本征值为实数，不同本征值的本征函数正交。 $\square$

对分立谱厄密算符，其本征函数构成正交归一完备组 $\{\psi_a\}$，满足 $(\psi_b,\psi_a)=\delta_{ba}$（$\delta$ 为 Kronecker 符号），任一波函数可按 $\psi=\sum_a c_a\psi_a$ 展开（谱定理）；以下展开均指这种情形。若同一本征值对应多个线性无关本征态，则称该本征值简并。

## 2. 对易关系与共同本征态

算符一般不能交换次序，例如 $\hat p_x(\hat x\psi)\ne\hat x(\hat p_x\psi)$。这种不可交换性决定了两物理量能否同时具有确定值；本节把这一判定归结为共同本征态的存在性。

!!! abstract "定义 2.1（对易子与基本对易关系）"
    两个算符的**对易子**（commutator）为 $[\hat A,\hat B]=\hat A\hat B-\hat B\hat A$。坐标与动量算符满足（$i,j=x,y,z$，$\delta_{ij}$ 为 Kronecker 符号）

    $$[\hat x_i,\hat p_j]=i\hbar\delta_{ij},\qquad [\hat x_i,\hat x_j]=[\hat p_i,\hat p_j]=0 .$$

    对易子具有反对称性、线性性、Leibniz 法则与 Jacobi 恒等式。

!!! abstract "定理 2.1（共同本征态判据）"
    设 $\hat A,\hat B$ 为具有分立谱的厄密算符。则 $[\hat A,\hat B]=0$ 当且仅当它们存在一组共同的正交归一完备本征态。

??? note "证明"
    **要证**：$[\hat A,\hat B]=0$ 与「存在共同正交归一完备本征态」互为充要条件。

    **充分性**：设 $\{\psi_n\}$ 为共同本征态组，$\hat A\psi_n=a_n\psi_n$、$\hat B\psi_n=b_n\psi_n$。对任意 $\psi=\sum_nc_n\psi_n$，有 $\hat A\hat B\psi=\hat B\hat A\psi=\sum_nc_na_nb_n\psi_n$，故 $[\hat A,\hat B]=0$。

    **必要性**：由 $\hat A(\hat B\psi_n)=\hat B\hat A\psi_n=a_n(\hat B\psi_n)$ 知 $\hat B\psi_n$ 仍在 $\hat A$ 的本征值 $a_n$ 的本征子空间内。无简并时 $\hat B\psi_n$ 与 $\psi_n$ 成比例；有简并时在该子空间内把 $\hat B$ 对角化，即得共同本征态。

    **结论**：$[\hat A,\hat B]=0$ 当且仅当存在共同的正交归一完备本征态。 $\square$

因此 $[\hat x,\hat p_x]=i\hbar$ 的位置与动量不能同时确定，而 $[\hat p_x,\hat p_y]=0$ 的动量分量可以同时确定。

!!! abstract "定义 2.2（力学量的完全集）"
    一组两两对易的可观测量 $\hat A_1,\dots,\hat A_k$，若其共同本征值 $(a_1,\dots,a_k)$ 唯一确定一个量子态，则称它们构成**力学量的完全集**（complete set of commuting observables）。

## 3. 测量假设

前两节给出算符、本征展开与对易关系；本节把这些代数结构同单次测量的结果和测量后的状态联系起来。

叠加态的单次测量只给出一个本征值，测得各值的概率与测量后的状态由测量假设规定。

!!! abstract "定义 3.1（量子力学的测量假设）"
    设可观测量 $A$ 对应厄密算符 $\hat A$，测量前系统处于归一化态 $\psi=\sum_a c_a\psi_a$，$\psi_a$ 为 $\hat A$ 的归一化本征态。**测量假设**（measurement postulate）为：

    1. 测量 $A$ 的结果只能是某个本征值 $\lambda_a$；
    2. 测得 $\lambda_a$ 的概率为 $|c_a|^2$；
    3. **测量即制备**：若测得 $\lambda_a$，测量刚结束时系统处于 $\psi_a$；紧接着重复测量同一物理量必得相同结果。

若本征值 $\lambda_a$ 简并，应在该本征子空间内取一组正交归一基 $\{\psi_{ai}\}$，测得 $\lambda_a$ 的概率为 $\sum_i|c_{ai}|^2$；非简并时退化为 $|c_a|^2$。

偏振片既测量又制备偏振态（见[光的特性：几何光学、干涉、衍射与偏振](light.md)）；密集测量还会抑制演化，把系统冻结在初态，即**量子芝诺效应**（quantum Zeno effect）。

## 4. 期望值、不确定度与不确定关系

测量结果的统计分布由展开系数的模方给出；本节定义期望值与不确定度，并给出不确定关系。

期望值刻画多次测量的平均，不确定度刻画测量结果的散布。

!!! abstract "定义 4.1（期望值与不确定度）"
    对归一化态 $\psi$，物理量 $A$ 的**期望值**（expectation value）为

    $$\langle\hat A\rangle=(\psi,\hat A\psi)=\int\psi^*\hat A\psi\,d^3r,$$

    其**不确定度**（uncertainty）为 $\Delta A=\sqrt{\langle\hat A^2\rangle-\langle\hat A\rangle^2}$。

!!! abstract "定理 4.1（本征展开下的统计平均）"
    设 $\psi=\sum_a c_a\psi_a$ 是按 $\hat A$ 本征态展开的归一化态。则

    $$\langle\hat A\rangle=\sum_a|c_a|^2\lambda_a,\qquad \sum_a|c_a|^2=1.$$

??? note "证明"
    **要证**：$\langle\hat A\rangle=\sum_a|c_a|^2\lambda_a$，且 $\sum_a|c_a|^2=1$。

    代入定义 4.1，利用本征方程与正交归一性 $(\psi_b,\psi_a)=\delta_{ba}$：

    $$\langle\hat A\rangle=\sum_{a,b}c_b^*c_a(\psi_b,\hat A\psi_a)=\sum_{a,b}c_b^*c_a\lambda_a\delta_{ba}=\sum_a|c_a|^2\lambda_a.$$

    归一化条件给出 $\sum_a|c_a|^2=(\psi,\psi)=1$。

    **结论**：期望值是本征值的加权平均，权重为 $|c_a|^2$。 $\square$

由测量假设，$|c_a|^2$ 是测得 $\lambda_a$ 的概率，故 $\langle\hat A\rangle$ 是多次测量的平均而非单次结果；本征态上测量结果确定，$\Delta A=0$。

展开系数只有模方进入概率，整体相位不可观测，但各分量间的相对相位会决定叠加与干涉。

!!! abstract "定理 4.2（一般不确定关系）"
    设 $\hat A,\hat B,\hat C$ 均为厄密算符且 $[\hat A,\hat B]=i\hat C$。则对任意归一化态，

    $$\Delta A\,\Delta B\ge\frac12|\langle\hat C\rangle|.$$

??? note "证明"
    **要证**：$\Delta A\,\Delta B\ge\frac12|\langle\hat C\rangle|$。

    令 $f=(\hat A-\langle\hat A\rangle)\psi$、$g=(\hat B-\langle\hat B\rangle)\psi$，则 $\Delta A^2=(f,f)$、$\Delta B^2=(g,g)$。由 Cauchy–Schwarz 不等式，$\Delta A^2\Delta B^2\ge|(f,g)|^2$。

    记 $z=(f,g)$。由 $\hat A,\hat B$ 厄密，$z^*=(g,f)$，故

    $$\mathrm{Im}\,z=\frac{(f,g)-(g,f)}{2i}=\frac{\langle[\hat A,\hat B]\rangle}{2i}=\frac{\langle\hat C\rangle}{2}.$$

    于是 $|(f,g)|^2\ge(\mathrm{Im}\,z)^2=\frac14\langle\hat C\rangle^2$，开方即得。

    **结论**：$\Delta A\,\Delta B\ge\frac12|\langle\hat C\rangle|$。 $\square$

取 $\hat A=\hat x$、$\hat B=\hat p_x$，由 $[\hat x,\hat p_x]=i\hbar$ 得 $\Delta x\,\Delta p_x\ge\hbar/2$（见[波粒二象性与不确定关系](wave-particle.md)）。

## 5. 守恒量与对称性

经典力学中能量、动量、角动量的守恒条件，在量子力学中表现为相应算符与 $\hat H$ 的对易关系；本节由此给出守恒量判据并列出常见情形。

!!! abstract "定义 5.1（守恒量）"
    若物理量 $A$ 的期望值 $\langle\hat A\rangle$ 在系统演化过程中不随时间变化，则称 $A$ 为**守恒量**（conserved quantity）。

!!! abstract "定理 5.1（Ehrenfest 定理与守恒量判据）"
    设系统波函数满足薛定谔方程 $i\hbar\partial_t\psi=\hat H\psi$，$\hat H$ 为厄密算符。对任意算符 $\hat A$，

    $$\frac{d}{dt}\langle\hat A\rangle=\frac{1}{i\hbar}\langle[\hat A,\hat H]\rangle+\left\langle\frac{\partial\hat A}{\partial t}\right\rangle.$$

    若 $\hat A$ 不显含时间且 $[\hat A,\hat H]=0$，则 $\langle\hat A\rangle$ 不随时间变化，$A$ 为守恒量。

??? note "证明"
    **要证**：Ehrenfest 公式，以及 $\partial_t\hat A=0$ 且 $[\hat A,\hat H]=0$ 时 $\langle\hat A\rangle$ 守恒。

    由 $i\hbar\partial_t\psi=\hat H\psi$ 及共轭 $-i\hbar\partial_t\psi^*=(\hat H\psi)^*$，对 $\langle\hat A\rangle=\int\psi^*\hat A\psi\,d^3r$ 求导：

    $$\frac{d}{dt}\langle\hat A\rangle=\int(\partial_t\psi^*\hat A\psi+\psi^*\hat A\partial_t\psi)\,d^3r+\left\langle\frac{\partial\hat A}{\partial t}\right\rangle.$$

    代入薛定谔方程并用 $\hat H$ 的厄密性，前两项化为 $\frac{1}{i\hbar}\int\psi^*(\hat A\hat H-\hat H\hat A)\psi\,d^3r=\frac{1}{i\hbar}\langle[\hat A,\hat H]\rangle$。故 $\partial_t\hat A=0$ 且 $[\hat A,\hat H]=0$ 时导数为零。

    **结论**：Ehrenfest 定理成立，且此时 $\langle\hat A\rangle$ 守恒。 $\square$

例如自由粒子的动量守恒（$[\hat{\boldsymbol p},\hat H]=0$），中心力场中的角动量守恒（$[\hat{\boldsymbol L},\hat H]=0$），$\hat H$ 不显含时间时能量守恒。

若 $V(-x)=V(x)$，宇称算符 $\hat P\psi(x)=\psi(-x)$ 与 $\hat H$ 对易，宇称守恒；能量、动量与角动量守恒分别对应时间平移、空间平移与转动对称。

对称性与守恒量进一步限制允许的跃迁，给出**选择定则**（selection rule）：只有满足特定量子数变化规律的跃迁才有非零强度。

## 例题

!!! example "例 6.1（无限深势阱中的期望值与不确定度）"
    粒子处于宽 $a$ 的一维无限深势阱（$0\le x\le a$）的第 $n$ 个定态 $\phi_n=\sqrt{\frac2a}\sin\frac{n\pi x}{a}$。求 $\langle x\rangle$、$\Delta x$、$\langle p\rangle$、$\Delta p$，并验证不确定关系。

??? note "解答"
    **解**：由 $|\phi_n|^2$ 关于 $x=a/2$ 对称，$\langle x\rangle=a/2$。由定义 4.1 直接积分得

    $$\langle x^2\rangle=\frac{a^2}{3}-\frac{a^2}{2n^2\pi^2},\qquad \Delta x=\frac{a}{\sqrt{12}}\sqrt{1-\frac{6}{n^2\pi^2}}.$$

    由驻波性 $\langle p\rangle=0$，且 $\langle p^2\rangle=(n\pi\hbar/a)^2$，故 $\Delta p=n\pi\hbar/a$。于是

    $$\Delta x\,\Delta p=\frac{\hbar}{\sqrt{12}}\sqrt{n^2\pi^2-6}.$$

    $n=1$ 时约为 $0.57\hbar>\hbar/2$，$n\to\infty$ 时线性增长，故不确定关系始终成立。 $\square$

!!! example "例 6.2（叠加态的能量测量）"
    某系统处于 $\psi=\frac12\phi_1+\frac{\sqrt3}{2}\phi_2$，其中 $\phi_{1,2}$ 是正交归一的能量本征态，$E_1=-13.6\,\mathrm{eV}$、$E_2=-3.4\,\mathrm{eV}$。求能量测量取各值的概率、能量期望值及测量后的状态。

??? note "解答"
    **解**：由测量假设（定义 3.1），取 $E_1$ 的概率为 $|c_1|^2=\frac14$，取 $E_2$ 的概率为 $|c_2|^2=\frac34$。由定理 4.1，期望值

    $$\langle H\rangle=\frac14(-13.6)+\frac34(-3.4)=-5.95\,\mathrm{eV}.$$

    若测得 $E_2$，测量后状态塌缩为 $\phi_2$，紧接着重测必得 $E_2$。 $\square$

## 习题

1. 计算 $[\hat x\hat p_x,\hat x]$ 与 $[\hat p_x^2,\hat x]$，其中 $\hat p_x=-i\hbar\frac{d}{dx}$。
2. 证明：若 $[\hat A,\hat B]=0$ 且 $\hat A$ 的本征值非简并，则 $\hat A$ 的每个本征态也是 $\hat B$ 的本征态。

??? note "习题答案"
    **1.** 由对易子的 Leibniz 法则，$[\hat x\hat p_x,\hat x]=\hat x[\hat p_x,\hat x]+[\hat x,\hat x]\hat p_x=-i\hbar\hat x$；由 $[\hat p_x^2,\hat x]=\hat p_x[\hat p_x,\hat x]+[\hat p_x,\hat x]\hat p_x$ 得 $-2i\hbar\hat p_x$。

    **2.** 设 $\hat A\psi_a=a\psi_a$ 且 $a$ 非简并。由 $[\hat A,\hat B]=0$ 得 $\hat A(\hat B\psi_a)=a(\hat B\psi_a)$，故 $\hat B\psi_a$ 也是本征值为 $a$ 的本征态；由非简并性它必与 $\psi_a$ 成比例，故 $\psi_a$ 是 $\hat B$ 的本征态。

## 相关页面

- 本区目录：[量子物理](index.md)
- 先修：[波粒二象性与不确定关系](wave-particle.md)、[薛定谔方程与一维定态问题](schrodinger.md)：波函数统计诠释与定态本征方程。
- 后续：[氢原子与角动量](hydrogen.md)、[自旋与泡利矩阵](spin.md)、[交换对称性与多电子原子](many-electron.md)、[二能级体系与量子信息](qubit.md)：共同本征态、自旋测量与量子信息。
- 延伸：[形式体系与态矢量](../qm/formalism.md)：算符代数与表象的系统形式。

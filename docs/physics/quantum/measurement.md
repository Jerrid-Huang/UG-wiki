# 物理量的测量与算符

量子力学用波函数描述状态，用算符描述可观测量。本页回答三个问题：物理量如何由算符表示、测量会得到什么结果、哪些物理量随时间守恒。其中的“测量假设”与“对易关系”是量子力学区别于经典力学最核心的地方。

!!! tip "前置与后续"
    前置：[波粒二象性与不确定关系](wave-particle.md) 中的波函数统计诠释与叠加原理。后续：[氢原子与角动量](hydrogen.md)、[自旋与泡利矩阵](spin.md)、[二能级体系与量子信息](qubit.md)。

## 1. 算符与本征方程

### 1.1 力学量与算符

在经典力学中，位置、动量、能量都是数；在量子力学中，它们被换成作用在波函数上的**算符**（operator）。最常用的对应关系是

$$\hat\boldsymbol{r}=\boldsymbol{r},\qquad \hat\boldsymbol{p}=-i\hbar\nabla,\qquad \hat H=-\frac{\hbar^2}{2m}\nabla^2+V(\boldsymbol{r}),\qquad \hat\boldsymbol{L}=\hat\boldsymbol{r}\times\hat\boldsymbol{p}.$$

!!! abstract "定义 1.1（线性算符与本征方程）"
    若算符 $\hat A$ 满足 $\hat A(c_1\psi_1+c_2\psi_2)=c_1\hat A\psi_1+c_2\hat A\psi_2$，则称它为**线性算符**（linear operator）。若存在数 $\lambda_a$ 与非零函数 $\psi_a$ 使

    $$\hat A\psi_a=\lambda_a\psi_a,$$

    则称 $\lambda_a$ 为 $\hat A$ 的**本征值**（eigenvalue），$\psi_a$ 为对应的**本征函数**（eigenfunction，或本征态）。所有本征值的集合称为该算符的**谱**（spectrum）。

例如平面波 $e^{ikx}$ 是动量算符 $-i\hbar\partial_x$ 的本征函数，本征值 $\hbar k$；它也是自由粒子哈密顿量的本征函数。量子力学假定：每个可观测量对应一个**厄密算符**（Hermitian operator），即满足 $\hat A^\dagger=\hat A$，或等价地 $(\psi,\hat A\phi)=(\hat A\psi,\phi)$。

!!! abstract "定理 1.1（厄密算符的本征值与本征态）"
    厄密算符的本征值为实数；属于不同本征值的本征态彼此正交；其全部本征态构成完备组，任一波函数可按它们展开。

??? note "证明"
    **要证**：厄密算符的本征值是实数，属于不同本征值的本征态彼此正交，且全部本征态构成完备组。

    先证本征值为实数。由厄密性 $(\psi_a,\hat A\psi_a)=(\hat A\psi_a,\psi_a)$，左端为 $\lambda_a\|\psi_a\|^2$，右端为 $\lambda_a^*\|\psi_a\|^2$，而 $\|\psi_a\|^2\ne0$，故 $\lambda_a=\lambda_a^*$，本征值为实数。

    再证正交性。设 $\hat A\psi_b=\lambda_b\psi_b$ 且 $\lambda_b\ne\lambda_a$，同样由厄密性 $(\psi_a,\hat A\psi_b)=(\hat A\psi_a,\psi_b)$，左端为 $\lambda_b(\psi_a,\psi_b)$，右端为 $\lambda_a^*(\psi_a,\psi_b)=\lambda_a(\psi_a,\psi_b)$，故

    $$(\lambda_b-\lambda_a)(\psi_a,\psi_b)=0 .$$

    因 $\lambda_b\ne\lambda_a$，只能有 $(\psi_a,\psi_b)=0$，即两本征态正交。完备性由希尔伯特空间中厄密算符本征函数的完备性定理保证。$\square$

## 2. 期望值与不确定度

### 2.1 期望值与涨落

!!! abstract "定义 2.1（期望值与不确定度）"
    对归一化波函数 $\psi$，物理量 $A$ 的**期望值**（expectation value）定义为

    $$\langle\hat A\rangle=(\psi,\hat A\psi)=\int\psi^*\hat A\psi\,d^3r,$$

    其**不确定度**（涨落）为 $\Delta A=\sqrt{\langle\hat A^2\rangle-\langle\hat A\rangle^2}$。$\Delta A=0$ 当且仅当 $\psi$ 是 $\hat A$ 的本征态。

!!! abstract "定理 2.1（本征展开下的统计平均）"
    若 $\psi=\sum_ac_a\psi_a$，其中 $\psi_a$ 是 $\hat A$ 的归一化本征态、本征值为 $\lambda_a$，则

    $$\langle\hat A\rangle=\sum_a|c_a|^2\lambda_a,\qquad \sum_a|c_a|^2=1 .$$

    即 $|c_a|^2$ 可解释为测量 $A$ 得到 $\lambda_a$ 的概率。

??? note "证明"
    **要证**：$\langle\hat A\rangle=\sum_a|c_a|^2\lambda_a$，且 $|c_a|^2$ 正是测量 $A$ 得到 $\lambda_a$ 的概率。

    把展开式代入期望值定义，利用本征方程与正交归一性 $\int\psi_b^*\psi_ad^3r=\delta_{ba}$：

    $$\langle\hat A\rangle=\sum_{a,b}c_b^*c_a\int\psi_b^*\hat A\psi_ad^3r=\sum_{a,b}c_b^*c_a\lambda_a\delta_{ba}=\sum_a|c_a|^2\lambda_a .$$

    由归一化 $\sum_a|c_a|^2=1$，加权平均的形式说明 $|c_a|^2$ 正是取 $\lambda_a$ 的概率。$\square$

这条定理把“算符的本征值”与“测量的可能结果”直接联系起来，也解释了为何本征态上的测量结果是确定的：此时只有一个 $c_a\ne0$，涨落为零。

### 2.2 力学量的完全集

一组彼此对易的算符若能唯一地确定系统的状态，就称为**力学量的完全集**（complete set of commuting observables）。以氢原子为例，$\hat H$、$\hat L^2$、$\hat L_z$ 两两对易，它们的共同本征态 $|nlm\rangle$ 由三个量子数唯一确定；若再加入自旋，还需 $\hat S_z$。寻找完全集，本质上就是寻找一组“好量子数”。

## 3. 对易关系与共同本征态

### 3.1 对易子

算符一般不能交换次序。$\hat p_x(\hat x\psi)=-i\hbar(\psi+x\psi')$，而 $\hat x(\hat p_x\psi)=-i\hbar x\psi'$，两者相差 $-i\hbar\psi$。为刻画这种不可交换性，定义

!!! abstract "定义 3.1（对易子与基本对易关系）"
    两个算符的**对易子**（commutator）定义为 $[\hat A,\hat B]=\hat A\hat B-\hat B\hat A$。坐标与动量满足

    $$[\hat x,\hat p_x]=[\hat y,\hat p_y]=[\hat z,\hat p_z]=i\hbar,\qquad [\hat x_i,\hat p_j]=i\hbar\delta_{ij},$$

    而不同方向的坐标、不同方向的动量彼此对易：$[\hat x,\hat p_y]=[\hat x,\hat y]=[\hat p_x,\hat p_y]=0$。对易子满足反对称性、线性性、Leibniz 法则与 Jacobi 恒等式。

对易子的物理含义是“能否同时具有确定值”。$[\hat A,\hat B]=0$ 时两物理量相容；$[\hat x,\hat p_x]=i\hbar\ne0$ 时位置与动量不能同时确定，这正是[波粒二象性与不确定关系](wave-particle.md)中 $\Delta x\,\Delta p_x\ge\hbar/2$ 的算符根源。更一般地，若 $[\hat A,\hat B]=i\hat C$，则 $\Delta A\,\Delta B\ge\frac12|\langle\hat C\rangle|$。

### 3.2 共同本征态

!!! abstract "定理 3.1（共同本征态判据）"
    两个厄密算符 $\hat A$、$\hat B$ 对易，当且仅当它们存在一组共同的正交归一完备本征态，即可以同时把系统制备成二者都有确定值的状态。

??? note "证明"
    **要证**：$[\hat A,\hat B]=0$ 与“存在一组共同的正交归一完备本征态”互为充要条件。

    **充分性**：设 $\{\psi_n\}$ 是共同本征态，$\hat A\psi_n=a_n\psi_n$、$\hat B\psi_n=b_n\psi_n$。则对任意 $\psi=\sum_nc_n\psi_n$ 有 $\hat A\hat B\psi=\sum_nc_na_nb_n\psi_n=\hat B\hat A\psi$，故 $[\hat A,\hat B]=0$。

    **必要性**：设 $[\hat A,\hat B]=0$，$\hat A\psi_n=a_n\psi_n$。则 $\hat A(\hat B\psi_n)=\hat B\hat A\psi_n=a_n(\hat B\psi_n)$，说明 $\hat B\psi_n$ 仍是 $\hat A$ 的、本征值为 $a_n$ 的本征态。若 $a_n$ 非简并，则 $\hat B\psi_n$ 必与 $\psi_n$ 成比例，即 $\psi_n$ 也是 $\hat B$ 的本征态；若有简并，可在简并子空间内把 $\hat B$ 对角化，仍得到一组共同本征态。$\square$

典型的例子是角动量：$[\hat L^2,\hat L_z]=0$，故氢原子中可以同时确定角动量大小与 $z$ 分量，其共同本征态就是球谐函数 $Y_{lm}$（见[氢原子与角动量](hydrogen.md)）。自旋体系中 $[\hat S^2,\hat S_z]=0$，但 $[\hat S_x,\hat S_y]=i\hbar\hat S_z\ne0$，故不能同时确定 $x$ 与 $y$ 方向的自旋分量。

## 4. 测量假设

测量是量子力学最特殊的环节：不测量时状态按薛定谔方程连续演化，测量时却发生突变。

!!! abstract "定义 4.1（量子力学的测量假设）"
    1. 每个可观测量对应一个厄密算符 $\hat A$；
    2. 测量 $A$ 的结果只能是 $\hat A$ 的某个本征值 $\lambda_a$；
    3. 若测量前系统处于 $\psi=\sum_ac_a\psi_a$，则测得 $\lambda_a$ 的概率为 $|c_a|^2$，多次测量的平均值为 $\langle\hat A\rangle=\sum_a|c_a|^2\lambda_a$；
    4. **测量即制备**：若测得 $\lambda_a$，则测量刚结束时系统塌缩到 $\psi_a$；紧接着重复测量同一物理量必定得到相同结果。

测量的第 4 条与经典物理的直觉冲突最大。它意味着测量不是被动读取，而是改变了系统的状态；也正是它使“测量”成为一个不可忽略的物理过程。用偏振片可以类比：自然光通过偏振片后成为特定方向的线偏振光，再通过同一偏振片则不再改变——偏振片既测量又制备了偏振态。

### 4.1 量子芝诺效应

若在极短时间 $\Delta t$ 后对初态 $\psi_n$ 作投影测量，系统仍处于 $\psi_n$ 的概率为

$$P_n(\Delta t)=|(\psi_n,\psi(\Delta t))|^2\approx1-\frac{(\Delta t)^2}{\hbar^2}(\Delta E_n)^2,$$

其中 $\Delta E_n$ 是初态上的能量展宽。若在总时间 $T=k\Delta t$ 内重复 $k$ 次测量并令 $\Delta t\to0$，则

$$P_n(T)\approx\left[1-\frac{(\Delta t)^2(\Delta E_n)^2}{\hbar^2}\right]^k\xrightarrow{\Delta t\to0}1 .$$

持续而密集的观测把系统“冻结”在初态上，这称为**量子芝诺效应**（quantum Zeno effect）。它已在光晶格中的冷原子等系统中被实验证实，也是量子计算中需要设法避免的退相干机制之一。

### 4.2 测量与波粒二象性

双缝实验中，电子究竟通过了哪一条缝？要回答这个问题就必须进行“哪条路径”的测量，而任何这样的测量都会与电子发生相互作用，使两条路径不再相干，屏上的干涉条纹随之消失，只剩两条单缝图样的叠加。可见粒子性与波动性并非同时显示，而是取决于观测方式。惠勒的延迟选择实验进一步表明，即使在光子通过双缝之后再决定是否放置探测器，结果仍与放置方式自洽——观测方式与所得现象不可分割。

## 5. 守恒量

若某物理量的期望值不随时间变化，就称它为**守恒量**（conserved quantity）。经典力学中能量、动量、角动量在相应条件下守恒，量子力学中也有对应结论，判据由算符与哈密顿量的对易关系给出。

### 5.1 守恒量与对称性

每个守恒量背后都对应一种对称性：能量守恒对应时间平移对称，动量守恒对应空间平移对称，角动量守恒对应转动对称。在量子力学中，这种对应关系体现为相应算符与 $\hat H$ 对易——对称操作不改变系统的能量，因而状态在演化中保持该对称性的量子数不变。

!!! abstract "定理 5.1（守恒量判据与 Ehrenfest 定理）"
    若 $\hat A$ 不显含时间且 $[\hat A,\hat H]=0$，则 $\langle\hat A\rangle$ 不随时间变化，$A$ 为守恒量；此时 $\hat A$ 与 $\hat H$ 有共同本征态，能量本征态可以同时是 $A$ 的本征态。一般地，

    $$\frac{d}{dt}\langle\hat A\rangle=\frac{1}{i\hbar}\langle[\hat A,\hat H]\rangle+\left\langle\frac{\partial\hat A}{\partial t}\right\rangle .$$

??? note "证明"
    **要证**：$\frac{d}{dt}\langle\hat A\rangle=\frac{1}{i\hbar}\langle[\hat A,\hat H]\rangle+\left\langle\frac{\partial\hat A}{\partial t}\right\rangle$；特别地，$\hat A$ 不显含时间且 $[\hat A,\hat H]=0$ 时 $\langle\hat A\rangle$ 不随时间变化。

    由薛定谔方程 $i\hbar\partial_t\psi=\hat H\psi$ 及其共轭 $-i\hbar\partial_t\psi^*=(\hat H\psi)^*$，对 $\langle\hat A\rangle=\int\psi^*\hat A\psi\,d^3r$ 求时间导数：

    $$\frac{d}{dt}\langle\hat A\rangle=\int(\partial_t\psi^*\hat A\psi+\psi^*\hat A\partial_t\psi)d^3r=\frac{1}{i\hbar}\int\psi^*(\hat A\hat H-\hat H\hat A)\psi\,d^3r,$$

    此处用了 $\hat H$ 的厄密性把 $\int(\hat H\psi)^*\hat A\psi$ 化为 $\int\psi^*\hat H\hat A\psi$。若 $\hat A$ 显含时间，再补上 $\langle\partial_t\hat A\rangle$ 项即得 Ehrenfest 定理。于是 $[\hat A,\hat H]=0$ 且 $\partial_t\hat A=0$ 时导数为零。$\square$

### 5.2 常见的守恒量

!!! abstract "命题 5.1（常见的守恒量）"
    设系统的哈密顿量为 $\hat H$。自由粒子的动量守恒（$[\hat\boldsymbol{p},\hat H]=0$）；中心力场中角动量守恒（$[\hat\boldsymbol{L},\hat H]=0$），故氢原子的 $l$、$m$ 是好量子数；若势场为偶函数 $V(-x)=V(x)$，则宇称算符 $\hat P\psi(x)=\psi(-x)$ 与 $\hat H$ 对易，宇称守恒。

反过来，守恒量也给出选择定则：只有使相应量子数改变的跃迁才被允许，这正是光谱线强度的来源之一。

## 例题

!!! example "例 6.1（无限深势阱中的期望值与不确定度）"
    粒子处于宽为 $a$ 的一维无限深势阱（$0\le x\le a$）的第 $n$ 个定态 $\phi_n=\sqrt{\frac2a}\sin\frac{n\pi x}{a}$。求 $\langle x\rangle$、$\Delta x$、$\langle p\rangle$、$\Delta p$，并验证不确定关系。

??? note "解答"
    由对称性 $\langle x\rangle=a/2$。直接积分得

    $$\langle x^2\rangle=\frac{a^2}{3}-\frac{a^2}{2n^2\pi^2},\qquad \Delta x=\frac{a}{\sqrt{12}}\sqrt{1-\frac{6}{n^2\pi^2}} .$$

    动量期望值 $\langle p\rangle=0$（定态为驻波），而

    $$\langle p^2\rangle=\left(\frac{n\pi\hbar}{a}\right)^2,\qquad \Delta p=\frac{n\pi\hbar}{a},$$

    故 $\Delta x\,\Delta p=\frac{\hbar}{\sqrt{12}}\sqrt{n^2\pi^2-6}$。$n=1$ 时约为 $0.57\hbar>\frac\hbar2$，$n\to\infty$ 时该乘积线性增长，不确定关系始终成立。$\square$

!!! example "例 6.2（叠加态的能量测量）"
    某系统处于 $\psi=\frac12\phi_1+\frac{\sqrt3}{2}\phi_2$，其中 $\phi_{1,2}$ 是能量本征态，$E_1=-13.6\,\mathrm{eV}$、$E_2=-3.4\,\mathrm{eV}$。求能量测量取各值的概率与能量期望值。

??? note "解答"
    概率分别为 $|c_1|^2=\frac14$、$|c_2|^2=\frac34$。期望值

    $$\langle H\rangle=\frac14(-13.6)+\frac34(-3.4)=-5.95\,\mathrm{eV}.$$

    若测量得到 $E_2$，则测量后状态塌缩为 $\phi_2$，紧接着重测必得 $E_2$。$\square$

!!! example "例 6.3（对易子的计算）"
    计算 $[\hat x^2,\hat p_x]$，其中 $\hat p_x=-i\hbar\frac{d}{dx}$。

??? note "解答"
    把它作用在任意函数 $f(x)$ 上：

    $$[\hat x^2,\hat p_x]f=x^2(-i\hbar f')-(-i\hbar)(x^2f)'=-i\hbar x^2f'+i\hbar(2xf+x^2f')=2i\hbar xf .$$

    故 $[\hat x^2,\hat p_x]=2i\hbar\hat x$。同理 $[\hat x,\hat p_x^2]=2i\hbar\hat p_x$。$\square$

!!! example "例 6.4（宇称守恒）"
    设势场满足 $V(-x)=V(x)$，定义宇称算符 $\hat P\psi(x)=\psi(-x)$。证明 $[\hat P,\hat H]=0$，并求其本征值。

??? note "解答"
    对任意 $\psi$，有 $\hat P\hat H\psi(x)=\hat H\psi(-x)=-\frac{\hbar^2}{2m}\psi''(-x)+V(-x)\psi(-x)$；而 $\hat H\hat P\psi(x)=-\frac{\hbar^2}{2m}\psi''(-x)+V(x)\psi(-x)$。因 $V$ 为偶函数，两式相等，故 $[\hat P,\hat H]=0$，宇称是守恒量。

    又 $\hat P^2\psi=\psi$，故若 $\hat P\psi=\lambda\psi$ 则 $\lambda^2=1$，即 $\lambda=\pm1$：本征态只能取偶函数或奇函数。$\square$

## 习题

1. 计算 $[\hat x\hat p_x,\hat x]$ 与 $[\hat p_x^2,\hat x]$。
2. 一维无限深势阱中的粒子处于基态，若测量其动量，可能得到哪些值？概率各为多少？
3. 证明：若 $[\hat A,\hat B]=0$ 且 $\hat A$ 的本征值非简并，则 $\hat A$ 的每个本征态也是 $\hat B$ 的本征态。
4. 设谐振子处于 $\psi=\frac{1}{\sqrt2}(\phi_0+\phi_1)$，求能量期望值；若测量能量，得到 $E_0$ 与 $E_1$ 的概率各是多少？

??? note "习题答案"
    **1.** $[\hat x\hat p_x,\hat x]=\hat x[\hat p_x,\hat x]+[\hat x,\hat x]\hat p_x=\hat x(-i\hbar)=-i\hbar\hat x$。$[\hat p_x^2,\hat x]=\hat p_x[\hat p_x,\hat x]+[\hat p_x,\hat x]\hat p_x=-2i\hbar\hat p_x$。

    **2.** 基态 $\phi_1=\sqrt{\frac2a}\sin\frac{\pi x}{a}=\frac{1}{i\sqrt{2a}}(e^{i\pi x/a}-e^{-i\pi x/a})$，故动量只能取 $p=\pm\frac{\pi\hbar}{a}$，概率各为 $\frac12$。注意这与“定态动量为零”并不矛盾：定态上 $\langle p\rangle=0$ 是两种取值的平均。

    **3.** 设 $\hat A\psi_a=a\psi_a$ 且 $a$ 非简并。由 $[\hat A,\hat B]=0$ 得 $\hat A(\hat B\psi_a)=a(\hat B\psi_a)$，说明 $\hat B\psi_a$ 也是本征值为 $a$ 的本征态；由非简并性它必与 $\psi_a$ 成比例，故 $\psi_a$ 是 $\hat B$ 的本征态。

    **4.** $\langle H\rangle=\frac12(E_0+E_1)=\frac12(\frac12\hbar\omega+\frac32\hbar\omega)=\hbar\omega$。测量得 $E_0$ 与 $E_1$ 的概率各为 $\frac12$。

## 相关页面

- 本区目录：[量子物理](../index.md)
- 前置：[波粒二象性与不确定关系](wave-particle.md)、[薛定谔方程与一维定态问题](schrodinger.md)
- 后续：[氢原子与角动量](hydrogen.md)、[自旋与泡利矩阵](spin.md)、[交换对称性与多电子原子](many-electron.md)
- 应用：[二能级体系与量子信息](qubit.md)

## 教材出处

教材：*量子物理*（2025 修订版讲义），第 3 章“波函数与薛定谔方程”，PDF p.103–114。

# 态、表象与测量

量子力学的实验读数不是一条连续轨道，而是一组可能值及其概率。要算出这些数，需要三步：把态写成矢量、把物理量写成算符、把具体势场的本征值问题化成能谱。本页是这条主线的总览，三张子页分别承担这三步。

三页共用一套从波函数抽象出来的语言：内积既给出分量，也给出测量概率与能量本征展开的系数。与之平行的公设式讲法见[形式体系与态矢量](formalism.md)；时间依赖与绘景的处理见[表象、绘景与矩阵力学](pictures.md)。

!!! tip "前置与后续"
    前置：线性代数中的内积空间、正交基与酉变换，见[内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)；傅里叶变换见[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)；物理图像见[波粒二象性与不确定关系](../quantum/wave-particle.md)。
    
    后续：[角动量与自旋](cohen-spin.md)把同一套语言用到角动量；[氢原子与角动量](../quantum/hydrogen.md)给出球坐标下的应用；入门版的测量讨论见[物理量的测量与算符](../quantum/measurement.md)。

## 本页内容

三页共用同一套记号（统一方式见后文「记号约定」）；按表格顺序阅读，正好完成「写态—测量—定谱」三步。

| 页面 | 回答什么问题 |
| :--- | :--- |
| [态矢量与表象](cohen-states-vectors.md) | 波函数怎样编码为 ket 的分量；正交归一基、封闭关系与酉基变换；坐标表象与动量表象的傅里叶变换 |
| [测量与不确定关系](cohen-states-measurement.md) | 可观测量为什么是厄米算符；测量假设与坍缩；期望值、方差与不确定关系；对易与共同本征基 |
| [一维定态与能谱](cohen-states-stationary.md) | 边界条件怎样把谱挑成离散的；无限深势阱与其本征函数的完备性；谐振子的代数解法 |

## 一条主线

三页的共同枢纽是内积 $\langle u_n|\psi\rangle$ 以及由它组成的封闭关系。在第一页它是分量 $c_n$，在第二页 $|c_n|^2$ 是测量概率，在第三页它是能量本征函数的展开系数；同一个数在三种语境下分别承担代数、统计与展开三种角色。

第一页只用线性代数。它把坐标波函数剥成 ket，说明任意态都能按一组正交归一基展开，分量由内积给出，范数平方是分量模方之和；封闭关系使「先展开再求和」还原原态。换基由一个酉矩阵完成，分量与算符矩阵随之作酉变换，内积与概率不变，所以选择表象只是选工具。收尾的坐标—动量表象由傅里叶变换相连，同一态在两组连续基上的波函数互为变换。

第二页把可观测量与读数接上。谱分解把厄米算符写成实本征值与本征子空间投影的加权和；测量假设把读数定为某个本征值，概率由投影算出，测后态是对应本征子空间的归一化投影。期望值与方差成为概率分布的两个矩，不确定度衡量单次读数的分散，其乘积的下界由对易子给出；最后把「能否同时测量」化为代数条件：对易时有共同本征基，不对易时不存在联合概率。

第三页把语言落到两个势场。定态是哈密顿量的本征态；无限深势阱的边界条件把波数挑成 $k=n\pi/L$，能谱是离散的 $E_n\propto n^2$，本征函数完备到足以展开任意态；谐振子则只用对易关系与升降算符给出等间距能谱 $E_n=(n+\frac12)\hbar\omega$，基态能量不为零。前者说明离散谱来自边界条件，后者说明代数关系也能给出整条谱。

三页的一致性可由一个极限核对：无限深势阱的相邻能级间隔

$$\Delta E_n=E_{n+1}-E_n=\frac{(2n+1)\pi^2\hbar^2}{2mL^2}$$

随 $L\to\infty$ 趋于零，离散求和过渡为连续谱上的积分，第三页的完备展开正是第一页连续封闭关系的离散版本。反过来取 $L\to0$，$E_1=\pi^2\hbar^2/(2mL^2)\to\infty$，束缚越紧基态能量越高；这一步同时检查了 $\hbar^2$ 的量纲（$E_1$ 的量纲为能量）。

## 记号约定

- 态与相位：$|\psi\rangle$ 是 ket，$\langle\psi|$ 是 bra，内积 $\langle\varphi|\psi\rangle$ 对右变元线性；物理态归一化为 $\langle\psi|\psi\rangle=1$，整体相位不可观测，而展开系数之间的相对相位决定干涉。
- 算符与单位：可观测量用大写斜体 $A,B,H$，位置与动量算符为 $X,P$，$[X,P]=\mathrm{i}\hbar I$；$A^{\dagger}$ 是厄米共轭，$\mathrm{i}$ 为正体，单位算符记 $I$；默认 SI，能量以 $\mathrm{J}$ 或 $\mathrm{eV}$ 给出，$\hbar=1.054\,571\,817\times10^{-34}\ \mathrm{J\,s}$。
- 基、表象与矩阵：$\{|u_n\rangle\}$ 记离散正交归一基，$\{|x\rangle\}$、$\{|p\rangle\}$ 记连续基；$c_n=\langle u_n|\psi\rangle$，$\psi(x)=\langle x|\psi\rangle$；封闭关系为 $\sum_n|u_n\rangle\langle u_n|=I$ 与 $\int|x\rangle\langle x|\,\mathrm{d}x=I$；$A_{ij}=\langle u_i|A|u_j\rangle$，换基时 $A'=UAU^{\dagger}$。
- 概率与矩：$p_n=\langle\psi|P_n|\psi\rangle=|c_n|^2$（非简并情形）；$\langle A\rangle=\langle\psi|A|\psi\rangle=\sum_na_np_n$；不确定度 $\Delta A=\sqrt{\langle A^2\rangle-\langle A\rangle^2}$；$\Delta A\,\Delta B\ge\frac12|\langle[A,B]\rangle|$。
- 势场符号：无限深势阱宽 $L$、粒子质量 $m$、本征函数 $\varphi_n$ 与能级 $E_n$（每个能级非简并）；一维谐振子角频率 $\omega$、能级 $E_n=(n+\frac12)\hbar\omega$；一维归一化 $\int|\psi|^2\,\mathrm{d}x=1$ 使波函数的量纲为长度的 $-1/2$ 次方。

## 例题

!!! example "例 1（同一势阱叠加态的三页读法）"
    宽度为 $L$ 的一维无限深势阱中，能量本征态 $|\varphi_n\rangle$ 满足 $H|\varphi_n\rangle=E_n|\varphi_n\rangle$ 与 $\langle\varphi_m|\varphi_n\rangle=\delta_{mn}$。$t=0$ 时粒子处于
    
    $$|\psi\rangle=\frac{1}{\sqrt2}\big(|\varphi_1\rangle+\mathrm{i}|\varphi_2\rangle\big).$$
    
    (1) 写出坐标表象波函数 $\psi(x)$ 并核对归一化；(2) 测量能量，求得到 $E_1$、$E_2$ 的概率、$\langle H\rangle$ 与 $\Delta E$；(3) 用势阱能谱求 $E_1,E_2$，说明测得 $E_1$ 后系统处于什么态，再测能量会得到什么。

??? note "解答"
    **（1）态矢量与表象。** 由[态矢量与表象](cohen-states-vectors.md)的定义 3.2，$|\psi\rangle$ 在正交归一基 $\{|\varphi_n\rangle\}$ 上的分量为 $c_n=\langle\varphi_n|\psi\rangle$，即 $c_1=1/\sqrt2$、$c_2=\mathrm{i}/\sqrt2$，其余为零。由同页命题 3.1，范数平方是各分量模方之和：
    
    $$\langle\psi|\psi\rangle=|c_1|^2+|c_2|^2=\frac12+\frac12=1.$$
    
    坐标表象波函数为 $\psi(x)=\langle x|\psi\rangle=\frac{1}{\sqrt2}\big(\varphi_1(x)+\mathrm{i}\varphi_2(x)\big)$。相对相位 $\mathrm{i}$ 不改变两个能量概率，却会改变 $\psi(x)$ 的叠加结构；只有取模方时它才以干涉项出现。
    
    **（2）测量与不确定关系。** 由[测量与不确定关系](cohen-states-measurement.md)的假设 2.1，测量 $H$ 得到 $E_n$ 的概率为 $p_n=|\langle\varphi_n|\psi\rangle|^2=|c_n|^2$，故 $p(E_1)=p(E_2)=1/2$，其余概率为零，总和为 $1$。同页命题 3.1 给出
    
    $$\langle H\rangle=\frac12E_1+\frac12E_2=\frac{E_1+E_2}{2}.$$
    
    再由同页推论 3.1，
    
    $$(\Delta E)^2=\frac{E_1^2+E_2^2}{2}-\Big(\frac{E_1+E_2}{2}\Big)^2=\frac{(E_2-E_1)^2}{4},$$
    
    故 $\Delta E=(E_2-E_1)/2$；$E_n$ 与 $\Delta E$ 都以能量为单位。
    
    **（3）一维定态与能谱。** 由[一维定态与能谱](cohen-states-stationary.md)的命题 2.1，
    
    $$E_1=\frac{\pi^2\hbar^2}{2mL^2},\qquad E_2=\frac{2\pi^2\hbar^2}{mL^2},\qquad \Delta E=\frac{3\pi^2\hbar^2}{4mL^2},$$
    
    代入 (2) 得 $\langle H\rangle=\frac{5\pi^2\hbar^2}{4mL^2}$。同页命题 2.1 说明每个能级非简并；测得 $E_1$ 后，假设 2.1 的投影把态变为 $P_1|\psi\rangle/\sqrt{p_1}=|\varphi_1\rangle$（$P_1=|\varphi_1\rangle\langle\varphi_1|$），紧接着再测能量必得 $E_1$，概率为 $1$。这一展开能成立，是因为同页命题 3.1 保证 $\{\varphi_n\}$ 完备。
    
    三问共用同一个分量 $c_n=\langle\varphi_n|\psi\rangle$：它在 (1) 中是波函数的展开系数，在 (2) 中是概率幅，在 (3) 中是能量本征展开的系数；$|c_1|^2+|c_2|^2=1$ 在三页给出同一归一化。它也对上了主线中的极限：$L$ 增大时 $E_2-E_1\propto L^{-2}\to0$，离散能级趋于连续谱。

## 相关页面

- 子页：[态矢量与表象](cohen-states-vectors.md)——波函数、Dirac 记号与基变换；[测量与不确定关系](cohen-states-measurement.md)——算符、测量假设与不确定关系；[一维定态与能谱](cohen-states-stationary.md)——无限深势阱、完备性与谐振子。
- 平行路线：[形式体系与态矢量](formalism.md)——同一组主题的公设式讲法；[表象、绘景与矩阵力学](pictures.md)——时间依赖放在态上还是算符上。
- 后续：[角动量与自旋](cohen-spin.md)——把态空间与测量假设用到二维自旋空间。
- 数学工具：[内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)——内积空间、正交基与酉变换；[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)——傅里叶变换与 Plancherel 定理。
- 入门图像：[波粒二象性与不确定关系](../quantum/wave-particle.md)——波函数的统计诠释；[薛定谔方程与一维定态问题](../quantum/schrodinger.md)、[物理量的测量与算符](../quantum/measurement.md)——入门版的一维定态与测量；[氢原子与角动量](../quantum/hydrogen.md)——球坐标下的应用。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。

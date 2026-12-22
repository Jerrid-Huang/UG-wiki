# 角动量代数与本征谱

角动量（angular momentum）在量子力学里首先不是动力学量，而是转动对称性的生成元：只要三维转动群确定，对易关系与本征谱就全部确定，与具体系统的哈密顿量无关。本页从转动对称性的生成元出发，依次导出对易关系、角动量平方与第三分量的谱，并在标准相位下把相关矩阵元全部定出。结论是它们的共同本征值只能取一组离散值，由整数或半整数的角动量量子数标记，其具体实现见后续页面。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的算符、本征值问题与对易关系；球坐标与特殊函数见[数学物理方法](../../math/math-physics/index.md)。

    后续：[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md) 把 $\boldsymbol J$ 实现成作用在空间波函数上的算符；[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md) 用本页的矩阵元处理两个角动量的合成。

## 1. 转动算符与生成元

把系统整体绕单位轴 $\hat{\boldsymbol n}$ 转过角 $\theta$，态矢量按一个幺正算符变换。绕不同轴的转动次序会影响结果，所以转动群是非阿贝尔的；有限转动是无穷小转动的累乘，刻画无穷小转动的三个生成元就是角动量。

!!! abstract "定义 1.1（转动算符与角动量）"
    绕单位轴 $\hat{\boldsymbol n}$ 转动角 $\theta$ 的**转动算符**（rotation operator）为

    $$D(\hat{\boldsymbol n},\theta)=\exp\left(-\frac{\mathrm{i}}{\hbar}\theta\,\hat{\boldsymbol n}\cdot\boldsymbol J\right),$$

    其中 $\boldsymbol J=(J_1,J_2,J_3)$ 是三个厄米算符（Hermitian operator），称为系统的**角动量**，也是转动群的生成元。满足 $D(R_2R_1)=D(R_2)D(R_1)$ 的算符族称为转动群的一个**表示**（representation）；主动转动下可观测量按 $A\mapsto D^\dagger(R)AD(R)$ 变换。

绕 3 轴的转动是常用特例：$D_z(\varphi)=\exp(-\mathrm{i}\varphi J_3/\hbar)$。本页统一记 $J_3$（即 $J_z$），它与球坐标的方位角 $\varphi$ 对应。

## 2. 角动量的对易关系

生成元之间的对易关系是转动群非阿贝尔性的无穷小版本，因此角动量代数来自几何，而不是某条动力学假设。

!!! abstract "定理 2.1（角动量对易关系）"
    设 $D(R)$ 是三维转动群的一个幺正表示，$\boldsymbol J$ 为其厄米生成元。则

    $$[J_i,J_j]=\mathrm{i}\hbar\,\epsilon_{ijk}J_k,$$

    其中 $\epsilon_{ijk}$ 是 Levi–Civita 符号（$\epsilon_{123}=1$，奇置换变号，重复指标为零），重复指标求和。这组关系不依赖系统的内部结构，轨道角动量、自旋与场的角动量都服从同一代数。

??? note "证明"
    **要证**：$[J_i,J_j]=\mathrm{i}\hbar\epsilon_{ijk}J_k$。

    **已知**：定义 1.1 的无穷小展开 $D(\delta\boldsymbol\omega)=1-\frac{\mathrm{i}}{\hbar}\delta\boldsymbol\omega\cdot\boldsymbol J+O(\delta\omega^2)$；表示关系 $D(R_2R_1)=D(R_2)D(R_1)$；三维转动中两个无穷小转动的交换子对应转动矢量 $\delta\boldsymbol\omega_1\times\delta\boldsymbol\omega_2$。

    **第一步（群中的交换子）**：令 $R_a=1+\delta\Omega_a$ 为绕轴 $a$ 的无穷小转动，$\delta\Omega_a$ 为 $O(\delta\omega)$。利用 $\delta\Omega_a^2=O(\delta\omega^2)$ 展开 $R_1R_2R_1^{-1}R_2^{-1}$，得

    $$R_1R_2R_1^{-1}R_2^{-1}=1+[\delta\Omega_1,\delta\Omega_2]+O(\delta\omega^3).$$

    该交换子是绕转动矢量 $\delta\boldsymbol\omega_1\times\delta\boldsymbol\omega_2$ 的无穷小转动。

    **第二步（表示中的交换子）**：由表示关系，左边等于 $D(R_1)D(R_2)D(R_1)^{-1}D(R_2)^{-1}$。代入定义 1.1 的展开并保留二阶项：

    $$D(R_1)D(R_2)D(R_1)^{-1}D(R_2)^{-1}=1-\frac{1}{\hbar^2}\delta\omega_1^i\delta\omega_2^j[J_i,J_j]+O(\delta\omega^3).$$

    右边由第一步的转动矢量写成

    $$1-\frac{\mathrm{i}}{\hbar}(\delta\boldsymbol\omega_1\times\delta\boldsymbol\omega_2)\cdot\boldsymbol J=1-\frac{\mathrm{i}}{\hbar}\epsilon_{ijk}\delta\omega_1^i\delta\omega_2^jJ_k+O(\delta\omega^3).$$

    **第三步（比较系数）**：二阶项对任意的 $\delta\boldsymbol\omega_1,\delta\boldsymbol\omega_2$ 相等，故

    $$-\frac{1}{\hbar^2}[J_i,J_j]=-\frac{\mathrm{i}}{\hbar}\epsilon_{ijk}J_k,$$

    即 $[J_i,J_j]=\mathrm{i}\hbar\epsilon_{ijk}J_k$。

    **结论**：角动量的对易关系由转动群的交换子唯一确定。$\square$

对易关系只用了转动群的乘法结构：$\hbar$ 来自生成元的量纲，$\epsilon_{ijk}$ 来自三维转动的定向。轨道、自旋与场的实现可以不同，但生成元都服从同一代数；下一节只再用 $J_i$ 的厄米性与这组关系。

## 3. 升降算符与卡西米尔算符

$J_1,J_2,J_3$ 彼此不对易，不能同时对角化；但可以构造与三者都对易的角动量平方，并把 $J_1,J_2$ 组合成两个线性组合。这样对易关系化简，组合后的算符作用在共同本征态上只改变一个量子数。

!!! abstract "命题 3.1（角动量代数的常用形式）"
    设 $J_i$ 为厄米算符并满足定理 2.1。定义 $J^2=J_1^2+J_2^2+J_3^2$ 与**升降算符**（ladder operator）$J_\pm=J_1\pm\mathrm{i}J_2$。则

    $$[J^2,J_i]=0,\qquad [J_3,J_\pm]=\pm\hbar J_\pm,\qquad [J_+,J_-]=2\hbar J_3,$$

    且 $J_\pm^\dagger=J_\mp$，以及恒等式

    $$J^2=J_3^2+\frac12(J_+J_-+J_-J_+),\qquad J_\mp J_\pm=J^2-J_3^2\mp\hbar J_3.$$

??? note "证明"
    **要证**：上述对易关系、$J_\pm^\dagger=J_\mp$ 以及关于 $J^2$、$J_\mp J_\pm$ 的恒等式成立。

    **已知**：定理 2.1 及其轮换；$J_\pm=J_1\pm\mathrm{i}J_2$；$J_i$ 厄米。

    **第一步（$J^2$ 与各分量对易）**：由乘积法则，

    $$[J^2,J_3]=[J_1^2,J_3]+[J_2^2,J_3]=J_1[J_1,J_3]+[J_1,J_3]J_1+J_2[J_2,J_3]+[J_2,J_3]J_2.$$

    代入 $[J_1,J_3]=-\mathrm{i}\hbar J_2$、$[J_2,J_3]=\mathrm{i}\hbar J_1$，四项两两相消，故 $[J^2,J_3]=0$；把下标按 $1\to2\to3\to1$ 轮换，同样得 $[J^2,J_1]=[J^2,J_2]=0$。

    **第二步（$J_3$ 与升降算符）**：

    $$[J_3,J_\pm]=[J_3,J_1]\pm\mathrm{i}[J_3,J_2]=\mathrm{i}\hbar J_2\pm\mathrm{i}(-\mathrm{i}\hbar J_1)=\pm\hbar(J_1\pm\mathrm{i}J_2)=\pm\hbar J_\pm.$$

    **第三步（$J_+$ 与 $J_-$、恒等式）**：

    $$[J_+,J_-]=[J_1+\mathrm{i}J_2,J_1-\mathrm{i}J_2]=-\mathrm{i}[J_1,J_2]+\mathrm{i}[J_2,J_1]=2\hbar J_3.$$

    由 $J_i$ 厄米得 $J_\pm^\dagger=J_1\mp\mathrm{i}J_2=J_\mp$。把乘积展开，

    $$J_-J_+=J_1^2+J_2^2+\mathrm{i}[J_1,J_2]=J^2-J_3^2-\hbar J_3,$$

    $$J_+J_-=J_1^2+J_2^2-\mathrm{i}[J_1,J_2]=J^2-J_3^2+\hbar J_3,$$

    两式相加除以 $2$ 即得 $J^2=J_3^2+\frac12(J_+J_-+J_-J_+)$。

    **结论**：$[J^2,J_i]=0$，$J_\pm$ 把 $J_3$ 的本征值升降 $\hbar$，$J_\mp J_\pm$ 的取值只由 $J^2,J_3$ 决定。$\square$

$J^2$ 与所有生成元对易，因此是角动量代数的**卡西米尔算符**（Casimir operator）：它在固定 $j$ 的阶梯上取同一个值，可用来标记该阶梯；这个值由下一节求出。

## 4. 角动量的本征态

因为 $J^2$ 与 $J_3$ 对易，二者有共同本征态。固定 $J^2$ 的本征值后，$J_\pm$ 把 $J_3$ 的本征值逐级移动；范数非负迫使阶梯在两端终止，这一条件决定整条谱。

!!! abstract "定理 4.1（角动量谱）"
    设 $J_i$ 是有限维态空间（或 $J^2$ 的离散谱子空间）上的厄米算符并满足定理 2.1。则 $J^2$ 与 $J_3$ 有共同本征态；从任一共同本征态出发反复施加 $J_\pm$，所得阶梯内的归一化态 $|jm\rangle$ 满足

    $$J^2|jm\rangle=\hbar^2j(j+1)|jm\rangle,\qquad J_3|jm\rangle=\hbar m|jm\rangle,$$

    其中 $j=0,\frac12,1,\frac32,\dots$，对给定的 $j$ 有 $m=-j,-j+1,\dots,j$，共 $2j+1$ 个态。

??? note "证明"
    **要证**：$J^2$ 的本征值为 $\hbar^2j(j+1)$，$J_3$ 的本征值为 $\hbar m$，且 $m=-j,\dots,j$，$j$ 为非负整数或半整数。

    **已知**：$J_i$ 厄米并满足定理 2.1；有限维空间中对易厄米算符有共同本征基；命题 3.1 的 $[J_3,J_\pm]=\pm\hbar J_\pm$、$[J^2,J_\pm]=0$、$J_\pm^\dagger=J_\mp$ 与 $J_\mp J_\pm=J^2-J_3^2\mp\hbar J_3$。取共同本征态 $|m\rangle$，记 $J_3|m\rangle=\hbar m|m\rangle$、$J^2|m\rangle=\hbar^2\lambda|m\rangle$（$m,\lambda$ 为实数）。

    **第一步（升降与范数）**：由对易关系，

    $$J_3J_\pm|m\rangle=\hbar(m\pm1)J_\pm|m\rangle,\qquad J^2J_\pm|m\rangle=\hbar^2\lambda J_\pm|m\rangle,$$

    故 $J_\pm|m\rangle$ 仍是共同本征态（或零），$m$ 改变 $\pm1$ 且 $\lambda$ 不变。计算范数：

    $$\|J_\pm|m\rangle\|^2=\langle m|J_\mp J_\pm|m\rangle=\hbar^2\big[\lambda-m(m\pm1)\big]\ge0.$$

    两式分别给出 $\lambda\ge m(m+1)$ 与 $\lambda\ge m(m-1)$，故 $m$ 有上、下界。

    **第二步（阶梯终止）**：设阶梯上、下端为 $m_+$、$m_-$，则 $J_+|m_+\rangle=0$、$J_-|m_-\rangle=0$，否则会得到超出界的态。代入范数公式，

    $$\lambda=m_+(m_++1)=m_-(m_--1).$$

    两式相减得 $(m_++m_-)(m_+-m_-+1)=0$；因为 $m_+\ge m_-$，第二个因子非零，故 $m_-=-m_+$。由 $m_+\ge m_-=-m_+$ 得 $m_+\ge0$，记 $j=m_+$，则 $\lambda=j(j+1)$、$m_+=j$、$m_-=-j$。

    **第三步（量子化）**：从 $m_-=-j$ 出发反复施加 $J_+$，每步加 $1$，经过 $2j$ 步到达 $m_+=j$，故 $2j$ 是非负整数，即 $j=0,\frac12,1,\dots$。于是 $m=-j,-j+1,\dots,j$，共 $2j+1$ 个。

    **结论**：角动量谱只能是 $\hbar^2j(j+1)$ 与 $\hbar m$，$j$ 为整数或半整数。$\square$

范数非负给出 $m$ 的有界性；有限维（或离散谱）只是保证共同本征态存在。$j$ 可取任意非负整数或半整数，$j=0$ 给出 1 维标量表示，$j=\frac12$ 给出 2 维表示。

## 5. 升降算符的矩阵元

谱给定后，$J_\pm$ 作用在一个本征态上只改变 $m$ 一步。系数由范数定出模、由相位约定定出符号，于是固定 $j$ 的整个阶梯内所有矩阵元都被唯一确定。

!!! abstract "定理 5.1（升降算符的矩阵元）"
    在定理 4.1 的同一个 $2j+1$ 维阶梯中取归一化态 $|jm\rangle$。在标准相位约定（Condon–Shortley）下，

    $$J_\pm|jm\rangle=\hbar\sqrt{j(j+1)-m(m\pm1)}\,|j,m\pm1\rangle,$$

    其中 $m=\pm j$ 时相应右端为零（越出阶梯的项按零理解）。

??? note "证明"
    **要证**：$J_\pm|jm\rangle$ 的系数为 $\hbar\sqrt{j(j+1)-m(m\pm1)}$。

    **已知**：同一阶梯内 $J_\pm|jm\rangle$ 正比于 $|j,m\pm1\rangle$（端点为零），且范数为 $\hbar^2[j(j+1)-m(m\pm1)]$（定理 4.1 第一步）；标准相位约定取非零系数为非负实数。

    **第一步（比例关系）**：记 $J_\pm|jm\rangle=c_\pm|j,m\pm1\rangle$。当 $m=j$ 时 $J_+|j,j\rangle=0$，当 $m=-j$ 时 $J_-|j,-j\rangle=0$；其余 $m$ 由定理 4.1 的阶梯只含一个归一化态，比例关系成立。

    **第二步（模由范数定出）**：由 $|j,m\pm1\rangle$ 归一化，

    $$|c_\pm|^2=\|J_\pm|jm\rangle\|^2=\hbar^2\big[j(j+1)-m(m\pm1)\big].$$

    **第三步（标准相位定号）**：标准约定要求 $c_\pm$ 为非负实数，故 $c_\pm=\hbar\sqrt{j(j+1)-m(m\pm1)}$；端点处根号为零，与 $J_\pm|jm\rangle=0$ 一致。

    **结论**：升降算符的矩阵元完全由角动量代数确定。$\square$

相位按标准约定固定后，$J_1=(J_++J_-)/2$ 与 $J_2=(J_+-J_-)/(2\mathrm{i})$ 在同一阶梯内的矩阵也随之确定；$j=1$ 的显式矩阵见例 1，$j=\frac12$ 的矩阵与 Pauli 矩阵相差因子 $\hbar/2$（见[自旋与泡利矩阵](../quantum/spin.md)）。

## 6. 固定 $j$ 的表示空间

固定 $j$ 的 $2j+1$ 个态张成一个在 $J_i$ 下封闭的有限维空间。下面证明它不能进一步分解为更小的不变子空间，并确定 $J_i$ 在其中的矩阵。

!!! abstract "命题 6.1（固定 $j$ 的不可约表示）"
    设 $\mathcal H_j=\operatorname{span}\{|jm\rangle:m=-j,\dots,j\}$ 为定理 4.1 的阶梯张成的 $2j+1$ 维空间。则

    (1) $J_i\mathcal H_j\subset\mathcal H_j$，且 $J^2|_{\mathcal H_j}=\hbar^2j(j+1)I$（$I$ 为单位算符）；

    (2) $\mathcal H_j$ 不含非零真子空间 $\mathcal V$ 满足 $J_i\mathcal V\subset\mathcal V$，即 $\mathcal H_j$ 给出一个**不可约表示**（irreducible representation）；

    (3) $J_1,J_2,J_3$ 在基 $\{|jm\rangle\}$ 下的矩阵由定理 5.1 完全确定。

??? note "证明"
    **要证**：$\mathcal H_j$ 在 $J_i$ 下不变、不含非零真不变子空间，且 $J_i$ 的矩阵由定理 5.1 确定。

    **已知**：定理 4.1 的谱与定理 5.1 的矩阵元；$J_1=(J_++J_-)/2$、$J_2=(J_+-J_-)/(2\mathrm{i})$。

    **第一步（不变性）**：$J_3|jm\rangle=\hbar m|jm\rangle$ 仍在 $\mathcal H_j$ 中；$J_\pm|jm\rangle$ 正比于 $|j,m\pm1\rangle$，在 $m=\pm j$ 时为零，故 $J_\pm$ 也保持 $\mathcal H_j$；$J_1,J_2$ 是 $J_\pm$ 的线性组合，所以 $J_i\mathcal H_j\subset\mathcal H_j$。又 $J^2$ 在 $\mathcal H_j$ 上取常数 $\hbar^2j(j+1)$。

    **第二步（不可约性）**：设 $\{0\}\ne\mathcal V\subset\mathcal H_j$ 是 $J_i$ 不变子空间；因 $J_\pm$ 是 $J_1,J_2$ 的线性组合，$J_\pm$ 也保持 $\mathcal V$。取 $0\ne|v\rangle\in\mathcal V$ 并按 $|jm\rangle$ 展开，取其中系数非零且 $m$ 最小的分量 $|jm_0\rangle$；对 $|v\rangle$ 施加 $J_+^{j-m_0}$ 后只有该分量存活，得到非零的 $|j,j\rangle\in\mathcal V$；再反复施加 $J_-$ 得到所有 $|jm\rangle\in\mathcal V$，故 $\mathcal V=\mathcal H_j$。

    **第三步（矩阵确定）**：在基 $\{|jm\rangle\}$ 中，$J_3$ 是对角矩阵，$J_\pm$ 的矩阵元由定理 5.1 给出，$J_1,J_2$ 由上述线性组合得到，故三个分量的矩阵完全确定。

    **结论**：固定 $j$ 的 $2j+1$ 个态构成不可约表示，其矩阵由 $j$ 唯一确定。$\square$

多个这样的空间可以彼此正交地并列，记作 $\bigoplus_j\mathcal H_j$；两个角动量并存时总空间是张量积，并按 $j$ 重新分解，见[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)。量子谱的经典对应见[刚体运动学与定点转动](../mechanics/rigid-body.md)。

## 例题

!!! example "例 1（$j=1$ 的矩阵表示）"
    取 $J_3$ 的本征基 $\{|1,1\rangle,|1,0\rangle,|1,-1\rangle\}$。(1) 用定理 5.1 写出 $J_+$ 与 $J_-$ 的 $3\times3$ 矩阵；(2) 写出 $J_3$、$J^2$ 与 $J_1=(J_++J_-)/2$；(3) 用矩阵乘法验证 $J_-J_+|1,0\rangle=2\hbar^2|1,0\rangle$。

??? note "解答"
    **（1）** 由定理 5.1，$J_+|1,0\rangle=\hbar\sqrt2|1,1\rangle$、$J_+|1,-1\rangle=\hbar\sqrt2|1,0\rangle$、$J_+|1,1\rangle=0$；$J_-$ 的矩阵元是 $J_+$ 的共轭转置。按 $(1,0,-1)$ 的顺序排列，

    $$J_+=\hbar\begin{pmatrix}0&\sqrt2&0\\0&0&\sqrt2\\0&0&0\end{pmatrix},\qquad J_-=J_+^\dagger=\hbar\begin{pmatrix}0&0&0\\\sqrt2&0&0\\0&\sqrt2&0\end{pmatrix}.$$

    **（2）** $J_3=\hbar\operatorname{diag}(1,0,-1)$，$J^2=\hbar^2j(j+1)I=2\hbar^2I$，而

    $$J_1=\frac{J_++J_-}{2}=\frac{\hbar}{\sqrt2}\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix}.$$

    **（3）** 先作用 $J_+$：$J_+|1,0\rangle=\hbar\sqrt2\,|1,1\rangle$；再作用 $J_-$：$J_-(\hbar\sqrt2|1,1\rangle)=\hbar\sqrt2\cdot\hbar\sqrt2\,|1,0\rangle=2\hbar^2|1,0\rangle$。这与范数公式 $\hbar^2[j(j+1)-m(m+1)]$ 在 $j=1,m=0$ 处取 $2\hbar^2$ 一致。

## 习题

1. 在 $j=\frac12$ 的 $J_3$ 本征基 $\{|{\tfrac12},{\tfrac12}\rangle,|{\tfrac12},{-\tfrac12}\rangle\}$ 中，用定理 4.1 与定理 5.1 写出 $J_3$、$J^2$、$J_+$、$J_-$ 的矩阵，并验证 $J_1^2+J_2^2+J_3^2=J^2$。
2. 对任意固定的 $j$，利用命题 3.1 的恒等式计算 $\langle jm|J_1^2+J_2^2|jm\rangle$，并证明 $\langle jm|J_1|jm\rangle=\langle jm|J_2|jm\rangle=0$。

??? note "习题答案"
    **1.** $J_3=\frac{\hbar}{2}\begin{pmatrix}1&0\\0&-1\end{pmatrix}$，$J^2=\frac34\hbar^2 I$。由定理 5.1，$J_+|{\tfrac12},{-\tfrac12}\rangle=\hbar|{\tfrac12},{\tfrac12}\rangle$，$J_+|{\tfrac12},{\tfrac12}\rangle=J_-|{\tfrac12},{-\tfrac12}\rangle=0$，故

    $$J_+=\hbar\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad J_-=J_+^\dagger=\hbar\begin{pmatrix}0&0\\1&0\end{pmatrix}.$$

    于是 $J_1=\frac{\hbar}{2}\begin{pmatrix}0&1\\1&0\end{pmatrix}$，$J_2=\frac{\hbar}{2}\begin{pmatrix}0&-\mathrm{i}\\\mathrm{i}&0\end{pmatrix}$，$J_1^2=J_2^2=J_3^2=\frac{\hbar^2}{4}I$，三式相加得 $J_1^2+J_2^2+J_3^2=\frac34\hbar^2I=J^2$。

    **2.** 由命题 3.1，$J_+J_-+J_-J_+=2(J^2-J_3^2)$，故

    $$\langle jm|J_1^2+J_2^2|jm\rangle=\frac12\langle jm|J_+J_-+J_-J_+|jm\rangle=\hbar^2\big[j(j+1)-m^2\big].$$

    又 $J_\pm$ 把 $m$ 变为 $m\pm1$，与 $|jm\rangle$ 正交，故 $\langle jm|J_\pm|jm\rangle=0$；由 $J_1=(J_++J_-)/2$、$J_2=(J_+-J_-)/(2\mathrm{i})$ 得两个期望值都为零。

## 相关页面

- 概览：[角动量与对称性](angular-momentum.md)——本页所属的三页总览。
- 下一个主题：[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md)——把 $\boldsymbol J$ 实现成球坐标下的微分算符。
- 平行主题：[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)——用本页的矩阵元合成两个角动量。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。

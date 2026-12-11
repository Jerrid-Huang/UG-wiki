# 角动量代数与本征谱

角动量在量子力学里首先不是动力学量，而是转动对称性的生成元：只要三维空间的转动群确定，对易关系与本征谱就全部确定，与具体系统无关。本页从转动算符出发导出角动量代数，引入升降算符，再用「阶梯必须停住」定出整条谱与矩阵元。球坐标下的实现见[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md)，两个角动量的合成见[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的算符、本征值问题与对易关系；球坐标与特殊函数见[数学物理方法](../../math/math-physics/index.md)。

    后续：[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md) 把 $\mathbf J$ 实现成作用在空间波函数上的算符；[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md) 直接用本页的矩阵元处理两个角动量的合成；$j=\frac12$ 的具体实现见[自旋与泡利矩阵](../quantum/spin.md)。

## 1. 转动算符与生成元

把系统整体转动一个角度，态矢量按某个幺正算符变换。转动群是非阿贝尔的：绕不同轴转动的次序会影响结果。既然有限转动是无穷小转动的累乘，写出无穷小转动就确定了整个群，而这一步引入的三个生成元就是角动量。

!!! abstract "定义 1.1（转动算符与角动量）"
    绕单位轴 $\hat{\boldsymbol n}$ 转动角 $\theta$ 的**转动算符**（rotation operator）为

    $$D(\hat{\boldsymbol n},\theta)=\exp\left(-\frac{i}{\hbar}\theta\,\hat{\boldsymbol n}\cdot\mathbf J\right),$$

    其中三个厄米算符 $\mathbf J=(J_1,J_2,J_3)$ 称为系统的**角动量**（angular momentum），也是转动群的生成元。有限转动满足表示关系 $D(R_2R_1)=D(R_2)D(R_1)$；主动转动下可观测量按 $A\mapsto D^\dagger(R)AD(R)$ 变换。

## 2. 角动量的对易关系

生成元之间的对易关系正是这种非阿贝尔性的无穷小版本，角动量代数因此是几何的结果，而不是某条动力学假设。

!!! abstract "定理 2.1（角动量对易关系）"
    转动算符的生成元满足

    $$[J_i,J_j]=i\hbar\,\epsilon_{ijk}J_k.$$

    这条代数不依赖于系统的内部结构，自旋、轨道角动量与场的角动量都服从同一组关系。

??? note "证明"
    **要证**：$[J_i,J_j]=i\hbar\epsilon_{ijk}J_k$。

    **已知**：$D(\delta\boldsymbol\omega)=1-\frac{i}{\hbar}\delta\boldsymbol\omega\cdot\mathbf J+O(\delta\omega^2)$ 是无穷小转动；$D$ 是转动群的表示，$D(R_2R_1)=D(R_2)D(R_1)$；三维转动中两个无穷小转动之交换子对应转动矢量 $\delta\boldsymbol\omega_1\times\delta\boldsymbol\omega_2$。

    **第一步（在群中算交换子）**：考虑 $R_1R_2R_1^{-1}R_2^{-1}$，其中 $R_a$ 是绕轴 $a$ 的无穷小转动。把 $R_a=1+\delta\Omega_a$ 展开，利用 $\delta\Omega_a^2=O(\delta\omega^2)$，

    $$R_1R_2R_1^{-1}R_2^{-1}=1+[\delta\Omega_1,\delta\Omega_2]+O(\delta\omega^3).$$

    几何上 $[\delta\Omega_1,\delta\Omega_2]$ 是绕 $\delta\boldsymbol\omega_1\times\delta\boldsymbol\omega_2$ 的无穷小转动，即其转动矢量为 $\delta\boldsymbol\omega_1\times\delta\boldsymbol\omega_2$。

    **第二步（在表示中算交换子）**：由表示关系，

    $$D(R_1)D(R_2)D(R_1)^{-1}D(R_2)^{-1}=D(R_1R_2R_1^{-1}R_2^{-1}).$$

    左边把 $D=1-\frac{i}{\hbar}\delta\boldsymbol\omega\cdot\mathbf J$ 代入，展开到二阶：

    $$D(R_1)D(R_2)D(R_1)^{-1}D(R_2)^{-1}=1-\frac{1}{\hbar^2}\delta\omega_1^i\delta\omega_2^j[J_i,J_j]+O(\delta\omega^3).$$

    右边则由第一步的转动矢量写成

    $$1-\frac{i}{\hbar}(\delta\boldsymbol\omega_1\times\delta\boldsymbol\omega_2)\cdot\mathbf J=1-\frac{i}{\hbar}\epsilon_{ijk}\delta\omega_1^i\delta\omega_2^jJ_k+O(\delta\omega^3).$$

    **第三步（比较系数）**：二阶项对任意的 $\delta\boldsymbol\omega_1,\delta\boldsymbol\omega_2$ 相等，故

    $$-\frac{1}{\hbar^2}[J_i,J_j]=-\frac{i}{\hbar}\epsilon_{ijk}J_k,$$

    即 $[J_i,J_j]=i\hbar\epsilon_{ijk}J_k$。

    **结论**：角动量的对易关系由转动群的交换子唯一确定。$\square$

## 3. 升降算符与卡西米尔算符

$J^2$ 与三个分量都对易，而 $J_1,J_2$ 彼此不对易，所以能同时对角化的只有 $J^2$ 与其中一个分量。把剩下的两个自由度组合成 $J_\pm=J_1\pm iJ_2$ 之后，对易关系只剩三条，而且作用在本征态上只改变一个量子数。

!!! abstract "命题 3.1（角动量代数的常用形式）"
    定义 $J^2=J_1^2+J_2^2+J_3^2$ 与升降算符 $J_\pm=J_1\pm iJ_2$。则

    $$[J^2,J_i]=0,\qquad [J_3,J_\pm]=\pm\hbar J_\pm,\qquad [J_+,J_-]=2\hbar J_3,$$

    且 $J_\pm^\dagger=J_\mp$，$J^2=J_3^2+\frac12(J_+J_-+J_-J_+)$。

??? note "证明"
    **要证**：上述四条对易关系与恒等式成立。

    **已知**：$[J_1,J_2]=i\hbar J_3$ 及其轮换（定理 2.1）；$J_\pm=J_1\pm iJ_2$；$J_i$ 厄米。

    **第一步（$J^2$ 与各分量对易）**：由乘积法则，

    $$[J^2,J_3]=[J_1^2,J_3]+[J_2^2,J_3]=J_1[J_1,J_3]+[J_1,J_3]J_1+J_2[J_2,J_3]+[J_2,J_3]J_2.$$

    代入 $[J_1,J_3]=-i\hbar J_2$、$[J_2,J_3]=i\hbar J_1$，四项两两相消，故 $[J^2,J_3]=0$；对 $J_1$ 与 $J_2$ 只需把下标按 $1\to2\to3\to1$ 循环置换，同一计算给出 $[J^2,J_1]=[J^2,J_2]=0$。

    **第二步（$J_3$ 与升降算符）**：

    $$[J_3,J_\pm]=[J_3,J_1]\pm i[J_3,J_2]=i\hbar J_2\pm i(-i\hbar J_1)=\pm\hbar(J_1\pm iJ_2)=\pm\hbar J_\pm.$$

    **第三步（$J_+$ 与 $J_-$）**：

    $$[J_+,J_-]=[J_1+iJ_2,J_1-iJ_2]=-i[J_1,J_2]+i[J_2,J_1]=2\hbar J_3.$$

    最后，$J_\pm^\dagger=J_1\mp iJ_2=J_\mp$，而 $J_+J_-+J_-J_+=2(J_1^2+J_2^2)$，故恒等式成立。

    **结论**：$J^2$ 是卡西米尔算符，$J_\pm$ 把 $J_3$ 的本征值升降 $\hbar$。$\square$

## 4. 角动量的本征态

因为 $J^2$ 与 $J_3$ 对易，二者有共同本征态。固定 $J^2$ 的本征值后，$J_3$ 的谱被升降算符切成一条有限的阶梯：向上走到某处必须停住，否则范数会变成负数。这一条「必须停住」就决定了整个角动量谱。

!!! abstract "定理 4.1（角动量谱）"
    存在共同本征态 $|jm\rangle$ 满足

    $$J^2|jm\rangle=\hbar^2j(j+1)|jm\rangle,\qquad J_3|jm\rangle=\hbar m|jm\rangle,$$

    其中 $j=0,\frac12,1,\frac32,\dots$，对给定的 $j$ 有 $m=-j,-j+1,\dots,j$，共 $2j+1$ 个态。

??? note "证明"
    **要证**：$J^2$ 的本征值为 $\hbar^2j(j+1)$，$J_3$ 的本征值为 $\hbar m$，且 $m=-j,\dots,j$，$j$ 为非负整数或半整数。

    **已知**：$[J^2,J_3]=0$，故有共同本征态；$J_\pm$ 满足 $[J_3,J_\pm]=\pm\hbar J_\pm$、$[J^2,J_\pm]=0$（命题 3.1）；$J_\pm^\dagger=J_\mp$。

    **第一步（升降与范数）**：由对易关系，

    $$J_3J_\pm|jm\rangle=(m\hbar\pm\hbar)J_\pm|jm\rangle,$$

    故 $J_\pm|jm\rangle$ 仍是 $J_3$ 的本征态，本征值变为 $\hbar(m\pm1)$，且 $J^2$ 的本征值不变。计算范数：

    $$\|J_\pm|jm\rangle\|^2=\langle jm|J_\mp J_\pm|jm\rangle=\hbar^2\big[j(j+1)-m(m\pm1)\big].$$

    范数非负给出 $j(j+1)-m(m+1)\ge0$ 与 $j(j+1)-m(m-1)\ge0$，即 $-j\le m\le j$。

    **第二步（阶梯必须终止）**：$m$ 有界，故向上走到某个 $m_+$ 时必须有 $J_+|jm_+\rangle=0$，否则会得到 $m_++1$ 的态；向下走到 $m_-$ 时同样必须有 $J_-|jm_-\rangle=0$，否则会得到 $m_--1$ 的态。由第一步的范数公式，

    $$j(j+1)=m_+(m_++1)=m_-(m_--1).$$

    第一式给出 $m_+=j$（取非负根），第二式给出 $m_-=-j$。

    **第三步（量子化）**：从 $m_-=-j$ 出发反复施加 $J_+$，每步加 $1$，经过 $N$ 步到达 $m_+=j$，故 $2j=N$ 是非负整数，即 $j=0,\frac12,1,\dots$。于是 $m=-j,-j+1,\dots,j$，共 $2j+1$ 个。

    **结论**：角动量谱只能是 $j(j+1)\hbar^2$ 与 $m\hbar$，$j$ 为整数或半整数。$\square$

## 5. 升降算符的矩阵元

谱给定之后，$J_\pm$ 作用在一个本征态上得到的是相邻态的倍数，倍数由第一步的范数公式定出；剩下的一个自由度只剩相位，标准约定把它取成非负实数，于是一个 $j$ 内所有矩阵元都被固定。

!!! abstract "定理 5.1（升降算符的矩阵元）"
    在标准相位约定下，

    $$J_\pm|jm\rangle=\hbar\sqrt{j(j+1)-m(m\pm1)}\,|j,m\pm1\rangle.$$

??? note "证明"
    **要证**：$J_\pm|jm\rangle$ 的系数为 $\hbar\sqrt{j(j+1)-m(m\pm1)}$。

    **已知**：$J_\pm|jm\rangle$ 是 $|j,m\pm1\rangle$ 的倍数（定理 4.1 第一步）；范数公式 $\|J_\pm|jm\rangle\|^2=\hbar^2[j(j+1)-m(m\pm1)]$；标准相位约定取系数为正实数。

    **第一步**：令 $J_\pm|jm\rangle=c_\pm|j,m\pm1\rangle$，由 $|j,m\pm1\rangle$ 归一得 $|c_\pm|^2=\|J_\pm|jm\rangle\|^2=\hbar^2[j(j+1)-m(m\pm1)]$。

    **第二步**：标准约定要求 $c_\pm$ 为非负实数，故 $c_\pm=\hbar\sqrt{j(j+1)-m(m\pm1)}$。

    **结论**：升降算符的矩阵元完全由角动量代数确定。$\square$

## 例题

!!! example "例 1（$j=1$ 的矩阵表示）"
    取 $J_3$ 的本征基 $\{|1,1\rangle,|1,0\rangle,|1,-1\rangle\}$。(1) 用定理 5.1 写出 $J_+$ 与 $J_-$ 的 $3\times3$ 矩阵；(2) 写出 $J_3$、$J^2$ 与 $J_1=(J_++J_-)/2$；(3) 用矩阵乘法验证 $J_-J_+|1,0\rangle=2\hbar^2|1,0\rangle$。

??? note "解答"
    **(1)** 由定理 5.1，$J_+|1,0\rangle=\hbar\sqrt2|1,1\rangle$、$J_+|1,-1\rangle=\hbar\sqrt2|1,0\rangle$、$J_+|1,1\rangle=0$；$J_-$ 的矩阵元是 $J_+$ 的共轭转置。按 $(1,0,-1)$ 的顺序排列，

    $$J_+=\hbar\begin{pmatrix}0&\sqrt2&0\\0&0&\sqrt2\\0&0&0\end{pmatrix},\qquad J_-=J_+^\dagger=\hbar\begin{pmatrix}0&0&0\\\sqrt2&0&0\\0&\sqrt2&0\end{pmatrix}.$$

    **(2)** $J_3=\hbar\operatorname{diag}(1,0,-1)$，$J^2=\hbar^2j(j+1)I=2\hbar^2I$，而

    $$J_1=\frac{J_++J_-}{2}=\frac{\hbar}{\sqrt2}\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix}.$$

    **(3)** 先作用 $J_+$：$J_+|1,0\rangle=\hbar\sqrt2\,|1,1\rangle$；再作用 $J_-$：$J_-(\hbar\sqrt2|1,1\rangle)=\hbar\sqrt2\cdot\hbar\sqrt2\,|1,0\rangle=2\hbar^2|1,0\rangle$。这与范数公式 $\hbar^2[j(j+1)-m(m+1)]$ 在 $j=1,m=0$ 处取 $2\hbar^2$ 一致。

## 习题

1. 由 $J_\pm=J_1\pm iJ_2$ 与 $[J_i,J_j]=i\hbar\epsilon_{ijk}J_k$ 证明 $[J^2,J_\pm]=0$、$[J_3,J_\pm]=\pm\hbar J_\pm$，并说明 $J_\pm|jm\rangle$ 仍是 $J^2$ 的本征态。

2. 用 $J_+J_-=J^2-J_3^2+\hbar J_3$ 与定理 4.1 的谱，证明 $J_+J_-|jm\rangle=\hbar^2\big[j(j+1)-m(m-1)\big]|jm\rangle$，并验证 $m=-j$ 时右边的系数为零。

??? note "习题答案"
    **1.** 由命题 3.1 得 $[J^2,J_3]=0$；把下标循环置换，同一计算给出 $[J^2,J_1]=[J^2,J_2]=0$，故 $[J^2,J_\pm]=[J^2,J_1]\pm i[J^2,J_2]=0$。又 $[J_3,J_\pm]=\pm\hbar J_\pm$。于是

    $$J^2J_\pm|jm\rangle=J_\pm J^2|jm\rangle=\hbar^2j(j+1)J_\pm|jm\rangle,$$

    故 $J_\pm|jm\rangle$ 仍是 $J^2$ 的本征态，本征值不变。

    **2.** 展开 $J_+J_-=(J_1+iJ_2)(J_1-iJ_2)=J_1^2+J_2^2-i[J_1,J_2]=J^2-J_3^2+\hbar J_3$，末一步用了 $[J_1,J_2]=i\hbar J_3$。作用在 $|jm\rangle$ 上，

    $$J_+J_-|jm\rangle=\big[\hbar^2j(j+1)-\hbar^2m^2+\hbar^2m\big]|jm\rangle=\hbar^2\big[j(j+1)-m(m-1)\big]|jm\rangle.$$

    取 $m=-j$ 得 $j(j+1)-(-j)(-j-1)=j(j+1)-j(j+1)=0$，与阶梯在底端停住一致。

## 相关页面

- 概览：[角动量与对称性](angular-momentum.md)——本页所属的三页总览。
- 下一个主题：[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md)——把 $\mathbf J$ 实现成球坐标下的微分算符。
- 平行主题：[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)——用本页的矩阵元合成两个角动量。
- 公设基础：[形式体系与态矢量](formalism.md)——对易关系、谱分解与 Ehrenfest 定理的完整表述。
- 最小非平凡表示：[自旋与泡利矩阵](../quantum/spin.md)——$j=\frac12$ 的泡利矩阵实现。
- 经典对应：[刚体力学](../mechanics/rigid-body.md)——$\mathbf L=I\boldsymbol\omega$ 与对易代数给出的量子谱。

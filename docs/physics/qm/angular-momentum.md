# 角动量与对称性

角动量在量子力学里首先不是动力学量，而是转动对称性的生成元。只要三维空间的转动群确定，角动量的对易关系、本征谱和角动量相加的规则就全部确定，与具体系统无关。本页从转动算符出发导出角动量代数，用升降算符构造本征态，再讨论轨道角动量、Clebsch–Gordan 系数，最后把对称性与守恒量的一般逻辑收束为“与哈密顿量对易的生成元守恒”。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的算符、本征值问题与对易关系；球坐标与特殊函数见[数学物理方法](../../math/math-physics/index.md)。后续：本页的分波量子数与 CG 系数直接用于[定态微扰与散射](perturbation-scattering.md)；[自旋与泡利矩阵](../quantum/spin.md) 是 $j=1/2$ 的具体实现，[氢原子与角动量](../quantum/hydrogen.md) 是 $l$ 取整数的物理实例。

## 1. 转动与角动量代数

把系统整体转动一个角度，态矢量按某个幺正算符变换。转动群是非阿贝尔的：绕不同轴转动的次序会影响结果。生成元之间的对易关系正是这种非阿贝尔性的无穷小版本，角动量代数因此是几何的结果，而不是某条动力学假设。

!!! abstract "定义 1.1（转动算符与角动量）"
    绕单位轴 $\hat{\boldsymbol n}$ 转动角 $\theta$ 的**转动算符**（rotation operator）为
    
    $$D(\hat{\boldsymbol n},\theta)=\exp\left(-\frac{i}{\hbar}\theta\,\hat{\boldsymbol n}\cdot\mathbf J\right),$$
    
    其中三个厄米算符 $\mathbf J=(J_1,J_2,J_3)$ 称为系统的**角动量**（angular momentum），也是转动群的生成元。有限转动满足表示关系 $D(R_2R_1)=D(R_2)D(R_1)$；主动转动下可观测量按 $A\mapsto D^\dagger(R)AD(R)$ 变换。

!!! abstract "定理 1.1（角动量对易关系）"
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

!!! abstract "命题 1.1（角动量代数的常用形式）"
    定义 $J^2=J_1^2+J_2^2+J_3^2$ 与升降算符 $J_\pm=J_1\pm iJ_2$。则
    
    $$[J^2,J_i]=0,\qquad [J_3,J_\pm]=\pm\hbar J_\pm,\qquad [J_+,J_-]=2\hbar J_3,$$
    
    且 $J_\pm^\dagger=J_\mp$，$J^2=J_3^2+\frac12(J_+J_-+J_-J_+)$。

??? note "证明"
    **要证**：上述四条对易关系与恒等式成立。
    
    **已知**：$[J_1,J_2]=i\hbar J_3$ 及其轮换；$J_\pm=J_1\pm iJ_2$；$J_i$ 厄米。
    
    **第一步（$J^2$ 与各分量对易）**：由乘积法则，
    
    $$[J^2,J_3]=[J_1^2,J_3]+[J_2^2,J_3]=J_1[J_1,J_3]+[J_1,J_3]J_1+J_2[J_2,J_3]+[J_2,J_3]J_2.$$
    
    代入 $[J_1,J_3]=-i\hbar J_2$、$[J_2,J_3]=i\hbar J_1$，四项两两相消，故 $[J^2,J_3]=0$；对 $J_1,J_2$ 同理。
    
    **第二步（$J_3$ 与升降算符）**：
    
    $$[J_3,J_\pm]=[J_3,J_1]\pm i[J_3,J_2]=i\hbar J_2\pm i(-i\hbar J_1)=\pm\hbar(J_1\pm iJ_2)=\pm\hbar J_\pm.$$
    
    **第三步（$J_+$ 与 $J_-$）**：
    
    $$[J_+,J_-]=[J_1+iJ_2,J_1-iJ_2]=-i[J_1,J_2]+i[J_2,J_1]=2\hbar J_3.$$
    
    最后，$J_\pm^\dagger=J_1\mp iJ_2=J_\mp$，而 $J_+J_-+J_-J_+=2(J_1^2+J_2^2)$，故恒等式成立。
    
    **结论**：$J^2$ 是卡西米尔算符，$J_\pm$ 把 $J_3$ 的本征值升降 $\hbar$。$\square$

## 2. 角动量的本征态

因为 $J^2$ 与 $J_3$ 对易，二者有共同本征态。固定 $J^2$ 的本征值后，$J_3$ 的谱被升降算符切成一条有限的阶梯：向上走到某处必须停住，否则范数会变成负数。这一条“必须停住”就决定了整个角动量谱。

!!! abstract "定理 2.1（角动量谱）"
    存在共同本征态 $|jm\rangle$ 满足
    
    $$J^2|jm\rangle=\hbar^2j(j+1)|jm\rangle,\qquad J_3|jm\rangle=\hbar m|jm\rangle,$$
    
    其中 $j=0,\frac12,1,\frac32,\dots$，对给定的 $j$ 有 $m=-j,-j+1,\dots,j$，共 $2j+1$ 个态。

??? note "证明"
    **要证**：$J^2$ 的本征值为 $\hbar^2j(j+1)$，$J_3$ 的本征值为 $\hbar m$，且 $m=-j,\dots,j$，$j$ 为非负整数或半整数。
    
    **已知**：$[J^2,J_3]=0$，故有共同本征态；$J_\pm$ 满足 $[J_3,J_\pm]=\pm\hbar J_\pm$、$[J^2,J_\pm]=0$；$J_\pm^\dagger=J_\mp$。
    
    **第一步（升降与范数）**：由对易关系，
    
    $$J_3J_\pm|jm\rangle=(m\hbar\pm\hbar)J_\pm|jm\rangle,$$
    
    故 $J_\pm|jm\rangle$ 仍是 $J_3$ 的本征态，本征值变为 $\hbar(m\pm1)$，且 $J^2$ 的本征值不变。计算范数：
    
    $$\|J_\pm|jm\rangle\|^2=\langle jm|J_\mp J_\pm|jm\rangle=\hbar^2\big[j(j+1)-m(m\pm1)\big].$$
    
    范数非负给出 $j(j+1)-m(m+1)\ge0$ 与 $j(j+1)-m(m-1)\ge0$，即 $-j\le m\le j$。
    
    **第二步（阶梯必须终止）**：$m$ 有界，故向上走到某个 $m_+$ 时必须有 $J_+|jm_+\rangle=0$，否则会得到 $m_++1$ 的态；同理向下走到 $m_-$ 时 $J_-|jm_-\rangle=0$。由第一步的范数公式，
    
    $$j(j+1)=m_+(m_++1)=m_-(m_--1).$$
    
    第一式给出 $m_+=j$（取非负根），第二式给出 $m_-=-j$。
    
    **第三步（量子化）**：从 $m_-=-j$ 出发反复施加 $J_+$，每步加 $1$，经过 $N$ 步到达 $m_+=j$，故 $2j=N$ 是非负整数，即 $j=0,\frac12,1,\dots$。于是 $m=-j,-j+1,\dots,j$，共 $2j+1$ 个。
    
    **结论**：角动量谱只能是 $j(j+1)\hbar^2$ 与 $m\hbar$，$j$ 为整数或半整数。$\square$

!!! abstract "定理 2.2（升降算符的矩阵元）"
    在标准相位约定下，
    
    $$J_\pm|jm\rangle=\hbar\sqrt{j(j+1)-m(m\pm1)}\,|j,m\pm1\rangle.$$

??? note "证明"
    **要证**：$J_\pm|jm\rangle$ 的系数为 $\hbar\sqrt{j(j+1)-m(m\pm1)}$。
    
    **已知**：$J_\pm|jm\rangle$ 是 $|j,m\pm1\rangle$ 的倍数（定理 2.1 第一步）；范数公式 $\|J_\pm|jm\rangle\|^2=\hbar^2[j(j+1)-m(m\pm1)]$；标准相位约定取系数为正实数。
    
    **第一步**：令 $J_\pm|jm\rangle=c_\pm|j,m\pm1\rangle$，由 $|j,m\pm1\rangle$ 归一得 $|c_\pm|^2=\|J_\pm|jm\rangle\|^2=\hbar^2[j(j+1)-m(m\pm1)]$。
    
    **第二步**：标准约定要求 $c_\pm$ 为非负实数，故 $c_\pm=\hbar\sqrt{j(j+1)-m(m\pm1)}$。
    
    **结论**：升降算符的矩阵元完全由角动量代数确定。$\square$

## 3. 轨道角动量与球谐函数

把 $\mathbf J$ 具体化为 $\mathbf L=\mathbf x\times\mathbf p/\hbar$，角动量就有了空间波函数的实现。此时半整数 $l$ 被排除：波函数是空间点的单值函数，绕 $z$ 轴转 $2\pi$ 必须回到自身，不能只差一个负号。特别地，$l=1$ 的三个球谐函数正是直角坐标 $x,y,z$ 的线性组合：矢量在转动下的变换规则就是 $j=1$ 的表示。

!!! abstract "定义 3.1（轨道角动量与球谐函数）"
    单粒子的**轨道角动量**（orbital angular momentum）定义为
    
    $$\mathbf L=\frac{1}{\hbar}\mathbf x\times\mathbf p,\qquad L_i=\epsilon_{ijk}x_jp_k/\hbar,$$
    
    它满足与 $\mathbf J$ 相同的对易关系。球坐标下的共同本征函数称为**球谐函数**（spherical harmonic）：
    
    $$Y_{lm}(\theta,\varphi)=\langle\theta\varphi|lm\rangle,\qquad L^2Y_{lm}=l(l+1)\hbar^2Y_{lm},\quad L_3Y_{lm}=m\hbar Y_{lm}.$$

!!! abstract "定理 3.1（轨道角动量的整数谱）"
    轨道角动量只能取非负整数 $l=0,1,2,\dots$，且 $m=-l,\dots,l$；最高权态为
    
    $$Y_{ll}(\theta,\varphi)=c_l(\sin\theta)^l e^{il\varphi}.$$

??? note "证明"
    **要证**：轨道角动量的 $l$ 只能是非负整数，且最高权态为 $c_l(\sin\theta)^le^{il\varphi}$。
    
    **已知**：球坐标下 $L_\pm=e^{\pm i\varphi}\big(\partial_\theta\pm i\cot\theta\,\partial_\varphi\big)$；最高权态满足 $L_+Y_{ll}=0$；波函数在空间中是单值的，$\varphi\to\varphi+2\pi$ 时 $Y_{ll}$ 不变。
    
    **第一步（解最高权方程）**：$L_+Y_{ll}=0$ 即
    
    $$\left(\partial_\theta+i\cot\theta\,\partial_\varphi\right)Y_{ll}=0.$$
    
    令 $Y_{ll}=f(\theta)e^{il\varphi}$，代入得 $\partial_\theta f-l\cot\theta\,f=0$，其解为 $f=c_l(\sin\theta)^l$。
    
    **第二步（单值性）**：绕 $z$ 轴转 $2\pi$ 时 $e^{il\varphi}\to e^{2\pi il}e^{il\varphi}$，单值性要求 $e^{2\pi il}=1$，故 $l$ 为整数。
    
    **第三步（降梯子）**：$L_-$ 每次把 $m$ 减 $1$，从 $m=l$ 降到 $m=-l$，故所有 $m$ 都是整数；$l$ 非负由 $l(l+1)\ge0$ 与最高权约定给出。
    
    **结论**：轨道角动量的谱为整数，球谐函数 $Y_{lm}$ 是单值的。$\square$

## 4. 角动量相加与 Clebsch–Gordan 系数

两个独立子系统的角动量相加，总空间的维数是两个子空间维数之积，但它作为转动表示是可约的：总角动量取一系列 $j$，每个 $j$ 出现一次。把乘积基换成总角动量基的系数就是 Clebsch–Gordan 系数，它们只由转动群的几何决定。

!!! abstract "定义 4.1（角动量相加与 CG 系数）"
    设 $\mathbf J_1,\mathbf J_2$ 属于独立自由度，$[J_{1i},J_{2j}]=0$，总角动量为 $\mathbf J=\mathbf J_1+\mathbf J_2$。乘积基为 $|j_1m_1j_2m_2\rangle$，总角动量基为 $|j_1j_2jm\rangle$，展开
    
    $$|j_1j_2jm\rangle=\sum_{m_1m_2}\langle j_1m_1j_2m_2|jm\rangle\,|j_1m_1j_2m_2\rangle,$$
    
    系数 $\langle j_1m_1j_2m_2|jm\rangle$ 称为 **Clebsch–Gordan 系数**（CG coefficient）。

!!! abstract "定理 4.1（总角动量的取值范围）"
    给定 $j_1,j_2$，总角动量只能取
    
    $$j=|j_1-j_2|,\,|j_1-j_2|+1,\,\dots,\,j_1+j_2,$$
    
    每个允许的 $j$ 恰好出现一次，且
    
    $$\sum_{j=|j_1-j_2|}^{j_1+j_2}(2j+1)=(2j_1+1)(2j_2+1).$$

??? note "证明"
    **要证**：$j$ 取 $|j_1-j_2|$ 到 $j_1+j_2$ 的每个值各一次，且维数等式成立。
    
    **已知**：$J_z=J_{1z}+J_{2z}$，故 $m=m_1+m_2$；乘积基的 $m$ 取值从 $-j_1-j_2$ 到 $j_1+j_2$；对给定 $m$，乘积态的个数为 $N(m)$。
    
    **第一步（最高权）**：$m$ 的最大值是 $j_1+j_2$，只有一个乘积态 $|j_1,j_1\rangle|j_2,j_2\rangle$，所以 $j_{\max}=j_1+j_2$。
    
    **第二步（数简并）**：不妨设 $j_1\ge j_2$。对允许的 $m$ 且 $|m|\le j_1-j_2$，满足 $m_1+m_2=m$ 的乘积态个数恒为 $N(m)=2j_2+1$。从最高权出发反复降梯，在 $m=j_1-j_2$ 处 $N(m)=2j_2+1$ 恰好等于已出现的多重态数，降梯在此停止，得到 $j=j_1+j_2,\dots,j_1-j_2$。若存在 $j_0<j_1-j_2$，取 $m=j_0$（它是允许的乘积态 $m$ 值）；此时 $j\ge j_1-j_2$ 的 $2j_2+1$ 个多重态各贡献一个态，再加上 $j_0$ 自己的一个态，总数至少为 $2j_2+2$，但 $N(j_0)=2j_2+1$，矛盾。故 $j_{\min}=j_1-j_2$，且每个 $j$ 只出现一次。
    
    **第三步（维数核对）**：于是 $j_{\min}=|j_1-j_2|$，且每个 $j$ 出现一次。对 $j$ 求和，
    
    $$\sum_{j=j_{\min}}^{j_{\max}}(2j+1)=(2j_1+1)(2j_2+1),$$
    
    与乘积空间维数一致。
    
    **结论**：$j$ 取三角不等式允许的每个值一次，总空间分解为 $\bigoplus_j\mathcal H_j$。$\square$

!!! abstract "定理 4.2（CG 系数的正交性）"
    记 $C^{jm}_{m_1m_2}=\langle j_1m_1j_2m_2|jm\rangle$，则
    
    $$\sum_{m_1m_2}(C^{jm}_{m_1m_2})^*C^{j'm'}_{m_1m_2}=\delta_{jj'}\delta_{mm'},\qquad \sum_{jm}C^{jm*}_{m_1m_2}C^{jm}_{m_1'm_2'}=\delta_{m_1m_1'}\delta_{m_2m_2'}.$$

??? note "证明"
    **要证**：CG 系数矩阵是酉矩阵，其行与列分别正交归一。
    
    **已知**：乘积基 $\{|j_1m_1j_2m_2\rangle\}$ 与总角动量基 $\{|j_1j_2jm\rangle\}$ 都是正交归一基；两组基之间的变换矩阵元就是 CG 系数。
    
    **第一步（酉性与矩阵元）**：基变换保持内积，故 $U^\dagger U=UU^\dagger=1$；把行指标 $(j,m)$、列指标 $(m_1,m_2)$ 与 $U_{(jm),(m_1m_2)}=C^{jm}_{m_1m_2}$ 代入，即得两式。
    
    **结论**：CG 系数构成酉矩阵；实际计算时用 $J_\pm$ 作用得到递推关系，再结合归一化与相位约定唯一确定。$\square$

两个自旋 $1/2$ 的合成是最简单的例子：$2\otimes2=1\oplus3$。三重态对称、单态反对称；这个对称性决定了氦原子基态的交换性质，也是理解化学键与磁性的起点。

## 5. 对称性与守恒量

对称性在量子力学里的含义比经典力学更强：它不仅给出守恒量，还给出能级的分类与跃迁的选择规则。连续对称性的生成元若与哈密顿量对易，就是守恒量；若不对易，相应的量子数就不是好量子数。

!!! abstract "定义 5.1（对称变换、标量算符与矢量算符）"
    若幺正算符 $U$ 使所有概率 $|\langle\phi|\psi\rangle|^2$ 保持不变，称 $U$ 为一个**对称变换**（symmetry transformation）。可观测量按 $A\mapsto U^\dagger AU$ 变换。若 $[A,J_i]=0$ 对一切 $i$ 成立，称 $A$ 为转动**标量**；若三个算符 $V_i$ 满足
    
    $$[V_i,J_j]=i\hbar\epsilon_{ijk}V_k,$$
    
    称 $\mathbf V$ 为**矢量算符**（vector operator）。

!!! abstract "定理 5.1（连续对称性给出守恒量）"
    设单参数幺正变换 $U(\alpha)=e^{-i\alpha G/\hbar}$ 是哈密顿量 $H$ 的对称变换，即 $U^\dagger(\alpha)HU(\alpha)=H$ 对一切 $\alpha$ 成立。则 $[G,H]=0$，且 $G$ 的期望值不随时间改变；$G$ 与 $H$ 可同时对角化。

??? note "证明"
    **要证**：$[G,H]=0$，$\frac{d}{dt}\langle G\rangle=0$，且 $G,H$ 可同时对角化。
    
    **已知**：$U(\alpha)=e^{-i\alpha G/\hbar}$，$G$ 厄米；对称性给出 $U^\dagger HU=H$；[形式体系与态矢量](formalism.md) 的定理 5.1（Ehrenfest 定理）。
    
    **第一步（无穷小形式）**：取 $\alpha$ 无穷小，$U=1-i\alpha G/\hbar+O(\alpha^2)$，代入 $U^\dagger HU=H$ 并保留一阶项：
    
    $$H+\frac{i\alpha}{\hbar}[G,H]+O(\alpha^2)=H,$$
    
    故 $[G,H]=0$。
    
    **第二步（守恒）**：由 Ehrenfest 定理，
    
    $$\frac{d}{dt}\langle G\rangle=\frac{1}{i\hbar}\langle[G,H]\rangle+\left\langle\frac{\partial G}{\partial t}\right\rangle=0,$$
    
    因为 $[G,H]=0$ 且 $G$ 不显含时间。
    
    **第三步（同时对角化）**：对易的厄米算符存在共同本征基，故可选 $H$ 的本征态同时是 $G$ 的本征态，$G$ 的本征值就是好量子数。
    
    **结论**：连续对称性的生成元与哈密顿量对易，因而守恒并可用于标记能级。$\square$

!!! abstract "定理 5.2（转动不变性与角动量守恒）"
    若 $[H,J_i]=0$ 对 $i=1,2,3$ 都成立，则 $[H,J^2]=0$、$[H,J_3]=0$，$J^2$ 与 $J_3$ 都是守恒量；$H$ 的本征态可按 $|E,j,m\rangle$ 分类，每个能级至少含一个 $2j+1$ 重的多重态。

??? note "证明"
    **要证**：$[H,J^2]=[H,J_3]=0$，$J^2,J_3$ 守恒，且能级可按 $j,m$ 分类。
    
    **已知**：$[H,J_i]=0$（$i=1,2,3$）；$J^2=J_1^2+J_2^2+J_3^2$；$[J^2,J_3]=0$；定理 5.1。
    
    **第一步（$J^2$ 与 $J_3$ 守恒）**：由乘积法则，$[H,J^2]=\sum_i(J_i[H,J_i]+[H,J_i]J_i)=0$；$[H,J_3]=0$ 是假设。由定理 5.1，$J^2$ 与 $J_3$ 的期望值都不随时间改变。
    
    **第二步（分类）**：$H,J^2,J_3$ 两两对易，故存在共同本征基 $|E,j,m\rangle$。固定 $E,j$ 后，$m=-j,\dots,j$ 共 $2j+1$ 个态具有相同能量（除非另有相互作用破坏转动对称性），这就是转动不变性带来的多重态结构。
    
    **结论**：转动不变的系统可以用 $j,m$ 标记能级，角动量守恒与能级简并是同一件事的两面。$\square$

## 例题

!!! example "例 1（两个自旋 1/2 的合成）"
    用升降算符构造两个自旋 $1/2$ 的四个总自旋态，并验证三重态满足 $S^2=2\hbar^2$、单态满足 $S^2=0$。

??? note "解答"
    记 $|\uparrow\rangle,|\downarrow\rangle$ 为单粒子 $S_z$ 本征态。最高权态为 $|1,1\rangle=|\uparrow\uparrow\rangle$。用 $S_-=S_{1-}+S_{2-}$，
    
    $$S_-|\uparrow\uparrow\rangle=\hbar\big(|\downarrow\uparrow\rangle+|\uparrow\downarrow\rangle\big),$$
    
    而 $S_-|1,1\rangle=\hbar\sqrt2|1,0\rangle$，故
    
    $$|1,0\rangle=\frac{1}{\sqrt2}\big(|\uparrow\downarrow\rangle+|\downarrow\uparrow\rangle\big),\qquad |1,-1\rangle=|\downarrow\downarrow\rangle.$$
    
    与 $|1,0\rangle$ 正交的单态为
    
    $$|0,0\rangle=\frac{1}{\sqrt2}\big(|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle\big).$$
    
    在 $|1,0\rangle$ 上 $S_z=0$，且 $S_+S_-|1,0\rangle=2\hbar^2|1,0\rangle$，故 $S^2=S_z^2+\hbar S_z+S_-S_+=2\hbar^2$；在 $|0,0\rangle$ 上 $S_+S_-=0$，故 $S^2=0$。三重态在交换两个自旋时对称，单态反对称。

!!! example "例 2（$1\otimes1$ 的分解与最高权）"
    说明 $1\otimes1=0\oplus1\oplus2$ 的维数分解，并构造 $|2,2\rangle$、$|2,1\rangle$ 与 $|1,1\rangle$。

??? note "解答"
    维数 $3\times3=9=5+3+1$。最高权态 $|2,2\rangle=|1,1\rangle_1|1,1\rangle_2$。用 $J_-$，
    
    $$J_-|2,2\rangle=\hbar\sqrt2\big(|1,0\rangle_1|1,1\rangle_2+|1,1\rangle_1|1,0\rangle_2\big),$$
    
    而 $J_-|2,2\rangle=2\hbar|2,1\rangle$，故
    
    $$|2,1\rangle=\frac{1}{\sqrt2}\big(|1,0\rangle_1|1,1\rangle_2+|1,1\rangle_1|1,0\rangle_2\big).$$
    
    与之正交的 $|1,1\rangle$ 为
    
    $$|1,1\rangle=\frac{1}{\sqrt2}\big(|1,0\rangle_1|1,1\rangle_2-|1,1\rangle_1|1,0\rangle_2\big),$$
    
    它满足 $J_+|1,1\rangle=0$，故是 $j=1$ 的最高权态。$j=0$ 的态由两个矢量的标量积给出：$\frac{1}{\sqrt3}\big(|1,1\rangle_1|1,-1\rangle_2-|1,0\rangle_1|1,0\rangle_2+|1,-1\rangle_1|1,1\rangle_2\big)$，对应 $3\otimes3$ 分解中的单态。

!!! example "例 3（自旋 1/2 的 $2\pi$ 转动）"
    计算 $D_z(2\pi)$ 作用在 $|+_x\rangle=\frac{1}{\sqrt2}(|\uparrow\rangle+|\downarrow\rangle)$ 上的结果，并说明为什么观测不到这个负号。

??? note "解答"
    $D_z(\varphi)=e^{-i\varphi\sigma_z/2}$，在 $|\uparrow\rangle,|\downarrow\rangle$ 上分别给出 $e^{-i\varphi/2}$ 与 $e^{i\varphi/2}$。故
    
    $$D_z(\varphi)|+_x\rangle=\frac{1}{\sqrt2}\big(e^{-i\varphi/2}|\uparrow\rangle+e^{i\varphi/2}|\downarrow\rangle\big).$$
    
    取 $\varphi=2\pi$，两个系数都变成 $-1$，即 $D_z(2\pi)|+_x\rangle=-|+_x\rangle$。但任何概率或期望值都只含 $|\cdot|^2$ 或双线性组合，整体负号不进入可观测量；只有当把自旋 $1/2$ 的态与整数角动量的态相干叠加时，这个负号才会影响干涉，而这种叠加被超选择规则禁止。

## 习题

1. 由 $J_\pm=J_1\pm iJ_2$ 与 $[J_i,J_j]=i\hbar\epsilon_{ijk}J_k$ 证明 $[J^2,J_\pm]=0$、$[J_3,J_\pm]=\pm\hbar J_\pm$，并说明 $J_\pm|jm\rangle$ 仍是 $J^2$ 的本征态。
2. 把 $j_1=1/2$ 与 $j_2=1$ 相加，列出所有可能的 $j$ 并核对维数；构造 $|3/2,3/2\rangle$ 与 $|3/2,1/2\rangle$，再写出与 $|3/2,1/2\rangle$ 正交的 $|1/2,1/2\rangle$。
3. 设 $H=H_0+\lambda\mathbf L\cdot\mathbf S$，其中 $H_0$ 转动不变。证明 $[H,\mathbf J]=0$ 但 $[H,L_z]\ne0$，并指出哪些量子数是好量子数。

??? note "习题答案"
    **1.** 由命题 1.1 直接得 $[J^2,J_3]=0$，同理 $[J^2,J_1]=[J^2,J_2]=0$，故 $[J^2,J_\pm]=0$。又 $[J_3,J_\pm]=\pm\hbar J_\pm$。于是
    
    $$J^2J_\pm|jm\rangle=J_\pm J^2|jm\rangle=\hbar^2j(j+1)J_\pm|jm\rangle,$$
    
    故 $J_\pm|jm\rangle$ 仍是 $J^2$ 的本征态，本征值不变。
    
    **2.** $j=3/2,1/2$，维数 $4+2=6=2\times3$。$|3/2,3/2\rangle=|\uparrow\rangle|1,1\rangle$；由 $J_-$，
    
    $$|3/2,1/2\rangle=\frac{1}{\sqrt3}|\downarrow\rangle|1,1\rangle+\sqrt{\frac23}|\uparrow\rangle|1,0\rangle,$$
    
    正交态为
    
    $$|1/2,1/2\rangle=\sqrt{\frac23}|\downarrow\rangle|1,1\rangle-\frac{1}{\sqrt3}|\uparrow\rangle|1,0\rangle,$$
    
    满足 $J_+|1/2,1/2\rangle=0$。
    
    **3.** $\mathbf J=\mathbf L+\mathbf S$，$[J_i,L_j]=i\hbar\epsilon_{ijk}L_k$、$[J_i,S_j]=i\hbar\epsilon_{ijk}S_k$，故 $\mathbf J$ 与 $\mathbf L\cdot\mathbf S$ 对易，$[H,\mathbf J]=0$；$J^2,J_z$ 是好量子数（另有宇称与能量）。但
    
    $$[L_z,\mathbf L\cdot\mathbf S]=[L_z,L_xS_x+L_yS_y]=i\hbar(L_yS_x-L_xS_y)\ne0,$$
    
    故 $L_z$ 与 $S_z$ 单独都不守恒，只有总角动量守恒。

## 相关页面

- [形式体系与态矢量](formalism.md)：对易关系、谱分解与 Ehrenfest 定理的完整表述，本页多处直接引用。
- [自旋与泡利矩阵](../quantum/spin.md)：$j=1/2$、泡利矩阵与磁场中的自旋，是角动量代数最小的非平凡表示。
- [氢原子与角动量](../quantum/hydrogen.md)：球谐函数与库仑问题的 $l$ 量子数，本页第 3 节的具体物理背景。
- [定态微扰与散射](perturbation-scattering.md)：分波展开把角动量本征态用于连续谱散射。
- [特殊函数](../../math/math-physics/special-functions.md)：球谐函数、Legendre 多项式与相关函数的性质。

## 教材出处

教材：*Quantum Mechanics: Fundamentals*（Gottfried & Yan，2nd ed., Springer 2003），第 2 章 §2.5（PDF p.86–99）与第 3 章 §3.1–3.5（PDF p.129–157）。第 2 章 §2.5 给出转动、角动量生成元与对称性—守恒量的一般论证；第 3 章 §3.1–3.2 给出角动量谱与球谐函数，§3.3 讨论自旋，§3.5 给出角动量相加、CG 系数与矢量算符的选择规则。
# 球谐函数与转动对称性

把 $\mathbf J$ 具体化为 $\mathbf L=\mathbf x\times\mathbf p/\hbar$，角动量就有了空间波函数的实现：本征函数是球谐函数 $Y_{lm}$，而绕 $z$ 轴转 $2\pi$ 必须回到自身这条单值性要求把半整数 $l$ 排除。这条几何事实用到哈密顿量上，就是「转动不变 ⇒ 角动量守恒 ⇒ 能级按 $2j+1$ 重简并」。抽象的代数部分见[角动量代数与本征谱](angular-momentum-algebra.md)。

!!! tip "前置与后续"
    前置：[角动量代数与本征谱](angular-momentum-algebra.md) 中的升降算符、谱与矩阵元；球坐标与特殊函数见[数学物理方法](../../math/math-physics/index.md)与[特殊函数](../../math/math-physics/special-functions.md)。

    后续：[定态微扰与散射](perturbation-scattering.md) 用 $l$ 做分波展开；[对称性与守恒律](symmetry-conservation.md) 把本页的守恒量论证推广到宇称与选择定则；$l$ 取整数的物理实例见[氢原子与角动量](../quantum/hydrogen.md)。

## 1. 轨道角动量与球谐函数

!!! abstract "定义 1.1（轨道角动量与球谐函数）"
    单粒子的**轨道角动量**（orbital angular momentum）定义为

    $$\mathbf L=\frac{1}{\hbar}\mathbf x\times\mathbf p,\qquad L_i=\epsilon_{ijk}x_jp_k/\hbar,$$

    它满足与 $\mathbf J$ 相同的对易关系。球坐标下的共同本征函数称为**球谐函数**（spherical harmonic）：

    $$Y_{lm}(\theta,\varphi)=\langle\theta\varphi|lm\rangle,\qquad L^2Y_{lm}=l(l+1)\hbar^2Y_{lm},\quad L_3Y_{lm}=m\hbar Y_{lm}.$$

轨道角动量的本征态是球面上的驻波：$l$ 决定角向的节点结构，$m$ 决定绕 $z$ 轴一周时相位变化的倍数。特别地，$l=1$ 的三个球谐函数正是直角坐标 $x,y,z$ 的线性组合，所以矢量在转动下的变换规则就是 $j=1$ 的表示。

## 2. 最高权态与整数谱

球坐标下 $L_\pm$ 变成作用在 $\theta,\varphi$ 上的一阶微分算符，最高权态由 $L_+Y_{ll}=0$ 这个一阶方程直接积出；$l$ 的整数性则完全来自波函数的单值性。

!!! abstract "定理 2.1（轨道角动量的整数谱）"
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

## 3. 单值性与 $2\pi$ 转动

代数只要求 $j$ 是整数或半整数，两者的区别出现在「绕轴转 $2\pi$」上：转动算符在 $j$ 为半整数时给出 $-1$。空间波函数是空间点的单值函数，$-1$ 不是允许的变换，于是轨道角动量只能取整数。

!!! abstract "命题 3.1（$2\pi$ 转动与单值性）"
    设 $D_z(\varphi)=\exp(-i\varphi J_3/\hbar)$。在共同本征态 $|jm\rangle$ 上 $D_z(2\pi)$ 的取值是 $(-1)^{2j}$：整角动量给出 $+1$，半整角动量给出 $-1$。因此以空间波函数描述的自由度只能承载整数角动量。

??? note "证明"
    **要证**：$D_z(2\pi)|jm\rangle=(-1)^{2j}|jm\rangle$，并由单值性排除半整数的轨道角动量。

    **已知**：$D_z(\varphi)=e^{-i\varphi J_3/\hbar}$（[角动量代数与本征谱](angular-momentum-algebra.md)的定义 1.1）；$J_3|jm\rangle=\hbar m|jm\rangle$，且 $m$ 与 $j$ 相差整数步（同页定理 4.1）；波函数 $Y_{lm}=\langle\theta\varphi|lm\rangle$ 满足 $\varphi\to\varphi+2\pi$ 时回到自身。

    **第一步（本征基上的取值）**：$D_z(2\pi)=e^{-2\pi iJ_3/\hbar}$ 在 $|jm\rangle$ 上取本征值 $e^{-2\pi im}$，而

    $$e^{-2\pi im}=(-1)^{2m}.$$

    **第二步（换成 $j$）**：$m$ 与 $j$ 相差整数，故 $2m$ 与 $2j$ 相差偶数，$(-1)^{2m}=(-1)^{2j}$：$j$ 为整数时取 $1$，$j$ 为半整数时取 $-1$。

    **第三步（单值性）**：$Y_{lm}$ 随 $\varphi$ 的变化是 $e^{im\varphi}$，转到 $\varphi+2\pi$ 时乘上 $e^{2\pi im}$；单值性要求这个因子等于 $1$，即 $m$ 为整数，于是 $l$ 也是整数。若 $l$ 是半整数，则 $D_z(2\pi)Y_{ll}=(-1)^{2l}Y_{ll}=-Y_{ll}$，与单值性矛盾。

    **结论**：整数谱不是代数强制的，而是空间波函数单值性挑出的分支。$\square$

自旋不受这条限制：它是内部自由度，没有 $(\theta,\varphi)$ 这套坐标，$j$ 取半整数的态照样存在。$2\pi$ 转动的负号只影响半整数与整数角动量态之间的相干叠加，而这种叠加被超选择规则禁止，见本页例 1。

## 4. 对称变换、标量算符与矢量算符

对称性在量子力学里的含义比经典力学更强：它不仅给出守恒量，还给出能级的分类与跃迁的选择规则。先把「什么算对称变换」以及「算符怎样随转动变」写成定义。

!!! abstract "定义 4.1（对称变换、标量算符与矢量算符）"
    若幺正算符 $U$ 使所有概率 $|\langle\phi|\psi\rangle|^2$ 保持不变，称 $U$ 为一个**对称变换**（symmetry transformation）。可观测量按 $A\mapsto U^\dagger AU$ 变换。若 $[A,J_i]=0$ 对一切 $i$ 成立，称 $A$ 为转动**标量**；若三个算符 $V_i$ 满足

    $$[V_i,J_j]=i\hbar\epsilon_{ijk}V_k,$$

    称 $\mathbf V$ 为**矢量算符**（vector operator）。

!!! abstract "定理 4.1（连续对称性给出守恒量）"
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

## 5. 转动不变性与多重态

把上节的论证用到转动群上：生成元是三个 $J_i$，若它们都与 $H$ 对易，$j$ 与 $m$ 就成为标记能级的好量子数，能级按 $2j+1$ 重简并。

!!! abstract "定理 5.1（转动不变性与角动量守恒）"
    若 $[H,J_i]=0$ 对 $i=1,2,3$ 都成立，则 $[H,J^2]=0$、$[H,J_3]=0$，$J^2$ 与 $J_3$ 都是守恒量；$H$ 的本征态可按 $|E,j,m\rangle$ 分类，每个能级至少含一个 $2j+1$ 重的多重态。

??? note "证明"
    **要证**：$[H,J^2]=[H,J_3]=0$，$J^2,J_3$ 守恒，且能级可按 $j,m$ 分类。

    **已知**：$[H,J_i]=0$（$i=1,2,3$）；$J^2=J_1^2+J_2^2+J_3^2$；$[J^2,J_3]=0$（[角动量代数与本征谱](angular-momentum-algebra.md)的命题 3.1）；定理 4.1。

    **第一步（$J^2$ 与 $J_3$ 守恒）**：由乘积法则，$[H,J^2]=\sum_i(J_i[H,J_i]+[H,J_i]J_i)=0$；$[H,J_3]=0$ 是假设。由定理 4.1，$J^2$ 与 $J_3$ 的期望值都不随时间改变。

    **第二步（分类）**：$H,J^2,J_3$ 两两对易，故存在共同本征基 $|E,j,m\rangle$。固定 $E,j$ 后，$m=-j,\dots,j$ 共 $2j+1$ 个态具有相同能量（除非另有相互作用破坏转动对称性），这就是转动不变性带来的多重态结构。

    **结论**：转动不变的系统可以用 $j,m$ 标记能级，角动量守恒与能级简并是同一件事的两面。$\square$

## 例题

!!! example "例 1（自旋 $\frac12$ 的 $2\pi$ 转动）"
    计算 $D_z(2\pi)$ 作用在 $|+_x\rangle=\frac{1}{\sqrt2}(|\uparrow\rangle+|\downarrow\rangle)$ 上的结果，并说明为什么观测不到这个负号。

??? note "解答"
    $D_z(\varphi)=e^{-i\varphi\sigma_z/2}$，在 $|\uparrow\rangle,|\downarrow\rangle$ 上分别给出 $e^{-i\varphi/2}$ 与 $e^{i\varphi/2}$。故

    $$D_z(\varphi)|+_x\rangle=\frac{1}{\sqrt2}\big(e^{-i\varphi/2}|\uparrow\rangle+e^{i\varphi/2}|\downarrow\rangle\big).$$

    取 $\varphi=2\pi$，两个系数都变成 $-1$，即 $D_z(2\pi)|+_x\rangle=-|+_x\rangle$。但任何概率或期望值都只含 $|\cdot|^2$ 或双线性组合，整体负号不进入可观测量；只有当把自旋 $\frac12$ 的态与整数角动量的态相干叠加时，这个负号才会影响干涉，而这种叠加被超选择规则禁止。

!!! example "例 2（$l=1$ 的三个球谐与直角坐标）"
    由 $Y_{11}=c_1\sin\theta\,e^{i\varphi}$ 出发，说明 $l=1$ 的三个球谐函数是 $x,y,z$ 的线性组合。

??? note "解答"
    球坐标中 $z=r\cos\theta$，$x\pm iy=r\sin\theta\,e^{\pm i\varphi}$。由

    $$Y_{11}=c_1\sin\theta\,e^{i\varphi}=\frac{c_1}{r}(x+iy)$$

    知 $Y_{11}$ 是 $x+iy$ 的倍数。对 $Y_{11}$ 作用降算符 $L_-=e^{-i\varphi}(\partial_\theta-i\cot\theta\,\partial_\varphi)$，两项各给出 $c_1\cos\theta\,e^{i\varphi}$，相加后再乘 $e^{-i\varphi}$ 得 $2c_1\cos\theta$，即 $Y_{10}\propto z/r$；再降一步得 $Y_{1,-1}\propto\sin\theta e^{-i\varphi}\propto(x-iy)/r$。三个函数张成的空间与 $(x,y,z)$ 张成的空间相同，所以矢量在转动下按 $j=1$ 的表示变换，这正是定义 4.1 中矢量算符对易关系 $[V_i,J_j]=i\hbar\epsilon_{ijk}V_k$ 的几何内容。

## 习题

1. 由 $\partial_\varphi=x\partial_y-y\partial_x$ 与 $\mathbf L=\mathbf x\times\mathbf p/\hbar$ 证明 $L_3=-i\partial_\varphi$，求出它的本征函数，并说明单值性怎样把 $m$ 限制为整数。

2. 设 $H=H_0+\lambda\mathbf L\cdot\mathbf S$，其中 $H_0$ 转动不变。证明 $[H,\mathbf J]=0$ 但 $[H,L_z]\ne0$，并指出哪些量子数是好量子数。

??? note "习题答案"
    **1.** 把 $L_3=(xp_y-yp_x)/\hbar$ 中的 $p_j=-i\hbar\partial_j$ 代入得 $L_3=-i(x\partial_y-y\partial_x)=-i\partial_\varphi$。本征方程 $-i\partial_\varphi\Phi=m\Phi$ 的解为 $\Phi=e^{im\varphi}$；单值性 $\Phi(\varphi+2\pi)=\Phi(\varphi)$ 要求 $e^{2\pi im}=1$，即 $m$ 为整数。这是定理 2.1 中 $l$ 取整数最直接的来源。

    **2.** $\mathbf J=\mathbf L+\mathbf S$，且 $[J_i,L_j]=i\hbar\epsilon_{ijk}L_k$、$[J_i,S_j]=i\hbar\epsilon_{ijk}S_k$，故 $\mathbf J$ 与 $\mathbf L\cdot\mathbf S$ 对易，得 $[H,\mathbf J]=0$。于是 $J^2,J_z$ 是好量子数（另有宇称与能量）。但

    $$[L_z,\mathbf L\cdot\mathbf S]=[L_z,L_xS_x+L_yS_y]=i\hbar(L_yS_x-L_xS_y)\ne0,$$

    故 $L_z$ 与 $S_z$ 单独都不守恒，只有总角动量守恒；由定理 5.1，能级按 $j$ 的多重态分类。

## 相关页面

- 概览：[角动量与对称性](angular-momentum.md)——本页所属的三页总览。
- 代数部分：[角动量代数与本征谱](angular-momentum-algebra.md)——$J_\pm$、谱与矩阵元的一般形式。
- 平行主题：[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)——两个球谐的耦合与 CG 系数。
- 推广：[对称性与守恒律](symmetry-conservation.md)——宇称、选择定则与守恒量的一般论证。
- 应用：[定态微扰与散射](perturbation-scattering.md)——按 $l$ 的分波展开。
- 数学工具：[特殊函数](../../math/math-physics/special-functions.md)——球谐函数与 Legendre 多项式。

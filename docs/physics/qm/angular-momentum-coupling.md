# 角动量相加与 Clebsch–Gordan 系数

两个独立子系统的角动量相加，总空间的维数是两个子空间维数之积，但它作为转动表示是可约的：总角动量取一系列 $j$，每个 $j$ 出现一次。把乘积基换成总角动量基的系数就是 Clebsch–Gordan 系数，它们只由转动群的几何决定，与具体系统无关。本页证明取值范围的三角不等式、写出 CG 系数的正交性与递推，并用两个自旋的合成做例子；单个角动量的谱与矩阵元见[角动量代数与本征谱](angular-momentum-algebra.md)。

!!! tip "前置与后续"
    前置：[角动量代数与本征谱](angular-momentum-algebra.md) 中的谱、升降算符与矩阵元，本页的递推完全依赖它们；张量积与酉矩阵见[内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)。

    后续：[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md) 中球谐函数按总角动量重新组合；[定态微扰与散射](perturbation-scattering.md) 的自旋轨道耦合按 $j$ 给能级分类；$j=\frac12$ 的单个自旋见[自旋与泡利矩阵](../quantum/spin.md)。

## 1. 角动量相加与 CG 系数

两个独立自由度各自带一个角动量时，总角动量是两者的矢量和。乘积空间的基有 $(2j_1+1)(2j_2+1)$ 个，但它在转动下并不保持乘积结构：换到总角动量基之后，空间分解成若干块，每块的维数都是奇数 $2j+1$。

!!! abstract "定义 1.1（角动量相加与 CG 系数）"
    设 $\mathbf J_1,\mathbf J_2$ 属于独立自由度，$[J_{1i},J_{2j}]=0$，总角动量为 $\mathbf J=\mathbf J_1+\mathbf J_2$。乘积基为 $|j_1m_1j_2m_2\rangle$，总角动量基为 $|j_1j_2jm\rangle$，展开

    $$|j_1j_2jm\rangle=\sum_{m_1m_2}\langle j_1m_1j_2m_2|jm\rangle\,|j_1m_1j_2m_2\rangle,$$

    系数 $\langle j_1m_1j_2m_2|jm\rangle$ 称为 **Clebsch–Gordan 系数**（CG coefficient）。

## 2. 总角动量的取值范围

给定 $j_1,j_2$，允许的总角动量由一条三角不等式给出：最高权态是唯一的乘积态 $|j_1,j_1\rangle|j_2,j_2\rangle$，从它开始降梯，降到简并度不再够用为止。

!!! abstract "定理 2.1（总角动量的取值范围）"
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

## 3. CG 系数的正交性

两组基都是正交归一基，它们之间的变换矩阵因此是酉矩阵；写成矩阵元就是 CG 系数的两组正交归一关系。

!!! abstract "定理 3.1（CG 系数的正交性）"
    记 $C^{jm}_{m_1m_2}=\langle j_1m_1j_2m_2|jm\rangle$，则

    $$\sum_{m_1m_2}(C^{jm}_{m_1m_2})^*C^{j'm'}_{m_1m_2}=\delta_{jj'}\delta_{mm'},\qquad \sum_{jm}C^{jm*}_{m_1m_2}C^{jm}_{m_1'm_2'}=\delta_{m_1m_1'}\delta_{m_2m_2'}.$$

??? note "证明"
    **要证**：CG 系数矩阵是酉矩阵，其行与列分别正交归一。

    **已知**：乘积基 $\{|j_1m_1j_2m_2\rangle\}$ 与总角动量基 $\{|j_1j_2jm\rangle\}$ 都是正交归一基；两组基之间的变换矩阵元就是 CG 系数。

    **第一步（酉性与矩阵元）**：基变换保持内积，故 $U^\dagger U=UU^\dagger=1$；把行指标 $(j,m)$、列指标 $(m_1,m_2)$ 与 $U_{(jm),(m_1m_2)}=C^{jm}_{m_1m_2}$ 代入，两个方向的分量分别给出上两式。

    **结论**：CG 系数构成酉矩阵；实际计算时用 $J_\pm$ 作用得到递推关系，再结合归一化与相位约定唯一确定。$\square$

## 4. 由 $J_\pm$ 定出 CG 系数

正交性只说明 CG 矩阵是酉的，并没有给出数值。实际做法是对展开式两边同时施加 $J_\pm$，把结果按乘积基比较系数，得到相邻系数之间的线性关系；从最高权系数出发逐级下降，全部系数就唯一确定下来。

!!! abstract "命题 4.1（CG 系数的递推关系）"
    设 $C^{jm}_{m_1m_2}=\langle j_1m_1j_2m_2|jm\rangle$。对 $J_+$ 比较系数给出

    $$\sqrt{j(j+1)-m(m+1)}\,C^{j,m+1}_{m_1m_2}=\sqrt{j_1(j_1+1)-m_1(m_1-1)}\,C^{jm}_{m_1-1,m_2}+\sqrt{j_2(j_2+1)-m_2(m_2-1)}\,C^{jm}_{m_1,m_2-1},$$

    把式中所有表示上升的指标同时反转（$C^{j,m+1}\to C^{j,m-1}$、$C^{jm}_{m_k-1}\to C^{jm}_{m_k+1}$、$m(m+1)\to m(m-1)$、$m_k(m_k-1)\to m_k(m_k+1)$），就得到 $J_-$ 给出的同一组关系。

??? note "证明"
    **要证**：对 $J_+$ 比较系数给出上述递推式。

    **已知**：定义 1.1 的展开；$\mathbf J=\mathbf J_1+\mathbf J_2$ 给出 $J_\pm=J_{1\pm}+J_{2\pm}$；[角动量代数与本征谱](angular-momentum-algebra.md)的定理 5.1（矩阵元公式）。

    **第一步（左边）**：由定理 5.1，$J_+|j_1j_2jm\rangle=\hbar\sqrt{j(j+1)-m(m+1)}\,|j_1j_2,j,m+1\rangle$，再按定义 1.1 把 $|j_1j_2,j,m+1\rangle$ 展开成乘积基，得

    $$\hbar\sqrt{j(j+1)-m(m+1)}\sum_{m_1m_2}C^{j,m+1}_{m_1m_2}\,|j_1m_1j_2m_2\rangle.$$

    **第二步（右边）**：$J_{1+}+J_{2+}$ 分别作用在两个因子上，用定理 5.1 得

    $$\sum_{m_1m_2}C^{jm}_{m_1m_2}\Big[\hbar\sqrt{j_1(j_1+1)-m_1(m_1+1)}\,|j_1,m_1+1\rangle|j_2m_2\rangle+\hbar\sqrt{j_2(j_2+1)-m_2(m_2+1)}\,|j_1m_1\rangle|j_2,m_2+1\rangle\Big].$$

    **第三步（比较系数）**：取 $|j_1m_1\rangle|j_2m_2\rangle$ 的系数。第二步第一项中给出这个态的是指标 $m_1-1$ 的那一项，系数为 $\sqrt{j_1(j_1+1)-m_1(m_1-1)}\,C^{jm}_{m_1-1,m_2}$；第二项给出 $\sqrt{j_2(j_2+1)-m_2(m_2-1)}\,C^{jm}_{m_1,m_2-1}$。与第一步的系数相等并约去 $\hbar$，就得到递推式。

    **结论**：CG 系数完全由角动量代数、归一化与一条相位约定确定。$\square$

## 例题

两个自旋 $1/2$ 的合成是最简单的例子：$2\otimes2=1\oplus3$。三重态对称、单态反对称；这个对称性决定了氦原子基态的交换性质，也是理解化学键与磁性的起点。

!!! example "例 1（两个自旋 $1/2$ 的合成）"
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

## 习题

1. 把 $j_1=\frac12$ 与 $j_2=1$ 相加，列出所有可能的 $j$ 并核对维数；构造 $|3/2,3/2\rangle$ 与 $|3/2,1/2\rangle$，再写出与 $|3/2,1/2\rangle$ 正交的 $|1/2,1/2\rangle$。

2. 设 $j_1=1$、$j_2=\frac32$。写出总角动量的所有可能取值并核对维数，再数出 $m=\frac52$ 的乘积态有几个，并说明它为什么只能是 $j=\frac52$ 的最高权态。

??? note "习题答案"
    **1.** $j=\frac32,\frac12$，维数 $4+2=6=2\times3$。$|3/2,3/2\rangle=|\uparrow\rangle|1,1\rangle$；由 $J_-$，

    $$|3/2,1/2\rangle=\frac{1}{\sqrt3}|\downarrow\rangle|1,1\rangle+\sqrt{\frac23}|\uparrow\rangle|1,0\rangle,$$

    正交态为

    $$|1/2,1/2\rangle=\sqrt{\frac23}|\downarrow\rangle|1,1\rangle-\frac{1}{\sqrt3}|\uparrow\rangle|1,0\rangle,$$

    满足 $J_+|1/2,1/2\rangle=0$。

    **2.** 由定理 2.1，$j$ 从 $|1-\frac32|=\frac12$ 到 $1+\frac32=\frac52$，即 $j=\frac12,\frac32,\frac52$；维数 $2+4+6=12=3\times4$，与乘积空间一致。满足 $m_1+m_2=\frac52$ 的只有 $m_1=1$、$m_2=\frac32$ 这一组，乘积态只有一个，所以 $j=\frac52$ 的多重态由 $|1,1\rangle|\frac32,\frac32\rangle$ 领头，$j<\frac52$ 的分量不可能含 $m=\frac52$。

## 相关页面

- 概览：[角动量与对称性](angular-momentum.md)——本页所属的三页总览。
- 前置：[角动量代数与本征谱](angular-momentum-algebra.md)——谱、$J_\pm$ 的矩阵元与相位约定。
- 平行主题：[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md)——球谐函数的角向结构与整数谱。
- 应用：[定态微扰与散射](perturbation-scattering.md)——自旋轨道耦合与分波展开。
- 最小例子：[自旋与泡利矩阵](../quantum/spin.md)——$j=\frac12$ 与磁场中的自旋。
- 入门实例：[氢原子与角动量](../quantum/hydrogen.md)——库仑问题里的 $l$ 与 $m$。

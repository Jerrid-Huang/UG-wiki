# 正交矩阵与 QR 分解

在 $\mathbb{R}^n$ 中，长度与夹角由标准内积 $\langle\boldsymbol{x},\boldsymbol{y}\rangle=\boldsymbol{x}^{\mathrm T}\boldsymbol{y}$ 给出。正交矩阵正是保持这一内积的方阵，因而对应旋转与反射。本页从矩阵角度整理正交矩阵的刻画、Gram–Schmidt 与 QR 分解、实对称矩阵的正交相似对角化，以及实 Schur 形式与正规矩阵的标准形。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)与[内积空间与谱定理](axler-inner-product.md)。后续：数值实现见[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)与[最小二乘问题](../numerical-linear-algebra/least-squares.md)；复数情形见[欧氏空间与酉空间](euclidean-unitary-space.md)。

## 1. 正交矩阵与正交变换

正交矩阵把每个向量的长度与任意两个向量的内积都保持不变；反过来，保持内积的方阵必为正交矩阵。这给出「正交」的几何含义，也使正交矩阵的判定可以完全通过列向量完成。

!!! abstract "定义 1.1（正交矩阵）"
    设 $\boldsymbol{Q}\in\mathbb{R}^{n\times n}$。若

    $$\boldsymbol{Q}^{\mathrm T}\boldsymbol{Q}=\boldsymbol{Q}\boldsymbol{Q}^{\mathrm T}=\boldsymbol{I},$$

    则称 $\boldsymbol{Q}$ 为**正交矩阵**。全体 $n$ 阶正交矩阵记作 $O(n)$，其中 $\det\boldsymbol{Q}=1$ 的部分记作 $SO(n)$。

    这一条件等价于 $\boldsymbol{Q}$ 的 $n$ 个列向量（或行向量）两两正交且长度均为 $1$；由 $\det(\boldsymbol{Q})^2=\det(\boldsymbol{Q}^{\mathrm T}\boldsymbol{Q})=1$ 得 $\det\boldsymbol{Q}=\pm1$。

!!! abstract "定理 1.1（正交矩阵的等价刻画）"
    设 $\boldsymbol{Q}\in\mathbb{R}^{n\times n}$。下列条件等价：
    (1) $\boldsymbol{Q}$ 是正交矩阵；
    (2) $\|\boldsymbol{Q}\boldsymbol{x}\|=\|\boldsymbol{x}\|$ 对一切 $\boldsymbol{x}\in\mathbb{R}^n$ 成立；
    (3) $\langle\boldsymbol{Q}\boldsymbol{x},\boldsymbol{Q}\boldsymbol{y}\rangle=\langle\boldsymbol{x},\boldsymbol{y}\rangle$ 对一切 $\boldsymbol{x},\boldsymbol{y}\in\mathbb{R}^n$ 成立；
    (4) $\boldsymbol{Q}$ 的列向量构成 $\mathbb{R}^n$ 的标准正交基。

??? note "证明"
    **要证**：上述四个条件两两等价。

    **已知**：定义 1.1 中正交矩阵与列向量标准正交的等价性；$\|\boldsymbol{x}\|^2=\langle\boldsymbol{x},\boldsymbol{x}\rangle$。

    **第一步（(1) 推出 (2)、(3)）**：由 $\boldsymbol{Q}^{\mathrm T}\boldsymbol{Q}=\boldsymbol{I}$，

    $$\|\boldsymbol{Q}\boldsymbol{x}\|^2=(\boldsymbol{Q}\boldsymbol{x})^{\mathrm T}(\boldsymbol{Q}\boldsymbol{x})=\boldsymbol{x}^{\mathrm T}\boldsymbol{Q}^{\mathrm T}\boldsymbol{Q}\boldsymbol{x}=\|\boldsymbol{x}\|^2,$$

    同理 $\langle\boldsymbol{Q}\boldsymbol{x},\boldsymbol{Q}\boldsymbol{y}\rangle=\boldsymbol{x}^{\mathrm T}\boldsymbol{Q}^{\mathrm T}\boldsymbol{Q}\boldsymbol{y}=\langle\boldsymbol{x},\boldsymbol{y}\rangle$。

    **第二步（(2) 推出 (3)）**：以 $\boldsymbol{x}+\boldsymbol{y}$ 代入 (2) 并展开，得 $\langle\boldsymbol{Q}\boldsymbol{x},\boldsymbol{Q}\boldsymbol{y}\rangle=\langle\boldsymbol{x},\boldsymbol{y}\rangle$。

    **第三步（(3) 推出 (1)）**：取 $\boldsymbol{x}=\boldsymbol{e}_i$、$\boldsymbol{y}=\boldsymbol{e}_j$，得 $\boldsymbol{Q}$ 的列向量标准正交，故 $\boldsymbol{Q}^{\mathrm T}\boldsymbol{Q}=\boldsymbol{I}$；方阵 $\boldsymbol{Q}$ 可逆，于是 $\boldsymbol{Q}\boldsymbol{Q}^{\mathrm T}=\boldsymbol{I}$。

    **结论**：(1) 与 (4) 由定义 1.1 直接等价，(1)、(2)、(3) 也已连通，故四者等价。$\square$

对 $n=2$，正交矩阵恰为两类：$\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$ 与 $\begin{pmatrix}\cos\theta&\sin\theta\\ \sin\theta&-\cos\theta\end{pmatrix}$，前者是旋转（行列式 $1$），后者是反射（行列式 $-1$）。一般地，对单位向量 $\boldsymbol{u}$，$\boldsymbol{H}_{\boldsymbol{u}}=\boldsymbol{I}-2\boldsymbol{u}\boldsymbol{u}^{\mathrm T}$ 是正交矩阵且 $\det\boldsymbol{H}_{\boldsymbol{u}}=-1$，它是关于超平面 $\boldsymbol{u}^{\perp}$ 的镜面反射；任意正交矩阵都可写成有限多个这样的反射之积。正交矩阵的复特征值满足 $|\lambda|=1$：由 $\boldsymbol{Q}\boldsymbol{x}=\lambda\boldsymbol{x}$ 得 $|\lambda|^2\|\boldsymbol{x}\|^2=\|\boldsymbol{Q}\boldsymbol{x}\|^2=\|\boldsymbol{x}\|^2$；实特征值只能是 $\pm1$。

## 2. 标准正交基与 Gram–Schmidt

[内积空间与谱定理](axler-inner-product.md)已给出 Gram–Schmidt 过程。这里把它写成矩阵等式：对可逆矩阵的列向量作 Gram–Schmidt，等价于把该矩阵分解成正交矩阵与上三角矩阵的乘积。

!!! abstract "定理 2.1（Gram–Schmidt 的矩阵形式）"
    设 $\boldsymbol{A}=(\boldsymbol{a}_1\ \cdots\ \boldsymbol{a}_n)\in\mathbb{R}^{n\times n}$ 可逆。对列向量作 Gram–Schmidt 得到标准正交列 $\boldsymbol{q}_1,\dots,\boldsymbol{q}_n$，令 $\boldsymbol{Q}=(\boldsymbol{q}_1\ \cdots\ \boldsymbol{q}_n)$。则

    $$\boldsymbol{a}_k=\sum_{i=1}^{k}r_{ik}\boldsymbol{q}_i,\qquad r_{ik}=\langle\boldsymbol{a}_k,\boldsymbol{q}_i\rangle\ (i\le k),$$

    且 $r_{kk}>0$。于是 $\boldsymbol{A}=\boldsymbol{Q}\boldsymbol{R}$，其中 $\boldsymbol{Q}$ 正交，$\boldsymbol{R}=(r_{ik})$ 上三角且对角元为正。

??? note "证明"
    **要证**：上述列展开成立，且 $\boldsymbol{Q}$ 正交、$\boldsymbol{R}$ 上三角且对角元为正。

    **已知**：$\boldsymbol{A}$ 可逆，故 $\boldsymbol{a}_1,\dots,\boldsymbol{a}_n$ 线性无关；Gram–Schmidt 过程给出标准正交的 $\boldsymbol{q}_1,\dots,\boldsymbol{q}_n$。

    **第一步（每列展开）**：记 $\boldsymbol{\beta}_k=\boldsymbol{a}_k-\sum_{i<k}\langle\boldsymbol{a}_k,\boldsymbol{q}_i\rangle\boldsymbol{q}_i$，则 $\boldsymbol{\beta}_k\perp\boldsymbol{q}_i$（$i<k$），且 $\boldsymbol{\beta}_k\ne\boldsymbol{0}$。由 $\boldsymbol{q}_k=\boldsymbol{\beta}_k/\|\boldsymbol{\beta}_k\|$ 得

    $$\boldsymbol{a}_k=\sum_{i<k}\langle\boldsymbol{a}_k,\boldsymbol{q}_i\rangle\boldsymbol{q}_i+\|\boldsymbol{\beta}_k\|\boldsymbol{q}_k=\sum_{i\le k}r_{ik}\boldsymbol{q}_i,$$

    其中 $r_{ik}=\langle\boldsymbol{a}_k,\boldsymbol{q}_i\rangle$（$i<k$）、$r_{kk}=\|\boldsymbol{\beta}_k\|=\langle\boldsymbol{a}_k,\boldsymbol{q}_k\rangle>0$。

    **第二步（矩阵形式）**：把上式按列写成 $\boldsymbol{A}=\boldsymbol{Q}\boldsymbol{R}$。当 $i>k$ 时系数为 $0$，故 $\boldsymbol{R}$ 上三角；$\boldsymbol{Q}$ 的列标准正交，由定理 1.1 它是正交矩阵。

    **结论**：$\boldsymbol{A}=\boldsymbol{Q}\boldsymbol{R}$ 且 $\boldsymbol{Q}$、$\boldsymbol{R}$ 满足要求。$\square$

在标准正交基 $\{\boldsymbol{e}_1,\dots,\boldsymbol{e}_n\}$ 下，每个向量 $\boldsymbol{v}$ 的坐标就是内积 $\langle\boldsymbol{v},\boldsymbol{e}_i\rangle$，即 $\boldsymbol{v}=\sum_{i=1}^n\langle\boldsymbol{v},\boldsymbol{e}_i\rangle\boldsymbol{e}_i$，并且 $\|\boldsymbol{v}\|^2=\sum_{i=1}^n|\langle\boldsymbol{v},\boldsymbol{e}_i\rangle|^2$。两组标准正交基之间的过渡矩阵是正交矩阵（这一事实在欧氏空间与酉空间中推广为酉矩阵）。

## 3. QR 分解：存在性、唯一性与 Householder 实现

对一般 $m\times n$ 矩阵，Gram–Schmidt 若遇到列不满秩，正交化过程中会出现零向量，不便直接整理成 QR 因子。改用 Householder 反射逐个消去主对角线以下的元素，则对任意矩阵都可行；这样得到的分解称为 QR 分解。

!!! abstract "定义 3.1（QR 分解）"
    设 $\boldsymbol{A}\in\mathbb{R}^{m\times n}$。若存在正交矩阵 $\boldsymbol{Q}\in O(m)$ 与满足 $r_{ij}=0\ (i>j)$ 的矩阵 $\boldsymbol{R}\in\mathbb{R}^{m\times n}$，使 $\boldsymbol{A}=\boldsymbol{Q}\boldsymbol{R}$，则称 $\boldsymbol{A}=\boldsymbol{Q}\boldsymbol{R}$ 为 $\boldsymbol{A}$ 的一个 **QR 分解**。当 $\boldsymbol{A}$ 是可逆方阵时，通常要求 $r_{ii}>0$。

!!! abstract "命题 3.1（Householder 反射）"
    设 $\boldsymbol{v}\in\mathbb{R}^m$ 非零，令 $\boldsymbol{H}_{\boldsymbol{v}}=\boldsymbol{I}-\frac{2}{\boldsymbol{v}^{\mathrm T}\boldsymbol{v}}\boldsymbol{v}\boldsymbol{v}^{\mathrm T}$。则 $\boldsymbol{H}_{\boldsymbol{v}}$ 对称、正交且 $\det\boldsymbol{H}_{\boldsymbol{v}}=-1$，它把 $\boldsymbol{x}$ 变为关于超平面 $\boldsymbol{v}^{\perp}$ 的镜面反射；对任意非零 $\boldsymbol{a}\in\mathbb{R}^m$，可取这样的 $\boldsymbol{H}$ 使 $\boldsymbol{H}\boldsymbol{a}=\|\boldsymbol{a}\|\boldsymbol{e}_1$。

??? note "证明"
    **要证**：$\boldsymbol{H}_{\boldsymbol{v}}$ 是对称正交的反射，并能把非零向量映到 $\|\boldsymbol{a}\|\boldsymbol{e}_1$。

    **已知**：$\boldsymbol{v}\ne\boldsymbol{0}$，$\langle\boldsymbol{v},\boldsymbol{x}\rangle=\boldsymbol{v}^{\mathrm T}\boldsymbol{x}$。

    **第一步（对称与正交）**：$\boldsymbol{H}_{\boldsymbol{v}}^{\mathrm T}=\boldsymbol{H}_{\boldsymbol{v}}$。又 $(\boldsymbol{v}\boldsymbol{v}^{\mathrm T})^2=(\boldsymbol{v}^{\mathrm T}\boldsymbol{v})\boldsymbol{v}\boldsymbol{v}^{\mathrm T}$，直接展开得 $\boldsymbol{H}_{\boldsymbol{v}}^2=\boldsymbol{I}$，故 $\boldsymbol{H}_{\boldsymbol{v}}$ 正交。它在 $\operatorname{span}\{\boldsymbol{v}\}$ 上等于 $-1$、在 $\boldsymbol{v}^{\perp}$ 上等于恒等，故 $\det\boldsymbol{H}_{\boldsymbol{v}}=-1$，且公式 $\boldsymbol{H}_{\boldsymbol{v}}\boldsymbol{x}=\boldsymbol{x}-2\frac{\boldsymbol{v}^{\mathrm T}\boldsymbol{x}}{\boldsymbol{v}^{\mathrm T}\boldsymbol{v}}\boldsymbol{v}$ 正是镜面反射。

    **第二步（消去向量）**：若 $\boldsymbol{a}=\|\boldsymbol{a}\|\boldsymbol{e}_1$，取 $\boldsymbol{H}_{\boldsymbol{v}}=\boldsymbol{I}$。否则令 $\boldsymbol{v}=\boldsymbol{a}-\|\boldsymbol{a}\|\boldsymbol{e}_1\ne\boldsymbol{0}$，则 $\boldsymbol{v}^{\mathrm T}\boldsymbol{a}=\|\boldsymbol{a}\|^2-\|\boldsymbol{a}\|a_1$，$\boldsymbol{v}^{\mathrm T}\boldsymbol{v}=2\|\boldsymbol{a}\|(\|\boldsymbol{a}\|-a_1)=2\boldsymbol{v}^{\mathrm T}\boldsymbol{a}$，于是

    $$\boldsymbol{H}_{\boldsymbol{v}}\boldsymbol{a}=\boldsymbol{a}-\frac{2\boldsymbol{v}^{\mathrm T}\boldsymbol{a}}{\boldsymbol{v}^{\mathrm T}\boldsymbol{v}}\boldsymbol{v}=\boldsymbol{a}-\boldsymbol{v}=\|\boldsymbol{a}\|\boldsymbol{e}_1.$$

    **结论**：命题成立。$\square$

!!! abstract "定理 3.1（QR 分解的存在性）"
    任意 $\boldsymbol{A}\in\mathbb{R}^{m\times n}$ 都有 QR 分解，且可使 $\boldsymbol{Q}$ 为 $m$ 阶正交矩阵、$\boldsymbol{R}$ 的主对角元 $r_{ii}\ge0$。

??? note "证明"
    **要证**：任意实矩阵可经左乘正交矩阵化为上三角矩阵。

    **已知**：命题 3.1 对任意非零列向量给出消去其余分量的 Householder 反射；$m=1$ 或 $n=1$ 时直接由该命题得到。

    **第一步（第一列）**：记 $\boldsymbol{a}_1$ 为 $\boldsymbol{A}$ 的第一列。若 $\boldsymbol{a}_1=\boldsymbol{0}$，取 $\boldsymbol{Q}_1=\boldsymbol{I}$；否则由命题 3.1 取正交 $\boldsymbol{Q}_1$ 使 $\boldsymbol{Q}_1\boldsymbol{a}_1=\|\boldsymbol{a}_1\|\boldsymbol{e}_1$。于是

    $$\boldsymbol{Q}_1\boldsymbol{A}=\begin{pmatrix}r_{11}&*\\ \boldsymbol{0}&\boldsymbol{A}_1\end{pmatrix},\qquad r_{11}=\|\boldsymbol{a}_1\|\ge0,$$

    其中 $\boldsymbol{A}_1$ 是 $(m-1)\times(n-1)$ 矩阵。

    **第二步（归纳）**：对 $\boldsymbol{A}_1$ 重复第一步，得到正交 $\boldsymbol{Q}_2$ 使 $\boldsymbol{Q}_2\boldsymbol{A}_1$ 成为上三角。令 $\widetilde{\boldsymbol{Q}}_2=\operatorname{diag}(1,\boldsymbol{Q}_2)$，则 $\widetilde{\boldsymbol{Q}}_2\boldsymbol{Q}_1\boldsymbol{A}$ 已经是分块上三角，而右上角块无关紧要；继续对右下角块操作，最终得到正交 $\boldsymbol{Q}$ 使 $\boldsymbol{Q}\boldsymbol{A}=\boldsymbol{R}$ 上三角，且各步对角元非负。于是 $\boldsymbol{A}=\boldsymbol{Q}^{\mathrm T}\boldsymbol{R}$，令 $\tilde{\boldsymbol{Q}}=\boldsymbol{Q}^{\mathrm T}$ 即得 $\boldsymbol{A}=\tilde{\boldsymbol{Q}}\boldsymbol{R}$。

    **结论**：所得 $\tilde{\boldsymbol{Q}}$ 与 $\boldsymbol{R}$ 满足要求。$\square$

!!! abstract "定理 3.2（可逆方阵 QR 分解的唯一性）"
    设 $\boldsymbol{A}\in\mathbb{R}^{n\times n}$ 可逆。若 $\boldsymbol{A}=\boldsymbol{Q}_1\boldsymbol{R}_1=\boldsymbol{Q}_2\boldsymbol{R}_2$，其中 $\boldsymbol{Q}_i$ 正交、$\boldsymbol{R}_i$ 上三角且对角元为正，则 $\boldsymbol{Q}_1=\boldsymbol{Q}_2$、$\boldsymbol{R}_1=\boldsymbol{R}_2$。

??? note "证明"
    **要证**：正对角上三角因子的 QR 分解唯一。

    **已知**：$\boldsymbol{A}$ 可逆，故 $\boldsymbol{R}_1,\boldsymbol{R}_2$ 可逆；$\boldsymbol{Q}_2^{-1}=\boldsymbol{Q}_2^{\mathrm T}$。

    **第一步（化成正交上三角矩阵）**：由 $\boldsymbol{Q}_1\boldsymbol{R}_1=\boldsymbol{Q}_2\boldsymbol{R}_2$ 得

    $$\boldsymbol{M}:=\boldsymbol{Q}_2^{\mathrm T}\boldsymbol{Q}_1=\boldsymbol{R}_2\boldsymbol{R}_1^{-1}.$$

    右边是上三角矩阵且对角元为正，左边是正交矩阵。

    **第二步（上三角正交矩阵必为对角矩阵）**：设 $\boldsymbol{M}$ 上三角且 $\boldsymbol{M}^{\mathrm T}\boldsymbol{M}=\boldsymbol{I}$。由第一列只有非零元 $m_{11}$ 且单位长度，得 $m_{11}=\pm1$；再用第一列与其余列正交，得第一行非对角元全为 $0$。删去第一行第一列重复此论证，得 $\boldsymbol{M}=\operatorname{diag}(\pm1,\dots,\pm1)$。

    **第三步（对角元为正）**：$\boldsymbol{M}=\boldsymbol{R}_2\boldsymbol{R}_1^{-1}$ 的对角元是 $(\boldsymbol{R}_2)_{ii}/(\boldsymbol{R}_1)_{ii}>0$，故 $\boldsymbol{M}=\boldsymbol{I}$，从而 $\boldsymbol{Q}_1=\boldsymbol{Q}_2$；再由 $\boldsymbol{R}_i=\boldsymbol{Q}_i^{\mathrm T}\boldsymbol{A}$ 得 $\boldsymbol{R}_1=\boldsymbol{R}_2$。

    **结论**：正对角条件下的 QR 分解唯一。$\square$

对列满秩的 $m\times n$ 矩阵，若只要求 $\boldsymbol{Q}$ 为 $m\times n$ 列标准正交矩阵、$\boldsymbol{R}$ 为 $n\times n$ 正对角上三角矩阵，则 QR 同样唯一；一般矩阵的 QR 则不唯一。除 Householder 反射外，也可用 Givens 旋转（只在两个坐标构成的平面上旋转）逐个消元。实际计算中 QR 的 Householder 或 Givens 实现比直接 Gram–Schmidt 数值稳定，相关算法与误差分析见[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)。

## 4. 实对称矩阵的正交相似对角化

实对称矩阵是最重要的一类正规矩阵。它总能在标准正交基下对角化；这一结论把二次型的主轴化变成了纯粹的矩阵命题。

!!! abstract "定义 4.1（正交相似）"
    设 $\boldsymbol{A},\boldsymbol{B}\in\mathbb{R}^{n\times n}$。若存在正交矩阵 $\boldsymbol{Q}$ 使 $\boldsymbol{B}=\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}$，则称 $\boldsymbol{A}$ 与 $\boldsymbol{B}$ **正交相似**。正交相似是等价关系；因为 $\boldsymbol{Q}^{-1}=\boldsymbol{Q}^{\mathrm T}$，正交相似必相似。

!!! abstract "定理 4.1（实对称矩阵的谱定理）"
    设 $\boldsymbol{A}\in\mathbb{R}^{n\times n}$。则 $\boldsymbol{A}$ 可正交相似于对角矩阵当且仅当 $\boldsymbol{A}$ 对称；具体地，若 $\boldsymbol{A}=\boldsymbol{A}^{\mathrm T}$，则存在正交矩阵 $\boldsymbol{Q}$ 与实对角矩阵 $\boldsymbol{\Lambda}$ 使 $\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}=\boldsymbol{\Lambda}$，且 $\boldsymbol{\Lambda}$ 的对角元就是 $\boldsymbol{A}$ 的 $n$ 个特征值（计重数）。

??? note "证明"
    **要证**：对称矩阵可正交对角化，反之正交对角化推出对称。

    **已知**：$\boldsymbol{A}$ 为实方阵；复矩阵的特征多项式在 $\mathbb{C}$ 上分裂。

    **第一步（特征值为实数）**：设 $\boldsymbol{A}\boldsymbol{z}=\lambda\boldsymbol{z}$，$\boldsymbol{z}\in\mathbb{C}^n\setminus\{\boldsymbol{0}\}$。左乘 $\boldsymbol{z}^*$ 得 $\boldsymbol{z}^*\boldsymbol{A}\boldsymbol{z}=\lambda\|\boldsymbol{z}\|^2$；由 $\boldsymbol{A}^*=\boldsymbol{A}^{\mathrm T}=\boldsymbol{A}$ 知 $\boldsymbol{z}^*\boldsymbol{A}\boldsymbol{z}\in\mathbb{R}$，故 $\lambda\in\mathbb{R}$。再由实系数方程 $(\boldsymbol{A}-\lambda\boldsymbol{I})\boldsymbol{x}=\boldsymbol{0}$ 可取实单位特征向量 $\boldsymbol{e}_1$，$\boldsymbol{A}\boldsymbol{e}_1=\lambda_1\boldsymbol{e}_1$。

    **第二步（正交补不变）**：令 $U=\boldsymbol{e}_1^{\perp}$。对 $\boldsymbol{x}\in U$，

    $$\langle\boldsymbol{A}\boldsymbol{x},\boldsymbol{e}_1\rangle=\langle\boldsymbol{x},\boldsymbol{A}^{\mathrm T}\boldsymbol{e}_1\rangle=\langle\boldsymbol{x},\boldsymbol{A}\boldsymbol{e}_1\rangle=\lambda_1\langle\boldsymbol{x},\boldsymbol{e}_1\rangle=0,$$

    故 $U$ 在 $\boldsymbol{A}$ 下不变；$\boldsymbol{A}|_U$ 仍是实对称映射。

    **第三步（归纳）**：对维数归纳。$U$ 是 $(n-1)$ 维实内积空间，设结论对 $n-1$ 维成立，则 $U$ 有由特征向量组成的标准正交基 $\boldsymbol{e}_2,\dots,\boldsymbol{e}_n$。于是 $\boldsymbol{e}_1,\dots,\boldsymbol{e}_n$ 是 $\mathbb{R}^n$ 的标准正交特征基，令 $\boldsymbol{Q}=(\boldsymbol{e}_1\ \cdots\ \boldsymbol{e}_n)$，即得 $\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。

    **第四步（反向）**：若 $\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}=\boldsymbol{\Lambda}$ 为对角矩阵，则 $\boldsymbol{A}=\boldsymbol{Q}\boldsymbol{\Lambda}\boldsymbol{Q}^{\mathrm T}$，于是 $\boldsymbol{A}^{\mathrm T}=\boldsymbol{Q}\boldsymbol{\Lambda}^{\mathrm T}\boldsymbol{Q}^{\mathrm T}=\boldsymbol{A}$。

    **结论**：实对称矩阵恰为可正交对角化的实矩阵。$\square$

由 $\boldsymbol{A}=\boldsymbol{Q}\boldsymbol{\Lambda}\boldsymbol{Q}^{\mathrm T}$ 得谱分解 $\boldsymbol{A}=\sum_{i=1}^n\lambda_i\boldsymbol{q}_i\boldsymbol{q}_i^{\mathrm T}$。对角元即特征值（差一个排列），而特征值的正负与大小决定对应二次型的类型。正交相似保持特征值不变；它比一般相似更强，因为变换矩阵必须是正交矩阵。

## 5. 正交相抵与正交标准形

方阵的正交相似只允许一个正交矩阵作用；对一般 $m\times n$ 矩阵，允许左右各乘一个正交矩阵，分类会简单得多，其不变量是奇异值。

!!! abstract "定义 5.1（正交相抵）"
    设 $\boldsymbol{A},\boldsymbol{B}\in\mathbb{R}^{m\times n}$。若存在 $\boldsymbol{P}\in O(m)$、$\boldsymbol{Q}\in O(n)$ 使 $\boldsymbol{B}=\boldsymbol{P}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}$，则称 $\boldsymbol{A}$ 与 $\boldsymbol{B}$ **正交相抵**。

!!! abstract "定义 5.2（奇异值）"
    设 $\boldsymbol{A}\in\mathbb{R}^{m\times n}$，$r=\operatorname{rank}\boldsymbol{A}$。矩阵 $\boldsymbol{A}^{\mathrm T}\boldsymbol{A}$ 是半正定对称矩阵；它的 $r$ 个正特征值记为 $s_1^2\ge\cdots\ge s_r^2>0$，称 $s_i$ 为 $\boldsymbol{A}$ 的**奇异值**。

!!! abstract "定理 5.1（正交相抵标准形与奇异值分解）"
    设 $\boldsymbol{A}\in\mathbb{R}^{m\times n}$，秩为 $r$，正奇异值为 $s_1\ge\cdots\ge s_r>0$。则存在 $\boldsymbol{P}\in O(m)$、$\boldsymbol{Q}\in O(n)$ 使

    $$\boldsymbol{P}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}=\begin{pmatrix}\boldsymbol{\Sigma}&\boldsymbol{0}\\\boldsymbol{0}&\boldsymbol{0}\end{pmatrix},\qquad \boldsymbol{\Sigma}=\operatorname{diag}(s_1,\dots,s_r),$$

    即 $\boldsymbol{A}=\boldsymbol{P}\begin{pmatrix}\boldsymbol{\Sigma}&\boldsymbol{0}\\\boldsymbol{0}&\boldsymbol{0}\end{pmatrix}\boldsymbol{Q}^{\mathrm T}$。此外，两个同阶实矩阵正交相抵当且仅当它们的正奇异值相同。

??? note "证明"
    **要证**：可化为对角标准形，且奇异值完全决定正交相抵类。

    **已知**：$\boldsymbol{A}^{\mathrm T}\boldsymbol{A}$ 半正定对称，秩为 $r$；定理 4.1 保证它可正交对角化。

    **第一步（对角化 $\boldsymbol{A}^{\mathrm T}\boldsymbol{A}$）**：取正交 $\boldsymbol{Q}$ 使

    $$\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}=\operatorname{diag}(s_1^2,\dots,s_r^2,0,\dots,0).$$

    记 $\boldsymbol{A}\boldsymbol{Q}=(\boldsymbol{b}_1\ \cdots\ \boldsymbol{b}_n)$，则 $\boldsymbol{b}_i^{\mathrm T}\boldsymbol{b}_j$ 是该对角矩阵的 $(i,j)$ 元。因此 $i\le r$ 时 $\boldsymbol{b}_i=s_i\boldsymbol{u}_i$，其中 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r$ 标准正交；$i>r$ 时 $\boldsymbol{b}_i=\boldsymbol{0}$。

    **第二步（补成标准正交基）**：将 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r$ 扩充为 $\mathbb{R}^m$ 的标准正交基，记为 $\boldsymbol{P}=(\boldsymbol{u}_1\ \cdots\ \boldsymbol{u}_m)$，则 $\boldsymbol{P}$ 正交且

    $$\boldsymbol{A}\boldsymbol{Q}=\boldsymbol{P}\begin{pmatrix}\boldsymbol{\Sigma}&\boldsymbol{0}\\\boldsymbol{0}&\boldsymbol{0}\end{pmatrix}.$$

    右乘 $\boldsymbol{Q}^{\mathrm T}$ 并左乘 $\boldsymbol{P}^{\mathrm T}$，即得所需标准形。

    **第三步（完全不变量）**：若 $\boldsymbol{B}=\boldsymbol{P}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}$，则 $\boldsymbol{B}^{\mathrm T}\boldsymbol{B}=\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}$，两者有相同的非零特征值，故正奇异值相同。反之，若正奇异值相同，则两者都正交相抵于同一个标准形，由传递性它们彼此正交相抵。

    **结论**：标准形存在且奇异值是完全不变量。$\square$

这个分解就是奇异值分解的矩阵形式；$\boldsymbol{P}$、$\boldsymbol{Q}$ 的列分别是 $\mathbb{R}^m$ 与 $\mathbb{R}^n$ 中的标准正交组。常用推论：$\|\boldsymbol{A}\|_F^2=\sum_{i=1}^r s_i^2$、$\max_{\|\boldsymbol{x}\|=1}\|\boldsymbol{A}\boldsymbol{x}\|=s_1$。更多数值应用见[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)。

## 6. Schur 三角化与正规矩阵

实对称矩阵可以正交对角化，但一般实矩阵不行；退而求其次，可以在实正交基下化成对角块为 $1\times1$ 或 $2\times2$ 的分块上三角。这就是实 Schur 形式；在复域上，酉变换则可以把任意复矩阵化为上三角。

!!! abstract "定义 6.1（正规矩阵）"
    设 $\boldsymbol{A}\in\mathbb{R}^{n\times n}$。若 $\boldsymbol{A}\boldsymbol{A}^{\mathrm T}=\boldsymbol{A}^{\mathrm T}\boldsymbol{A}$，则称 $\boldsymbol{A}$ 为**正规矩阵**。对称矩阵、反对称矩阵与正交矩阵都是正规矩阵。

!!! abstract "定理 6.1（实 Schur 三角化）"
    设 $\boldsymbol{A}\in\mathbb{R}^{n\times n}$。则存在 $\boldsymbol{Q}\in O(n)$ 使 $\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}$ 为分块上三角矩阵，其对角块或为 $1\times1$ 的实特征值，或为 $2\times2$ 实块，每个 $2\times2$ 块的两个特征值是一对共轭非实数。

??? note "证明"
    **要证**：可经实正交相似化为上述分块上三角形式。

    **已知**：实矩阵的复特征值成共轭对出现。

    **第一步（有实特征值时）**：取单位实特征向量 $\boldsymbol{u}$，把它扩充为标准正交基 $\boldsymbol{Q}_1=(\boldsymbol{u}\ \boldsymbol{Q}_2)$。则 $\boldsymbol{Q}_1^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}_1=\begin{pmatrix}\lambda&*\\\boldsymbol{0}&\boldsymbol{B}\end{pmatrix}$，其中 $\boldsymbol{B}$ 为 $(n-1)$ 阶实矩阵。对 $\boldsymbol{B}$ 归纳。

    **第二步（无实特征值时）**：取非实特征值 $\lambda=a+ib$（$b\ne0$）与特征向量 $\boldsymbol{z}=\boldsymbol{u}+i\boldsymbol{v}$，其中 $\boldsymbol{u},\boldsymbol{v}\in\mathbb{R}^n$。比较 $\boldsymbol{A}\boldsymbol{z}=\lambda\boldsymbol{z}$ 的实部、虚部得 $\boldsymbol{A}\boldsymbol{u}=a\boldsymbol{u}-b\boldsymbol{v}$，$\boldsymbol{A}\boldsymbol{v}=b\boldsymbol{u}+a\boldsymbol{v}$。若 $\boldsymbol{u},\boldsymbol{v}$ 线性相关，则 $\boldsymbol{A}$ 有实特征向量，与 $\lambda$ 非实矛盾；故 $W=\operatorname{span}\{\boldsymbol{u},\boldsymbol{v}\}$ 是二维不变子空间。取 $W$ 的一组标准正交基并扩充为 $\mathbb{R}^n$ 的标准正交基 $\boldsymbol{Q}_1$，则 $\boldsymbol{Q}_1^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}_1$ 的左上角 $2\times2$ 块具有特征值 $a\pm ib$，左下角为零块。对右下角块归纳。

    **结论**：反复操作得到所需分块上三角矩阵。$\square$

!!! abstract "定理 6.2（复 Schur 定理）"
    设 $\boldsymbol{A}\in\mathbb{C}^{n\times n}$。则存在酉矩阵 $\boldsymbol{U}$ 使 $\boldsymbol{U}^*\boldsymbol{A}\boldsymbol{U}$ 为上三角矩阵，其对角元恰为 $\boldsymbol{A}$ 的特征值。

定理 6.2 的证明与定理 6.1 的第一步相同，只需把实正交矩阵换成酉矩阵；酉矩阵与酉相似的系统讨论见[欧氏空间与酉空间](euclidean-unitary-space.md)。

!!! abstract "定理 6.3（实正规矩阵的正交相似标准形）"
    设 $\boldsymbol{A}\in\mathbb{R}^{n\times n}$ 正规。则存在 $\boldsymbol{Q}\in O(n)$ 使

    $$\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}=\operatorname{diag}\left(\begin{pmatrix}a_1&b_1\\-b_1&a_1\end{pmatrix},\dots,\begin{pmatrix}a_s&b_s\\-b_s&a_s\end{pmatrix},\lambda_{2s+1},\dots,\lambda_n\right),$$

    其中 $b_j>0$，$\lambda_k\in\mathbb{R}$，且所有 $2\times2$ 块的特征值 $a_j\pm ib_j$ 与实对角元 $\lambda_k$ 全体恰为 $\boldsymbol{A}$ 的特征值。

定理 6.3 是复谱定理的实形式（证明见[欧氏空间与酉空间](euclidean-unitary-space.md)）：把 $\boldsymbol{A}$ 看成复矩阵，它是正规矩阵，因而可用酉矩阵对角化；非实特征值成共轭对，把对应特征向量的实部与虚部标准化后拼成正交实基，就得到 $2\times2$ 旋转缩放块。对称矩阵的特征值全为实数（此时 $s=0$），正交矩阵的 $2\times2$ 块满足 $a_j^2+b_j^2=1$，反对称矩阵的 $2\times2$ 块满足 $a_j=0$。特征值连同重数完全决定实正规矩阵的正交相似类。

## 例题

!!! example "例 1.1（用 Householder 反射求 QR 分解）"
    求 $\boldsymbol{A}=\begin{pmatrix}3&1\\4&2\end{pmatrix}$ 的 QR 分解，并验证 $\boldsymbol{R}$ 的对角元为正。

??? note "解答"
    **目标**：用 Householder 反射消去第一列的下方分量，得到正对角的上三角因子。

    **第一步**：第一列 $\boldsymbol{a}_1=(3,4)^{\mathrm T}$，$\|\boldsymbol{a}_1\|=5$。取 $\boldsymbol{v}=\boldsymbol{a}_1-5\boldsymbol{e}_1=(-2,4)^{\mathrm T}$，则

    $$\boldsymbol{H}=\boldsymbol{I}-\frac{2}{\boldsymbol{v}^{\mathrm T}\boldsymbol{v}}\boldsymbol{v}\boldsymbol{v}^{\mathrm T}=\begin{pmatrix}3/5&4/5\\4/5&-3/5\end{pmatrix}.$$

    **第二步**：$\boldsymbol{H}\boldsymbol{a}_1=(5,0)^{\mathrm T}$，$\boldsymbol{H}\boldsymbol{A}=\begin{pmatrix}5&11/5\\0&-2/5\end{pmatrix}$。

    **第三步**：为使对角元为正，取 $\boldsymbol{Q}=\boldsymbol{H}\operatorname{diag}(1,-1)=\begin{pmatrix}3/5&-4/5\\4/5&3/5\end{pmatrix}$，则 $\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}=\begin{pmatrix}5&11/5\\0&2/5\end{pmatrix}=\boldsymbol{R}$。

    **结论**：$\boldsymbol{A}=\boldsymbol{Q}\boldsymbol{R}$，其中 $\boldsymbol{Q}$ 如上、$\boldsymbol{R}=\begin{pmatrix}5&11/5\\0&2/5\end{pmatrix}$；$\boldsymbol{Q}$ 正交且 $\boldsymbol{R}$ 的对角元 $5,2/5$ 均为正。$\square$

!!! example "例 1.2（实对称矩阵的正交相似对角化）"
    求正交矩阵 $\boldsymbol{Q}$ 使 $\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}$ 为对角矩阵，其中 $\boldsymbol{A}=\begin{pmatrix}2&1\\1&2\end{pmatrix}$。

??? note "解答"
    **目标**：求 $\boldsymbol{A}$ 的一组标准正交特征基。

    **第一步**：特征多项式 $\det(\lambda\boldsymbol{I}-\boldsymbol{A})=(\lambda-2)^2-1=(\lambda-1)(\lambda-3)$，特征值 $\lambda_1=3$、$\lambda_2=1$。

    **第二步**：对 $\lambda_1=3$，解 $(\boldsymbol{A}-3\boldsymbol{I})\boldsymbol{v}=\boldsymbol{0}$ 得 $\boldsymbol{v}_1=(1,1)^{\mathrm T}$；对 $\lambda_2=1$，解 $(\boldsymbol{A}-\boldsymbol{I})\boldsymbol{v}=\boldsymbol{0}$ 得 $\boldsymbol{v}_2=(-1,1)^{\mathrm T}$。二者正交。

    **第三步**：单位化，$\boldsymbol{q}_1=(1,1)^{\mathrm T}/\sqrt2$、$\boldsymbol{q}_2=(-1,1)^{\mathrm T}/\sqrt2$，令 $\boldsymbol{Q}=(\boldsymbol{q}_1\ \boldsymbol{q}_2)=\frac1{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}$，则 $\boldsymbol{Q}^{\mathrm T}\boldsymbol{A}\boldsymbol{Q}=\operatorname{diag}(3,1)$。

    **结论**：所求 $\boldsymbol{Q}$ 如上，对角矩阵为 $\operatorname{diag}(3,1)$。$\square$

!!! example "例 1.3（秩一矩阵的奇异值分解）"
    求 $\boldsymbol{A}=\begin{pmatrix}2&1\\4&2\end{pmatrix}$ 的正奇异值与正交相抵标准形。

??? note "解答"
    **目标**：求出 $\boldsymbol{A}^{\mathrm T}\boldsymbol{A}$ 的特征向量，组装 $\boldsymbol{P}$、$\boldsymbol{Q}$。

    **第一步**：$\boldsymbol{A}^{\mathrm T}\boldsymbol{A}=\begin{pmatrix}20&10\\10&5\end{pmatrix}$，特征值为 $25,0$，故秩 $r=1$、正奇异值 $s_1=5$。

    **第二步**：取 $\boldsymbol{A}^{\mathrm T}\boldsymbol{A}$ 的单位特征向量 $\boldsymbol{q}_1=(2,1)^{\mathrm T}/\sqrt5$（特征值 $25$）与 $\boldsymbol{q}_2=(-1,2)^{\mathrm T}/\sqrt5$（特征值 $0$），令 $\boldsymbol{Q}=(\boldsymbol{q}_1\ \boldsymbol{q}_2)$。

    **第三步**：$\boldsymbol{A}\boldsymbol{q}_1=(5,10)^{\mathrm T}/\sqrt5=(\sqrt5,2\sqrt5)^{\mathrm T}$，其长度为 $5$，故 $\boldsymbol{u}_1=(1,2)^{\mathrm T}/\sqrt5$；且 $\boldsymbol{A}\boldsymbol{q}_2=\boldsymbol{0}$。取 $\boldsymbol{u}_2=(-2,1)^{\mathrm T}/\sqrt5$，令 $\boldsymbol{P}=(\boldsymbol{u}_1\ \boldsymbol{u}_2)$，则 $\boldsymbol{A}=\boldsymbol{P}\operatorname{diag}(5,0)\boldsymbol{Q}^{\mathrm T}$。

    **结论**：正奇异值为 $5$，正交相抵标准形为 $\operatorname{diag}(5,0)$。$\square$

## 习题

1. 证明：正交矩阵的任意复特征值 $\lambda$ 都满足 $|\lambda|=1$，其一切实特征值只能是 $1$ 或 $-1$。
2. 设 $\boldsymbol{A}\in\mathbb{R}^{m\times n}$ 列满秩，证明它的 QR 分解 $\boldsymbol{A}=\boldsymbol{Q}\boldsymbol{R}$（$\boldsymbol{Q}$ 为 $m\times n$ 列标准正交矩阵，$\boldsymbol{R}$ 为 $n\times n$ 正对角上三角矩阵）唯一。
3. 证明：实矩阵 $\boldsymbol{A}$ 能正交相似于对角矩阵当且仅当 $\boldsymbol{A}$ 是对称矩阵。

??? note "习题答案"
    **1.** 设 $\boldsymbol{Q}\boldsymbol{x}=\lambda\boldsymbol{x}$，$\boldsymbol{x}\in\mathbb{C}^n\setminus\{\boldsymbol{0}\}$。因为实正交矩阵也是酉矩阵，$\boldsymbol{Q}^*\boldsymbol{Q}=\boldsymbol{I}$，所以 $\|\boldsymbol{x}\|^2=\boldsymbol{x}^*\boldsymbol{x}=\boldsymbol{x}^*\boldsymbol{Q}^*\boldsymbol{Q}\boldsymbol{x}=|\lambda|^2\|\boldsymbol{x}\|^2$，故 $|\lambda|=1$。若 $\lambda\in\mathbb{R}$，则 $\lambda=\pm1$。

    **2.** 设 $\boldsymbol{A}=\boldsymbol{Q}_1\boldsymbol{R}_1=\boldsymbol{Q}_2\boldsymbol{R}_2$。则 $\boldsymbol{Q}_2^{\mathrm T}\boldsymbol{Q}_1=\boldsymbol{R}_2\boldsymbol{R}_1^{-1}$；右边是上三角且对角元为正，左边是 $n$ 阶正交矩阵，故由定理 3.2 的论证得 $\boldsymbol{Q}_2^{\mathrm T}\boldsymbol{Q}_1=\boldsymbol{I}$，从而 $\boldsymbol{Q}_1=\boldsymbol{Q}_2$、$\boldsymbol{R}_1=\boldsymbol{R}_2$。

    **3.** 由定理 4.1 直接得到：若 $\boldsymbol{A}=\boldsymbol{Q}\boldsymbol{\Lambda}\boldsymbol{Q}^{\mathrm T}$，则 $\boldsymbol{A}^{\mathrm T}=\boldsymbol{Q}\boldsymbol{\Lambda}^{\mathrm T}\boldsymbol{Q}^{\mathrm T}=\boldsymbol{A}$；反之由定理 4.1 对对称矩阵构造 $\boldsymbol{Q}$。

## 相关页面

- 前置基础：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)、[内积空间与谱定理](axler-inner-product.md)
- 本页对照：[欧氏空间与酉空间](euclidean-unitary-space.md)
- 数值实现：[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)
- 结构与不变量：[特征值与上三角化](axler-eigenvalues.md)、[体积、可逆性与特征多项式](axler-determinant-volume.md)

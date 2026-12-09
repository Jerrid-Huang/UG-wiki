# 奇异值分解与低秩逼近

奇异值分解（SVD）把任意矩阵分解为“旋转—拉伸—旋转”三个简单动作，是数值线性代数中最通用、数值上最稳定的分解。本页证明 SVD 的存在性，解释其几何意义，给出伪逆与最小二乘解，证明 Eckart–Young 低秩逼近定理，并概述主要数值算法。

!!! tip "前置与后续"
    前置：[正交变换与 QR 分解](orthogonal-qr.md)、[最小二乘问题](least-squares.md)、[特征值问题的数值方法](eigenvalue.md)。后续可阅读[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)、[图矩阵与图空间](../../graph/graph-matrix.md)中的谱方法。

## 1. SVD 的存在性与基本形式

### 1.1 满形式与紧形式

!!! abstract "定理 1.1（奇异值分解）"
    设 $A\in\mathbb{R}^{m\times n}$，$\operatorname{rank}(A)=r$。则存在正交矩阵 $U\in\mathbb{R}^{m\times m}$、$V\in\mathbb{R}^{n\times n}$ 与矩阵 $\Sigma\in\mathbb{R}^{m\times n}$，使
    
    $$A=U\Sigma V^T,\qquad \Sigma=\operatorname{diag}(\sigma_1,\dots,\sigma_r,0,\dots,0),$$
    
    其中 $\sigma_1\ge\sigma_2\ge\cdots\ge\sigma_r>0$。这些 $\sigma_i$ 称为 $A$ 的**奇异值**（singular value），$U$ 的列称为**左奇异向量**，$V$ 的列称为**右奇异向量**。

??? note "证明"
    **要证**：存在正交矩阵 $U\in\mathbb{R}^{m\times m}$、$V\in\mathbb{R}^{n\times n}$ 与矩阵 $\Sigma\in\mathbb{R}^{m\times n}$（对角元为 $\sigma_1\ge\cdots\ge\sigma_r>0$，其余为 $0$），使 $A=U\Sigma V^T$。

    矩阵 $A^TA$ 对称半正定，故存在正交矩阵 $V=(\boldsymbol{v}_1,\dots,\boldsymbol{v}_n)$ 使
    
    $$A^TA=V\operatorname{diag}(\sigma_1^2,\dots,\sigma_r^2,0,\dots,0)V^T,$$
    
    其中 $\sigma_1\ge\cdots\ge\sigma_r>0$。当 $i>r$ 时 $\sigma_i=0$，由 $\|A\boldsymbol{v}_i\|_2^2=\boldsymbol{v}_i^TA^TA\boldsymbol{v}_i=0$ 得 $A\boldsymbol{v}_i=\boldsymbol{0}$。令 $\boldsymbol{u}_i=A\boldsymbol{v}_i/\sigma_i$（$i\le r$），则
    
    $$\boldsymbol{u}_i^T\boldsymbol{u}_j=\frac{\boldsymbol{v}_i^TA^TA\boldsymbol{v}_j}{\sigma_i\sigma_j}=\frac{\sigma_j^2\boldsymbol{v}_i^T\boldsymbol{v}_j}{\sigma_i\sigma_j}=\delta_{ij},$$
    
    即 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r$ 标准正交。把它们扩充为 $\mathbb{R}^m$ 的标准正交基，并令 $U=(\boldsymbol{u}_1,\dots,\boldsymbol{u}_m)$。对任意 $\boldsymbol{x}=\sum_i c_i\boldsymbol{v}_i$，
    
    $$A\boldsymbol{x}=\sum_{i\le r}c_iA\boldsymbol{v}_i=\sum_{i\le r}c_i\sigma_i\boldsymbol{u}_i=U\Sigma V^T\boldsymbol{x},$$
    
    故 $A=U\Sigma V^T$。$\square$

SVD 与特征值分解的关系是：右奇异向量是 $A^TA$ 的特征向量，左奇异向量是 $AA^T$ 的特征向量，奇异值是这两个半正定矩阵特征值的平方根。但 SVD 不要求 $A$ 是方阵或对称的，因此适用范围更广。

实际计算中常使用**紧形式**（thin SVD）：只保留前 $r$ 个奇异值及对应的奇异向量，$A=U_r\Sigma_rV_r^T$，其中 $U_r\in\mathbb{R}^{m\times r}$、$V_r\in\mathbb{R}^{n\times r}$ 列正交。当 $r\ll\min(m,n)$ 时，紧形式能大幅节省存储。

奇异值本身是唯一的（按降序排列），但奇异向量不唯一：当某个奇异值重根时，对应的奇异子空间可以任意旋转；当 $\sigma_i=\sigma_{i+1}$ 时，$u_i,u_{i+1}$ 与 $v_i,v_{i+1}$ 可同时作正交变换而保持 $A$ 不变。

## 2. 几何意义与基本性质

### 2.1 几何意义

从几何上看，$V^T$ 把输入空间的标准球旋转/反射，$\Sigma$ 把球沿各坐标轴拉伸 $\sigma_i$ 倍（不足 $n$ 维时补零），$U$ 再旋转/反射到输出空间。因此，**单位球在 $A$ 下的像是一个半轴长为 $\sigma_1,\dots,\sigma_r$ 的椭球**。奇异值正是 $A$ 在各个正交方向上的拉伸倍数。

若 $A$ 的秩为 $r$，则像空间是 $\mathbb{R}^m$ 中的 $r$ 维子空间；当 $r<n$ 时，$A$ 把某些非零方向压成零，这些方向就是零奇异值对应的右奇异向量。

!!! abstract "定理 2.1（奇异值的基本性质）"
    设 $A\in\mathbb{R}^{m\times n}$，$\operatorname{rank}(A)=r$，$A=U\Sigma V^T$ 是定理 1.1 中的奇异值分解，$\sigma_1\ge\cdots\ge\sigma_r>0$ 为 $A$ 的奇异值。则：
    
    1. $\operatorname{rank}(A)=r$，即非零奇异值的个数等于矩阵的秩；
    2. $\|A\|_2=\sigma_1$，$\|A\|_F=\sqrt{\sigma_1^2+\cdots+\sigma_r^2}$；
    3. $A$ 的奇异值与 $A^T$ 的奇异值相同；
    4. 若 $A$ 可逆，则 $\operatorname{cond}_2(A)=\sigma_1/\sigma_r$。

??? note "证明"
    **要证**：四条性质同时成立：(1) $\operatorname{rank}(A)=r$；(2) $\|A\|_2=\sigma_1$、$\|A\|_F=\sqrt{\sigma_1^2+\cdots+\sigma_r^2}$；(3) $A$ 与 $A^T$ 的奇异值相同；(4) $A$ 可逆时 $\operatorname{cond}_2(A)=\sigma_1/\sigma_r$。

    由 $A=U\Sigma V^T$ 与正交变换保持 2 范数、Frobenius 范数，
    
    $$\|A\|_2=\|\Sigma\|_2=\sigma_1,\qquad \|A\|_F=\|\Sigma\|_F=\sqrt{\sum_{i=1}^{r}\sigma_i^2}.$$
    
    又 $A^T=V\Sigma^TU^T$，转置只交换 $U,V$ 的位置，奇异值不变。秩等于 $\Sigma$ 中非零对角元的个数 $r$。若 $A$ 可逆，则 $r=n$，$A^{-1}=V\Sigma^{-1}U^T$，故 $\operatorname{cond}_2(A)=\|A\|_2\|A^{-1}\|_2=\sigma_1/\sigma_n$。$\square$

### 2.2 与特征值分解的关系

!!! example "例 2.1（对称矩阵的 SVD）"
    求 $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$ 的 SVD。

??? note "解答"
    $A$ 的特征值为 $3,-1$，对应单位特征向量 $\boldsymbol{q}_1=(1,1)^T/\sqrt2$、$\boldsymbol{q}_2=(1,-1)^T/\sqrt2$。奇异值为 $3,1$。取 $Q=(\boldsymbol{q}_1,\boldsymbol{q}_2)$，则
    
    $$U=Q=\frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad V=Q\operatorname{diag}(1,-1),$$
    
    则 $A=U\operatorname{diag}(3,1)V^T$。这里用 $V$ 的第二列变号来吸收特征值 $-1$ 的符号。

## 3. 伪逆与最小二乘

### 3.1 伪逆的构造

!!! abstract "定理 3.1（伪逆与最小范数解）"
    设 $A=U\Sigma V^T$ 的秩为 $r$，定义
    
    $$A^+=V\Sigma^+U^T,\qquad \Sigma^+=\operatorname{diag}\left(\frac1{\sigma_1},\dots,\frac1{\sigma_r},0,\dots,0\right),$$
    
    称 $A^+$ 为 $A$ 的 **Moore–Penrose 伪逆**（pseudoinverse）。对任意 $\boldsymbol{b}\in\mathbb{R}^m$，$\boldsymbol{x}^+=A^+\boldsymbol{b}$ 是最小二乘问题的解，且在所有最小二乘解中它的 2 范数最小（称为**最小范数解**）。

??? note "证明"
    **要证**：对任意 $\boldsymbol{b}$，$\boldsymbol{x}^+=V\Sigma^+U^T\boldsymbol{b}$ 使 $\|A\boldsymbol{x}-\boldsymbol{b}\|_2$ 达到最小，且它是所有最小二乘解中 2 范数最小的那个。

    令 $\boldsymbol{x}=V\boldsymbol{z}$、$\boldsymbol{c}=U^T\boldsymbol{b}$，则
    
    $$\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2=\|\Sigma\boldsymbol{z}-\boldsymbol{c}\|_2^2=\sum_{i=1}^{r}(\sigma_iz_i-c_i)^2+\sum_{i=r+1}^{m}c_i^2.$$
    
    要使其最小，必须取 $z_i=c_i/\sigma_i$（$i\le r$）；而 $z_{r+1},\dots,z_n$ 可任取。为了使 $\|\boldsymbol{x}\|_2=\|\boldsymbol{z}\|_2$ 最小，取 $z_i=0$（$i>r$）。于是 $\boldsymbol{x}^+=V\Sigma^+U^T\boldsymbol{b}$。$\square$

### 3.2 与正规方程、QR 解法的关系

伪逆满足四条 Penrose 条件：$AA^+A=A$、$A^+AA^+=A^+$、$(AA^+)^T=AA^+$、$(A^+A)^T=A^+A$。当 $A$ 可逆时 $A^+=A^{-1}$；当 $A$ 列满秩时 $A^+=(A^TA)^{-1}A^T$；当 $A$ 行满秩时 $A^+=A^T(AA^T)^{-1}$。这三条公式说明伪逆统一了“解方程”“最小二乘”与“最小范数”三种情形。

从计算角度看，伪逆并不需要显式形成；实际中通常直接用 SVD 或 QR 求解相应的最小二乘问题，避免显式求逆带来的额外误差。

!!! example "例 3.1（秩亏最小二乘的 SVD 解）"
    设 $A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$，$\boldsymbol{b}=(2,0)^T$，用 SVD 求最小范数解。

??? note "解答"
    $A$ 只有一个非零奇异值 $\sigma_1=2$，对应 $\boldsymbol{u}_1=(1,1)^T/\sqrt2$、$\boldsymbol{v}_1=(1,1)^T/\sqrt2$。于是
    
    $$A^+=\frac{1}{\sigma_1}\boldsymbol{v}_1\boldsymbol{u}_1^T=\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad \boldsymbol{x}^+=A^+\boldsymbol{b}=\begin{pmatrix}1/2\\1/2\end{pmatrix}.$$
    
    这与在[最小二乘问题](least-squares.md)中按正规方程求得的最小范数解一致。

## 4. Eckart–Young 低秩逼近

### 4.1 最佳低秩逼近

SVD 给出了矩阵在低秩矩阵集合中的最佳逼近，这是数据压缩、降维与去噪的理论基础。

!!! abstract "定理 4.1（Eckart–Young）"
    设 $A=U\Sigma V^T$，$\operatorname{rank}(A)=r$，令
    
    $$A_k=\sum_{i=1}^{k}\sigma_i\boldsymbol{u}_i\boldsymbol{v}_i^T\qquad(0\le k<r).$$
    
    则 $A_k$ 是 $A$ 的最佳秩 $k$ 逼近：
    
    $$\|A-A_k\|_2=\sigma_{k+1},\qquad \|A-A_k\|_F=\sqrt{\sum_{i=k+1}^{r}\sigma_i^2}.$$
    
    且任何秩不超过 $k$ 的矩阵 $B$ 都满足 $\|A-B\|_2\ge\sigma_{k+1}$。

??? note "证明"
    **要证**：截断的 $A_k=\sum_{i\le k}\sigma_i\boldsymbol{u}_i\boldsymbol{v}_i^T$ 满足 $\|A-A_k\|_2=\sigma_{k+1}$、$\|A-A_k\|_F=\sqrt{\sum_{i>k}\sigma_i^2}$，且任何秩不超过 $k$ 的 $B$ 都有 $\|A-B\|_2\ge\sigma_{k+1}$。

    先证 2 范数下界。设 $B$ 的秩不超过 $k$，则 $\dim\mathcal{N}(B)\ge n-k$。子空间 $\operatorname{span}\{\boldsymbol{v}_1,\dots,\boldsymbol{v}_{k+1}\}$ 的维数为 $k+1$，故与 $\mathcal{N}(B)$ 的交非平凡，存在单位向量 $\boldsymbol{x}$ 同时属于二者。于是 $B\boldsymbol{x}=0$，
    
    $$\|A-B\|_2^2\ge\|(A-B)\boldsymbol{x}\|_2^2=\|A\boldsymbol{x}\|_2^2=\sum_{i=1}^{k+1}\sigma_i^2(\boldsymbol{v}_i^T\boldsymbol{x})^2\ge\sigma_{k+1}^2,$$
    
    最后一步用到 $\sum_i(\boldsymbol{v}_i^T\boldsymbol{x})^2=\|\boldsymbol{x}\|^2=1$。故 $\|A-B\|_2\ge\sigma_{k+1}$。取 $B=A_k$ 时 $\|A-A_k\|_2=\sigma_{k+1}$，下界可达。
    
    对 Frobenius 范数，使用 Mirsky 不等式
    
    $$\sum_{i=1}^{n}\big(\sigma_i(A)-\sigma_i(B)\big)^2\le\|A-B\|_F^2.$$
    
    因 $B$ 的秩不超过 $k$，有 $\sigma_{k+1}(B)=\cdots=\sigma_n(B)=0$，故 $\sum_{i=k+1}^{n}\sigma_i(A)^2\le\|A-B\|_F^2$。取 $B=A_k$ 时等号成立，Frobenius 范数的最佳性得证。$\square$

!!! example "例 4.1（最佳秩 1 逼近）"
    设 $A=\operatorname{diag}(3,2,1)$，求最佳秩 1 逼近及误差。

??? note "解答"
    按定理 4.1，$A_1=\operatorname{diag}(3,0,0)$。误差为
    
    $$\|A-A_1\|_2=2,\qquad \|A-A_1\|_F=\sqrt{2^2+1^2}=\sqrt5.$$
    
    任何秩 1 矩阵都无法在 2 范数意义下把误差降到 $2$ 以下。

### 4.2 典型应用

低秩逼近在图像压缩、推荐系统、潜语义分析与模型降阶中都有应用：把数据矩阵截断到前 $k$ 个奇异值，相当于保留主要能量、丢弃噪声与次要方向。

在统计学习中，主成分分析（PCA）正是对中心化数据矩阵作 SVD 并取前若干个主成分；在控制理论中，平衡截断（balanced truncation）用 Hankel 奇异值决定保留哪些状态。

## 5. 数值算法

### 5.1 Golub–Kahan 算法

计算 SVD 的标准途径是 **Golub–Kahan 算法**：先用 Householder 变换把 $A$ 化为上双对角矩阵 $B$（$A=U_1BV_1^T$），再对双对角矩阵作隐式 QR 迭代求其奇异值。总运算量约为 $O(mn^2)$（$m\ge n$），是 LAPACK 中 `gesvd` 的核心。

### 5.2 单边 Jacobi 与随机化方法

另一类方法是**单边 Jacobi 方法**（one-sided Jacobi）：只对 $A$ 的列作正交旋转，使各列逐渐正交；列范数即奇异值。它对小奇异值具有较高的相对精度，适合求病态矩阵的 SVD。

当只需要少数几个最大奇异值时，可用幂法或 Lanczos 方法作用于 $A^TA$ 或 $AA^T$；但显式形成 $A^TA$ 会使条件数平方，实际常用不形成乘积的 Lanczos 双对角化。

### 5.3 计算代价与选择

对 $m\ge n$ 的稠密矩阵，Golub–Kahan 算法的运算量约为 $O(mn^2)$，与 QR 分解同阶；单边 Jacobi 的常数更大，但精度更高。若只需前 $k$ 个奇异值，Lanczos 双对角化可把代价降到 $O(mnk)$。

选择算法时应考虑矩阵规模、稀疏性、所需奇异值个数与精度要求：稠密小矩阵用 Golub–Kahan；稀疏大矩阵用 Lanczos 或随机化方法；病态矩阵且关心小奇异值时可考虑单边 Jacobi。

!!! abstract "定义 5.1（数值秩）"
    给定容差 $\tau>0$，称满足 $\sigma_i>\tau$ 的奇异值个数为 $A$ 在容差 $\tau$ 下的**数值秩**（numerical rank）。常用取法为
    
    $$\tau=\max(m,n)\,\varepsilon\,\sigma_1,$$
    
    其中 $\varepsilon$ 是机器精度。若奇异值在 $\tau$ 附近成簇，数值秩的判定本身可能不稳定。

数值秩的概念解释了一个常见现象：理论上满秩的矩阵，由于舍入误差，可能表现出低秩行为；反之，理论秩亏的矩阵在小扰动下也可能“看起来满秩”。因此判断秩时应同时观察奇异值的间隙，而不能只看是否严格为零。

当矩阵规模很大且只需求前若干个奇异值时，**随机化 SVD**（randomized SVD）非常有效：先用随机投影把矩阵压缩到低维子空间，再对小子空间作精确 SVD。它以很小的概率失败，但在机器学习与数据分析中已成为常用工具。

## 例题

!!! example "例 6.1（SVD 与条件数）"
    设 $A=\begin{pmatrix}1&0\\0&10^{-6}\end{pmatrix}$，求其 SVD、条件数与数值秩（取 $\tau=10^{-12}$）。

??? note "解答"
    $A$ 本身是对角矩阵，$U=V=I$，$\Sigma=A$，奇异值为 $1$ 与 $10^{-6}$。$\operatorname{cond}_2(A)=10^6$。两个奇异值都大于 $\tau=10^{-12}$，故数值秩为 $2$。若把 $\tau$ 改为 $10^{-5}$，则数值秩变为 $1$。$\square$

## 习题

1. 求 $A=\begin{pmatrix}0&3\\0&0\end{pmatrix}$ 的 SVD，并写出伪逆。
2. 证明：$\|A\|_2=\sigma_1$ 与 $\|A\|_F^2=\sum_i\sigma_i^2$。
3. 设 $A$ 的奇异值为 $5,3,1$，求最佳秩 2 逼近的 2 范数误差与 Frobenius 范数误差。
4. 说明为什么用 $A^TA$ 计算奇异值会损失精度，而直接对 $A$ 作双对角化不会。

??? note "习题答案"
    **1.** $A$ 只有一个非零奇异值 $3$，$\boldsymbol{u}_1=(1,0)^T$，$\boldsymbol{v}_1=(0,1)^T$，$A=U\operatorname{diag}(3,0)V^T$，$A^+=\frac13\begin{pmatrix}0&0\\1&0\end{pmatrix}$。
    
    **2.** 由 $A=U\Sigma V^T$ 及正交不变性，$\|A\|_2=\|\Sigma\|_2=\sigma_1$，$\|A\|_F^2=\|\Sigma\|_F^2=\sum_i\sigma_i^2$。
    
    **3.** 最佳秩 2 逼近丢弃 $\sigma_3=1$，故 2 范数误差为 $1$，Frobenius 范数误差也为 $1$。
    
    **4.** $A^TA$ 的条件数是 $A$ 的条件数平方，小奇异值在形成 $A^TA$ 时被平方后可能低于机器精度而丢失；Golub–Kahan 算法只对 $A$ 作正交变换，误差不被平方放大。

## 相关页面

- 先修：[正交变换与 QR 分解](orthogonal-qr.md)、[最小二乘问题](least-squares.md)、[特征值问题的数值方法](eigenvalue.md)
- 后续：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
- 应用：[图矩阵与图空间](../../graph/graph-matrix.md)、[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)

## 教材出处

教材：*数值线性代数*（徐树方、高立、张平文，第二版，北京大学出版社），第 5–6 章。
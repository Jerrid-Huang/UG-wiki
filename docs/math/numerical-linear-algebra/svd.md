# 奇异值分解与低秩逼近

奇异值分解（SVD）把任意矩阵化为“旋转—拉伸—旋转”的标准形，是 2 范数、最小二乘、低秩逼近与数值秩的共同来源。本页证明奇异值分解及其扰动性质，给出 Moore–Penrose 伪逆与最小二乘的最小范数解，证明 Eckart–Young 低秩逼近，并整理把矩阵二对角化后用隐式 QR 迭代计算 SVD 的算法。

!!! tip "前置与后续"
    前置：[正交变换与 QR 分解](orthogonal-qr.md)、[向量范数与矩阵范数](norms.md)、[最小二乘问题](least-squares.md)、[特征值问题的数值方法](eigenvalue.md)。后续可读 [Krylov 子空间方法与共轭梯度法](krylov-cg.md)、[图矩阵与图空间](../../graph/graph-matrix.md) 中的谱方法，以及 [函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 奇异值分解定理

对一般矩形矩阵，对称特征值的谱分解不再适用；但允许左右各乘一个正交矩阵，仍可把矩阵化为对角形。奇异值分解正是这种标准形，它把 $A$ 的秩、范数与条件数都集中到一组非负对角元上。

### 1.1 存在性与基本形式

!!! abstract "定理 1.1（奇异值分解）"
    设 $A\in\mathbb{R}^{m\times n}$，$\operatorname{rank}(A)=r$。则存在正交矩阵 $U\in\mathbb{R}^{m\times m}$、$V\in\mathbb{R}^{n\times n}$ 及矩阵 $\Sigma\in\mathbb{R}^{m\times n}$，使

    $$U^TAV=\Sigma=\begin{pmatrix}\Sigma_r&0\\0&0\end{pmatrix},\qquad \Sigma_r=\operatorname{diag}(\sigma_1,\dots,\sigma_r),$$

    其中 $\sigma_1\ge\sigma_2\ge\cdots\ge\sigma_r>0$，零块大小使 $\Sigma$ 与 $A$ 同型。等价地 $A=U\Sigma V^T$。

??? note "证明"
    **要证**：存在正交矩阵 $U,V$ 及上述 $\Sigma$，使 $U^TAV=\Sigma$。

    **已知**：(1) $A^TA$ 对称半正定；(2) 存在正交矩阵 $V=(\boldsymbol v_1,\dots,\boldsymbol v_n)$ 使 $V^TA^TAV=\operatorname{diag}(\sigma_1^2,\dots,\sigma_r^2,0,\dots,0)$，其中 $\sigma_1\ge\cdots\ge\sigma_r>0$ 且 $r=\operatorname{rank}(A)$。

    **第一步**：对 $i>r$，由 $\|A\boldsymbol v_i\|_2^2=\boldsymbol v_i^TA^TA\boldsymbol v_i=0$ 得 $A\boldsymbol v_i=\boldsymbol 0$。对 $i\le r$ 令 $\boldsymbol u_i=A\boldsymbol v_i/\sigma_i$，则

    $$\boldsymbol u_i^T\boldsymbol u_j=\frac{\boldsymbol v_i^TA^TA\boldsymbol v_j}{\sigma_i\sigma_j}=\frac{\sigma_j^2\boldsymbol v_i^T\boldsymbol v_j}{\sigma_i\sigma_j}=\delta_{ij},$$

    故 $\boldsymbol u_1,\dots,\boldsymbol u_r$ 标准正交。

    **第二步**：将 $\boldsymbol u_1,\dots,\boldsymbol u_r$ 扩充为 $\mathbb{R}^m$ 的标准正交基 $\boldsymbol u_1,\dots,\boldsymbol u_m$，令 $U=(\boldsymbol u_1,\dots,\boldsymbol u_m)$。对 $j\le r$ 有 $U^TA\boldsymbol v_j=\sigma_j\boldsymbol e_j$；对 $j>r$ 有 $U^TA\boldsymbol v_j=\boldsymbol 0$。因此 $U^TAV$ 的第 $j$ 列为 $\sigma_j\boldsymbol e_j$ 或零列，恰为 $\Sigma$。

    **结论**：$A=U\Sigma V^T$。$\square$

!!! abstract "定义 1.1（奇异值、左奇异向量与右奇异向量）"
    在定理 1.1 的分解中，$\sigma_1,\dots,\sigma_r$ 称为 $A$ 的**奇异值**（singular values），约定其余为零；$V$ 的列称为**右奇异向量**，$U$ 的列称为**左奇异向量**。按降序可写成长度为 $p=\min(m,n)$ 的序列 $\sigma_1\ge\cdots\ge\sigma_p\ge0$。

奇异值不依赖分解的选取：$\sigma_i^2$ 是 $A^TA$ 的特征值，非零 $\sigma_i$ 也是 $AA^T$ 的非零特征值的平方根。但奇异向量在奇异值重复时并不唯一，对应的左右奇异子空间可同时作正交旋转。

实际存储常用**紧形式**（thin SVD）$A=U_r\Sigma_rV_r^T$，其中 $U_r\in\mathbb{R}^{m\times r}$、$V_r\in\mathbb{R}^{n\times r}$ 列标准正交；当 $r\ll\min(m,n)$ 时它比满形式节省大量空间。

从几何上看，$V^T$ 把输入空间旋转，$\Sigma$ 沿各坐标方向拉伸 $\sigma_i$ 倍，$U$ 再旋转到输出空间；单位球在 $A$ 下的像是半轴长为 $\sigma_1,\dots,\sigma_r$ 的椭球。

### 1.2 基本性质与扰动

!!! abstract "定理 1.2（奇异值的基本性质）"
    设 $A=U\Sigma V^T$，$\operatorname{rank}(A)=r$。则：

    1. $\operatorname{rank}(A)=r$；
    2. $\|A\|_2=\sigma_1$，$\|A\|_F^2=\sum_{i=1}^r\sigma_i^2$；
    3. $A$ 与 $A^T$ 有相同的奇异值；
    4. 若 $m=n=r$（$A$ 可逆），则 $\operatorname{cond}_2(A)=\sigma_1/\sigma_n$。

??? note "证明"
    **要证**：上述四条性质同时成立。

    **已知**：(1) $A=U\Sigma V^T$，$U,V$ 为正交矩阵；(2) 正交变换保持秩、2 范数与 Frobenius 范数；(3) $A^T=V\Sigma^TU^T$。

    **第一步**：$\Sigma$ 恰有 $r$ 个非零对角元，故 $\operatorname{rank}(A)=\operatorname{rank}(\Sigma)=r$。

    **第二步**：$\|A\|_2=\|\Sigma\|_2=\sigma_1$，$\|A\|_F^2=\|\Sigma\|_F^2=\sum_{i=1}^r\sigma_i^2$；转置仅交换 $U,V$ 的位置，不改变 $\Sigma$ 的对角元。若 $A$ 可逆，则 $r=n$ 且 $A^{-1}=V\Sigma^{-1}U^T$，故 $\operatorname{cond}_2(A)=\|A\|_2\|A^{-1}\|_2=\sigma_1/\sigma_n$。

    **结论**：四条性质均成立。$\square$

奇异值对扰动是良态的。下面的结论可由对称矩阵特征值的 Weyl 定理得到，它说明奇异值按相同次序匹配时的误差不超过矩阵本身的 2 范数误差。

!!! abstract "定理 1.3（奇异值的扰动）"
    设 $A,B\in\mathbb{R}^{m\times n}$，奇异值分别为 $\sigma_1\ge\cdots\ge\sigma_p$ 与 $\tau_1\ge\cdots\ge\tau_p$，$p=\min(m,n)$。则

    $$|\sigma_i-\tau_i|\le\|A-B\|_2,\qquad i=1,\dots,p.$$

??? note "证明"
    **要证**：$|\sigma_i-\tau_i|\le\|A-B\|_2$ 对 $i=1,\dots,p$ 成立。

    **已知**：(1) 对称矩阵的 Weyl 定理：若 Hermite 矩阵 $H_1,H_2$ 的特征值降序为 $\lambda_i,\mu_i$，则 $|\lambda_i-\mu_i|\le\|H_1-H_2\|_2$；(2) 对 $E\in\mathbb{R}^{m\times n}$，$H_E=\begin{pmatrix}0&E\\E^T&0\end{pmatrix}$ 的特征值为 $\pm\sigma_i(E)$ 及可能的零。

    **第一步**：令 $H_A=\begin{pmatrix}0&A\\A^T&0\end{pmatrix}$，$H_B=\begin{pmatrix}0&B\\B^T&0\end{pmatrix}$。$H_A$ 的前 $p$ 个特征值（降序）正是 $\sigma_1,\dots,\sigma_p$，$H_B$ 同理为 $\tau_1,\dots,\tau_p$。

    **第二步**：对满足 $\|x\|_2^2+\|y\|_2^2=1$ 的 $(x,y)$，有 $\|H_E(x,y)\|_2^2=\|Ey\|_2^2+\|E^Tx\|_2^2\le\|E\|_2^2$，取 $x,y$ 为 $A-B$ 的首个左右奇异向量并同除以 $\sqrt2$ 可使等号成立，故 $\|H_A-H_B\|_2=\|A-B\|_2$。代入 Weyl 定理即得所需不等式。

    **结论**：奇异值按降序对应时满足 Lipschitz 估计。$\square$

## 2. Moore–Penrose 伪逆与最小二乘

最小二乘问题 $\min_{\boldsymbol x}\|A\boldsymbol x-\boldsymbol b\|_2$ 在 $A$ 列满秩时由法方程 $A^TA\boldsymbol x=A^T\boldsymbol b$ 唯一求解；当 $A$ 奇异或行数小于列数时，最小二乘解不唯一。奇异值分解给出统一刻画，并从中挑出 2 范数最小的那个解。

!!! abstract "定义 2.1（Moore–Penrose 伪逆）"
    设 $A\in\mathbb{R}^{m\times n}$。若 $X\in\mathbb{R}^{n\times m}$ 满足 $AXA=A$、$XAX=X$、$(AX)^T=AX$、$(XA)^T=XA$，则称 $X$ 为 $A$ 的 **Moore–Penrose 广义逆**（伪逆），记作 $A^\dagger$。

!!! abstract "定理 2.1（伪逆的 SVD 表示与最小范数解）"
    设 $A=U\Sigma V^T$，$\operatorname{rank}(A)=r$，并记 $\Sigma^\dagger=\operatorname{diag}(1/\sigma_1,\dots,1/\sigma_r,0,\dots)\in\mathbb{R}^{n\times m}$。则 $A^\dagger=V\Sigma^\dagger U^T$ 满足四条 Penrose 条件；对任意 $\boldsymbol b\in\mathbb{R}^m$，$\boldsymbol x^\dagger=A^\dagger\boldsymbol b$ 是最小二乘问题的解，并且在所有最小二乘解中 2 范数最小。

??? note "证明"
    **要证**：$A^\dagger=V\Sigma^\dagger U^T$ 满足四条 Penrose 条件，且 $\boldsymbol x^\dagger=A^\dagger\boldsymbol b$ 最小化 $\|A\boldsymbol x-\boldsymbol b\|_2$ 并在所有最小化点中 $\|\boldsymbol x\|_2$ 最小。

    **已知**：(1) $A=U\Sigma V^T$，$U,V$ 正交；(2) $\Sigma\Sigma^\dagger\Sigma=\Sigma$，$\Sigma^\dagger\Sigma\Sigma^\dagger=\Sigma^\dagger$；(3) $\Sigma\Sigma^\dagger$ 与 $\Sigma^\dagger\Sigma$ 都是对称对角阵。

    **第一步**：由 $\Sigma\Sigma^\dagger\Sigma=\Sigma$ 得 $AA^\dagger A=U\Sigma\Sigma^\dagger\Sigma V^T=A$，同理 $A^\dagger AA^\dagger=A^\dagger$；又 $AA^\dagger=U\Sigma\Sigma^\dagger U^T$ 与 $A^\dagger A=V\Sigma^\dagger\Sigma V^T$ 均对称，故四条 Penrose 条件成立。

    **第二步**：对任意 $\boldsymbol b$，令 $\boldsymbol x=V\boldsymbol z$，$\boldsymbol c=U^T\boldsymbol b$。则

    $$\|A\boldsymbol x-\boldsymbol b\|_2^2=\|\Sigma\boldsymbol z-\boldsymbol c\|_2^2=\sum_{i=1}^r(\sigma_i z_i-c_i)^2+\sum_{i=r+1}^m c_i^2.$$

    前 $r$ 个分量要求 $z_i=c_i/\sigma_i$ 才能取到最小值；$z_{r+1},\dots,z_n$ 可任意，为使 $\|\boldsymbol x\|_2=\|\boldsymbol z\|_2$ 最小应取它们全为零。于是 $\boldsymbol z=\Sigma^\dagger\boldsymbol c$，即 $\boldsymbol x^\dagger=V\Sigma^\dagger U^T\boldsymbol b$。

    **结论**：$A^\dagger$ 为伪逆且 $\boldsymbol x^\dagger$ 为最小范数最小二乘解。$\square$

当 $A$ 可逆时 $A^\dagger=A^{-1}$；当 $A$ 列满秩时 $A^\dagger=(A^TA)^{-1}A^T$；当 $A$ 行满秩时 $A^\dagger=A^T(AA^T)^{-1}$。伪逆把解方程、最小二乘与最小范数三种情形统一为同一个 $A^\dagger\boldsymbol b$。

直接用 SVD 计算最小二乘解比先形成 $A^TA$ 更稳定：$A$ 列满秩时 $\kappa_2(A)^2=\kappa_2(A^TA)$，形成 $A^TA$ 会把条件数平方，例如 $1+\varepsilon^2$ 在浮点舍入下可能变成 $1$，从而丢失 $A$ 的量级仅为 $\varepsilon$ 的信息。

## 3. 低秩逼近与数值秩

如果只保留前 $k$ 个奇异值及其奇异向量，得到 $\operatorname{rank}(A_k)\le k$ 的矩阵；下面的 Eckart–Young 定理说明这是所有秩不超过 $k$ 的矩阵中对 $A$ 的最佳逼近。

!!! abstract "定理 3.1（Eckart–Young，2 范数）"
    设 $A=U\Sigma V^T$，$\operatorname{rank}(A)=r$，对 $0\le k<r$ 令

    $$A_k=\sum_{i=1}^k\sigma_i\boldsymbol u_i\boldsymbol v_i^T.$$

    则对任意满足 $\operatorname{rank}(B)\le k$ 的 $B$，有 $\|A-B\|_2\ge\sigma_{k+1}$，且 $\|A-A_k\|_2=\sigma_{k+1}$。

??? note "证明"
    **要证**：对任意秩不超过 $k$ 的 $B$ 有 $\|A-B\|_2\ge\sigma_{k+1}$，而 $B=A_k$ 时取到等号。

    **已知**：(1) $A=U\Sigma V^T$ 为奇异值分解；(2) $\operatorname{rank}(B)\le k$ 时 $\dim\mathcal N(B)\ge n-k$；(3) $\boldsymbol v_1,\dots,\boldsymbol v_{k+1}$ 标准正交。

    **第一步**：子空间 $\operatorname{span}\{\boldsymbol v_1,\dots,\boldsymbol v_{k+1}\}$ 与 $\mathcal N(B)$ 的维数之和为 $(k+1)+(n-k)>n$，故交非平凡。取交中的单位向量 $\boldsymbol x$，则 $B\boldsymbol x=0$ 且 $\boldsymbol x=\sum_{i=1}^{k+1}(\boldsymbol v_i^T\boldsymbol x)\boldsymbol v_i$。

    **第二步**：于是

    $$\|(A-B)\boldsymbol x\|_2^2=\|A\boldsymbol x\|_2^2=\sum_{i=1}^{k+1}\sigma_i^2(\boldsymbol v_i^T\boldsymbol x)^2\ge\sigma_{k+1}^2\sum_{i=1}^{k+1}(\boldsymbol v_i^T\boldsymbol x)^2=\sigma_{k+1}^2.$$

    故 $\|A-B\|_2\ge\sigma_{k+1}$。另一方面 $A-A_k=\sum_{i=k+1}^r\sigma_i\boldsymbol u_i\boldsymbol v_i^T$ 的非零奇异值为 $\sigma_{k+1},\dots,\sigma_r$，其 2 范数为 $\sigma_{k+1}$。

    **结论**：截断奇异值分解在 2 范数下最优。$\square$

!!! abstract "推论 3.1（Frobenius 范数下的最佳性）"
    在定理 3.1 的记号下，$\|A-A_k\|_F=\left(\sum_{i=k+1}^r\sigma_i^2\right)^{1/2}$；对任意 $\operatorname{rank}(B)\le k$ 的 $B$，有 $\|A-B\|_F\ge\|A-A_k\|_F$。

上述 Frobenius 结论可由奇异值的 Mirsky 不等式 $\sum_{i=1}^p(\sigma_i(A)-\sigma_i(B))^2\le\|A-B\|_F^2$ 推出：秩不超过 $k$ 时 $\sigma_{k+1}(B)=\cdots=\sigma_p(B)=0$，将 $\sigma_i(A)$ 在 $i>k$ 的平方和截出即可。

!!! abstract "定义 3.1（数值秩）"
    给定容差 $\tau>0$，称 $A$ 的奇异值中大于 $\tau$ 的个数为 $A$ 在容差 $\tau$ 下的**数值秩**（numerical rank）。常用取法为 $\tau=\max(m,n)\varepsilon\sigma_1$，其中 $\varepsilon$ 是机器精度。

若某些奇异值落在容差附近，数值秩的判定对扰动敏感；应同时观察相邻奇异值之间的间隙，而不能只检查是否严格为零。低秩逼近则用于图像压缩、去噪、主成分分析与模型降阶：截断到前 $k$ 项相当于保留主要能量并丢弃次要方向。

## 4. 二对角化与隐式 SVD 迭代

计算 SVD 不能显式形成 $A^TA$：那会把条件数平方。标准路线是先用正交变换把 $A$ 化为上二对角阵 $B$，再隐式地对三对角阵 $B^TB$ 做带位移的对称 QR 迭代，使奇异值从 $B$ 的对角线上收敛出来。

### 4.1 Householder 二对角化

**算法 4.1（Householder 二对角化）** 设 $A\in\mathbb{R}^{m\times n}$，$m\ge n$。交替进行左右 Householder 变换：

1. 对 $k=1,\dots,n$，取 Householder 变换 $P_k$，使左乘 $P_k^T$ 后第 $k$ 列在 $k+1:m$ 行为零；
2. 若 $k<n-1$，取 Householder 变换 $H_k$，使右乘 $H_k$ 后第 $k$ 行在 $k+2:n$ 列为零；
3. 继续交替，最终得到正交矩阵 $U,V$ 及上二对角阵 $B$：

$$U^TAV=\begin{pmatrix}B\\0\end{pmatrix},\qquad B=\begin{pmatrix}\delta_1&\gamma_1&&\\&\ddots&\ddots&\\&&\ddots&\gamma_{n-1}\\&&&\delta_n\end{pmatrix}.$$

此时的 $B^TB$ 是对称三对角阵，对角元为 $\delta_i^2+\gamma_{i-1}^2$，非对角元为 $\delta_i\gamma_i$（约定 $\gamma_0=0$）；所以二对角化正是对 $A^TA$ 三对角化的隐式实现，却没有真正形成乘积。这一阶段需 $4mn^2-4n^3/3$ 次运算；若同时累积 $U$ 和 $V$，还要分别增加 $4m^2n-4n^3/3$ 与 $4n^3/3$。

### 4.2 带 Wilkinson 位移的 SVD 迭代

对 $T=B^TB$ 的右下 $2\times2$ 块

$$T_2=\begin{pmatrix}\delta_{n-1}^2+\gamma_{n-2}^2&\delta_{n-1}\gamma_{n-1}\\\delta_{n-1}\gamma_{n-1}&\delta_n^2+\gamma_{n-1}^2\end{pmatrix},$$

**算法 4.2（带 Wilkinson 位移的 SVD 迭代）** 取其两个特征值中靠近 $\delta_n^2+\gamma_{n-1}^2$ 的那个作为位移 $\mu$。为在不形成 $T$ 的前提下完成一步隐式 QR 迭代，先由向量 $(\delta_1^2-\mu,\delta_1\gamma_1)^T$ 确定第一个 Givens 旋转，再在 $B$ 上左右交替追赶产生的非对角元：左乘 $G(1,2)$ 消去 $(2,1)$ 会在 $(1,3)$ 产生非零元，右乘 $G(2,3)$ 消去 $(1,3)$ 又会在 $(3,2)$ 产生非零元，如此交替直到恢复上二对角形。一般一步需要 $30n$ 次四则运算和 $2n$ 次开方。

迭代开始前要处理可约情形：$T$ 不可约当且仅当 $\delta_j\gamma_j\ne0$（$j=1,\dots,n-1$）。若某个 $\gamma_j=0$，则 $B$ 分块对角，问题裂成两个低阶二对角阵；若某个 $\delta_j=0$ 而 $\gamma_j\ne0$，可用 Givens 变换把 $B$ 的第 $j$ 行化为零，再按同样的方式分裂。

## 5. SVD 算法、收敛准则与计算代价

把二对角化与迭代配合收敛判定，得到完整的 SVD 算法。收敛准则是当 $|\delta_j|\le\varepsilon\|B\|_\infty$ 或 $|\gamma_j|\le\varepsilon(|\delta_j|+|\delta_{j+1}|)$ 时把该元视为零，其中 $\varepsilon$ 略大于机器精度。

**算法 5.1（SVD 算法）** 输入 $A\in\mathbb{R}^{m\times n}$（$m\ge n$）。

1. 二对角化：用算法 4.1 得到 $U^TAV=\begin{pmatrix}B\\0\end{pmatrix}$。
2. 收敛判定：把满足 $|b_{i,i+1}|\le(|b_{ii}|+|b_{i+1,i+1}|)\varepsilon$ 的超对角元置零，把满足 $|b_{ii}|\le\|B\|_\infty\varepsilon$ 的对角元置零。
3. 分裂与停止：确定最大 $p$ 与最小 $q$，使 $B=\operatorname{diag}(B_{11},B_{22},B_{33})$，其中 $B_{11}$ 为 $p$ 阶、$B_{33}$ 为 $q$ 阶对角阵、$B_{22}$ 的超对角元均非零。若 $q=n$，输出结果并停止。
4. 迭代：若 $B_{22}$ 有零对角元（最后一个除外），用 Givens 变换把对应行化为零并累积到 $U$，回到步骤 2；否则对 $B_{22}$ 施行算法 4.2，把所得变换累积到 $U,V$，回到步骤 2。

这一算法的渐近收敛速度是三次的。只计算奇异值时，平均运算量约为 $4mn^2-4n^3/3$；计算完整分解时约为 $4m^2n+8mn^2+9n^3$。除 QR 路线外，还有 Jacobi 方法、二分法和分而治之法：单边 Jacobi 只旋转 $A$ 的列使其正交，列范数即为奇异值，对小奇异值有较高相对精度；二分法适合求指定奇异值；分而治之法便于并行计算大型矩阵的全部奇异值。

## 例题

!!! example "例 6.1（2 阶矩阵的 SVD 与秩 1 逼近）"
    设 $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$，求其奇异值分解及最佳秩 1 逼近。

??? note "解答"
    $A$ 的特征值为 $3,-1$，对应单位特征向量 $\boldsymbol q_1=(1,1)^T/\sqrt2$、$\boldsymbol q_2=(1,-1)^T/\sqrt2$。奇异值为 $3,1$，取

    $$U=\frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad V=\frac{1}{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix},\qquad \Sigma=\operatorname{diag}(3,1),$$

    则 $A=U\Sigma V^T$。最佳秩 1 逼近为

    $$A_1=3\boldsymbol u_1\boldsymbol v_1^T=\frac{3}{2}\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad \|A-A_1\|_2=1,\quad \|A-A_1\|_F=1.$$

!!! example "例 6.2（秩亏最小二乘的最小范数解）"
    设 $A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$，$\boldsymbol b=(2,0)^T$，用伪逆求最小范数最小二乘解。

??? note "解答"
    $A^TA=\begin{pmatrix}2&2\\2&2\end{pmatrix}$ 的特征值为 $4,0$，故 $A$ 只有一个非零奇异值 $\sigma_1=2$，对应 $\boldsymbol u_1=\boldsymbol v_1=(1,1)^T/\sqrt2$。于是

    $$A^\dagger=\frac{1}{\sigma_1}\boldsymbol v_1\boldsymbol u_1^T=\frac{1}{4}\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad \boldsymbol x^\dagger=A^\dagger\boldsymbol b=\begin{pmatrix}1/2\\1/2\end{pmatrix}.$$

    验证：$A\boldsymbol x^\dagger=(1,1)^T$，残差 $\boldsymbol b-A\boldsymbol x^\dagger=(1,-1)^T$ 与 $\mathcal R(A)$ 正交，且 $\|\boldsymbol x^\dagger\|_2=\sqrt{1/2}$ 在该问题所有最小二乘解中最小。

!!! example "例 6.3（条件数与数值秩）"
    设 $A=\operatorname{diag}(1,10^{-6})$，取机器精度 $\varepsilon=10^{-16}$、$\tau=\max(m,n)\varepsilon\sigma_1$，求条件数与数值秩。

??? note "解答"
    $A$ 已是对角阵，奇异值为 $1,10^{-6}$，故 $\operatorname{cond}_2(A)=10^6$。由 $m=n=2$，阈值 $\tau=2\times10^{-16}\times1=2\times10^{-16}$；两个奇异值都超过 $\tau$，数值秩为 $2$。若取 $\tau=10^{-5}$，则只有 $1$ 超过阈值，数值秩降为 $1$，这提醒我们数值秩依赖于所选容差。

## 习题

1. 设 $A\in\mathbb{R}^{m\times n}$。证明 $A$ 的非零奇异值的平方正好是 $A^TA$ 与 $AA^T$ 的非零特征值。
2. 证明对称矩阵的奇异值正好是其特征值的绝对值。
3. 设 $\boldsymbol x,\boldsymbol y\in\mathbb{R}^n$，给出计算 $c=\cos\theta$ 与 $s=\sin\theta$ 的方法，使 $[\boldsymbol x,\boldsymbol y]\begin{pmatrix}c&s\\-s&c\end{pmatrix}$ 的两列正交；并说明它在单边 Jacobi SVD 中的作用。

??? note "习题答案"
    **1.** 写 $A=U\Sigma V^T$，则 $A^TA=V\Sigma^T\Sigma V^T$、$AA^T=U\Sigma\Sigma^TU^T$。$\Sigma^T\Sigma$ 的非零对角元正是 $\sigma_1^2,\dots,\sigma_r^2$，故结论成立。

    **2.** 由对称矩阵的谱分解 $A=Q\Lambda Q^T$，取 $U=Q$、$\Sigma=\operatorname{diag}(|\lambda_1|,\dots,|\lambda_n|)$、$V=Q\operatorname{diag}(\operatorname{sign}\lambda_1,\dots,\operatorname{sign}\lambda_n)$（零特征值处符号任取）即得 $A=U\Sigma V^T$，所以奇异值为 $|\lambda_i|$。

    **3.** 记 $\alpha=\boldsymbol x^T\boldsymbol y$，令旋转后两列为 $\boldsymbol u=c\boldsymbol x-s\boldsymbol y$、$\boldsymbol v=s\boldsymbol x+c\boldsymbol y$。由 $\boldsymbol u^T\boldsymbol v=0$ 得 $\tan2\theta=2\alpha/(\|\boldsymbol y\|_2^2-\|\boldsymbol x\|_2^2)$；取 $\theta\in(-\pi/4,\pi/4]$ 及相应的 $c,s$ 即可。单边 Jacobi SVD 反复对 $A$ 的列对施加这种旋转，使各列两两正交，最终列范数给出奇异值、累积的旋转给出右奇异向量。

## 相关页面

- 先修：[正交变换与 QR 分解](orthogonal-qr.md)、[向量范数与矩阵范数](norms.md)、[最小二乘问题](least-squares.md)、[特征值问题的数值方法](eigenvalue.md)
- 后续：[Krylov 子空间方法与共轭梯度法](krylov-cg.md)、[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
- 应用：[图矩阵与图空间](../../graph/graph-matrix.md)、[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)
